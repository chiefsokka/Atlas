"use client";

import { useCallback, useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { format } from "date-fns";
import { Plus } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input, Label, Select, Textarea } from "@/components/ui/input";
import { Dialog, DialogContent, DialogTitle } from "@/components/ui/dialog";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";

interface Assignment {
  id: string;
  title: string;
  type: string;
  instructions: string | null;
  dueDate: string | null;
  points: number | null;
  submissions: { id: string; grade: number | null; student?: { name: string | null } }[];
}

const TYPES = ["HOMEWORK", "CLASSWORK", "TEST", "VIDEO", "RESOURCE"];

export default function AssignmentsPage() {
  const { id } = useParams<{ id: string }>();
  const [assignments, setAssignments] = useState<Assignment[] | null>(null);
  const [open, setOpen] = useState(false);
  const [form, setForm] = useState({ title: "", type: "HOMEWORK", instructions: "", dueDate: "", points: "" });
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(
    () =>
      fetch(`/api/classrooms/${id}/assignments`)
        .then((r) => r.json())
        .then((d: { assignments: Assignment[] }) => setAssignments(d.assignments))
        .catch(() => setAssignments([])),
    [id]
  );

  useEffect(() => {
    void load();
  }, [load]);

  const create = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    const res = await fetch(`/api/classrooms/${id}/assignments`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        title: form.title,
        type: form.type,
        instructions: form.instructions || undefined,
        dueDate: form.dueDate ? new Date(form.dueDate).toISOString() : undefined,
        points: form.points ? Number(form.points) : undefined,
      }),
    });
    if (!res.ok) {
      const body = (await res.json().catch(() => ({}))) as { error?: string };
      setError(body.error ?? "Could not create assignment.");
    } else {
      setOpen(false);
      setForm({ title: "", type: "HOMEWORK", instructions: "", dueDate: "", points: "" });
      await load();
    }
    setBusy(false);
  };

  if (assignments === null) return <LoadingSpinner />;

  return (
    <div>
      <div className="mb-4 flex justify-end">
        <Button onClick={() => setOpen(true)}>
          <Plus className="h-4 w-4" aria-hidden /> New assignment
        </Button>
      </div>

      {assignments.length === 0 ? (
        <EmptyState title="No assignments yet" description="Create homework, classwork, tests, or assign platform resources." />
      ) : (
        <div className="space-y-3">
          {assignments.map((a) => (
            <Card key={a.id}>
              <CardContent className="flex flex-wrap items-center justify-between gap-3 p-4">
                <div>
                  <div className="flex items-center gap-2">
                    <p className="text-sm font-medium text-text-primary">{a.title}</p>
                    <Badge variant="muted">{a.type.toLowerCase()}</Badge>
                  </div>
                  <p className="mt-1 text-xs text-text-muted">
                    {a.dueDate ? `Due ${format(new Date(a.dueDate), "EEE d MMM, HH:mm")}` : "No deadline"}
                    {a.points ? ` · ${a.points} pts` : ""}
                  </p>
                </div>
                <Badge variant={a.submissions.length ? "success" : "warning"}>
                  {a.submissions.length} submission{a.submissions.length === 1 ? "" : "s"}
                </Badge>
              </CardContent>
            </Card>
          ))}
        </div>
      )}

      <Dialog open={open} onOpenChange={setOpen}>
        <DialogContent>
          <DialogTitle>New assignment</DialogTitle>
          <form onSubmit={create} className="mt-4 space-y-4">
            <div className="space-y-1.5">
              <Label htmlFor="as-title">Title</Label>
              <Input id="as-title" value={form.title} onChange={(e) => setForm({ ...form, title: e.target.value })} required />
            </div>
            <div className="grid grid-cols-2 gap-3">
              <div className="space-y-1.5">
                <Label htmlFor="as-type">Type</Label>
                <Select id="as-type" value={form.type} onChange={(e) => setForm({ ...form, type: e.target.value })}>
                  {TYPES.map((t) => (
                    <option key={t} value={t}>{t.toLowerCase()}</option>
                  ))}
                </Select>
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="as-points">Points</Label>
                <Input id="as-points" type="number" min={0} value={form.points} onChange={(e) => setForm({ ...form, points: e.target.value })} />
              </div>
            </div>
            <div className="space-y-1.5">
              <Label htmlFor="as-due">Due date</Label>
              <Input id="as-due" type="datetime-local" value={form.dueDate} onChange={(e) => setForm({ ...form, dueDate: e.target.value })} />
            </div>
            <div className="space-y-1.5">
              <Label htmlFor="as-inst">Instructions</Label>
              <Textarea id="as-inst" value={form.instructions} onChange={(e) => setForm({ ...form, instructions: e.target.value })} />
            </div>
            {error && <p className="text-sm text-error">{error}</p>}
            <Button type="submit" loading={busy} className="w-full">
              Assign to class
            </Button>
          </form>
        </DialogContent>
      </Dialog>
    </div>
  );
}
