"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { format } from "date-fns";
import { Clock, Crosshair, ListChecks } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Select } from "@/components/ui/input";
import { Mascot } from "@/components/shared/mascot";
import { LoadingSpinner } from "@/components/shared/loading";
import { usePaywall } from "@/components/shared/paywall-modal";

interface Readiness { ready: boolean; criteria: Record<string, { done: number; need: number }> }
interface Subject { id: string; name: string; readiness?: Readiness }
const CRIT_NAMES = (n: string): Record<string, string> => /math/i.test(n) ? { A: "Knowing and understanding", B: "Investigating patterns", C: "Communicating", D: "Real-life contexts" } : /language and literature/i.test(n) ? { A: "Analysing", B: "Organizing", C: "Producing text", D: "Using language" } : { A: "Criterion A", B: "Criterion B", C: "Criterion C", D: "Criterion D" };
interface Weak { subjectId: string; subject: string; kind: "criterion" | "unit"; label: string; ratio: number; attempts: number }
interface Perf { level: { name: string }; attempts: number; weak: Weak[]; factors: { subjects: Record<string, { name: string; attempts: number }> } }
interface Past { id: string; title: string; status: string; score: number | null; totalMarks: number; submittedAt: string | null; startedAt: string }

export default function PracticeTestSetup() {
  const router = useRouter();
  const showPaywall = usePaywall((s) => s.show);
  const [subjects, setSubjects] = useState<Subject[] | null>(null);
  const [subjectId, setSubjectId] = useState("");
  const [perf, setPerf] = useState<Perf | null>(null);
  const [past, setPast] = useState<Past[]>([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [perfDone, setPerfDone] = useState(false);

  useEffect(() => {
    fetch("/api/student/performance", { cache: "no-store" }).then((r) => (r.ok ? r.json() : null)).then(setPerf).catch(() => {}).finally(() => setPerfDone(true));
    fetch("/api/student/practice-test", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : { tests: [], subjects: [] }))
      .then((d: { tests: Past[]; subjects: Subject[] }) => { setPast(d.tests ?? []); setSubjects(d.subjects ?? []); })
      .catch(() => setSubjects([]));
  }, []);

  // default to the subject the student has practised most
  useEffect(() => {
    if (!subjects || subjectId || !perfDone) return;
    const counts = perf?.factors?.subjects ?? {};
    const best = Object.entries(counts).sort((a, b) => b[1].attempts - a[1].attempts)[0]?.[0];
    setSubjectId(best && subjects.some((s) => s.id === best) ? best : subjects[0]?.id ?? "");
  }, [subjects, perf, subjectId, perfDone]);

  const weak = (perf?.weak ?? []).filter((w) => !subjectId || w.subjectId === subjectId).slice(0, 4);

  const start = async () => {
    if (!subjectId) return;
    setBusy(true);
    setError(null);
    try {
      const res = await fetch("/api/student/practice-test", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ subjectId }) });
      const body = (await res.json().catch(() => ({}))) as { id?: string; error?: string; paywalled?: boolean };
      if (!res.ok || !body.id) {
        if (body.paywalled) showPaywall();
        throw new Error(body.error ?? "Could not build the test.");
      }
      router.push(`/student/practice-test/${body.id}`);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Something went wrong.");
      setBusy(false);
    }
  };

  if (!subjects) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader
        back={{ href: "/student/question-bank", label: "Question bank" }}
        title="Practice test"
        description="A timed, 100-mark paper made for you. It is built to target your weak points, so it does not waste time on what you already know."
      />

      <div className="grid gap-6 lg:grid-cols-[minmax(0,1fr)_20rem]">
        <div className="space-y-6">
          <Card>
            <CardContent className="space-y-5 p-5">
              <div className="flex items-start gap-4">
                <Mascot pose="think" className="h-16 w-16 shrink-0" />
                <div>
                  <p className="font-semibold text-text-primary">How Pip builds your test</p>
                  <p className="mt-1 text-sm leading-relaxed text-text-body">
                    Before choosing a single question, Pip reads your performance record: your marks by criterion, your weakest topics, and what you have already mastered. Questions you aced are left out. The
                    paper is then filled, to exactly 100 marks, with questions that go after the criteria and topics where you lose marks. New topics are included too, so Pip can find gaps it has not seen yet.
                  </p>
                </div>
              </div>

              <div>
                <label htmlFor="pt-subject" className="mb-1.5 block text-sm font-medium text-text-primary">Subject</label>
                <Select id="pt-subject" value={subjectId} onChange={(e) => setSubjectId(e.target.value)} className="w-full sm:w-80">
                  {subjects.map((s) => (<option key={s.id} value={s.id}>{s.name}{s.readiness && !s.readiness.ready ? " (locked)" : ""}</option>))}
                </Select>
              </div>

              <div className="rounded-card border border-border bg-surface-alt p-4">
                <p className="mb-2 flex items-center gap-2 text-sm font-semibold text-text-primary"><Crosshair className="h-4 w-4 text-accent" aria-hidden /> What this test will aim at</p>
                {weak.length ? (
                  <ul className="space-y-1.5 text-sm text-text-body">
                    {weak.map((w, i) => (
                      <li key={i} className="flex items-center justify-between gap-3">
                        <span>{w.kind === "criterion" ? `${w.label}` : w.label} <span className="text-text-muted">· {w.subject}</span></span>
                        <span className="font-mono text-xs text-rose-600 dark:text-rose-300">{Math.round(w.ratio * 100)}% so far</span>
                      </li>
                    ))}
                  </ul>
                ) : (
                  <p className="text-sm text-text-body">
                    {perf && perf.attempts > 0
                      ? "No clear weak spots in this subject yet. The test will sample new topics and tougher questions."
                      : "You have not answered any questions yet, so this first test samples a spread of topics. Your result will set your starting level."}
                  </p>
                )}
              </div>

              <div className="flex flex-wrap items-center gap-x-5 gap-y-2 text-sm text-text-muted">
                <span className="inline-flex items-center gap-1.5"><ListChecks className="h-4 w-4" aria-hidden /> 100 marks</span>
                <span className="inline-flex items-center gap-1.5"><Clock className="h-4 w-4" aria-hidden /> About 90 minutes, timed</span>
                <span>Marked by Pip against the mark schemes</span>
              </div>

              {(() => {
                const cur = subjects.find((x) => x.id === subjectId);
                const r = cur?.readiness;
                if (!cur || !r || r.ready) return null;
                const names = CRIT_NAMES(cur.name);
                return (
                  <div className="rounded-card border border-border bg-surface-alt p-4" role="status">
                    <p className="text-sm font-semibold text-text-primary">Practice test unlocks after 20 questions per criterion</p>
                    <p className="mt-1 text-sm text-text-body">Pip needs enough of your answers in {cur.name} to aim the test at your weak spots. Complete these in the question bank first:</p>
                    <ul className="mt-3 space-y-2">
                      {Object.entries(r.criteria).map(([k, v]) => (
                        <li key={k}>
                          <div className="flex items-center justify-between text-sm"><span>{k}: {names[k]}</span><span className="font-mono text-xs text-text-muted">{v.done}/{v.need}</span></div>
                          <div className="mt-1 h-1.5 overflow-hidden rounded-full bg-border" aria-hidden><div className="h-full rounded-full bg-accent" style={{ width: `${Math.round((v.done / v.need) * 100)}%` }} /></div>
                        </li>
                      ))}
                    </ul>
                    <Link href="/student/question-bank" className="mt-3 inline-block text-sm font-medium text-accent hover:underline">Go to the question bank</Link>
                  </div>
                );
              })()}

              {error && <p className="text-sm text-error">{error}</p>}
              <Button onClick={start} loading={busy} disabled={!subjectId || subjects.find((x) => x.id === subjectId)?.readiness?.ready === false} size="lg">Build my practice test</Button>
            </CardContent>
          </Card>
        </div>

        <aside>
          <h2 className="mb-3 text-lg font-semibold text-text-primary">Your recent tests</h2>
          {past.length === 0 ? (
            <p className="rounded-card border border-dashed border-border p-4 text-sm text-text-muted">No tests yet. Your first one sets the baseline for your level.</p>
          ) : (
            <ul className="space-y-2">
              {past.map((t) => (
                <li key={t.id}>
                  <Link href={`/student/practice-test/${t.id}`} className="flex items-center justify-between gap-3 rounded-card border border-border bg-surface p-3 transition hover:border-accent/50">
                    <span className="min-w-0">
                      <span className="block truncate text-sm font-medium text-text-primary">{t.title}</span>
                      <span className="block text-xs text-text-muted">{format(new Date(t.submittedAt ?? t.startedAt), "d MMM, HH:mm")}</span>
                    </span>
                    <span className="shrink-0 font-mono text-sm text-text-primary">{t.status === "SUBMITTED" ? `${t.score}/${t.totalMarks}` : "Resume"}</span>
                  </Link>
                </li>
              ))}
            </ul>
          )}
        </aside>
      </div>
    </div>
  );
}
