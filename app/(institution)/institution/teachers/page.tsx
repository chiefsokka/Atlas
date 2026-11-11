"use client";

import { format } from "date-fns";
import { PageHeader } from "@/components/shared/page-header";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { useInstitution } from "@/components/institution/use-institution";

export default function InstitutionTeachersPage() {
  const { data, error } = useInstitution();
  if (error) return <EmptyState title="Couldn't load" description={error} />;
  if (!data) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader
        title="Teachers"
        description={`Invite teachers with the join code: ${data.institution?.joinCode ?? "—"} (they enter it at signup).`}
      />
      {data.teachers.length === 0 ? (
        <EmptyState title="No teachers yet" description="Share your institution join code with teaching staff." />
      ) : (
        <div className="overflow-hidden rounded-card border border-border bg-surface">
          <table className="w-full text-sm">
            <thead className="bg-surface-alt text-left text-xs uppercase tracking-wide text-text-muted">
              <tr>
                <th className="px-4 py-3">Teacher</th>
                <th className="px-4 py-3">Classrooms</th>
                <th className="px-4 py-3">Joined</th>
              </tr>
            </thead>
            <tbody>
              {data.teachers.map((t) => (
                <tr key={t.id} className="border-t border-border">
                  <td className="px-4 py-3">
                    <p className="font-medium text-text-primary">{t.name ?? "—"}</p>
                    <p className="text-xs text-text-muted">{t.email}</p>
                  </td>
                  <td className="px-4 py-3">
                    <Badge variant="muted">{t._count.teacherClassrooms}</Badge>
                  </td>
                  <td className="px-4 py-3 text-text-muted">{format(new Date(t.createdAt), "d MMM yyyy")}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
