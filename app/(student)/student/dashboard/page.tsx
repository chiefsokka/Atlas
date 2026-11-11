"use client";

import { subjectColor } from "@/lib/subject-color";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useSession } from "next-auth/react";
import { ArrowRight } from "lucide-react";
import { format } from "date-fns";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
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

/** "Today": one column that reads top to bottom as the order you should do things. */
export default function StudentDashboard() {
  const { data: session } = useSession();
  const [data, setData] = useState<DashboardData | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    fetch("/api/student/dashboard", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then(setData)
      .catch(() => setError(true));
  }, []);

  if (error) return <EmptyState title="Couldn't load your dashboard" description="Please refresh the page. If it keeps happening, log out and back in." />;
  if (!data) return <LoadingSpinner />;

  const hour = new Date().getHours();
  const firstName = session?.user?.name?.split(" ")[0] ?? "there";
  const todayName = format(new Date(), "EEEE");
  const tasks = data.studyPlan?.weeks?.[0]?.days?.find((d) => d.day === todayName)?.tasks ?? [];
  const minutes = tasks.reduce((n, t) => n + t.minutes, 0);
  const weak = data.diagnostic?.weakAreas?.find((w) => w.severity === "high") ?? data.diagnostic?.weakAreas?.[0];
  const due = data.upcomingAssignments.filter((a) => !a.submitted).slice(0, 4);

  return (
    <div className="mx-auto max-w-3xl">
      <header className="mb-10 flex items-end justify-between gap-4">
        <div>
          <p className="text-sm text-text-muted">{format(new Date(), "EEEE d MMMM")}</p>
          <Greeting name={firstName} hour={hour} />
        </div>
        <div className="text-right" aria-label={`${data.streakDays} day streak`}>
          <p className="font-display text-5xl leading-none text-text-primary sm:text-6xl">{data.streakDays}</p>
          <p className="mt-1 text-xs uppercase tracking-wide text-text-muted">day streak</p>
        </div>
      </header>

      <FunFact className="-mt-4 mb-8" />

      {data.performance && (
        <LevelBadge
          className="mb-6"
          index={data.performance.levelIndex}
          name={data.performance.levelName}
          score={data.performance.ascentScore}
          progress={data.performance.progress}
          nextName={data.performance.nextName}
        />
      )}

      {data.performance?.adviceLine ? (
        <p className="mb-10 border-l-2 border-accent pl-4 text-sm text-text-body">
          <strong className="text-text-primary">{data.performance.adviceFromPip ? "Pip says: " : "Focus: "}</strong>
          {data.performance.adviceLine}{" "}
          <Link href="/student/practice-test" className="text-accent hover:underline">
            Take a targeted practice test
          </Link>
        </p>
      ) : weak ? (
        <p className="mb-10 border-l-2 border-accent pl-4 text-sm text-text-body">
          Atlas noticed <strong className="text-text-primary">{weak.topic}</strong> needs attention.{" "}
          <Link href="/student/question-bank" className="text-accent hover:underline">
            Practise it
          </Link>
        </p>
      ) : data.performance && data.performance.attempts === 0 ? (
        <p className="mb-10 border-l-2 border-accent pl-4 text-sm text-text-body">
          Answer a few questions in the{" "}
          <Link href="/student/question-bank" className="text-accent hover:underline">question bank</Link>{" "}
          and Pip will start tracking your level and your weak spots.
        </p>
      ) : null}

      <section aria-labelledby="today-h" className="mb-12">
        <div className="mb-3 flex items-baseline justify-between">
          <h2 id="today-h" className="text-lg font-semibold text-text-primary">Today&apos;s route</h2>
          {minutes > 0 && <span className="font-mono text-xs text-text-muted">{minutes} min</span>}
        </div>
        {tasks.length === 0 ? (
          <p className="text-sm text-text-muted">
            Nothing planned.{" "}
            <Link href="/student/study-plan" className="text-accent hover:underline">Open your study plan</Link> or{" "}
            <Link href="/student/question-bank" className="text-accent hover:underline">try a few questions</Link>.
          </p>
        ) : (
          <ol className="divide-y divide-border border-y border-border">
            {tasks.map((t, i) => (
              <li key={i} className="flex items-start gap-4 py-3">
                <span className="w-6 pt-0.5 font-mono text-xs text-text-muted">{i + 1}</span>
                <span className="min-w-0 flex-1 text-sm text-text-body">
                  <span className="font-medium text-text-primary">{t.subject}</span>
                  <span className="block">{t.task}</span>
                </span>
                <span className="font-mono text-xs text-text-muted">{t.minutes}m</span>
              </li>
            ))}
          </ol>
        )}
      </section>

      {due.length > 0 && (
        <section aria-labelledby="due-h" className="mb-12">
          <h2 id="due-h" className="mb-3 text-lg font-semibold text-text-primary">Due soon</h2>
          <ul className="divide-y divide-border border-y border-border">
            {due.map((a) => (
              <li key={a.id} className="flex items-center justify-between gap-3 py-3">
                <span className="min-w-0">
                  <span className="block truncate text-sm font-medium text-text-primary">{a.title}</span>
                  <span className="block text-xs text-text-muted">
                    {a.classroom}
                    {a.dueDate ? ` · ${format(new Date(a.dueDate), "EEE d MMM")}` : ""}
                  </span>
                </span>
                <Badge variant="warning">{a.type.toLowerCase()}</Badge>
              </li>
            ))}
          </ul>
        </section>
      )}

      <section aria-labelledby="subj-h" className="mb-12">
        <div className="mb-3 flex items-baseline justify-between">
          <h2 id="subj-h" className="text-lg font-semibold text-text-primary">Your subjects</h2>
          <Link href="/student/subjects" className="text-xs text-accent hover:underline">All subjects</Link>
        </div>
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
          <ul className="space-y-1.5">
            {data.subjectProgress.map((sp) => (
              <li key={sp.subject.id}>
                <Link
                  href={`/student/subjects/${sp.subject.id}`}
                  className="group flex items-center gap-3 rounded-btn border border-border bg-surface py-2.5 pl-0 pr-4 hover:bg-surface-alt"
                  style={{ borderLeftColor: subjectColor(sp.subject.color), borderLeftWidth: 6 }}
                >
                  <span className="min-w-0 flex-1 pl-4">
                    <span className="block truncate text-sm font-medium text-text-primary">{sp.subject.name}</span>
                    <span className="block text-xs text-text-muted">
                      {sp.attempted ? `${sp.attempted} attempted` : "Not started"}
                    </span>
                  </span>
                  <span className="text-right font-mono text-xs text-text-muted">
                    {sp.accuracy != null ? `${Math.round(sp.accuracy)}%` : "–"}
                    {sp.targetGrade ? ` · aim ${sp.targetGrade}` : ""}
                  </span>
                </Link>
              </li>
            ))}
          </ul>
        )}
      </section>

      <nav aria-label="Jump to" className="flex flex-wrap gap-x-6 gap-y-2 text-sm">
        <Link href="/student/videos" className="text-accent hover:underline">Watch a solution</Link>
        <Link href="/student/question-bank" className="text-accent hover:underline">Question bank</Link>
        <Link href="/student/flashcards" className="text-accent hover:underline">Flashcards</Link>
        <Link href="/student/ai-assistant" className="text-accent hover:underline">Ask the AI tutor</Link>
      </nav>
    </div>
  );
}
