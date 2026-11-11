"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { format } from "date-fns";
import { CalendarRange, Crosshair, Sparkles } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Button } from "@/components/ui/button";
import { Mascot } from "@/components/shared/mascot";
import { LoadingSpinner } from "@/components/shared/loading";
import { LevelBadge } from "@/components/shared/level-badge";
import { CRIT_TONE } from "@/components/answer/question-body";
import { criteriaNames } from "@/lib/criteria";
import { usePaywall } from "@/components/shared/paywall-modal";
import { cn } from "@/lib/utils";

interface Bucket { awarded: number; possible: number; attempts: number }
interface SubjectF {
  name: string; awarded: number; possible: number; attempts: number;
  criteria: Record<string, Bucket>;
  units: Record<string, Bucket & { title: string }>;
  difficulty: Record<string, Bucket>;
}
interface Report {
  levelSummary: string; adviceLine: string; advice: string;
  strengths: { area: string; evidence: string }[];
  weaknesses: { area: string; evidence: string; fix: string }[];
  criteria: { subject: string; criterion: string; name: string; status: string; tip: string }[];
  nextSteps: string[];
}
interface Perf {
  level: { index: number; name: string; blurb: string; min: number };
  next: { name: string; min: number } | null;
  progress: number;
  ascentScore: number;
  attempts: number;
  marksAwarded: number;
  marksPossible: number;
  practiceTests: number;
  factors: { subjects: Record<string, SubjectF> };
  weak: { subjectId: string; subject: string; kind: string; label: string; ratio: number; attempts: number }[];
  report: Report | null;
  reportAt: string | null;
  studyPlan: { weeks?: unknown[] } | null;
  history: { at: string; ascentScore: number; levelIndex: number }[];
  recentTests: { id: string; title: string; score: number | null; totalMarks: number; submittedAt: string }[];
  levels: { index: number; name: string; min: number }[];
}

const pct = (b?: Bucket | null) => (b && b.possible ? Math.round((b.awarded / b.possible) * 100) : null);
const barTone = (p: number | null) => (p === null ? "bg-border" : p >= 75 ? "bg-emerald-500" : p >= 50 ? "bg-amber-500" : "bg-rose-500");

function Bar({ label, value, sub, chip }: { label: React.ReactNode; value: number | null; sub?: string; chip?: string }) {
  return (
    <div>
      <div className="mb-1 flex items-center justify-between gap-3 text-sm">
        <span className={cn("min-w-0 truncate", chip)}>{label}</span>
        <span className="shrink-0 font-mono text-xs text-text-muted">{value === null ? "no data" : `${value}%`}{sub ? ` · ${sub}` : ""}</span>
      </div>
      <div className="h-2 overflow-hidden rounded-full bg-surface-alt"><div className={cn("h-full rounded-full transition-all", barTone(value))} style={{ width: `${value ?? 0}%` }} /></div>
    </div>
  );
}

function Trend({ points }: { points: { at: string; ascentScore: number }[] }) {
  if (points.length < 2) return <p className="text-sm text-text-muted">Your climb will chart here as you answer more questions.</p>;
  const w = 320, h = 90, pad = 6;
  const xs = (i: number) => pad + (i / (points.length - 1)) * (w - pad * 2);
  const ys = (v: number) => h - pad - (v / 100) * (h - pad * 2);
  const d = points.map((p, i) => `${i ? "L" : "M"}${xs(i).toFixed(1)} ${ys(p.ascentScore).toFixed(1)}`).join(" ");
  return (
    <svg viewBox={`0 0 ${w} ${h}`} className="h-24 w-full" role="img" aria-label="Ascent score over time">
      <path d={d} fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" className="text-accent" />
      {points.map((p, i) => (<circle key={i} cx={xs(i)} cy={ys(p.ascentScore)} r={i === points.length - 1 ? 3.5 : 2} className="fill-accent" />))}
    </svg>
  );
}

export default function DiagnosticPage() {
  const [perf, setPerf] = useState<Perf | null>(null);
  const [report, setReport] = useState<Report | null>(null);
  const [reportAt, setReportAt] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const showPaywall = usePaywall((s) => s.show);

  useEffect(() => {
    fetch("/api/student/performance", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then((d: Perf) => { setPerf(d); setReport(d.report); setReportAt(d.reportAt); })
      .catch(() => setError("Could not load your diagnostics."));
  }, []);

  const ask = async () => {
    setBusy(true);
    setError(null);
    try {
      const res = await fetch("/api/student/performance/report", { method: "POST" });
      const body = (await res.json().catch(() => ({}))) as { report?: Report; reportAt?: string; error?: string; paywalled?: boolean };
      if (!res.ok || !body.report) {
        if (body.paywalled) showPaywall();
        throw new Error(body.error ?? "Pip could not write the report.");
      }
      setReport(body.report);
      setReportAt(body.reportAt ?? new Date().toISOString());
      setPerf((p) => (p ? { ...p, studyPlan: { weeks: [1] } } : p));
    } catch (e) {
      setError(e instanceof Error ? e.message : "Something went wrong.");
    } finally {
      setBusy(false);
    }
  };

  const subjects = useMemo(() => Object.entries(perf?.factors?.subjects ?? {}).sort((a, b) => b[1].attempts - a[1].attempts), [perf]);

  if (!perf) return error ? <p className="text-sm text-error">{error}</p> : <LoadingSpinner />;

  const overall = perf.marksPossible ? Math.round((perf.marksAwarded / perf.marksPossible) * 100) : null;

  return (
    <div>
      <PageHeader
        title="Diagnostics"
        description="Your level, your marks in every criterion, and Pip's read on what to work on next."
        actions={
          <Button onClick={ask} loading={busy}>
            <Sparkles className="h-4 w-4" aria-hidden /> {report ? "Refresh Pip's report" : "Ask Pip for my report"}
          </Button>
        }
      />
      {error && <p className="mb-4 text-sm text-error">{error}</p>}

      {/* level */}
      <section className="mb-6 grid gap-4 lg:grid-cols-[minmax(0,1fr)_22rem]">
        <div className="space-y-4 rounded-card border border-border bg-surface p-5">
          <LevelBadge href="#" index={perf.level.index} name={perf.level.name} score={perf.ascentScore} progress={perf.progress} nextName={perf.next?.name ?? null} className="border-0 bg-transparent p-0 hover:border-0" />
          <p className="text-sm leading-relaxed text-text-body">{perf.level.blurb}</p>

          <ol className="flex items-center gap-1" aria-label="All levels">
            {perf.levels.map((l) => (
              <li key={l.index} className="flex-1" title={`${l.name} (from ${l.min})`}>
                <div className={cn("h-2 rounded-full", l.index < perf.level.index ? "bg-accent" : l.index === perf.level.index ? "bg-accent ring-2 ring-accent/30" : "bg-surface-alt")} />
                <p className={cn("mt-1 hidden truncate text-[10px] sm:block", l.index === perf.level.index ? "font-semibold text-text-primary" : "text-text-muted")}>{l.name}</p>
              </li>
            ))}
          </ol>

          <dl className="grid grid-cols-3 gap-3 border-t border-border pt-4 text-center">
            <div><dt className="text-xs text-text-muted">Questions</dt><dd className="font-mono text-lg text-text-primary">{perf.attempts}</dd></div>
            <div><dt className="text-xs text-text-muted">Marks earned</dt><dd className="font-mono text-lg text-text-primary">{overall === null ? "–" : `${overall}%`}</dd></div>
            <div><dt className="text-xs text-text-muted">Practice tests</dt><dd className="font-mono text-lg text-text-primary">{perf.practiceTests}</dd></div>
          </dl>
          <p className="text-xs text-text-muted">
            Your ascent score blends how many marks you earn (harder questions count more, recent work counts most) with how much evidence there is, so a lucky streak on a few questions cannot carry you to the summit.
          </p>
        </div>

        <div className="rounded-card border border-border bg-surface p-5">
          <h2 className="mb-2 text-base font-semibold text-text-primary">Your climb</h2>
          <Trend points={perf.history} />
          {perf.recentTests.length > 0 && (
            <>
              <h3 className="mb-2 mt-4 text-sm font-semibold text-text-primary">Practice tests</h3>
              <ul className="space-y-1.5 text-sm">
                {perf.recentTests.map((t) => (
                  <li key={t.id}>
                    <Link href={`/student/practice-test/${t.id}`} className="flex justify-between gap-3 text-text-body hover:text-accent">
                      <span className="truncate">{t.title} · {format(new Date(t.submittedAt), "d MMM")}</span>
                      <span className="shrink-0 font-mono">{t.score}/{t.totalMarks}</span>
                    </Link>
                  </li>
                ))}
              </ul>
            </>
          )}
        </div>
      </section>

      {perf.attempts === 0 ? (
        <div className="rounded-card border border-dashed border-border p-8 text-center">
          <Mascot pose="read" className="mx-auto h-20 w-20" />
          <p className="mt-3 font-semibold text-text-primary">Nothing to diagnose yet</p>
          <p className="mx-auto mt-1 max-w-md text-sm text-text-muted">Answer questions in the question bank and press Check answer, or take a practice test. Pip records your marks in each criterion and builds your level from them.</p>
          <div className="mt-4 flex flex-wrap justify-center gap-2">
            <Link href="/student/question-bank" className="rounded-lg bg-accent px-4 py-2 text-sm font-semibold text-white">Open the question bank</Link>
            <Link href="/student/practice-test" className="rounded-lg border border-border px-4 py-2 text-sm font-semibold text-text-primary">Take a practice test</Link>
          </div>
        </div>
      ) : (
        <>
          {/* Pip's report */}
          <section className="mb-6 rounded-card border border-accent/30 bg-gradient-to-b from-accent-light/60 to-surface p-5">
            <div className="flex items-start gap-4">
              <Mascot pose={report ? "read" : "think"} className="h-14 w-14 shrink-0" />
              <div className="min-w-0 flex-1">
                <h2 className="text-lg font-semibold text-text-primary">Pip&apos;s report</h2>
                {!report ? (
                  <p className="mt-1 text-sm text-text-body">
                    {perf.attempts < 3 ? "Answer at least 3 questions and Pip can write your report." : "Press “Ask Pip for my report”. Pip reads your performance record, explains your level, and builds a study plan aimed at your weakest criteria."}
                  </p>
                ) : (
                  <div className="mt-2 space-y-5">
                    <p className="text-sm leading-relaxed text-text-body">{report.levelSummary}</p>
                    {reportAt && <p className="text-xs text-text-muted">Written {format(new Date(reportAt), "d MMM yyyy, HH:mm")}</p>}

                    <div className="grid gap-4 md:grid-cols-2">
                      <div>
                        <h3 className="mb-2 text-sm font-semibold text-emerald-700 dark:text-emerald-300">Strengths</h3>
                        <ul className="space-y-2">{report.strengths.map((s, i) => (<li key={i} className="rounded-lg bg-surface p-3 text-sm"><b className="text-text-primary">{s.area}</b><span className="block text-text-body">{s.evidence}</span></li>))}</ul>
                      </div>
                      <div>
                        <h3 className="mb-2 text-sm font-semibold text-rose-700 dark:text-rose-300">Work on</h3>
                        <ul className="space-y-2">{report.weaknesses.map((s, i) => (<li key={i} className="rounded-lg bg-surface p-3 text-sm"><b className="text-text-primary">{s.area}</b><span className="block text-text-body">{s.evidence}</span><span className="mt-1 block text-accent">{s.fix}</span></li>))}</ul>
                      </div>
                    </div>

                    {report.criteria?.length > 0 && (
                      <div>
                        <h3 className="mb-2 text-sm font-semibold text-text-primary">By criterion</h3>
                        <ul className="grid gap-2 md:grid-cols-2">
                          {report.criteria.map((c, i) => (
                            <li key={i} className="rounded-lg bg-surface p-3 text-sm">
                              <span className="flex items-center justify-between gap-2">
                                <span className={cn("rounded-md px-2 py-0.5 text-xs font-medium", CRIT_TONE[c.criterion])}><b>{c.criterion}</b> {c.name}</span>
                                <span className="text-xs text-text-muted">{c.status}</span>
                              </span>
                              <span className="mt-1 block text-xs text-text-muted">{c.subject}</span>
                              <span className="mt-1 block text-text-body">{c.tip}</span>
                            </li>
                          ))}
                        </ul>
                      </div>
                    )}

                    <p className="rounded-lg bg-surface p-4 text-sm leading-relaxed text-text-body">{report.advice}</p>
                    {report.nextSteps?.length > 0 && (
                      <ol className="list-inside list-decimal space-y-1 text-sm text-text-body">{report.nextSteps.map((s, i) => <li key={i}>{s}</li>)}</ol>
                    )}
                    <div className="flex flex-wrap gap-2">
                      <Link href="/student/study-plan" className="inline-flex h-9 items-center gap-2 rounded-lg bg-accent px-4 text-sm font-semibold text-white"><CalendarRange className="h-4 w-4" aria-hidden /> See my study plan</Link>
                      <Link href="/student/practice-test" className="inline-flex h-9 items-center gap-2 rounded-lg border border-border bg-surface px-4 text-sm font-semibold text-text-primary"><Crosshair className="h-4 w-4" aria-hidden /> Take a targeted practice test</Link>
                    </div>
                  </div>
                )}
              </div>
            </div>
          </section>

          {/* per subject */}
          <h2 className="mb-3 text-lg font-semibold text-text-primary">Your marks, subject by subject</h2>
          <div className="grid gap-4 lg:grid-cols-2">
            {subjects.map(([sid, s]) => {
              const names = criteriaNames(s.name);
              const weakUnits = Object.entries(s.units).map(([id, u]) => ({ id, title: u.title, p: pct(u), n: u.attempts })).sort((a, b) => (a.p ?? 100) - (b.p ?? 100)).slice(0, 4);
              return (
                <article key={sid} className="space-y-4 rounded-card border border-border bg-surface p-5">
                  <div className="flex items-center justify-between gap-3">
                    <h3 className="font-semibold text-text-primary">{s.name}</h3>
                    <span className="font-mono text-sm text-text-muted">{pct(s)}% · {s.attempts} q</span>
                  </div>
                  <div className="space-y-3">
                    {["A", "B", "C", "D"].map((k) => (
                      <Bar
                        key={k}
                        chip={cn("inline-flex w-fit rounded-md px-2 py-0.5 text-xs font-medium", CRIT_TONE[k])}
                        label={<><b>{k}</b> {names[k]}</>}
                        value={pct(s.criteria[k])}
                        sub={s.criteria[k] ? `${s.criteria[k].attempts} q` : undefined}
                      />
                    ))}
                  </div>
                  <div>
                    <p className="mb-2 text-xs font-semibold uppercase tracking-wide text-text-muted">By difficulty</p>
                    <div className="flex gap-2">
                      {(["EASY", "MEDIUM", "HARD"] as const).map((d) => (
                        <div key={d} className="flex-1 rounded-lg bg-surface-alt p-2 text-center">
                          <p className="text-xs text-text-muted">{d[0] + d.slice(1).toLowerCase()}</p>
                          <p className="font-mono text-sm text-text-primary">{pct(s.difficulty[d]) === null ? "–" : `${pct(s.difficulty[d])}%`}</p>
                        </div>
                      ))}
                    </div>
                  </div>
                  <div>
                    <p className="mb-2 text-xs font-semibold uppercase tracking-wide text-text-muted">Topics to revisit</p>
                    <ul className="space-y-1.5">
                      {weakUnits.map((u) => (
                        <li key={u.id}>
                          <Link href={`/student/question-bank?subject=${sid}&unit=${u.id}`} className="flex items-center justify-between gap-3 text-sm text-text-body hover:text-accent">
                            <span className="truncate">{u.title}</span>
                            <span className={cn("shrink-0 font-mono text-xs", (u.p ?? 100) < 60 ? "text-rose-600 dark:text-rose-300" : "text-text-muted")}>{u.p}%</span>
                          </Link>
                        </li>
                      ))}
                    </ul>
                  </div>
                </article>
              );
            })}
          </div>
        </>
      )}
    </div>
  );
}
