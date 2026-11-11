"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useSession } from "next-auth/react";
import { Plus, Users, ClipboardList } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { subjectColor } from "@/lib/subject-color";

interface Classroom {
  id: string;
  name: string;
  joinCode?: string;
  subject: { name: string; color: string } | null;
  _count: { enrollments: number; assignments: number };
}

export default function TeacherDashboard() {
  const { data: session } = useSession();
  const [classrooms, setClassrooms] = useState<Classroom[] | null>(null);

  useEffect(() => {
    fetch("/api/classrooms")
      .then((r) => r.json())
      .then((d: { classrooms: Classroom[] }) => setClassrooms(d.classrooms))
      .catch(() => setClassrooms([]));
  }, []);

  if (classrooms === null) return <LoadingSpinner />;

  const totalStudents = classrooms.reduce((n, c) => n + c._count.enrollments, 0);
  const totalAssignments = classrooms.reduce((n, c) => n + c._count.assignments, 0);

  return (
    <div>
      <PageHeader mascot="wave"
        title={`Welcome, ${session?.user?.name?.split(" ")[0] ?? "Teacher"}`}
        description="Your classes at a glance."
        actions={
          <Button asChild>
            <Link href="/teacher/classrooms?new=1">
              <Plus className="h-4 w-4" aria-hidden /> New classroom
            </Link>
          </Button>
        }
      />

      <div className="mb-8 grid gap-4 sm:grid-cols-3">
        {[
          { label: "Classrooms", value: classrooms.length, icon: Users },
          { label: "Students", value: totalStudents, icon: Users },
          { label: "Assignments", value: totalAssignments, icon: ClipboardList },
        ].map((s) => (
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

      {classrooms.length === 0 ? (
        <EmptyState
          title="No classrooms yet"
          description="Create your first classroom, then share its join code with students."
          action={
            <Button asChild>
              <Link href="/teacher/classrooms?new=1">Create classroom</Link>
            </Button>
          }
        />
      ) : (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {classrooms.map((c) => (
            <Link key={c.id} href={`/teacher/classrooms/${c.id}`}>
              <Card className="h-full transition-colors hover:border-accent/50">
                <CardContent className="p-5">
                  <div className="clip-tab h-2 w-12" style={{ backgroundColor: subjectColor(c.subject?.color) }} aria-hidden />
                  <h3 className="mt-3 font-semibold text-text-primary">{c.name}</h3>
                  <p className="mt-1 text-sm text-text-muted">{c.subject?.name ?? "General"}</p>
                  <p className="mt-2 text-xs text-text-muted">
                    {c._count.enrollments} students · {c._count.assignments} assignments
                  </p>
                </CardContent>
              </Card>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
