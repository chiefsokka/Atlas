"use client";

import { format } from "date-fns";
import { PageHeader } from "@/components/shared/page-header";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { useInstitution } from "@/components/institution/use-institution";

export default function InstitutionStudentsPage() {
  const { data, error } = useInstitution();
  if (error) return <EmptyState title="Couldn't load" description={error} />;
  if (!data) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader title="Students" description={`${data.students.length} enrolled · ${data.institution?.seats ?? "—"} seats licensed.`} />
      {data.students.length === 0 ? (
        <EmptyState title="No students yet" description="Students join via classroom join codes from their teachers." />
      ) : (
        <div className="overflow-hidden rounded-card border border-border bg-surface">
          <table className="w-full text-sm">
            <thead className="bg-surface-alt text-left text-xs uppercase tracking-wide text-text-muted">
              <tr>
                <th className="px-4 py-3">Student</th>
                <th className="px-4 py-3">Subscription</th>
                <th className="px-4 py-3">Joined</th>
              </tr>
            </thead>
            <tbody>
              {data.students.map((s) => (
                <tr key={s.id} className="border-t border-border">
                  <td className="px-4 py-3">
                    <p className="font-medium text-text-primary">{s.name ?? "—"}</p>
                    <p className="text-xs text-text-muted">{s.email}</p>
                  </td>
                  <td className="px-4 py-3">
                    <Badge variant={s.subscriptionStatus === "ACTIVE" ? "success" : s.subscriptionStatus === "TRIALING" ? "warning" : "muted"}>
                      {s.subscriptionStatus}
                    </Badge>
                  </td>
                  <td className="px-4 py-3 text-text-muted">{format(new Date(s.createdAt), "d MMM yyyy")}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
