"use client";

import { useEffect, useState } from "react";
import { RefreshCw } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { Badge } from "@/components/ui/badge";

interface Task { subject: string; task: string; minutes: number }
interface Day { day: string; tasks: Task[] }
interface Week { weekNumber: number; focus: string; days: Day[]; goals: string[] }
interface Plan {
  weeks?: Week[];
  topicPriorities?: { subject: string; topics: string[] }[];
  advice?: string;
}

export default function StudyPlanPage() {
  const [plan, setPlan] = useState<Plan | null | undefined>(undefined);
  const [week, setWeek] = useState(0);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [targetedPlan, setTargetedPlan] = useState(false);
  const [checked, setChecked] = useState<Set<string>>(new Set());

  // remember ticked tasks between visits (per browser)
  useEffect(() => {
    try {
      const saved = localStorage.getItem("atlas-plan-checked");
      if (saved) setChecked(new Set(JSON.parse(saved) as string[]));
    } catch {
      /* storage unavailable */
    }
  }, []);
  useEffect(() => {
    try {
      localStorage.setItem("atlas-plan-checked", JSON.stringify(Array.from(checked)));
    } catch {
      /* storage unavailable */
    }
  }, [checked]);

  useEffect(() => {
    fetch("/api/student/study-plan")
      .then(async (r) => {
        const d = (await r.json().catch(() => ({}))) as { studyPlan?: Plan | null; error?: string };
        if (!r.ok) setError(d.error ?? "Could not load your study plan. Please refresh.");
        setPlan(r.ok ? d.studyPlan ?? null : null);
      })
      .catch(() => {
        setError("Could not load your study plan. Check your connection and refresh.");
        setPlan(null);
      });
  }, []);

  const regenerate = async () => {
    setBusy(true);
    setError(null);
    try {
      // First choice: Pip's plan built from the performance record (targets the weakest criteria and topics).
      const targeted = await fetch("/api/student/performance/report", { method: "POST" }).catch(() => null);
      if (targeted?.ok) {
        const tb = (await targeted.json().catch(() => ({}))) as { plan?: Plan };
        if (tb.plan?.weeks?.length) {
          setPlan(tb.plan);
          setWeek(0);
          setTargetedPlan(true);
          return;
        }
      }
      // Not enough performance data yet (or Pip was busy): fall back to the general plan.
      const res = await fetch("/api/student/study-plan/regenerate", { method: "POST" });
      const body = (await res.json().catch(() => ({}))) as { studyPlan?: Plan; error?: string };
      if (!res.ok) {
        setError(body.error ?? "Could not build the plan. Please try again.");
      } else if (!body.studyPlan?.weeks?.length) {
        setError("Pip returned an empty plan. Please try again.");
      } else {
        setPlan(body.studyPlan);
        setWeek(0);
        setTargetedPlan(false);
      }
    } catch {
      setError("Could not reach the server. Check your connection and try again.");
    } finally {
      setBusy(false);
    }
  };

  if (plan === undefined) return <LoadingSpinner />;

  const current = plan?.weeks?.[week];

  return (
    <div>
      <PageHeader mascot="read"
        title="Study Plan"
        description="Pip builds your weekly schedule from your diagnostics, aimed at the criteria and topics where you lose the most marks."
        actions={
          <Button onClick={regenerate} loading={busy} variant="outline">
            <RefreshCw className="h-4 w-4" aria-hidden /> Rebuild from my diagnostics
          </Button>
        }
      />
      {error && <p className="mb-4 text-sm text-error">{error}</p>}
      {targetedPlan && <p className="mb-4 rounded-card bg-accent-light p-3 text-sm text-text-body">Rebuilt from your performance record. About 70% of the tasks target your weakest criteria and topics.</p>}

      {!plan?.weeks?.length ? (
        <EmptyState
          title="No study plan yet"
          description="Pick your subjects and target grades in your profile, then press Regenerate to build a weekly plan."
          action={
            <Button onClick={regenerate} loading={busy}>
              <RefreshCw className="h-4 w-4" aria-hidden /> Build my plan
            </Button>
          }
        />
      ) : (
        <>
          <div className="mb-6 flex flex-wrap gap-2">
            {plan.weeks.map((w, i) => (
              <Button key={i} size="sm" variant={i === week ? "default" : "outline"} onClick={() => setWeek(i)}>
                Week {w.weekNumber}
              </Button>
            ))}
          </div>

          {current && (
            <>
              <Card className="mb-6">
                <CardContent className="flex flex-wrap items-center gap-4 pt-6">
                  <Badge>Focus</Badge>
                  <p className="text-sm text-text-body">{current.focus}</p>
                </CardContent>
              </Card>

              <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
                {current.days?.map((d) => (
                  <Card key={d.day}>
                    <CardHeader className="pb-3">
                      <CardTitle className="text-base">{d.day}</CardTitle>
                    </CardHeader>
                    <CardContent>
                      {d.tasks.length === 0 ? (
                        <p className="text-sm text-text-muted">Rest day</p>
                      ) : (
                        <ul className="space-y-2">
                          {d.tasks.map((t, i) => {
                            const key = `${week}-${d.day}-${i}`;
                            const done = checked.has(key);
                            return (
                              <li key={i}>
                                <label className="flex cursor-pointer items-start gap-2 text-sm">
                                  <input
                                    type="checkbox"
                                    checked={done}
                                    onChange={() =>
                                      setChecked((prev) => {
                                        const next = new Set(prev);
                                        if (done) next.delete(key);
                                        else next.add(key);
                                        return next;
                                      })
                                    }
                                    className="mt-1 accent-[#4C6F60]"
                                  />
                                  <span className={done ? "text-text-muted line-through" : "text-text-body"}>
                                    <span className="font-medium text-text-primary">{t.subject}</span> — {t.task}{" "}
                                    <span className="font-mono text-xs text-text-muted">({t.minutes}m)</span>
                                  </span>
                                </label>
                              </li>
                            );
                          })}
                        </ul>
                      )}
                    </CardContent>
                  </Card>
                ))}
              </div>

              {current.goals?.length ? (
                <Card className="mt-6">
                  <CardHeader className="pb-3">
                    <CardTitle className="text-base">Weekly goals</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <ul className="list-inside list-disc space-y-1 text-sm text-text-body">
                      {current.goals.map((g, i) => <li key={i}>{g}</li>)}
                    </ul>
                  </CardContent>
                </Card>
              ) : null}
            </>
          )}

          {plan.advice && (
            <p className="mt-6 rounded-card bg-accent-light p-4 text-sm text-text-body">{plan.advice}</p>
          )}
        </>
      )}
    </div>
  );
}
