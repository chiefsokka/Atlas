"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Users } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { subjectColor } from "@/lib/subject-color";

interface Classroom {
  id: string;
  name: string;
  subject: { name: string; color: string } | null;
  teacher: { name: string | null } | null;
  _count: { enrollments: number };
}

export default function StudentClassroomsPage() {
  const [classrooms, setClassrooms] = useState<Classroom[] | null>(null);
  const [code, setCode] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const load = () =>
    fetch("/api/classrooms")
      .then((r) => r.json())
      .then((d: { classrooms: Classroom[] }) => setClassrooms(d.classrooms))
      .catch(() => setClassrooms([]));

  useEffect(() => {
    void load();
  }, []);

  const join = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    const res = await fetch("/api/classrooms/join", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ code }),
    });
    if (!res.ok) {
      const body = (await res.json().catch(() => ({}))) as { error?: string };
      setError(body.error ?? "Could not join.");
    } else {
      setCode("");
      await load();
    }
    setBusy(false);
  };

  if (classrooms === null) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader mascot="idle"
        title="Classrooms"
        description="Classes you've joined, with homework and announcements."
        actions={
          <form onSubmit={join} className="flex gap-2">
            <Input
              value={code}
              onChange={(e) => setCode(e.target.value.toUpperCase())}
              placeholder="Join code"
              className="w-36 font-mono"
              aria-label="Classroom join code"
            />
            <Button type="submit" loading={busy} disabled={code.length < 4}>
              Join
            </Button>
          </form>
        }
      />
      {error && <p className="mb-4 text-sm text-error">{error}</p>}

      {classrooms.length === 0 ? (
        <EmptyState
          icon={Users}
          title="No classrooms yet"
          description="Enter the join code from your teacher to connect to a class."
        />
      ) : (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {classrooms.map((c) => (
            <Link key={c.id} href={`/student/classroom/${c.id}`}>
              <Card className="h-full transition-colors hover:border-accent/50">
                <CardContent className="p-5">
                  <div
                    className="h-1.5 w-10 rounded-full"
                    style={{ backgroundColor: subjectColor(c.subject?.color) }}
                    aria-hidden
                  />
                  <h3 className="mt-3 font-semibold text-text-primary">{c.name}</h3>
                  <p className="mt-1 text-sm text-text-muted">
                    {c.subject?.name ?? "General"} · {c.teacher?.name ?? "Teacher"}
                  </p>
                  <p className="mt-2 text-xs text-text-muted">{c._count.enrollments} students</p>
                </CardContent>
              </Card>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
