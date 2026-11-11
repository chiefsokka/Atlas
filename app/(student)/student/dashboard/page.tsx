"use client";

import { subjectColor } from "@/lib/subject-color";

import { useEffect, useRef, useState } from "react";
import Link from "next/link";
import { useSession } from "next-auth/react";
import { ArrowRight, ArrowUpRight, Sparkles } from "lucide-react";
import { format } from "date-fns";
import "@/components/student/dash/polish.css";
import { EmptyState } from "@/components/shared/empty-state";
import { LevelBadge } from "@/components/shared/level-badge";
import { FunFact, Greeting } from "@/components/shared/greeting";

interface DashboardData {
  performance: { levelIndex: number; levelName: string; ascentScore: number; progress: number; nextName: string | null; attempts: number; adviceLine: string | null; adviceFromPip: boolean } | null;
  streakDays: number;
  subjectProgress: {
    subject: { id: string; name: string; color: string };
    accuracy: number | null;
    attempted: number;
    targetGrade: number | null;
  }[];
  upcomingAssignments: {
    id: string;
    title: string;
    type: string;
    dueDate: string | null;
    classroom: string;
    submitted: boolean;
  }[];
  recentActivity: { id: string; type: string; createdAt: string }[];
  diagnostic: { weakAreas: { topic: string; severity: string }[] } | null;
  recentMocks: { id: string; score: number | null; maxScore: number | null; subject: { name: string } | null; completedAt: string }[];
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
function Sec({ no, title, meta, href }: { no: string; title: string; meta?: string; href?: string }) {
  return (
    <div className="pl-h">
      <span className="no">{no}</span>
      <h2>{title}</h2>
      <span className="rule" />
      {meta && (href ? <Link href={href} className="meta">{meta}</Link> : <span className="meta">{meta}</span>)}
    </div>
  );
}

function Skeleton() {
  return (
    <div className="pl mx-auto max-w-3xl" aria-busy="true" aria-label="Loading your dashboard">
      <div className="pl-sk mb-3 h-3 w-40" />
      <div className="pl-sk mb-8 h-10 w-72" />
      <div className="pl-sk mb-6 h-24 w-full" />
      <div className="pl-sk mb-3 h-5 w-36" />
      <div className="pl-sk mb-2 h-14 w-full" />
      <div className="pl-sk mb-2 h-14 w-full" />
      <div className="pl-sk h-14 w-full" />
    </div>
  );
}

/** "Today": one column that reads top to bottom as the order you should do things. */
export default function StudentDashboard() {
  const { data: session } = useSession();
  const [data, setData] = useState<DashboardData | null>(null);
  const [error, setError] = useState(false);
  const root = useRef<HTMLDivElement>(null);
  const streak = useCount(data?.streakDays ?? 0);

  useEffect(() => {
    fetch("/api/student/dashboard", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then(setData)
      .catch(() => setError(true));
  }, []);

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
  }, [data]);

  if (error) return <EmptyState title="Couldn't load your dashboard" description="Please refresh the page. If it keeps happening, log out and back in." />;
  if (!data) return <Skeleton />;

  const hour = new Date().getHours();
  const firstName = session?.user?.name?.split(" ")[0] ?? "there";
  const todayName = format(new Date(), "EEEE");
  const tasks = data.studyPlan?.weeks?.[0]?.days?.find((d) => d.day === todayName)?.tasks ?? [];
  const minutes = tasks.reduce((n, t) => n + t.minutes, 0);
  const weak = data.diagnostic?.weakAreas?.find((w) => w.severity === "high") ?? data.diagnostic?.weakAreas?.[0];
  const due = data.upcomingAssignments.filter((a) => !a.submitted).slice(0, 4);

  const advice = data.performance?.adviceLine ? (
    <>
      <strong className="font-medium text-text-primary">{data.performance.adviceFromPip ? "Pip says: " : "Focus: "}</strong>
      {data.performance.adviceLine}{" "}
      <Link href="/student/practice-test">Take a targeted practice test</Link>
    </>
  ) : weak ? (
    <>
      Atlas noticed <strong className="font-medium text-text-primary">{weak.topic}</strong> needs attention.{" "}
      <Link href="/student/question-bank">Practise it</Link>
    </>
  ) : data.performance && data.performance.attempts === 0 ? (
    <>
      Answer a few questions in the <Link href="/student/question-bank">question bank</Link> and Pip will start tracking your level and your weak spots.
    </>
  ) : null;

  let n = 0;
  const step = () => ({ "data-pl": "", style: { "--n": n++ } as React.CSSProperties });

  return (
    <div ref={root} className="pl mx-auto max-w-3xl">
      <header className="flex items-end justify-between gap-4" {...step()}>
        <div>
          <p className="pl-eyebrow"><i aria-hidden />{format(new Date(), "EEEE d MMMM")}</p>
          <Greeting name={firstName} hour={hour} />
        </div>
        <div className="pl-streak" aria-label={`${data.streakDays} day streak`}>
          <span className="num" aria-hidden>{streak}</span>
          <span className="lab">day streak</span>
          <div className="pl-dots" aria-hidden>
            {Array.from({ length: 7 }).map((_, i) => <b key={i} className={i < Math.min(data.streakDays, 7) ? "on" : ""} />)}
          </div>
        </div>
      </header>
      <div className="pl-rule" {...step()} />

      <FunFact className="-mt-2 mb-8" />

      {data.performance && (
        <div {...step()}>
          <LevelBadge
            className="pl-card mb-6"
            index={data.performance.levelIndex}
            name={data.performance.levelName}
            score={data.performance.ascentScore}
            progress={data.performance.progress}
            nextName={data.performance.nextName}
          />
        </div>
      )}

      {advice && (
        <p className="pl-note" {...step()}>
          <Sparkles className="spark" aria-hidden />
          {advice}
        </p>
      )}

      <section aria-labelledby="today-h" className="mb-12" {...step()}>
        <Sec no="01" title="Today's route" meta={minutes > 0 ? `${minutes} min` : undefined} />
        {tasks.length === 0 ? (
          <p className="text-sm text-text-muted">
            Nothing planned.{" "}
            <Link href="/student/study-plan" className="text-accent hover:underline">Open your study plan</Link> or{" "}
            <Link href="/student/question-bank" className="text-accent hover:underline">try a few questions</Link>.
          </p>
        ) : (
          <ol className="pl-route">
            {tasks.map((t, i) => (
              <li key={i}>
                <span className="ix">{i + 1}</span>
                <span className="t">
                  <b>{t.subject}</b>
                  <span>{t.task}</span>
                </span>
                <span className="m">{t.minutes}m</span>
              </li>
            ))}
          </ol>
        )}
      </section>

      {due.length > 0 && (
        <section aria-labelledby="due-h" className="mb-12" {...step()}>
          <Sec no="02" title="Due soon" />
          <ul className="pl-due">
            {due.map((a) => (
              <li key={a.id}>
                <span className="min-w-0">
                  <span className="block truncate text-sm font-medium text-text-primary">{a.title}</span>
                  <span className="block text-xs text-text-muted">
                    {a.classroom}
                    {a.dueDate ? ` · ${format(new Date(a.dueDate), "EEE d MMM")}` : ""}
                  </span>
                </span>
                <span className="pl-chip">{a.type.toLowerCase()}</span>
              </li>
            ))}
          </ul>
        </section>
      )}

      <section aria-labelledby="subj-h" className="mb-12" {...step()}>
        <Sec no={due.length > 0 ? "03" : "02"} title="Your subjects" meta="All subjects" href="/student/subjects" />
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
              return (
                <li key={sp.subject.id}>
                  <Link href={`/student/subjects/${sp.subject.id}`} className="pl-card pl-row group" aria-label={`${sp.subject.name}, ${sp.accuracy != null ? Math.round(sp.accuracy) + "% accuracy" : "not started"}`}>
                    <span className="bar" style={{ background: col }} aria-hidden />
                    <span className="nm">
                      <b>{sp.subject.name}</b>
                      <span>{sp.attempted ? `${sp.attempted} attempted` : "Not started"}</span>
                    </span>
                    <span className="st">
                      {sp.accuracy != null ? `${Math.round(sp.accuracy)}%` : "–"}
                      {sp.targetGrade ? <small>aim {sp.targetGrade}</small> : null}
                    </span>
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

      <nav aria-label="Jump to" className="pl-jump" {...step()}>
        <Link href="/student/videos">Watch a solution <ArrowRight aria-hidden /></Link>
        <Link href="/student/question-bank">Question bank <ArrowRight aria-hidden /></Link>
        <Link href="/student/flashcards">Flashcards <ArrowRight aria-hidden /></Link>
        <Link href="/student/ai-assistant">Ask the AI tutor <ArrowRight aria-hidden /></Link>
      </nav>
    </div>
  );
}
