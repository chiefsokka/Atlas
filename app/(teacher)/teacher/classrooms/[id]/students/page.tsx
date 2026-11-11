"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { initials } from "@/lib/utils";

interface Enrollment {
  student: { id: string; name: string | null; email: string };
  joinedAt?: string;
}

export default function StudentsPage() {
  const { id } = useParams<{ id: string }>();
  const [enrollments, setEnrollments] = useState<Enrollment[] | null>(null);

  useEffect(() => {
    fetch(`/api/classrooms/${id}`)
      .then((r) => r.json())
      .then((d: { classroom: { enrollments: Enrollment[] } }) => setEnrollments(d.classroom.enrollments))
      .catch(() => setEnrollments([]));
  }, [id]);

  if (enrollments === null) return <LoadingSpinner />;

  return enrollments.length === 0 ? (
    <EmptyState title="No students enrolled" description="Share the class join code (shown on the Overview tab)." />
  ) : (
    <div className="overflow-hidden rounded-card border border-border bg-surface">
      <table className="w-full text-sm">
        <thead className="bg-surface-alt text-left text-xs uppercase tracking-wide text-text-muted">
          <tr>
            <th className="px-4 py-3">Student</th>
            <th className="px-4 py-3">Email</th>
          </tr>
        </thead>
        <tbody>
          {enrollments.map((e) => (
            <tr key={e.student.id} className="border-t border-border">
              <td className="flex items-center gap-3 px-4 py-3">
                <span className="flex h-8 w-8 items-center justify-center rounded-full bg-surface-alt text-xs font-semibold text-text-primary">
                  {initials(e.student.name)}
                </span>
                <span className="font-medium text-text-primary">{e.student.name ?? "Unnamed"}</span>
              </td>
              <td className="px-4 py-3 text-text-muted">{e.student.email}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
