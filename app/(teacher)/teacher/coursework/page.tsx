"use client";

import { useEffect, useState } from "react";
import { format } from "date-fns";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";

interface Submission {
  id: string;
  type: string;
  title: string | null;
  submittedAt: string;
  fileUrl: string;
  student: { name: string | null; email: string };
  aiFeedback: { summary?: string; overallEstimate?: string } | null;
}

export default function TeacherCourseworkPage() {
  const [submissions, setSubmissions] = useState<Submission[] | null>(null);

  useEffect(() => {
    fetch("/api/teacher/coursework")
      .then((r) => r.json())
      .then((d: { submissions: Submission[] }) => setSubmissions(d.submissions))
      .catch(() => setSubmissions([]));
  }, []);

  if (submissions === null) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader
        title="Student Coursework"
        description="AI-reviewed coursework submissions from your students."
      />
      {submissions.length === 0 ? (
        <EmptyState title="No submissions yet" description="Submissions from your enrolled students appear here." />
      ) : (
        <div className="space-y-3">
          {submissions.map((s) => (
            <Card key={s.id}>
              <CardContent className="p-4">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div>
                    <p className="text-sm font-medium text-text-primary">
                      {s.student.name ?? s.student.email} — {s.title ?? s.type.replaceAll("_", " ").toLowerCase()}
                    </p>
                    <p className="text-xs text-text-muted">{format(new Date(s.submittedAt), "d MMM yyyy")}</p>
                  </div>
                  <div className="flex items-center gap-2">
                    {s.aiFeedback?.overallEstimate && <Badge>{s.aiFeedback.overallEstimate}</Badge>}
                    <a href={s.fileUrl} target="_blank" rel="noreferrer" className="text-sm text-accent hover:underline">
                      View file
                    </a>
                  </div>
                </div>
                {s.aiFeedback?.summary && (
                  <p className="mt-2 rounded-btn bg-surface-alt p-2.5 text-sm text-text-body">{s.aiFeedback.summary}</p>
                )}
              </CardContent>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}
