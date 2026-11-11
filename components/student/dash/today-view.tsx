"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { ArrowRight, ArrowUpRight, Check, Sparkles } from "lucide-react";
import { format } from "date-fns";
import { subjectColor } from "@/lib/subject-color";
import { EmptyState } from "@/components/shared/empty-state";
import { LevelBadge } from "@/components/shared/level-badge";
import { FunFact, Greeting } from "@/components/shared/greeting";
import "./polish.css";

export interface TodayData {
  performance: { levelIndex: number; levelName: string; ascentScore: number; progress: number; nextName: string | null; attempts: number; adviceLine: string | null; adviceFromPip: boolean } | null;
  streakDays: number;
  subjectProgress: { subject: { id: string; name: string; color: string }; accuracy: number | null; attempted: number; targetGrade: number | null }[];
  upcomingAssignments: { id: string; title: string; type: string; dueDate: string | null; classroom: string; submitted: boolean }[];
  diagnostic: { weakAreas: { topic: string; severity: string }[] } | null;
  studyPlan: { weeks?: { weekNumber: number; days?: { day: string; tasks: { subject: string; task: string; minutes: number }[] }[] }[] } | null;
}

/** Counts up to `to` once on mount (skipped in performance mode and for reduced motion). */
function useCount(to: number) {
  const [v, setV] = useState(0);
  useEffect(() => {
    const still = document.documentElement.dataset.perf === "on" || window.matchMedia("(prefers-reduced-motion: reduce)").matches || to <= 0;
    if (still) { setV(to); return; }
    let raf = 0;
    const t0 = performance.now();
    const tick = (t: number) => {
      const k = Math.min(1, (t - t0) / 900);
      setV(Math.round(to * (1 - Math.pow(1 - k, 3))));
      if (k < 1) raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [to]);
  return v;
}

/** Heading with a mono index and a hairline, like the landing page. */
function Sec({ no, title, meta, href, id }: { no: string; title: string; meta?: string; href?: string; id?: string }) {
  return (
    <div className="pl-h">
      <span className="no">{no}</span>
      <h2 id={id}>{title}</h2>
      <span className="rule" />
      {meta && (href ? <Link href={href} className="meta">{meta}</Link> : <span className="meta">{meta}</span>)}
    </div>
  );
}

export function TodaySkeleton() {
  return (
    <div className="pl mx-auto max-w-[1100px]" aria-busy="true" aria-label="Loading your dashboard">
      <div className="pl-sk mb-8 h-56 w-full" />
      <div className="grid gap-10 lg:grid-cols-[minmax(0,1fr)_340px]">
        <div>
          <div className="pl-sk mb-4 h-5 w-40" />
          <div className="pl-sk mb-10 h-48 w-full" />
          <div className="pl-sk mb-4 h-5 w-40" />
          <div className="pl-sk h-40 w-full" />
        </div>
        <div>
          <div className="pl-sk mb-4 h-24 w-full" />
          <div className="pl-sk h-40 w-full" />
        </div>
      </div>
    </div>
  );
}

const JUMPS = [
  { href: "/student/question-bank", label: "Question bank", note: "Practise by topic" },
  { href: "/student/videos", label: "Video solutions", note: "Watch it worked through" },
  { href: "/student/flashcards", label: "Flashcards", note: "Five-minute recall" },
  { href: "/student/ai-assistant", label: "Ask the AI tutor", note: "Stuck? Ask Pip" },
];

/** "Today": what to do now on the left, where you stand on the right. */
export function TodayView({ data, firstName, demo = false }: { data: TodayData; firstName: string; demo?: boolean }) {
  const root = useRef<HTMLDivElement>(null);
  const now = useMemo(() => new Date(), []);
  const todayName = format(now, "EEEE");
  const tasks = data.studyPlan?.weeks?.[0]?.days?.find((d) => d.day === todayName)?.tasks ?? [];
  const weak = data.diagnostic?.weakAreas?.find((w) => w.severity === "high") ?? data.diagnostic?.weakAreas?.[0];
  const due = data.upcomingAssignments.filter((a) => !a.submitted).slice(0, 4);

  // Ticked route stops are remembered on this device for the day.
  const key = `atlas-today-${format(now, "yyyy-MM-dd")}`;
  const [done, setDone] = useState<number[]>([]);
  useEffect(() => {
    try { const v = JSON.parse(localStorage.getItem(key) ?? "[]"); if (Array.isArray(v)) setDone(v.filter((n) => typeof n === "number")); } catch { /* ignore */ }
  }, [key]);
  const toggle = (i: number) =>
    setDone((d) => {
      const next = d.includes(i) ? d.filter((x) => x !== i) : [...d, i];
      try { localStorage.setItem(key, JSON.stringify(next)); } catch { /* ignore */ }
      return next;
    });
  const doneCount = tasks.filter((_, i) => done.includes(i)).length;
  const minutesLeft = tasks.reduce((n, t, i) => n + (done.includes(i) ? 0 : t.minutes), 0);
  const routePct = tasks.length ? doneCount / tasks.length : 0;

  const streak = useCount(data.streakDays);
  const ascent = useCount(data.performance?.ascentScore ?? 0);

  // One throttled pointer listener drives the soft spotlight on whichever card is under the cursor.
  useEffect(() => {
    const el = root.current;
    if (!el || !window.matchMedia("(hover: hover)").matches) return;
    let raf = 0;
    const move = (e: PointerEvent) => {
      if (raf) return;
      raf = requestAnimationFrame(() => {
        raf = 0;
        const card = (e.target as HTMLElement | null)?.closest<HTMLElement>(".pl-card");
        if (!card) return;
        const r = card.getBoundingClientRect();
        card.style.setProperty("--mx", `${e.clientX - r.left}px`);
        card.style.setProperty("--my", `${e.clientY - r.top}px`);
      });
    };
    el.addEventListener("pointermove", move, { passive: true });
    return () => { el.removeEventListener("pointermove", move); cancelAnimationFrame(raf); };
  }, []);

  const advice = data.performance?.adviceLine ? (
    <>
      <strong>{data.performance.adviceFromPip ? "Pip says" : "Focus"}</strong>
      {data.performance.adviceLine}{" "}
      <Link href="/student/practice-test">Take a targeted practice test</Link>
    </>
  ) : weak ? (
    <>
      <strong>Atlas noticed</strong>
      {weak.topic} needs attention. <Link href="/student/question-bank">Practise it</Link>
    </>
  ) : data.performance && data.performance.attempts === 0 ? (
    <>
      <strong>Start here</strong>
      Answer a few questions in the <Link href="/student/question-bank">question bank</Link> and Pip will start tracking your level and your weak spots.
    </>
  ) : null;

  let n = 0;
  const step = () => ({ "data-pl": "", style: { "--n": n++ } as React.CSSProperties });
  const nextDue = due[0]?.dueDate ? format(new Date(due[0].dueDate), "EEE d MMM") : null;

  return (
    <div ref={root} className="pl mx-auto max-w-[1100px]">
      {/* ── hero: greeting + the four numbers that matter ── */}
      <section className="pl-hero" {...step()}>
        <div className="pl-hero-top">
          <div className="min-w-0">
            <p className="pl-eyebrow"><i aria-hidden />{format(now, "EEEE d MMMM")}</p>
            <Greeting name={firstName} hour={now.getHours()} />
          </div>
          <svg className="pl-ring" viewBox="0 0 64 64" role="img" aria-label={`Today's route ${Math.round(routePct * 100)}% done`}>
            <circle cx="32" cy="32" r="27" className="t" />
            <circle cx="32" cy="32" r="27" className="v" pathLength={100} strokeDasharray={`${Math.max(routePct * 100, tasks.length ? 1.5 : 0)} 100`} />
            <text x="32" y="36" textAnchor="middle">{tasks.length ? `${doneCount}/${tasks.length}` : "–"}</text>
          </svg>
        </div>
        <dl className="pl-stats">
          <div>
            <dt>Streak</dt>
            <dd><b>{streak}</b><span>{data.streakDays === 1 ? "day" : "days"}</span></dd>
            <div className="pl-dots" aria-hidden>
              {Array.from({ length: 7 }).map((_, i) => <i key={i} className={i < Math.min(data.streakDays, 7) ? "on" : ""} />)}
            </div>
          </div>
          <div>
            <dt>Ascent</dt>
            <dd><b>{data.performance ? ascent : "–"}</b><span>/ 100</span></dd>
            <p>{data.performance?.levelName ?? "Not rated yet"}</p>
          </div>
          <div>
            <dt>Today</dt>
            <dd><b>{tasks.length ? minutesLeft : "–"}</b><span>{tasks.length ? "min left" : ""}</span></dd>
            <p>{tasks.length ? `${doneCount} of ${tasks.length} stops done` : "Nothing planned"}</p>
          </div>
          <div>
            <dt>Due soon</dt>
            <dd><b>{due.length}</b><span>{due.length === 1 ? "task" : "tasks"}</span></dd>
            <p>{nextDue ? `Next: ${nextDue}` : "All clear"}</p>
          </div>
        </dl>
      </section>

      {!demo && <FunFact className="mb-10 mt-5" />}
      {demo && <div className="h-10" />}

      <div className="grid gap-x-12 gap-y-12 lg:grid-cols-[minmax(0,1fr)_340px]">
        <div className="min-w-0">
          <section aria-labelledby="today-h" className="mb-14" {...step()}>
            <Sec id="today-h" no="01" title="Today's route" meta={tasks.length ? `${doneCount}/${tasks.length} · ${minutesLeft} min left` : undefined} />
            {tasks.length === 0 ? (
              <p className="pl-empty">
                Nothing planned for today.{" "}
                <Link href="/student/study-plan">Open your study plan</Link> or <Link href="/student/question-bank">try a few questions</Link>.
              </p>
            ) : (
              <>
                <div className="pl-track" aria-hidden><i style={{ "--v": routePct } as React.CSSProperties} /></div>
                <ol className="pl-route">
                  {tasks.map((t, i) => {
                    const on = done.includes(i);
                    return (
                      <li key={i} className={on ? "on" : ""}>
                        <button type="button" className="ix" onClick={() => toggle(i)} aria-pressed={on} aria-label={`${on ? "Mark not done" : "Mark done"}: ${t.subject}, ${t.task}`}>
                          {on ? <Check aria-hidden /> : i + 1}
                        </button>
                        <span className="t">
                          <b>{t.subject}</b>
                          <span>{t.task}</span>
                        </span>
                        <span className="m">{t.minutes}m</span>
                      </li>
                    );
                  })}
                </ol>
              </>
            )}
          </section>

          <section aria-labelledby="subj-h" {...step()}>
            <Sec id="subj-h" no="02" title="Your subjects" meta="All subjects" href="/student/subjects" />
            {data.subjectProgress.length === 0 ? (
              <EmptyState
                title="No subjects selected yet"
                description="Pick your MYP subjects to start tracking progress."
                action={
                  <Link href="/student/profile" className="text-sm text-accent hover:underline">
                    Choose subjects <ArrowRight className="inline h-3 w-3" />
                  </Link>
                }
              />
            ) : (
              <ul className="pl-subj">
                {data.subjectProgress.map((sp, i) => {
                  const col = subjectColor(sp.subject.color);
                  const acc = sp.accuracy != null ? Math.round(sp.accuracy) : null;
                  return (
                    <li key={sp.subject.id}>
                      <Link href={`/student/subjects/${sp.subject.id}`} className="pl-card pl-row" aria-label={`${sp.subject.name}, ${acc != null ? acc + "% accuracy" : "not started"}`}>
                        <span className="dot" style={{ background: col }} aria-hidden />
                        <span className="nm">
                          <b>{sp.subject.name}</b>
                          <span>{sp.attempted ? `${sp.attempted} attempted` : "Not started"}{sp.targetGrade ? ` · aim ${sp.targetGrade}` : ""}</span>
                        </span>
                        <span className="st">{acc != null ? <>{acc}<small>%</small></> : "–"}</span>
                        <ArrowUpRight className="go" aria-hidden />
                        <span className="meter" aria-hidden>
                          <i style={{ "--v": Math.max(0, Math.min(1, (sp.accuracy ?? 0) / 100)), "--c": col, "--n": i } as React.CSSProperties} />
                        </span>
                      </Link>
                    </li>
                  );
                })}
              </ul>
            )}
          </section>
        </div>

        <aside className="pl-aside min-w-0" {...step()}>
          {data.performance && (
            <LevelBadge
              className="pl-card pl-level"
              index={data.performance.levelIndex}
              name={data.performance.levelName}
              score={data.performance.ascentScore}
              progress={data.performance.progress}
              nextName={data.performance.nextName}
            />
          )}

          {advice && (
            <p className="pl-note">
              <Sparkles className="spark" aria-hidden />
              {advice}
            </p>
          )}

          {due.length > 0 && (
            <section aria-labelledby="due-h">
              <p id="due-h" className="pl-cap">Due soon</p>
              <ul className="pl-due">
                {due.map((a) => (
                  <li key={a.id}>
                    <span className="min-w-0">
                      <b>{a.title}</b>
                      <span>{a.classroom}{a.dueDate ? ` · ${format(new Date(a.dueDate), "EEE d MMM")}` : ""}</span>
                    </span>
                    <span className="pl-chip">{a.type.toLowerCase()}</span>
                  </li>
                ))}
              </ul>
            </section>
          )}

          <nav aria-labelledby="jump-h">
            <p id="jump-h" className="pl-cap">Jump to</p>
            <ul className="pl-jump">
              {JUMPS.map((j) => (
                <li key={j.href}>
                  <Link href={j.href}>
                    <span><b>{j.label}</b><em>{j.note}</em></span>
                    <ArrowRight aria-hidden />
                  </Link>
                </li>
              ))}
            </ul>
          </nav>
        </aside>
      </div>
    </div>
  );
}
