"use client";

import { useEffect, useState } from "react";
import { format } from "date-fns";
import { PageHeader } from "@/components/shared/page-header";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";

interface Result {
  id: string;
  score: number | null;
  maxScore: number | null;
  completedAt: string | null;
  student: { name: string | null };
  subject: { name: string; color: string } | null;
}

export default function MockResultsPage() {
  const [results, setResults] = useState<Result[] | null>(null);

  useEffect(() => {
    fetch("/api/teacher/mock-results")
      .then((r) => r.json())
      .then((d: { results: Result[] }) => setResults(d.results))
      .catch(() => setResults([]));
  }, []);

  if (results === null) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader
        title="Mock Exam Results"
        description="Auto-synced from the eAssessment simulator as your students complete exams."
      />
      {results.length === 0 ? (
        <EmptyState
          title="No results yet"
          description="When students complete mock exams in the connected simulator, their scores appear here automatically."
        />
      ) : (
        <div className="overflow-hidden rounded-card border border-border bg-surface">
          <table className="w-full text-sm">
            <thead className="bg-surface-alt text-left text-xs uppercase tracking-wide text-text-muted">
              <tr>
                <th className="px-4 py-3">Student</th>
                <th className="px-4 py-3">Subject</th>
                <th className="px-4 py-3">Score</th>
                <th className="px-4 py-3">Completed</th>
              </tr>
            </thead>
            <tbody>
              {results.map((r) => {
                const pct = r.score != null && r.maxScore ? Math.round((r.score / r.maxScore) * 100) : null;
                return (
                  <tr key={r.id} className="border-t border-border">
                    <td className="px-4 py-3 font-medium text-text-primary">{r.student.name ?? "Student"}</td>
                    <td className="px-4 py-3 text-text-body">{r.subject?.name ?? "—"}</td>
                    <td className="px-4 py-3 font-mono text-text-primary">
                      {r.score ?? "—"}/{r.maxScore ?? "—"}
                      {pct != null && <span className="ml-2 text-xs text-text-muted">({pct}%)</span>}
                    </td>
                    <td className="px-4 py-3 text-text-muted">
                      {r.completedAt ? format(new Date(r.completedAt), "d MMM yyyy, HH:mm") : "—"}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
