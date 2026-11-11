"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import { Check, ChevronDown, Clock, Flag, X } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Button } from "@/components/ui/button";
import { Mascot } from "@/components/shared/mascot";
import { LoadingSpinner } from "@/components/shared/loading";
import { AnswerBox } from "@/components/answer/answer-box";
import { QuestionBody, CriteriaChips, CRIT_TONE } from "@/components/answer/question-body";
import { criteriaNames } from "@/lib/criteria";
import { cn } from "@/lib/utils";

interface PQ {
  id: string;
  maxMarks: number;
  difficulty: "EASY" | "MEDIUM" | "HARD";
  qType: "MCQ" | "SHORT" | "STRUCTURED";
  unit: string;
  subject: string;
  text: string;
  options: string[];
  criteria: Record<string, number> | null;
  calculator: boolean;
  answer?: string | null;
  markScheme?: string | null;
}
interface Result {
  perQuestion: { questionId: string; answer?: string; awarded: number; max: number; summary: string; improvements: string[]; criteriaMarks: Record<string, { awarded: number; max: number }> }[];
  criteria: Record<string, { awarded: number; max: number }>;
  debrief?: string;
}
interface Test {
  id: string;
  title: string;
  status: "IN_PROGRESS" | "SUBMITTED";
  begun: boolean;
  totalMarks: number;
  durationMin: number;
  endsAt: string;
  score: number | null;
  rationale: { briefing?: string; focus?: { units: string[]; criteria: string[] }; picks?: { questionId: string; reason: string }[] } | null;
  results: Result | null;
  questions: PQ[];
}
type Answers = Record<string, { text?: string; picked?: number }>;

const DIFF = { EASY: "Easy", MEDIUM: "Medium", HARD: "Hard" } as const;
const fmt = (s: number) => {
  const t = Math.max(0, Math.floor(s));
  const h = Math.floor(t / 3600);
  const m = Math.floor((t % 3600) / 60);
  const sec = t % 60;
  return `${h ? h + ":" : ""}${String(m).padStart(h ? 2 : 1, "0")}:${String(sec).padStart(2, "0")}`;
};

export default function PracticeTestPage() {
  const { id } = useParams<{ id: string }>();
  const [test, setTest] = useState<Test | null>(null);
  const [missing, setMissing] = useState(false);
  const [answers, setAnswers] = useState<Answers>({});
  const [cur, setCur] = useState(0);
  const [flags, setFlags] = useState<string[]>([]);
  const [now, setNow] = useState(Date.now());
  const [confirm, setConfirm] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [starting, setStarting] = useState(false);
  const autoRef = useRef(false);
  const KEY = `atlas-pt:${id}`;

  const load = useCallback(async () => {
    const res = await fetch(`/api/student/practice-test/${id}`, { cache: "no-store" });
    if (!res.ok) { setMissing(true); return; }
    setTest((await res.json()) as Test);
  }, [id]);
  useEffect(() => { void load(); }, [load]);

  // restore picks / flags saved in this browser
  useEffect(() => {
    try {
      const s = JSON.parse(localStorage.getItem(KEY) || "{}") as { answers?: Answers; flags?: string[]; cur?: number };
      if (s.answers) setAnswers(s.answers);
      if (s.flags) setFlags(s.flags);
      if (typeof s.cur === "number") setCur(s.cur);
    } catch { /* ignore */ }
  }, [KEY]);
  useEffect(() => {
    try { localStorage.setItem(KEY, JSON.stringify({ answers, flags, cur })); } catch { /* ignore */ }
  }, [KEY, answers, flags, cur]);

  useEffect(() => {
    const t = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(t);
  }, []);

  const remaining = test ? (new Date(test.endsAt).getTime() - now) / 1000 : 0;
  const live = !!test && test.status === "IN_PROGRESS" && test.begun;

  const submit = useCallback(async () => {
    if (!test || submitting) return;
    setSubmitting(true);
    setError(null);
    setConfirm(false);
    try {
      const res = await fetch(`/api/student/practice-test/${test.id}/submit`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ answers, timeSpentSec: Math.round(test.durationMin * 60 - Math.max(0, (new Date(test.endsAt).getTime() - Date.now()) / 1000)) }),
      });
      const body = (await res.json().catch(() => ({}))) as { error?: string };
      if (!res.ok) throw new Error(body.error ?? "Could not submit.");
      try {
        localStorage.removeItem(KEY);
        (test.questions ?? []).forEach((q) => localStorage.removeItem(`atlas-ans:pt-${test.id}-${q.id}`));
      } catch { /* ignore */ }
      await load();
    } catch (e) {
      setError(e instanceof Error ? e.message : "Something went wrong.");
      autoRef.current = false;
    } finally {
      setSubmitting(false);
    }
  }, [answers, load, submitting, test, KEY]);

  // time is up: hand the paper in automatically
  useEffect(() => {
    if (live && remaining <= 0 && !autoRef.current && !submitting) {
      autoRef.current = true;
      void submit();
    }
  }, [live, remaining, submitting, submit]);

  const begin = async () => {
    setStarting(true);
    await fetch(`/api/student/practice-test/${id}`, { method: "PATCH" });
    await load();
    setStarting(false);
  };

  const answered = useMemo(
    () => (test?.questions ?? []).filter((q) => (q.qType === "MCQ" ? answers[q.id]?.picked !== undefined : (answers[q.id]?.text ?? "").trim().length > 0)).length,
    [test, answers]
  );

  if (missing) return <p className="text-text-muted">This practice test could not be found. <Link className="text-accent underline" href="/student/practice-test">Back to practice tests</Link></p>;
  if (!test) return <LoadingSpinner />;

  /* ───────────── results ───────────── */
  if (test.status === "SUBMITTED" && test.results) return <Results test={test} />;

  /* ───────────── briefing ───────────── */
  if (!test.begun) {
    return (
      <div>
        <PageHeader back={{ href: "/student/practice-test", label: "Practice tests" }} title={test.title} description={`${test.totalMarks} marks · ${test.durationMin} minutes · marked by Pip`} />
        <div className="max-w-3xl space-y-5 rounded-card border border-border bg-surface p-5">
          <div className="flex items-start gap-4">
            <Mascot pose="think" className="h-16 w-16 shrink-0" />
            <div>
              <p className="font-semibold text-text-primary">Why this test</p>
              <p className="mt-1 text-sm leading-relaxed text-text-body">{test.rationale?.briefing}</p>
              {test.rationale?.focus && (
                <p className="mt-2 text-sm text-text-muted">
                  Topics: {test.rationale.focus.units.join(", ")}. Criteria: {test.rationale.focus.criteria.join(", ")}.
                </p>
              )}
            </div>
          </div>
          <ul className="list-inside list-disc space-y-1 text-sm text-text-body">
            <li>The clock starts when you press the button below, and it keeps running if you leave the page.</li>
            <li>Show your working. Pip awards marks for method as well as the final answer.</li>
            <li>Use the equation editor for maths and the calculator where allowed. Your answers are saved as you type.</li>
            <li>When time runs out, your paper is handed in automatically.</li>
          </ul>
          <Button size="lg" onClick={begin} loading={starting}><Clock className="h-4 w-4" aria-hidden /> Start the clock</Button>
        </div>
      </div>
    );
  }

  /* ───────────── sitting the test ───────────── */
  const q = test.questions[cur];
  const lowTime = remaining < 600;
  const names = criteriaNames(q?.subject ?? "");
  const why = test.rationale?.picks?.find((p) => p.questionId === q?.id)?.reason;

  return (
    <div>
      {/* top bar */}
      <div className="sticky top-[var(--portal-top)] z-20 -mx-1 mb-5 flex flex-wrap items-center gap-3 rounded-3xl border border-border/60 bg-bg/70 px-4 py-2.5 backdrop-blur-md">
        <p className="min-w-0 flex-1 truncate text-sm font-semibold text-text-primary">{test.title}</p>
        <span className="text-xs text-text-muted">{answered}/{test.questions.length} answered</span>
        <span className={cn("inline-flex items-center gap-1.5 rounded-full px-3 py-1 font-mono text-sm font-semibold", remaining < 120 ? "bg-rose-500/15 text-rose-600 dark:text-rose-300" : lowTime ? "bg-amber-400/20 text-amber-700 dark:text-amber-300" : "bg-accent-light text-accent")} aria-live="off">
          <Clock className="h-4 w-4" aria-hidden /> {fmt(remaining)}
        </span>
        <Button size="sm" onClick={() => setConfirm(true)} disabled={submitting}>Hand in</Button>
      </div>

      {confirm && (
        <div className="mb-5 rounded-card border border-amber-400/50 bg-amber-400/10 p-4" role="alertdialog" aria-label="Hand in your paper">
          <p className="text-sm font-semibold text-text-primary">Hand in now?</p>
          <p className="mt-1 text-sm text-text-body">
            {answered < test.questions.length ? `${test.questions.length - answered} question${test.questions.length - answered === 1 ? " is" : "s are"} unanswered. ` : "Every question has an answer. "}
            You cannot change your answers after handing in.
          </p>
          <div className="mt-3 flex gap-2">
            <Button size="sm" onClick={submit}>Yes, hand in</Button>
            <Button size="sm" variant="outline" onClick={() => setConfirm(false)}>Keep working</Button>
          </div>
        </div>
      )}
      {error && <p className="mb-4 rounded-card bg-error/10 p-3 text-sm text-error">{error}</p>}

      {submitting ? (
        <div className="grid place-items-center gap-4 rounded-card border border-border bg-surface px-6 py-16 text-center">
          <Mascot pose="think" className="h-20 w-20" float />
          <p className="text-lg font-semibold text-text-primary">Pip is marking your paper</p>
          <p className="max-w-md text-sm text-text-muted">Every answer is being checked against its mark scheme. This can take up to a minute. Please keep this page open.</p>
        </div>
      ) : (
        <div className="grid gap-5 lg:grid-cols-[11rem_minmax(0,1fr)]">
          {/* navigator */}
          <nav aria-label="Questions" className="lg:sticky lg:top-[calc(var(--portal-top)+4.5rem)] lg:self-start">
            <ol className="flex gap-1.5 overflow-x-auto pb-1 lg:grid lg:grid-cols-4 lg:gap-1.5 lg:overflow-visible">
              {test.questions.map((qq, i) => {
                const done = qq.qType === "MCQ" ? answers[qq.id]?.picked !== undefined : (answers[qq.id]?.text ?? "").trim().length > 0;
                return (
                  <li key={qq.id} className="shrink-0">
                    <button
                      onClick={() => setCur(i)}
                      aria-current={i === cur}
                      className={cn(
                        "relative grid h-9 w-9 place-items-center rounded-lg border text-sm font-semibold transition",
                        i === cur ? "border-accent bg-accent text-white" : done ? "border-accent/40 bg-accent-light text-accent" : "border-border bg-surface text-text-muted hover:bg-surface-alt"
                      )}
                    >
                      {i + 1}
                      {flags.includes(qq.id) && <Flag className="absolute -right-1 -top-1 h-3.5 w-3.5 fill-amber-400 text-amber-500" aria-label="Flagged" />}
                    </button>
                  </li>
                );
              })}
            </ol>
          </nav>

          {/* question */}
          {q && (
            <article className="min-w-0 space-y-4 rounded-card border border-border bg-surface p-4 sm:p-5">
              <div className="flex flex-wrap items-center gap-2">
                <h2 className="text-lg font-semibold text-text-primary">Question {cur + 1} <span className="font-normal text-text-muted">of {test.questions.length}</span></h2>
                <span className="rounded-md border border-border bg-surface-alt px-2 py-1 text-xs text-text-body">{DIFF[q.difficulty]}</span>
                <span className="text-xs text-text-muted">{q.unit}</span>
                <button
                  onClick={() => setFlags((f) => (f.includes(q.id) ? f.filter((x) => x !== q.id) : [...f, q.id]))}
                  className={cn("ml-auto inline-flex h-8 items-center gap-1.5 rounded-lg border px-2.5 text-xs font-medium", flags.includes(q.id) ? "border-amber-400 bg-amber-50 text-amber-700" : "border-border text-text-muted hover:bg-surface-alt")}
                >
                  <Flag className="h-3.5 w-3.5" aria-hidden /> {flags.includes(q.id) ? "Flagged" : "Flag"}
                </button>
              </div>
              <CriteriaChips subject={q.subject} criteria={q.criteria} total={q.maxMarks} />
              <p className="text-sm font-semibold text-text-primary">[Maximum mark: {q.maxMarks}]{q.calculator ? " · Calculator allowed" : ""}</p>
              <QuestionBody text={q.text} />
              {why && <p className="text-xs text-text-muted"><span className="font-semibold text-accent">Why Pip chose this:</span> {why}</p>}

              {q.qType === "MCQ" ? (
                <ul className="space-y-2">
                  {q.options.map((o, i) => (
                    <li key={i}>
                      <button
                        onClick={() => setAnswers((a) => ({ ...a, [q.id]: { ...a[q.id], picked: i } }))}
                        className={cn("w-full rounded-lg border px-3 py-2 text-left text-sm transition", answers[q.id]?.picked === i ? "border-accent bg-accent-light" : "border-border hover:bg-surface-alt")}
                      >
                        {o}
                      </button>
                    </li>
                  ))}
                </ul>
              ) : (
                <AnswerBox
                  key={q.id}
                  storageKey={`pt-${test.id}-${q.id}`}
                  minHeight={q.qType === "STRUCTURED" ? 220 : 150}
                  onChange={(text) => setAnswers((a) => (a[q.id]?.text === text ? a : { ...a, [q.id]: { ...a[q.id], text } }))}
                />
              )}

              <div className="flex items-center justify-between gap-3 pt-1">
                <Button variant="outline" size="sm" onClick={() => setCur((c) => Math.max(0, c - 1))} disabled={cur === 0}>Previous</Button>
                {cur < test.questions.length - 1 ? (
                  <Button size="sm" onClick={() => setCur((c) => c + 1)}>Next question</Button>
                ) : (
                  <Button size="sm" onClick={() => setConfirm(true)}>Finish and hand in</Button>
                )}
              </div>
              <p className="sr-only">{names.A}</p>
            </article>
          )}
        </div>
      )}
    </div>
  );
}

/* ───────────── results ───────────── */

function Results({ test }: { test: Test }) {
  const r = test.results as Result;
  const score = test.score ?? 0;
  const pct = test.totalMarks ? Math.round((score / test.totalMarks) * 100) : 0;
  const [open, setOpen] = useState<string | null>(null);
  const [level, setLevel] = useState<{ name: string; score: number } | null>(null);
  const subject = test.questions[0]?.subject ?? "";
  const names = criteriaNames(subject);
  const byId = new Map(test.questions.map((q) => [q.id, q]));
  const picks = new Map((test.rationale?.picks ?? []).map((p) => [p.questionId, p.reason]));

  useEffect(() => {
    fetch("/api/student/performance", { cache: "no-store" }).then((x) => (x.ok ? x.json() : null)).then((d: { level?: { name: string }; ascentScore?: number } | null) => d?.level && setLevel({ name: d.level.name, score: d.ascentScore ?? 0 })).catch(() => {});
  }, []);

  return (
    <div>
      <PageHeader back={{ href: "/student/practice-test", label: "Practice tests" }} title={`${test.title}: results`} description="Pip has marked every answer against its mark scheme. Your level and diagnostics have been updated." />

      <div className="grid gap-5 lg:grid-cols-[minmax(0,1fr)_20rem]">
        <div className="space-y-5">
          <div className="flex flex-wrap items-center gap-5 rounded-card border border-border bg-surface p-5">
            <div className="grid h-28 w-28 shrink-0 place-items-center rounded-full border-[6px] border-accent/70 text-center">
              <span><span className="block text-3xl font-semibold text-text-primary">{score}</span><span className="block text-xs text-text-muted">of {test.totalMarks}</span></span>
            </div>
            <div className="min-w-0 flex-1">
              <p className="text-2xl font-semibold text-text-primary">{pct}%</p>
              {r.debrief && <p className="mt-1 text-sm leading-relaxed text-text-body">{r.debrief}</p>}
            </div>
          </div>

          <section className="rounded-card border border-border bg-surface p-5">
            <h2 className="mb-3 text-base font-semibold text-text-primary">Marks by criterion</h2>
            <div className="space-y-3">
              {Object.entries(r.criteria).sort(([a], [b]) => a.localeCompare(b)).map(([k, v]) => {
                const p = v.max ? (v.awarded / v.max) * 100 : 0;
                return (
                  <div key={k}>
                    <div className="mb-1 flex items-center justify-between text-sm">
                      <span className={cn("rounded-md px-2 py-0.5 text-xs font-medium", CRIT_TONE[k])}><b>{k}</b> {names[k]}</span>
                      <span className="font-mono text-xs text-text-muted">{v.awarded}/{v.max}</span>
                    </div>
                    <div className="h-2 overflow-hidden rounded-full bg-surface-alt"><div className="h-full rounded-full bg-accent" style={{ width: `${p}%` }} /></div>
                  </div>
                );
              })}
            </div>
          </section>

          <section>
            <h2 className="mb-3 text-base font-semibold text-text-primary">Question by question</h2>
            <ol className="space-y-2">
              {r.perQuestion.map((p, i) => {
                const q = byId.get(p.questionId);
                if (!q) return null;
                const full = p.awarded >= p.max;
                const isOpen = open === p.questionId;
                return (
                  <li key={p.questionId} className="overflow-hidden rounded-card border border-border bg-surface">
                    <button onClick={() => setOpen(isOpen ? null : p.questionId)} aria-expanded={isOpen} className="flex w-full items-center gap-3 px-4 py-3 text-left">
                      <span className={cn("grid h-7 w-7 shrink-0 place-items-center rounded-full text-white", full ? "bg-emerald-500" : p.awarded === 0 ? "bg-rose-500" : "bg-amber-500")}>
                        {full ? <Check className="h-4 w-4" /> : p.awarded === 0 ? <X className="h-4 w-4" /> : <span className="text-xs font-bold">~</span>}
                      </span>
                      <span className="min-w-0 flex-1">
                        <span className="block text-sm font-medium text-text-primary">Question {i + 1} · {q.unit}</span>
                        {picks.get(p.questionId) && <span className="block truncate text-xs text-text-muted">{picks.get(p.questionId)}</span>}
                      </span>
                      <span className="shrink-0 font-mono text-sm text-text-primary">{p.awarded}/{p.max}</span>
                      <ChevronDown className={cn("h-4 w-4 shrink-0 text-text-muted transition-transform", isOpen && "rotate-180")} aria-hidden />
                    </button>
                    {isOpen && (
                      <div className="space-y-3 border-t border-border px-4 py-4">
                        <QuestionBody text={q.text} />
                        {p.answer && (
                          <div>
                            <p className="mb-1 text-xs font-semibold uppercase tracking-wide text-text-muted">Your answer</p>
                            <p className="whitespace-pre-wrap rounded-lg bg-surface-alt p-3 text-sm text-text-body">{p.answer}</p>
                          </div>
                        )}
                        <p className="text-sm text-text-body"><b className="text-text-primary">Pip:</b> {p.summary}</p>
                        {p.improvements.length > 0 && <ul className="list-inside list-disc text-sm text-text-body">{p.improvements.map((t, k) => <li key={k}>{t}</li>)}</ul>}
                        {q.answer && <p className="text-sm text-text-primary"><span className="mr-2 text-xs font-semibold uppercase tracking-wide text-text-muted">Model answer</span>{q.answer}</p>}
                        {q.markScheme && <pre className="whitespace-pre-wrap rounded-lg bg-surface-alt p-3 text-xs text-text-body">{q.markScheme}</pre>}
                      </div>
                    )}
                  </li>
                );
              })}
            </ol>
          </section>
        </div>

        <aside className="space-y-4">
          <div className="rounded-card border border-border bg-surface p-5">
            <p className="text-xs font-semibold uppercase tracking-wide text-text-muted">Your level now</p>
            <p className="mt-1 font-display text-2xl text-text-primary">{level?.name ?? "…"}</p>
            {level && <p className="text-sm text-text-muted">Ascent score {level.score}/100</p>}
            <Link href="/student/diagnostic" className="mt-3 inline-block text-sm font-medium text-accent underline underline-offset-2">Open your diagnostics</Link>
          </div>
          <Link href="/student/practice-test" className="block rounded-card border border-accent/40 bg-accent-light/60 p-4 text-sm font-medium text-text-primary transition hover:border-accent">Take another practice test (built from your updated weak points)</Link>
        </aside>
      </div>
    </div>
  );
}
