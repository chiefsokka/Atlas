"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Users, CreditCard, Building2, MessageCircleQuestion, TrendingUp, FolderKanban } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent } from "@/components/ui/card";
import { LoadingSpinner } from "@/components/shared/loading";
import { formatCents } from "@/lib/utils";

interface Analytics {
  totalUsers: number;
  newUsers30d: number;
  activeSubscriptions: number;
  payingStudents?: number;
  byTier?: { PLUS: number; PRO: number };
  mrrCents: number;
  totalInstitutions: number;
  totalClassrooms: number;
  pendingConsultancy: number;
  contentCounts: { lessons: number; questions: number; pastPapers: number; decks: number; books: number };
}

export default function AdminDashboard() {
  const [data, setData] = useState<Analytics | null>(null);

  useEffect(() => {
    fetch("/api/admin/analytics").then((r) => r.json()).then(setData).catch(() => {});
  }, []);

  if (!data) return <LoadingSpinner />;

  const stats = [
    { label: "Total users", value: data.totalUsers, sub: `+${data.newUsers30d} in 30 days`, icon: Users, href: "/admin/users" },
    { label: "Active subscriptions", value: data.activeSubscriptions ?? 0, sub: `${data.payingStudents ?? 0} paying · Plus ${data.byTier?.PLUS ?? 0} · Pro ${data.byTier?.PRO ?? 0} · MRR ≈ ${formatCents(data.mrrCents)}`, icon: CreditCard, href: "/admin/subscriptions" },
    { label: "Institutions", value: data.totalInstitutions, sub: `${data.totalClassrooms} active classrooms`, icon: Building2, href: "/admin/institutions" },
    { label: "Pending consultancy", value: data.pendingConsultancy, sub: "awaiting response", icon: MessageCircleQuestion, href: "/admin/consultancy" },
  ];

  const content = data.contentCounts;
  const totalContent = content.lessons + content.questions + content.pastPapers + content.decks + content.books;

  return (
    <div>
      <PageHeader mascot="read" title="Admin Dashboard" description="Platform health at a glance." />

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {stats.map((s) => (
          <Link key={s.label} href={s.href}>
            <Card className="h-full transition-colors hover:border-accent/50">
              <CardContent className="pt-6">
                <div className="flex items-center justify-between">
                  <s.icon className="h-5 w-5 text-accent" aria-hidden />
                  <TrendingUp className="h-4 w-4 text-text-muted" aria-hidden />
                </div>
                <p className="mt-3 font-mono text-3xl font-semibold text-text-primary">{s.value}</p>
                <p className="text-sm text-text-muted">{s.label}</p>
                <p className="mt-1 text-xs text-text-muted">{s.sub}</p>
              </CardContent>
            </Card>
          </Link>
        ))}
      </div>

      <h2 className="mb-3 mt-10 text-lg font-semibold text-text-primary">Content inventory</h2>
      <Card>
        <CardContent className="pt-6">
          {totalContent === 0 ? (
            <div className="flex flex-col items-start gap-3">
              <p className="text-sm text-text-muted">
                The platform has no academic content yet — by design. Upload subjects, units,
                questions, papers, lessons, flashcards, and books from the content hub.
              </p>
              <Link href="/admin/content" className="inline-flex items-center gap-2 text-sm font-medium text-accent hover:underline">
                <FolderKanban className="h-4 w-4" aria-hidden /> Open content hub
              </Link>
            </div>
          ) : (
            <dl className="grid grid-cols-2 gap-4 sm:grid-cols-5">
              {Object.entries(content).map(([k, v]) => (
                <div key={k}>
                  <dt className="text-xs uppercase tracking-wide text-text-muted">{k}</dt>
                  <dd className="font-mono text-2xl font-semibold text-text-primary">{v}</dd>
                </div>
              ))}
            </dl>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
