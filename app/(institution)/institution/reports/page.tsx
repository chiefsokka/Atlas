"use client";

import { format } from "date-fns";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { useInstitution } from "@/components/institution/use-institution";

export default function InstitutionReportsPage() {
  const { data, error } = useInstitution();
  if (error) return <EmptyState title="Couldn't load" description={error} />;
  if (!data) return <LoadingSpinner />;

  // Aggregate mock performance per subject.
  const bySubject = new Map<string, { total: number; scoreSum: number; maxSum: number }>();
  for (const m of data.recentMocks) {
    if (m.score == null || !m.maxScore) continue;
    const key = m.subject?.name ?? "General";
    const agg = bySubject.get(key) ?? { total: 0, scoreSum: 0, maxSum: 0 };
    agg.total += 1;
    agg.scoreSum += m.score;
    agg.maxSum += m.maxScore;
    bySubject.set(key, agg);
  }

  return (
    <div>
      <PageHeader title="Reports" description="Institution-wide performance summaries." />

      <Card>
        <CardHeader>
          <CardTitle>Mock exam performance by subject</CardTitle>
        </CardHeader>
        <CardContent>
          {bySubject.size === 0 ? (
            <p className="text-sm text-text-muted">No completed mock exams yet.</p>
          ) : (
            <div className="space-y-3">
              {[...bySubject.entries()].map(([subject, agg]) => {
                const pct = Math.round((agg.scoreSum / agg.maxSum) * 100);
                return (
                  <div key={subject}>
                    <div className="flex justify-between text-sm">
                      <span className="text-text-body">{subject} <span className="text-text-muted">({agg.total} exams)</span></span>
                      <span className="font-mono text-text-primary">{pct}%</span>
                    </div>
                    <div className="mt-1 h-2 rounded-full bg-surface-alt">
                      <div className="h-2 rounded-full bg-accent" style={{ width: `${pct}%` }} aria-hidden />
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </CardContent>
      </Card>

      <Card className="mt-6">
        <CardHeader>
          <CardTitle>Recent results</CardTitle>
        </CardHeader>
        <CardContent>
          {data.recentMocks.length === 0 ? (
            <p className="text-sm text-text-muted">Nothing yet.</p>
          ) : (
            <div className="space-y-2">
              {data.recentMocks.map((m) => (
                <div key={m.id} className="flex items-center justify-between rounded-btn bg-surface-alt p-3 text-sm">
                  <span className="text-text-body">
                    {m.student.name ?? "Student"} · {m.subject?.name ?? "—"}
                    {m.completedAt && (
                      <span className="ml-2 text-xs text-text-muted">{format(new Date(m.completedAt), "d MMM")}</span>
                    )}
                  </span>
                  <span className="font-mono text-text-primary">{m.score}/{m.maxScore}</span>
                </div>
              ))}
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
