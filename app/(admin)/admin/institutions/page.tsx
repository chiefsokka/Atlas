"use client";

import { useEffect, useState } from "react";
import { format } from "date-fns";
import { PageHeader } from "@/components/shared/page-header";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";

interface Institution {
  id: string;
  name: string;
  joinCode: string;
  seats: number;
  createdAt: string;
  plan: { name: string } | null;
  _count: { users: number; classrooms: number };
}

export default function InstitutionsAdminPage() {
  const [institutions, setInstitutions] = useState<Institution[] | null>(null);

  useEffect(() => {
    fetch("/api/admin/institutions")
      .then((r) => r.json())
      .then((d: { institutions: Institution[] }) => setInstitutions(d.institutions))
      .catch(() => setInstitutions([]));
  }, []);

  if (institutions === null) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader title="Institutions" description="Schools and organisations with institutional accounts." />
      {institutions.length === 0 ? (
        <EmptyState title="No institutions yet" description="Institutions appear here when admins sign up." />
      ) : (
        <div className="overflow-x-auto rounded-card border border-border bg-surface">
          <table className="w-full text-sm">
            <thead className="bg-surface-alt text-left text-xs uppercase tracking-wide text-text-muted">
              <tr>
                <th className="px-4 py-3">Institution</th>
                <th className="px-4 py-3">Join code</th>
                <th className="px-4 py-3">Plan</th>
                <th className="px-4 py-3">Users / Seats</th>
                <th className="px-4 py-3">Classrooms</th>
                <th className="px-4 py-3">Created</th>
              </tr>
            </thead>
            <tbody>
              {institutions.map((i) => (
                <tr key={i.id} className="border-t border-border">
                  <td className="px-4 py-3 font-medium text-text-primary">{i.name}</td>
                  <td className="px-4 py-3 font-mono text-xs text-text-body">{i.joinCode}</td>
                  <td className="px-4 py-3">
                    <Badge variant={i.plan ? "default" : "muted"}>{i.plan?.name ?? "No plan"}</Badge>
                  </td>
                  <td className="px-4 py-3 font-mono text-text-body">
                    {i._count.users}/{i.seats}
                  </td>
                  <td className="px-4 py-3 font-mono text-text-body">{i._count.classrooms}</td>
                  <td className="px-4 py-3 text-text-muted">{format(new Date(i.createdAt), "d MMM yyyy")}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
