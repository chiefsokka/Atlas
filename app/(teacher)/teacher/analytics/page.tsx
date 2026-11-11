"use client";

import { useEffect, useState } from "react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { ProgressRing } from "@/components/shared/progress-ring";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { Badge } from "@/components/ui/badge";
import { subjectColor } from "@/lib/subject-color";

interface ClassStats {
  id: string;
  name: string;
  subject: { name: string; color: string } | null;
  studentCount: number;
  assignmentCount: number;
  completionRate: number | null;
  averageGrade: number | null;
}
interface Diagnostic {
  id: string;
  student: { name: string | null };
  weakAreas: { topic: string; severity: string }[];
}

export default function TeacherAnalyticsPage() {
  const [data, setData] = useState<{ classes: ClassStats[]; diagnostics: Diagnostic[] } | null>(null);

  useEffect(() => {
    fetch("/api/teacher/analytics")
      .then((r) => r.json())
      .then(setData)
      .catch(() => setData({ classes: [], diagnostics: [] }));
  }, []);

  if (!data) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader title="Analytics" description="Class performance, completion rates, and AI-detected weaknesses." />

      {data.classes.length === 0 ? (
        <EmptyState title="No data yet" description="Analytics appear once you have classes with assignments." />
      ) : (
        <div className="grid gap-4 md:grid-cols-2">
          {data.classes.map((c) => (
            <Card key={c.id}>
              <CardHeader className="pb-3">
                <CardTitle className="flex items-center gap-2 text-base">
                  <span className="clip-tab h-3 w-5 " style={{ backgroundColor: subjectColor(c.subject?.color) }} aria-hidden />
                  {c.name}
                </CardTitle>
              </CardHeader>
              <CardContent className="flex items-center justify-between">
                <dl className="space-y-1 text-sm">
                  <div className="flex gap-2">
                    <dt className="text-text-muted">Students:</dt>
                    <dd className="font-mono text-text-primary">{c.studentCount}</dd>
                  </div>
                  <div className="flex gap-2">
                    <dt className="text-text-muted">Assignments:</dt>
                    <dd className="font-mono text-text-primary">{c.assignmentCount}</dd>
                  </div>
                  <div className="flex gap-2">
                    <dt className="text-text-muted">Avg grade:</dt>
                    <dd className="font-mono text-text-primary">{c.averageGrade ?? "—"}</dd>
                  </div>
                </dl>
                <div className="text-center">
                  <ProgressRing value={c.completionRate ?? 0} color={subjectColor(c.subject?.color)} />
                  <p className="mt-1 text-xs text-text-muted">Completion</p>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      )}

      <h2 className="mb-3 mt-10 text-lg font-semibold text-text-primary">Student weak areas (AI diagnostics)</h2>
      {data.diagnostics.length === 0 ? (
        <p className="text-sm text-text-muted">No diagnostic reports yet — these generate as students practise and complete mock exams.</p>
      ) : (
        <div className="space-y-2">
          {data.diagnostics.slice(0, 10).map((d) => (
            <Card key={d.id}>
              <CardContent className="flex flex-wrap items-center gap-2 p-4">
                <p className="mr-2 text-sm font-medium text-text-primary">{d.student.name ?? "Student"}</p>
                {(d.weakAreas ?? []).slice(0, 4).map((w, i) => (
                  <Badge key={i} variant={w.severity === "high" ? "error" : w.severity === "medium" ? "warning" : "muted"}>
                    {w.topic}
                  </Badge>
                ))}
              </CardContent>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}
