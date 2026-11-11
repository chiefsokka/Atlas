"use client";

import { Suspense, useEffect, useState } from "react";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Plus } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input, Label, Select } from "@/components/ui/input";
import { Dialog, DialogContent, DialogTitle } from "@/components/ui/dialog";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { Badge } from "@/components/ui/badge";
import { subjectColor } from "@/lib/subject-color";
import { MYP_GROUPS } from "@/lib/myp-subjects";

interface Subject { id: string; name: string; group: string }
interface Classroom {
  id: string;
  name: string;
  joinCode?: string;
  yearGroup: number | null;
  subject: { name: string; color: string } | null;
  _count: { enrollments: number; assignments: number };
}

function ClassroomsInner() {
  const params = useSearchParams();
  const [classrooms, setClassrooms] = useState<Classroom[] | null>(null);
  const [subjects, setSubjects] = useState<Subject[]>([]);
  const [open, setOpen] = useState(params.get("new") === "1");
  const [name, setName] = useState("");
  const [subjectId, setSubjectId] = useState("");
  const [yearGroup, setYearGroup] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const load = () =>
    fetch("/api/classrooms")
      .then((r) => r.json())
      .then((d: { classrooms: Classroom[] }) => setClassrooms(d.classrooms ?? []))
      .catch(() => setClassrooms([]));

  useEffect(() => {
    void load();
    fetch("/api/subjects").then((r) => r.json()).then((d: { subjects: Subject[] }) => setSubjects(d.subjects ?? [])).catch(() => {});
  }, []);

  const create = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    const res = await fetch("/api/classrooms", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name,
        subjectId: subjectId || undefined,
        yearGroup: yearGroup ? Number(yearGroup) : undefined,
      }),
    });
    if (!res.ok) {
      const body = (await res.json().catch(() => ({}))) as { error?: string };
      setError(body.error ?? "Could not create classroom.");
    } else {
      setOpen(false);
      setName("");
      await load();
    }
    setBusy(false);
  };

  if (classrooms === null) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader mascot="idle"
        title="Classrooms"
        description="Create classes, invite students with join codes, manage everything."
        actions={
          <Button onClick={() => setOpen(true)}>
            <Plus className="h-4 w-4" aria-hidden /> New classroom
          </Button>
        }
      />

      {classrooms.length === 0 ? (
        <EmptyState title="No classrooms yet" description="Create one to get started." />
      ) : (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {classrooms.map((c) => (
            <Card key={c.id}>
              <CardContent className="p-5">
                <div className="clip-tab h-2 w-12" style={{ backgroundColor: subjectColor(c.subject?.color) }} aria-hidden />
                <div className="mt-3 flex items-start justify-between gap-2">
                  <div>
                    <h3 className="font-semibold text-text-primary">{c.name}</h3>
                    <p className="text-sm text-text-muted">
                      {c.subject?.name ?? "General"}
                      {c.yearGroup ? ` · MYP ${c.yearGroup}` : ""}
                    </p>
                  </div>
                  {c.joinCode && (
                    <Badge variant="muted">
                      <span className="font-mono">{c.joinCode}</span>
                    </Badge>
                  )}
                </div>
                <p className="mt-2 text-xs text-text-muted">
                  {c._count.enrollments} students · {c._count.assignments} assignments
                </p>
                <Button variant="outline" size="sm" className="mt-4 w-full" asChild>
                  <Link href={`/teacher/classrooms/${c.id}`}>Open</Link>
                </Button>
              </CardContent>
            </Card>
          ))}
        </div>
      )}

      <Dialog open={open} onOpenChange={setOpen}>
        <DialogContent>
          <DialogTitle>New classroom</DialogTitle>
          <form onSubmit={create} className="mt-4 space-y-4">
            <div className="space-y-1.5">
              <Label htmlFor="c-name">Class name</Label>
              <Input id="c-name" value={name} onChange={(e) => setName(e.target.value)} required minLength={2} placeholder="e.g. MYP4 Sciences — Block B" />
            </div>
            <div className="space-y-1.5">
              <Label htmlFor="c-subject">Subject</Label>
              <Select id="c-subject" value={subjectId} onChange={(e) => setSubjectId(e.target.value)}>
                <option value="">No subject</option>
                {MYP_GROUPS.map((g) => {
                  const list = subjects.filter((s) => s.group === g.key);
                  return list.length ? (
                    <optgroup key={g.key} label={g.name}>
                      {list.map((s) => (
                        <option key={s.id} value={s.id}>{s.name}</option>
                      ))}
                    </optgroup>
                  ) : null;
                })}
              </Select>
            </div>
            <div className="space-y-1.5">
              <Label htmlFor="c-year">MYP year group</Label>
              <Select id="c-year" value={yearGroup} onChange={(e) => setYearGroup(e.target.value)}>
                <option value="">—</option>
                {[1, 2, 3, 4, 5].map((y) => (
                  <option key={y} value={y}>MYP {y}</option>
                ))}
              </Select>
            </div>
            {error && <p className="text-sm text-error">{error}</p>}
            <Button type="submit" loading={busy} className="w-full">
              Create
            </Button>
          </form>
        </DialogContent>
      </Dialog>
    </div>
  );
}

export default function TeacherClassroomsPage() {
  return (
    <Suspense>
      <ClassroomsInner />
    </Suspense>
  );
}
