"use client";

import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent } from "@/components/ui/card";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { useInstitution } from "@/components/institution/use-institution";
import { subjectColor } from "@/lib/subject-color";

export default function InstitutionClassroomsPage() {
  const { data, error } = useInstitution();
  if (error) return <EmptyState title="Couldn't load" description={error} />;
  if (!data) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader title="Classrooms" description="All active classrooms across your institution." />
      {data.classrooms.length === 0 ? (
        <EmptyState title="No classrooms yet" description="Teachers create classrooms from their portal." />
      ) : (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {data.classrooms.map((c) => (
            <Card key={c.id}>
              <CardContent className="p-5">
                <div className="clip-tab h-2 w-12" style={{ backgroundColor: subjectColor(c.subject?.color) }} aria-hidden />
                <h3 className="mt-3 font-semibold text-text-primary">{c.name}</h3>
                <p className="mt-1 text-sm text-text-muted">
                  {c.subject?.name ?? "General"} · {c.teacher.name ?? "Teacher"}
                </p>
                <p className="mt-2 text-xs text-text-muted">
                  {c._count.enrollments} students · {c._count.assignments} assignments
                </p>
              </CardContent>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}
