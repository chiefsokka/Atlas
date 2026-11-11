"use client";

import { GraduationCap, Users, School, Armchair } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { useInstitution } from "@/components/institution/use-institution";

export default function InstitutionDashboard() {
  const { data, error } = useInstitution();
  if (error) return <EmptyState title="Couldn't load institution" description={error} />;
  if (!data) return <LoadingSpinner />;

  const stats = [
    { label: "Teachers", value: data.teachers.length, icon: GraduationCap },
    { label: "Students", value: data.students.length, icon: Users },
    { label: "Active classrooms", value: data.classrooms.length, icon: School },
    { label: "Seats used", value: `${data.seatsUsed}/${data.institution?.seats ?? "—"}`, icon: Armchair },
  ];

  return (
    <div>
      <PageHeader mascot="wave"
        title={data.institution?.name ?? "Institution"}
        description="Institution-wide overview."
        actions={
          data.institution ? (
            <Badge variant="default" className="px-3 py-1.5 text-sm">
              Teacher join code: <span className="font-mono font-semibold">{data.institution.joinCode}</span>
            </Badge>
          ) : undefined
        }
      />

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {stats.map((s) => (
          <Card key={s.label}>
            <CardContent className="flex items-center gap-4 pt-6">
              <div className="flex h-10 w-10 items-center justify-center rounded-btn bg-accent-light">
                <s.icon className="h-5 w-5 text-accent" aria-hidden />
              </div>
              <div>
                <p className="font-mono text-2xl font-semibold text-text-primary">{s.value}</p>
                <p className="text-sm text-text-muted">{s.label}</p>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>

      <h2 className="mb-3 mt-10 text-lg font-semibold text-text-primary">Recent mock exam results</h2>
      {data.recentMocks.length === 0 ? (
        <p className="text-sm text-text-muted">No results yet — they sync automatically from the eAssessment simulator.</p>
      ) : (
        <div className="space-y-2">
          {data.recentMocks.slice(0, 8).map((m) => (
            <div key={m.id} className="flex items-center justify-between rounded-card border border-border bg-surface p-3.5 text-sm">
              <span className="font-medium text-text-primary">
                {m.student.name ?? "Student"} <span className="font-normal text-text-muted">· {m.subject?.name ?? "—"}</span>
              </span>
              <span className="font-mono text-text-primary">
                {m.score ?? "—"}/{m.maxScore ?? "—"}
              </span>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
