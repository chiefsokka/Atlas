"use client";

import { useEffect, useState } from "react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { LoadingSpinner } from "@/components/shared/loading";
import { formatCents } from "@/lib/utils";

interface Analytics {
  totalUsers: number;
  usersByRole: { role: string; _count: number }[];
  newUsers30d: number;
  activeSubscriptions: number;
  mrrCents: number;
  engagement: { type: string; _count: number }[];
  contentCounts: Record<string, number>;
}

const EVENT_LABELS: Record<string, string> = {
  lesson_viewed: "Lessons viewed",
  question_attempted: "Questions attempted",
  mock_completed: "Mock exams completed",
  flashcard_reviewed: "Flashcards reviewed",
  coursework_submitted: "Coursework submitted",
};

export default function AnalyticsAdminPage() {
  const [data, setData] = useState<Analytics | null>(null);

  useEffect(() => {
    fetch("/api/admin/analytics").then((r) => r.json()).then(setData).catch(() => {});
  }, []);

  if (!data) return <LoadingSpinner />;

  const maxEngagement = Math.max(1, ...data.engagement.map((e) => e._count));

  return (
    <div>
      <PageHeader title="Platform Analytics" description="Revenue, growth, engagement, and content usage." />

      <div className="grid gap-4 sm:grid-cols-3">
        <Card>
          <CardContent className="pt-6">
            <p className="text-sm text-text-muted">Estimated MRR</p>
            <p className="font-mono text-3xl font-semibold text-text-primary">{formatCents(data.mrrCents)}</p>
            <p className="mt-1 text-xs text-text-muted">{data.activeSubscriptions} active subscriptions · authoritative figures in Stripe</p>
          </CardContent>
        </Card>
        <Card>
          <CardContent className="pt-6">
            <p className="text-sm text-text-muted">User growth (30d)</p>
            <p className="font-mono text-3xl font-semibold text-text-primary">+{data.newUsers30d}</p>
            <p className="mt-1 text-xs text-text-muted">{data.totalUsers} total users</p>
          </CardContent>
        </Card>
        <Card>
          <CardContent className="pt-6">
            <p className="text-sm text-text-muted">Users by role</p>
            <ul className="mt-2 space-y-1 text-sm">
              {data.usersByRole.map((r) => (
                <li key={r.role} className="flex justify-between">
                  <span className="text-text-body">{r.role}</span>
                  <span className="font-mono text-text-primary">{r._count}</span>
                </li>
              ))}
            </ul>
          </CardContent>
        </Card>
      </div>

      <Card className="mt-6">
        <CardHeader>
          <CardTitle>Engagement — last 30 days</CardTitle>
        </CardHeader>
        <CardContent>
          {data.engagement.length === 0 ? (
            <p className="text-sm text-text-muted">No activity recorded yet.</p>
          ) : (
            <div className="space-y-3">
              {data.engagement.map((e) => (
                <div key={e.type}>
                  <div className="flex justify-between text-sm">
                    <span className="text-text-body">{EVENT_LABELS[e.type] ?? e.type}</span>
                    <span className="font-mono text-text-primary">{e._count}</span>
                  </div>
                  <div className="mt-1 h-2 rounded-full bg-surface-alt">
                    <div
                      className="h-2 rounded-full bg-accent"
                      style={{ width: `${Math.round((e._count / maxEngagement) * 100)}%` }}
                      aria-hidden
                    />
                  </div>
                </div>
              ))}
            </div>
          )}
        </CardContent>
      </Card>

      <Card className="mt-6">
        <CardHeader>
          <CardTitle>Resource usage (content inventory)</CardTitle>
        </CardHeader>
        <CardContent>
          <dl className="grid grid-cols-2 gap-4 sm:grid-cols-5">
            {Object.entries(data.contentCounts).map(([k, v]) => (
              <div key={k}>
                <dt className="text-xs uppercase tracking-wide text-text-muted">{k}</dt>
                <dd className="font-mono text-2xl font-semibold text-text-primary">{v}</dd>
              </div>
            ))}
          </dl>
        </CardContent>
      </Card>
    </div>
  );
}
