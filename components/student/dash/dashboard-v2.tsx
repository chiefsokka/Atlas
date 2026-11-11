"use client";

import "./dash.css";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useSession } from "next-auth/react";
import { Activity, ArrowRight, ArrowUpRight, CalendarRange, Check, FileQuestion, FileSearch, Layers, ListChecks, Sparkles, type LucideIcon } from "lucide-react";
import { format } from "date-fns";
import { EmptyState } from "@/components/shared/empty-state";
import { Mascot } from "@/components/shared/mascot";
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
type Subj = DashboardData["subjectProgress"][number];

const pad = (n: number) => String(n).padStart(2, "0");
const still = () => document.documentElement.getAttribute("data-perf") === "on" || window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const V = (o: Record<string, string | number>) => o as React.CSSProperties;

/** Counts up to a number once; requestAnimationFrame runs only while it is moving. */
function useCount(target: number, ms = 1200) {
  const [v, setV] = useState(0);
  useEffect(() => {
    if (still()) { setV(target); return; }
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

function Sec({ no, children, meta }: { no: number; children: React.ReactNode; meta?: React.ReactNode }) {
  return (
    <div className="dv-sec">
      <span className="no">{pad(no)}</span>
      <h2>{children}</h2>
      <span className="rule" aria-hidden />
      {meta}
    </div>
  );
}

/* ───────────────────────── the compass rose ─────────────────────────
   Every subject is a bearing. The length of its spoke is your accuracy, the shaded shape is your profile across
   subjects, and the needle rests on the bearing that needs you most (or follows whatever you point at). */
const R0 = 46, R1 = 150, CX = 200;
const at = (r: number, a: number): [number, number] => [CX + Math.sin(a) * r, CX - Math.cos(a) * r];

function Bearings({ subjects, ascent, charted, i0 }: { subjects: Subj[]; ascent: number; charted: boolean; i0: number }) {
  const router = useRouter();
  const [hot, setHot] = useState<number | null>(null);
  const [on, setOn] = useState(false);
  useEffect(() => { const id = requestAnimationFrame(() => setOn(true)); return () => cancelAnimationFrame(id); }, []);
  const n = subjects.length;
  const ang = (i: number) => (i / Math.max(1, n)) * Math.PI * 2;
  const val = (s: Subj) => (s.accuracy != null ? Math.max(0, Math.min(1, s.accuracy / 100)) : 0);

  const weakest = useMemo(() => {
    let w = -1;
    subjects.forEach((s, i) => { if (s.accuracy != null && (w < 0 || s.accuracy < (subjects[w].accuracy ?? 101))) w = i; });
    return w;
  }, [subjects]);
  const target = hot ?? (weakest >= 0 ? weakest : null);
  const ticks = useMemo(
    () => Array.from({ length: 72 }, (_, i) => {
      const a = (i * 5 * Math.PI) / 180, big = i % 6 === 0, [x1, y1] = at(186, a), [x2, y2] = at(big ? 176 : 181, a);
      return <line key={i} className={big ? "tk big" : "tk"} x1={x1} y1={y1} x2={x2} y2={y2} />;
    }),
    []
  );
  const area = n >= 3 ? subjects.map((s, i) => at(R0 + (R1 - R0) * val(s), ang(i)).map((x) => x.toFixed(1)).join(",")).join(" ") : "";
  const shown = hot != null ? subjects[hot] : null;
  const big = shown ? (shown.accuracy != null ? `${Math.round(shown.accuracy)}%` : "–") : charted ? String(ascent) : "–";
  const cap = shown ? "ACCURACY" : "ASCENT / 100";

  return (
    <>
      <div className="dv-rose" data-i style={V({ "--i": i0 })}>
        <svg viewBox="0 0 400 400" role="img" aria-label={`Compass rose of your subjects.${charted ? ` Ascent score ${ascent} out of 100.` : ""}`} style={V({ "--on": on ? 1 : 0 })} onMouseLeave={() => setHot(null)}>
          <g className="spin">{ticks}</g>
          <circle className="ring" cx={CX} cy={CX} r="170" />
          <circle className="ring dash" cx={CX} cy={CX} r={R1} />
          <circle className="ring dash" cx={CX} cy={CX} r={R0 + (R1 - R0) * 0.5} />
          <text className="card" x={CX} y="8">N</text><text className="card" x="393" y={CX + 1}>E</text><text className="card" x={CX} y="394">S</text><text className="card" x="7" y={CX + 1}>W</text>
          {area && <polygon className="area" points={area} />}
          {subjects.map((s, i) => {
            const a = ang(i), v = val(s), [x0, y0] = at(R0, a), [x1, y1] = at(R1, a), [xv, yv] = at(R0 + (R1 - R0) * v, a), [xn, yn] = at(163, a), [xh, yh] = at(170, a);
            return (
              <g key={s.subject.id} data-hot={hot === i} data-dim={hot != null && hot !== i} style={V({ "--k": i })}>
                <line className="sp-t" x1={x0} y1={y0} x2={x1} y2={y1} />
                {v > 0 && <line className="sp-v" pathLength={1} x1={x0} y1={y0} x2={xv} y2={yv} />}
                {v > 0 && <circle className="dot" cx={xv} cy={yv} r={hot === i ? 5 : 3.5} />}
                <text className="num" x={xn} y={yn + 0.5}>{pad(i + 1)}</text>
                <line className="hit" aria-hidden x1={x0} y1={y0} x2={xh} y2={yh} onMouseEnter={() => setHot(i)} onClick={() => router.push(`/student/subjects/${s.subject.id}`)} />
              </g>
            );
          })}
          <g className={target == null ? "needle sway" : "needle"} style={target == null ? undefined : { transform: `rotate(${on ? (ang(target) * 180) / Math.PI : 0}deg)` }}>
            <polygon className="n1" points={`${CX},64 ${CX + 5},${CX} ${CX - 5},${CX}`} />
            <polygon className="n2" points={`${CX},${CX + 44} ${CX + 5},${CX} ${CX - 5},${CX}`} />
          </g>
          <circle className="hub" cx={CX} cy={CX} r="38" />
          <text className="big" x={CX} y={CX + 7}>{big}</text>
          <text className="cap" x={CX} y={CX + 21}>{cap}</text>
        </svg>
        <p className="dv-heading">
          {shown ? <>Bearing {pad((hot ?? 0) + 1)} · <b>{shown.subject.name}</b></>
            : weakest >= 0 ? <>Heading · <b>{subjects[weakest].subject.name}</b> needs you most</>
            : <>No bearings yet · answer questions to chart them</>}
        </p>
      </div>

      <div className="dv-legend" data-i style={V({ "--i": i0 + 1 })}>
        <p className="dv-bearings-h"><span>Bearings · {pad(n)}</span><Link href="/student/subjects">All subjects</Link></p>
        {n === 0 ? (
          <p className="dv-empty" style={{ paddingTop: 12 }}>No subjects yet. <Link href="/student/profile">Choose your subjects</Link> and they will appear on the rose.</p>
        ) : (
          <ul className="dv-bearings" onMouseLeave={() => setHot(null)}>
            {subjects.map((s, i) => (
              <li key={s.subject.id}>
                <Link href={`/student/subjects/${s.subject.id}`} className="dv-bearing" data-hot={hot === i} onMouseEnter={() => setHot(i)} onFocus={() => setHot(i)} onBlur={() => setHot(null)}>
                  <span className="n">{pad(i + 1)}</span>
                  <b>{s.subject.name}</b>
                  <span className="v">{s.accuracy != null ? Math.round(s.accuracy) : "–"}{s.accuracy != null && <small>%</small>}</span>
                  <span className="s">{s.attempted ? `${s.attempted} attempted` : "Not started"}{s.targetGrade ? ` · aim ${s.targetGrade}` : ""}</span>
                </Link>
              </li>
            ))}
          </ul>
        )}
      </div>
    </>
  );
}

/* ───────────────────────── today's route, as a chart ───────────────────────── */
type Task = { subject: string; task: string; minutes: number };
function RouteChart({ tasks, done, toggle }: { tasks: Task[]; done: number[]; toggle: (i: number) => void }) {
  const n = tasks.length;
  const pts = tasks.map((_, i) => ({ x: ((i + 0.5) / n) * 1000, y: i % 2 ? 90 : 46 }));
  let d = `M0,68`;
  let px = 0, py = 68;
  for (const p of [...pts, { x: 1000, y: 68 }]) { const h = (p.x - px) / 2; d += ` C${px + h},${py} ${p.x - h},${p.y} ${p.x},${p.y}`; px = p.x; py = p.y; }
  const c = done.filter((i) => i < n).length;
  const next = tasks.findIndex((_, i) => !done.includes(i));
  let reach = 0;
  for (let i = 0; i < n && done.includes(i); i++) reach = i + 1;   // the lit line runs as far as the unbroken run of finished stops
  const p = reach === 0 ? 0 : reach === n ? 1 : (reach - 0.5) / n;
  return (
    <div className="dv-chart">
      <div className="dv-band" aria-hidden>
        <svg viewBox="0 0 1000 132" preserveAspectRatio="none"><path className="p0" d={d} /></svg>
        <svg className="lit" viewBox="0 0 1000 132" preserveAspectRatio="none" style={V({ "--p": p })}><path className="p1" d={d} /></svg>
        {pts.map((q, i) => (
          <button key={i} type="button" tabIndex={-1} className={`dv-node${i === next ? " next" : ""}`} aria-pressed={done.includes(i)} style={{ left: `${q.x / 10}%`, top: q.y }} onClick={() => toggle(i)}>
            {done.includes(i) ? <Check className="h-3.5 w-3.5" /> : pad(i + 1)}
          </button>
        ))}
        <span className="dv-flag">{c === n ? <b>Route complete</b> : <>Stop <b>{pad(Math.max(0, next) + 1)}</b> of {pad(n)}</>}</span>
      </div>
      <ol className="dv-stops" style={V({ "--n": n })}>
        {tasks.map((t, i) => {
          const isDone = done.includes(i);
          return (
            <li key={i}>
              <button type="button" className="dv-stop" aria-pressed={isDone} onClick={() => toggle(i)} aria-label={`${isDone ? "Mark not done" : "Mark done"}: ${t.subject}, ${t.task}`}>
                <span className="mk" aria-hidden>{isDone ? <Check className="h-3.5 w-3.5" /> : pad(i + 1)}</span>
                <span>
                  <span className="sj">{t.subject}<span>{t.minutes} min</span></span>
                  <span className="tk">{t.task}</span>
                  <span className="st">{isDone ? "Reached" : i === next ? "Next stop · tap when done" : "Ahead"}</span>
                </span>
              </button>
            </li>
          );
        })}
      </ol>
    </div>
  );
}

/* The landing page's parts, in the same order and with the same names: each one is the door to its tool. */
const PARTS: { part: string; name: string; line: string; href: string; icon: LucideIcon }[] = [
  { part: "Lens", name: "Diagnostics", line: "Bring your level into focus.", href: "/student/diagnostic", icon: Activity },
  { part: "Bezel", name: "Practice tests", line: "Set the timer. Sit the paper.", href: "/student/practice-test", icon: ListChecks },
  { part: "Needle", name: "Pip, your tutor", line: "Always pointing at the next step.", href: "/student/ai-assistant", icon: Sparkles },
  { part: "Dial", name: "Question bank", line: "Find where the marks are.", href: "/student/question-bank", icon: FileQuestion },
  { part: "Card wheel", name: "Flashcards", line: "Make it stick.", href: "/student/flashcards", icon: Layers },
  { part: "Paper leaves", name: "Coursework check", line: "See your next improvement.", href: "/student/coursework-checker", icon: FileSearch },
  { part: "Route plate", name: "Study plan", line: "Plot your course.", href: "/student/study-plan", icon: CalendarRange },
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
  const toggle = useCallback((i: number) => {
    setDone((d) => {
      const n = d.includes(i) ? d.filter((x) => x !== i) : [...d, i];
      try { localStorage.setItem(`atlas-route-${dayKey}`, JSON.stringify(n)); } catch { /* private mode */ }
      return n;
    });
  }, [dayKey]);

  /* One pointer listener lights whichever panel is under the cursor (two CSS variables, once a frame). */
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
  const ascent = useCount(data?.performance?.ascentScore ?? 0);

  if (error) return <EmptyState title="Couldn't load your dashboard" description="Please refresh the page. If it keeps happening, log out and back in." />;
  if (!data) {
    return (
      <div className="dv" aria-busy="true" aria-label="Loading your dashboard">
        <div className="dv-skel" style={{ height: 380 }} />
        <div className="dv-skel" style={{ height: 120, marginTop: 16 }} />
      </div>
    );
  }

  const firstName = session?.user?.name?.split(" ")[0] ?? (demo ? "Affan" : "there");
  const todayName = format(new Date(), "EEEE");
  const tasks = data.studyPlan?.weeks?.[0]?.days?.find((d) => d.day === todayName)?.tasks ?? [];
  const minutes = tasks.reduce((n, t) => n + t.minutes, 0);
  const doneCount = done.filter((i) => i < tasks.length).length;
  const left = tasks.reduce((n, t, i) => n + (done.includes(i) ? 0 : t.minutes), 0);
  const weak = data.diagnostic?.weakAreas?.find((w) => w.severity === "high") ?? data.diagnostic?.weakAreas?.[0];
  const due = data.upcomingAssignments.filter((a) => !a.submitted).slice(0, 4);
  const perf = data.performance;
  const charted = !!perf && perf.attempts > 0;
  const greeting = g?.text ?? (hour < 12 ? "Good morning" : hour < 18 ? "Good afternoon" : "Good evening");
  const mocks = data.recentMocks.slice(0, 4);
  const from = 14 - Math.min(14, data.streakDays);

  return (
    <div className="dv" ref={root}>
      {/* ══ stage ══ */}
      <section className="dv-stage" aria-label="Today">
        <div>
          <p className="dv-eyebrow" data-i style={V({ "--i": 0 })}><b>ATLAS / 08 · CASE</b>{format(new Date(), "EEE d MMM")}</p>
          <h1 className="dv-h1" data-i style={V({ "--i": 1 })}>
            <button type="button" onClick={roll} title="Tap for another greeting">{greeting},</button> <em>{firstName}.</em>
          </h1>
          {g && <p className="dv-note" data-i style={V({ "--i": 2 })}>{g.note}</p>}
          <p className="dv-lede" data-i style={V({ "--i": 3 })}>
            {tasks.length > 0
              ? doneCount === tasks.length
                ? <>Today&apos;s route is <strong>complete</strong>. Anything more is a bonus.</>
                : <><strong>{tasks.length - doneCount} {tasks.length - doneCount === 1 ? "stop" : "stops"}</strong> left on today&apos;s route, about <strong>{left} minutes</strong>.</>
              : <>Nothing is plotted for today yet. Open your study plan, or answer a few questions to get Atlas tracking.</>}
            {due.length > 0 && <> <strong>{due.length} due soon</strong> from your classes.</>}
          </p>
          <div className="dv-cta" data-i style={V({ "--i": 4 })}>
            <Link href={tasks.length ? "/student/study-plan" : "/student/question-bank"} className="dv-btn">
              {tasks.length ? "Open my route" : "Try a few questions"} <ArrowRight className="h-4 w-4" aria-hidden />
            </Link>
            <Link href="/student/practice-test" className="dv-ghost">Take a practice test</Link>
          </div>
        </div>
        <Bearings subjects={data.subjectProgress} ascent={ascent} charted={charted} i0={3} />
      </section>

      {/* ══ readouts ══ */}
      <section className="dv-read" aria-label="Readouts" data-i style={V({ "--i": 6 })}>
        <div className="dv-cell">
          <span className="k">Streak</span>
          <span className="val" aria-label={`${data.streakDays} day streak`}>{pad(streak)}<small>{data.streakDays === 1 ? "day" : "days"}</small></span>
          <span className="dv-trail" aria-hidden>
            {Array.from({ length: 14 }, (_, i) => <i key={i} className={i >= from && data.streakDays > 0 ? (i === 13 ? "on now" : "on") : ""} />)}
          </span>
        </div>
        <Link href="/student/diagnostic" className="dv-cell">
          <span className="k">Ascent</span>
          <span className="val">{charted ? pad(ascent) : "–"}<small>/100</small></span>
          <span className="sub">{charted ? `${perf!.levelName}${perf!.nextName ? ` · next: ${perf!.nextName}` : ""}` : "Not yet charted"}</span>
          <span className="dv-meter" aria-hidden><i style={V({ "--v": charted ? perf!.ascentScore / 100 : 0 })} /></span>
        </Link>
        <Link href="/student/study-plan" className="dv-cell">
          <span className="k">Route</span>
          <span className="val">{tasks.length ? <>{doneCount}<small>of {tasks.length}</small></> : "–"}</span>
          <span className="sub">{tasks.length ? `${minutes} min planned today` : "Nothing plotted"}</span>
          <span className="dv-meter" aria-hidden><i style={V({ "--v": tasks.length ? doneCount / tasks.length : 0 })} /></span>
        </Link>
        <Link href="/student/classroom" className="dv-cell">
          <span className="k">Due soon</span>
          <span className="val">{pad(due.length)}</span>
          <span className="sub">{due[0] ? `${due[0].title}${due[0].dueDate ? ` · ${format(new Date(due[0].dueDate), "EEE d MMM")}` : ""}` : "All clear"}</span>
        </Link>
      </section>

      {/* ══ 01 route ══ */}
      <section className="dv-block" aria-label="Today's route" data-i style={V({ "--i": 7 })}>
        <Sec no={1} meta={tasks.length > 0 ? <span className="meta">{doneCount}/{tasks.length} · {minutes} min</span> : undefined}>Today&apos;s <em>route</em></Sec>
        {tasks.length === 0 ? (
          <div className="dv-chart">
            <div className="dv-chart-empty">
              <p>No route is plotted for today.</p>
              <Link href="/student/study-plan" className="dv-btn">Plot my course <ArrowRight className="h-4 w-4" aria-hidden /></Link>
              <Link href="/student/question-bank" className="dv-ghost">Try a few questions</Link>
            </div>
          </div>
        ) : (
          <RouteChart tasks={tasks} done={done} toggle={toggle} />
        )}
      </section>

      {/* ══ 02 signals ══ */}
      <section className="dv-block" aria-label="Signals" data-i style={V({ "--i": 8 })}>
        <Sec no={2}>Signals</Sec>
        <div className="dv-signals">
          <div className="dv-card dv-c5">
            <p className="dv-tag"><b>A</b> / {perf?.adviceLine && perf.adviceFromPip ? "Pip says" : "Focus"}</p>
            <div className="dv-pip">
              <div>
                {perf?.adviceLine ? <p className="dv-say">{perf.adviceLine}</p>
                  : weak ? <p className="dv-say">Atlas noticed <em>{weak.topic}</em> needs attention.</p>
                  : <p className="dv-say">Answer a few questions and I&apos;ll start tracking your level and your weak spots.</p>}
                <Link href={perf?.adviceLine ? "/student/practice-test" : "/student/question-bank"} className="dv-link">
                  {perf?.adviceLine ? "Targeted practice test" : weak ? "Practise it" : "Open the question bank"} <ArrowRight className="h-3.5 w-3.5" aria-hidden />
                </Link>
              </div>
              <Mascot pose="think" className="owl" />
            </div>
          </div>
          <div className={`dv-card ${mocks.length ? "dv-c4" : "dv-c7"}`}>
            <p className="dv-tag"><b>B</b> / Due soon <Link href="/student/classroom">Classrooms</Link></p>
            {due.length === 0 ? (
              <p className="dv-empty">Nothing due. <Link href="/student/classroom">Join a classroom</Link> to see assignments here.</p>
            ) : (
              <ul className="dv-list">
                {due.map((a) => (
                  <li key={a.id}>
                    <span className="dv-date">{a.dueDate ? <>{format(new Date(a.dueDate), "EEE")}<br />{format(new Date(a.dueDate), "d MMM")}</> : "Open"}</span>
                    <span className="t"><b>{a.title}</b><span>{a.classroom}</span></span>
                    <span className="dv-chip">{a.type.toLowerCase()}</span>
                  </li>
                ))}
              </ul>
            )}
          </div>
          {mocks.length > 0 && (
            <div className="dv-card dv-c3">
              <p className="dv-tag"><b>C</b> / Recent mocks <Link href="/student/mock-exams">All</Link></p>
              <ul className="dv-list">
                {mocks.map((m) => (
                  <li key={m.id}>
                    <span className="dv-date">{format(new Date(m.completedAt), "d MMM")}</span>
                    <span className="t"><b>{m.subject?.name ?? "Mock exam"}</b></span>
                    <span className="dv-score">{m.score != null && m.maxScore ? `${m.score}/${m.maxScore}` : "–"}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}
          <div className="dv-card dv-c12 dv-fact"><FunFact /></div>
        </div>
      </section>

      {/* ══ 03 the instrument ══ */}
      <section className="dv-block" aria-label="The instrument" data-i style={V({ "--i": 9 })}>
        <Sec no={3} meta={<span className="meta">7 parts</span>}>The <em>instrument</em></Sec>
        <nav className="dv-parts" aria-label="Atlas tools">
          {PARTS.map((p, i) => (
            <Link key={p.href} href={p.href} className="dv-part">
              <span className="top"><span><b>{pad(i + 1)}</b> / {p.part}</span><ArrowUpRight className="h-3.5 w-3.5" aria-hidden /></span>
              <span className="big" aria-hidden>{i + 1}</span>
              <span className="bot">
                <p.icon aria-hidden />
                <strong>{p.name}</strong>
                <em>{p.line}</em>
              </span>
            </Link>
          ))}
        </nav>
        <div className="dv-foot">
          <span>Atlas / 08 · everything, held together</span>
          <button type="button" onClick={() => window.dispatchEvent(new KeyboardEvent("keydown", { key: "k", ctrlKey: true }))}>Search anything <kbd>/</kbd></button>
        </div>
      </section>
    </div>
  );
}
