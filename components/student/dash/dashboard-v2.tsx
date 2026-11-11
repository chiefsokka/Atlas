"use client";

import "./dash.css";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { useSession } from "next-auth/react";
import { ArrowRight, Check, FileQuestion, FileSearch, Layers, ListChecks, PlayCircle, Sparkles } from "lucide-react";
import { format } from "date-fns";
import { subjectColor } from "@/lib/subject-color";
import { EmptyState } from "@/components/shared/empty-state";
import { FunFact, pool, type G } from "@/components/shared/greeting";
import { demoData } from "./demo-data";

export interface DashboardData {
  performance: { levelIndex: number; levelName: string; ascentScore: number; progress: number; nextName: string | null; attempts: number; adviceLine: string | null; adviceFromPip: boolean } | null;
  streakDays: number;
  subjectProgress: { subject: { id: string; name: string; color: string }; accuracy: number | null; attempted: number; targetGrade: number | null }[];
  upcomingAssignments: { id: string; title: string; type: string; dueDate: string | null; classroom: string; submitted: boolean }[];
  recentActivity: { id: string; type: string; createdAt: string }[];
  diagnostic: { weakAreas: { topic: string; severity: string }[] } | null;
  recentMocks: { id: string; score: number | null; maxScore: number | null; subject: { name: string } | null; completedAt: string }[];
  studyPlan: { weeks?: { weekNumber: number; days?: { day: string; tasks: { subject: string; task: string; minutes: number }[] }[] }[] } | null;
}

/** Counts up to a number once, with requestAnimationFrame only while it is moving. */
function useCount(target: number, ms = 1100) {
  const [v, setV] = useState(0);
  useEffect(() => {
    if (document.documentElement.getAttribute("data-perf") === "on" || window.matchMedia("(prefers-reduced-motion: reduce)").matches) { setV(target); return; }
    let raf = 0;
    const t0 = performance.now();
    const step = (t: number) => {
      const k = Math.min(1, (t - t0) / ms);
      setV(Math.round(target * (1 - Math.pow(1 - k, 3))));
      if (k < 1) raf = requestAnimationFrame(step);
    };
    raf = requestAnimationFrame(step);
    return () => cancelAnimationFrame(raf);
  }, [target, ms]);
  return v;
}

const pad = (n: number) => String(n).padStart(2, "0");

function Head({ no, label, extra }: { no: number; label: string; extra?: React.ReactNode }) {
  return (
    <h2 className="dv-head">
      <b>{pad(no)}</b> / <span>{label}</span>
      {extra}
    </h2>
  );
}

/** The ascent dial: the landing page's compass. The arc is the Ascent score, the needle points at it. */
function Dial({ score, hasData }: { score: number; hasData: boolean }) {
  const [on, setOn] = useState(false);
  useEffect(() => { const id = requestAnimationFrame(() => setOn(true)); return () => cancelAnimationFrame(id); }, []);
  const R = 98, C = 2 * Math.PI * R;
  const frac = hasData ? Math.max(0.02, Math.min(1, score / 100)) : 0;
  const ticks = useMemo(
    () => Array.from({ length: 60 }, (_, i) => {
      const a = (i * 6 * Math.PI) / 180, big = i % 5 === 0, r1 = 112, r2 = big ? 104 : 108;
      return <line key={i} className={big ? "t t5" : "t"} x1={120 + Math.sin(a) * r1} y1={120 - Math.cos(a) * r1} x2={120 + Math.sin(a) * r2} y2={120 - Math.cos(a) * r2} />;
    }),
    []
  );
  return (
    <svg viewBox="0 0 240 240" role="img" aria-label={hasData ? `Ascent score ${score} out of 100` : "Ascent dial, no data yet"}>
      <circle className="tr" cx="120" cy="120" r="116" />
      {ticks}
      <circle className="track" cx="120" cy="120" r={R} />
      <circle className="arc" cx="120" cy="120" r={R} strokeDasharray={C} strokeDashoffset={on ? C * (1 - frac) : C} />
      <circle className="face" cx="120" cy="120" r="82" />
      <text className="lbl" x="120" y="68">0</text>
      <text className="lbl" x="178" y="123">25</text>
      <text className="lbl" x="120" y="180">50</text>
      <text className="lbl" x="62" y="123">75</text>
      <g className={hasData ? "needle" : "needle sway"} style={{ transform: `rotate(${on && hasData ? frac * 360 : 0}deg)` }}>
        <polygon className="n1" points="120,40 127,120 113,120" />
        <polygon className="n2" points="120,200 127,120 113,120" />
      </g>
      <circle className="pin" cx="120" cy="120" r="7" />
    </svg>
  );
}

const TILES = [
  { href: "/student/question-bank", label: "Question bank", hint: "Practise by topic", icon: FileQuestion },
  { href: "/student/flashcards", label: "Flashcards", hint: "Spaced repetition", icon: Layers },
  { href: "/student/ai-assistant", label: "Ask Pip", hint: "Your AI tutor", icon: Sparkles },
  { href: "/student/videos", label: "Video solutions", hint: "Worked answers", icon: PlayCircle },
  { href: "/student/practice-test", label: "Practice test", hint: "Timed, 100 marks", icon: ListChecks },
  { href: "/student/coursework-checker", label: "Coursework check", hint: "Criterion feedback", icon: FileSearch },
];

export function DashboardV2({ demo }: { demo?: boolean } = {}) {
  const { data: session } = useSession();
  const [data, setData] = useState<DashboardData | null>(null);
  const [error, setError] = useState(false);
  const [g, setG] = useState<G | null>(null);
  const [done, setDone] = useState<number[]>([]);
  const root = useRef<HTMLDivElement>(null);
  const last = useRef("");
  const dayKey = format(new Date(), "yyyy-MM-dd");

  useEffect(() => {
    if (demo) { setData(demoData()); return; }
    fetch("/api/student/dashboard", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then(setData)
      .catch(() => setError(true));
  }, [demo]);

  const hour = new Date().getHours();
  const roll = useCallback(() => {
    const options = pool(hour).filter((x) => x.text !== last.current);
    const next = options[Math.floor(Math.random() * options.length)];
    last.current = next.text;
    setG(next);
  }, [hour]);
  useEffect(() => { roll(); }, [roll]);

  useEffect(() => {
    try { setDone(JSON.parse(localStorage.getItem(`atlas-route-${dayKey}`) ?? "[]")); } catch { setDone([]); }
  }, [dayKey]);
  const toggle = (i: number) => {
    setDone((d) => {
      const n = d.includes(i) ? d.filter((x) => x !== i) : [...d, i];
      try { localStorage.setItem(`atlas-route-${dayKey}`, JSON.stringify(n)); } catch { /* private mode */ }
      return n;
    });
  };

  /* One pointer listener for every panel's spotlight; it writes two CSS variables on the hovered panel, once a frame. */
  useEffect(() => {
    const el = root.current;
    if (!el) return;
    let raf = 0, tx: HTMLElement | null = null, px = 0, py = 0;
    const move = (e: PointerEvent) => {
      if (e.pointerType !== "mouse" || document.documentElement.getAttribute("data-perf") === "on") return;
      const c = (e.target as HTMLElement).closest<HTMLElement>(".dv-card");
      if (!c) return;
      const r = c.getBoundingClientRect();
      tx = c; px = e.clientX - r.left; py = e.clientY - r.top;
      if (!raf) raf = requestAnimationFrame(() => { raf = 0; tx?.style.setProperty("--px", `${px}px`); tx?.style.setProperty("--py", `${py}px`); });
    };
    el.addEventListener("pointermove", move, { passive: true });
    return () => { el.removeEventListener("pointermove", move); cancelAnimationFrame(raf); };
  }, [data]);

  const streak = useCount(data?.streakDays ?? 0);

  if (error) return <EmptyState title="Couldn't load your dashboard" description="Please refresh the page. If it keeps happening, log out and back in." />;
  if (!data) {
    return (
      <div className="dv" aria-busy="true" aria-label="Loading your dashboard">
        <div className="dv-skel" style={{ height: 300, marginBottom: 16 }} />
        <div className="dv-grid"><div className="dv-skel dv-s7" /><div className="dv-skel dv-s5" /></div>
      </div>
    );
  }

  const firstName = session?.user?.name?.split(" ")[0] ?? (demo ? "Affan" : "there");
  const todayName = format(new Date(), "EEEE");
  const tasks = data.studyPlan?.weeks?.[0]?.days?.find((d) => d.day === todayName)?.tasks ?? [];
  const minutes = tasks.reduce((n, t) => n + t.minutes, 0);
  const doneCount = done.filter((i) => i < tasks.length).length;
  const weak = data.diagnostic?.weakAreas?.find((w) => w.severity === "high") ?? data.diagnostic?.weakAreas?.[0];
  const due = data.upcomingAssignments.filter((a) => !a.submitted).slice(0, 4);
  const perf = data.performance;
  const greeting = g?.text ?? (hour < 12 ? "Good morning" : hour < 18 ? "Good afternoon" : "Good evening");
  let n = 0;
  const idx = () => n++;
  const trail = Array.from({ length: 14 }, (_, i) => i);

  return (
    <div className="dv" ref={root}>
      {/* ── 00 / stage ── */}
      <section className="dv-hero" aria-label="Today">
        <div>
          <p className="dv-eyebrow" data-i style={{ ["--i" as string]: idx() }}><b>ATLAS / 01</b>{format(new Date(), "EEEE d MMMM")}</p>
          <h1 className="dv-h1" data-i style={{ ["--i" as string]: idx() }}>
            <button type="button" onClick={roll} title="Tap for another greeting">{greeting},</button> <em>{firstName}.</em>
          </h1>
          {g && <p className="dv-note" data-i style={{ ["--i" as string]: idx() }}>{g.note}</p>}
          <p className="dv-lede" data-i style={{ ["--i" as string]: idx() }}>
            {tasks.length > 0 ? (
              <><strong>{tasks.length} {tasks.length === 1 ? "stop" : "stops"}</strong> on today&apos;s route, about <strong>{minutes} minutes</strong>.</>
            ) : (
              <>Nothing is plotted for today yet. Open your study plan, or try a few questions to get Atlas tracking.</>
            )}
            {due.length > 0 && <> <strong>{due.length} due soon</strong> from your classes.</>}
          </p>
          <div className="dv-cta" data-i style={{ ["--i" as string]: idx() }}>
            <Link href={tasks.length ? "/student/study-plan" : "/student/question-bank"} className="dv-btn">
              {tasks.length ? "Open my route" : "Try a few questions"} <ArrowRight className="h-4 w-4" aria-hidden />
            </Link>
            <Link href="/student/practice-test" className="dv-ghost">Take a practice test</Link>
          </div>
        </div>
        <div className="dv-dial" data-i style={{ ["--i" as string]: idx() }}>
          <Link href="/student/diagnostic" aria-label={perf ? `Your level is ${perf.levelName}. Open your diagnostics.` : "Open your diagnostics"}>
            <Dial score={perf?.ascentScore ?? 0} hasData={!!perf && perf.attempts > 0} />
            <div className="dv-dial-cap">
              <b>{perf && perf.attempts > 0 ? perf.levelName : "Not yet charted"}</b>
              <span>
                {perf && perf.attempts > 0
                  ? <>Ascent <em>{perf.ascentScore}</em>/100{perf.nextName ? ` · next: ${perf.nextName}` : " · top of the map"}</>
                  : "Answer questions to chart your level"}
              </span>
            </div>
          </Link>
        </div>
      </section>

      <div className="dv-fact" data-i style={{ ["--i" as string]: idx() }}><FunFact /></div>

      <div className="dv-grid">
        {/* ── 01 / route ── */}
        <section className="dv-card dv-s7" aria-labelledby="dv-route" data-i style={{ ["--i" as string]: idx() }}>
          <Head no={1} label="Today's route" extra={tasks.length > 0 ? <span className="sp">{doneCount}/{tasks.length} · {minutes} min</span> : undefined} />
          <span id="dv-route" className="sr-only">Today&apos;s route</span>
          {tasks.length === 0 ? (
            <p className="dv-empty">
              Nothing planned. <Link href="/student/study-plan">Open your study plan</Link> or <Link href="/student/question-bank">try a few questions</Link>.
            </p>
          ) : (
            <ol className="dv-route" style={{ ["--done" as string]: tasks.length > 1 ? Math.min(1, doneCount / (tasks.length - 1)) : doneCount ? 1 : 0 }}>
              {tasks.map((t, i) => {
                const isDone = done.includes(i);
                return (
                  <li key={i} className="dv-stop" data-done={isDone}>
                    <button type="button" className="dv-node" onClick={() => toggle(i)} aria-pressed={isDone} aria-label={`${isDone ? "Mark not done" : "Mark done"}: ${t.subject}, ${t.task}`}>
                      <Check className="h-3.5 w-3.5" aria-hidden />
                    </button>
                    <div>
                      <span className="dv-subj">{t.subject}</span>
                      <span className="dv-what">{t.task}</span>
                    </div>
                    <span className="dv-min">{t.minutes}m</span>
                  </li>
                );
              })}
            </ol>
          )}
        </section>

        {/* ── 02 / streak ── */}
        <section className="dv-card dv-s5" aria-labelledby="dv-streak" data-i style={{ ["--i" as string]: idx() }}>
          <Head no={2} label="Streak" />
          <span id="dv-streak" className="sr-only">{data.streakDays} day streak</span>
          <p className="dv-streak-n" aria-hidden>{streak}<small>{data.streakDays === 1 ? "day" : "days"}</small></p>
          <div className="dv-trail" aria-hidden>
            {trail.map((i) => {
              const from = 14 - Math.min(14, data.streakDays);
              const on = i >= from && data.streakDays > 0;
              return <i key={i} className={on ? (i === 13 ? "on now" : "on") : ""} />;
            })}
          </div>
          <p className="dv-cap">
            {data.streakDays === 0 ? "Do one thing today to start your streak." : data.streakDays >= 7 ? "A full week and counting. Keep the line unbroken." : "Come back tomorrow to keep it going."}
          </p>
        </section>

        {/* ── 03 / focus ── */}
        <section className="dv-card dv-s5" aria-labelledby="dv-focus" data-i style={{ ["--i" as string]: idx() }}>
          <Head no={3} label={perf?.adviceLine && perf.adviceFromPip ? "Pip says" : "Focus"} />
          <span id="dv-focus" className="sr-only">Focus</span>
          {perf?.adviceLine ? (
            <>
              <p className="dv-focus">{perf.adviceLine}</p>
              <Link href="/student/practice-test" className="dv-link">Targeted practice test <ArrowRight className="h-3.5 w-3.5" aria-hidden /></Link>
            </>
          ) : weak ? (
            <>
              <p className="dv-focus">Atlas noticed <em>{weak.topic}</em> needs attention.</p>
              <Link href="/student/question-bank" className="dv-link">Practise it <ArrowRight className="h-3.5 w-3.5" aria-hidden /></Link>
            </>
          ) : (
            <>
              <p className="dv-focus">Answer a few questions and Pip will start tracking your level and your weak spots.</p>
              <Link href="/student/question-bank" className="dv-link">Open the question bank <ArrowRight className="h-3.5 w-3.5" aria-hidden /></Link>
            </>
          )}
        </section>

        {/* ── 04 / due ── */}
        <section className="dv-card dv-s7" aria-labelledby="dv-due" data-i style={{ ["--i" as string]: idx() }}>
          <Head no={4} label="Due soon" />
          <span id="dv-due" className="sr-only">Due soon</span>
          {due.length === 0 ? (
            <p className="dv-empty">Nothing due. <Link href="/student/classroom">Join a classroom</Link> to see assignments here.</p>
          ) : (
            <ul className="dv-list">
              {due.map((a) => (
                <li key={a.id}>
                  <span className="dv-date">{a.dueDate ? <>{format(new Date(a.dueDate), "EEE")}<br />{format(new Date(a.dueDate), "d MMM")}</> : "Open"}</span>
                  <span className="t"><b>{a.title}</b><span>{a.classroom}</span></span>
                  <span className="dv-tag">{a.type.toLowerCase()}</span>
                </li>
              ))}
            </ul>
          )}
        </section>

        {/* ── 05 / subjects ── */}
        <section className="dv-card" aria-labelledby="dv-subj" data-i style={{ ["--i" as string]: idx() }}>
          <Head no={5} label="Your subjects" extra={<Link href="/student/subjects" className="sp">All subjects</Link>} />
          <span id="dv-subj" className="sr-only">Your subjects</span>
          {data.subjectProgress.length === 0 ? (
            <p className="dv-empty">No subjects selected yet. <Link href="/student/profile">Choose your subjects</Link> to start tracking progress.</p>
          ) : (
            <div className="dv-subjects">
              {data.subjectProgress.map((sp) => {
                const c = subjectColor(sp.subject.color);
                const acc = sp.accuracy != null ? Math.round(sp.accuracy) : null;
                return (
                  <Link key={sp.subject.id} href={`/student/subjects/${sp.subject.id}`} className="dv-subject" style={{ ["--c" as string]: c, ["--v" as string]: acc != null ? acc / 100 : 0 }}>
                    <ArrowRight className="go h-4 w-4" aria-hidden />
                    <b>{sp.subject.name}</b>
                    <p className="pc">{acc != null ? acc : "–"}{acc != null && <small>%</small>}</p>
                    <div className="dv-bar" aria-hidden><i /></div>
                    <p className="meta">{sp.attempted ? `${sp.attempted} attempted` : "Not started"}{sp.targetGrade ? ` · aim ${sp.targetGrade}` : ""}</p>
                  </Link>
                );
              })}
            </div>
          )}
        </section>

        {/* ── 06 / mocks ── */}
        {data.recentMocks.length > 0 && (
          <section className="dv-card dv-s6" aria-labelledby="dv-mock" data-i style={{ ["--i" as string]: idx() }}>
            <Head no={6} label="Recent mocks" extra={<Link href="/student/mock-exams" className="sp">All mocks</Link>} />
            <span id="dv-mock" className="sr-only">Recent mocks</span>
            <ul className="dv-list">
              {data.recentMocks.slice(0, 4).map((m) => (
                <li key={m.id}>
                  <span className="dv-date">{format(new Date(m.completedAt), "d MMM")}</span>
                  <span className="t"><b>{m.subject?.name ?? "Mock exam"}</b></span>
                  <span className="dv-score">{m.score != null && m.maxScore ? `${m.score}/${m.maxScore}` : "–"}</span>
                </li>
              ))}
            </ul>
          </section>
        )}

        {/* ── 07 / jump ── */}
        <section className={`dv-card ${data.recentMocks.length > 0 ? "dv-s6" : ""}`} aria-labelledby="dv-jump" data-i style={{ ["--i" as string]: idx() }}>
          <Head
            no={data.recentMocks.length > 0 ? 7 : 6}
            label="Jump to"
            extra={
              <button type="button" className="dv-key sp" onClick={() => window.dispatchEvent(new KeyboardEvent("keydown", { key: "k", ctrlKey: true }))}>
                Search <kbd>/</kbd>
              </button>
            }
          />
          <span id="dv-jump" className="sr-only">Jump to</span>
          <div className="dv-jump">
            {TILES.map((t) => (
              <Link key={t.href} href={t.href} className="dv-tile">
                <t.icon aria-hidden />
                <b>{t.label}</b>
                <span>{t.hint}</span>
              </Link>
            ))}
          </div>
        </section>
      </div>
    </div>
  );
}
