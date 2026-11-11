"use client";

import { useCallback, useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { format } from "date-fns";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Textarea, Input, Label } from "@/components/ui/input";
import { Dialog, DialogContent, DialogTitle } from "@/components/ui/dialog";
import { LoadingSpinner } from "@/components/shared/loading";

interface Assignment {
  id: string;
  title: string;
  type: string;
  instructions: string | null;
  dueDate: string | null;
  points: number | null;
  submissions: { id: string; grade: number | null; feedback: string | null; submittedAt: string }[];
}
interface ClassroomDetail {
  id: string;
  name: string;
  subject: { name: string; color: string } | null;
  teacher: { name: string | null };
  announcements: { id: string; title: string; body: string; createdAt: string; author: { name: string | null } }[];
  scheduleSlots: { id: string; dayOfWeek: number; startTime: string; endTime: string; label: string | null }[];
}

const DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];

export default function StudentClassroomDetail() {
  const { classroomId } = useParams<{ classroomId: string }>();
  const [classroom, setClassroom] = useState<ClassroomDetail | null>(null);
  const [assignments, setAssignments] = useState<Assignment[]>([]);
  const [submitting, setSubmitting] = useState<Assignment | null>(null);
  const [text, setText] = useState("");
  const [file, setFile] = useState<File | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    const [c, a] = await Promise.all([
      fetch(`/api/classrooms/${classroomId}`).then((r) => r.json()),
      fetch(`/api/classrooms/${classroomId}/assignments`).then((r) => r.json()),
    ]);
    setClassroom(c.classroom);
    setAssignments(a.assignments ?? []);
  }, [classroomId]);

  useEffect(() => {
    void load().catch(() => {});
  }, [load]);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!submitting) return;
    setBusy(true);
    setError(null);
    const form = new FormData();
    form.set("assignmentId", submitting.id);
    if (text) form.set("textAnswer", text);
    if (file) form.set("file", file);
    const res = await fetch(`/api/classrooms/${classroomId}/submissions`, { method: "POST", body: form });
    if (!res.ok) {
      const body = (await res.json().catch(() => ({}))) as { error?: string };
      setError(body.error ?? "Submission failed.");
    } else {
      setSubmitting(null);
      setText("");
      setFile(null);
      await load();
    }
    setBusy(false);
  };

  if (!classroom) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader
        title={classroom.name}
        description={`${classroom.subject?.name ?? "General"} · ${classroom.teacher.name ?? "Teacher"}`}
      />

      <div className="grid gap-6 lg:grid-cols-3">
        <div className="space-y-6 lg:col-span-2">
          <Card>
            <CardHeader>
              <CardTitle>Homework & assignments</CardTitle>
            </CardHeader>
            <CardContent>
              {assignments.length === 0 ? (
                <p className="text-sm text-text-muted">Nothing assigned yet.</p>
              ) : (
                <ul className="space-y-3">
                  {assignments.map((a) => {
                    const sub = a.submissions[0];
                    return (
                      <li key={a.id} className="rounded-card border border-border p-4">
                        <div className="flex flex-wrap items-center justify-between gap-2">
                          <div>
                            <p className="text-sm font-medium text-text-primary">{a.title}</p>
                            <p className="text-xs text-text-muted">
                              {a.type.toLowerCase()}
                              {a.dueDate ? ` · due ${format(new Date(a.dueDate), "EEE d MMM, HH:mm")}` : ""}
                              {a.points ? ` · ${a.points} pts` : ""}
                            </p>
                          </div>
                          {sub ? (
                            <Badge variant={sub.grade != null ? "success" : "default"}>
                              {sub.grade != null ? `Graded: ${sub.grade}${a.points ? `/${a.points}` : ""}` : "Submitted"}
                            </Badge>
                          ) : (
                            <Button size="sm" onClick={() => setSubmitting(a)}>
                              Submit work
                            </Button>
                          )}
                        </div>
                        {a.instructions && <p className="mt-2 text-sm text-text-body">{a.instructions}</p>}
                        {sub?.feedback && (
                          <p className="mt-2 rounded-btn bg-surface-alt p-2.5 text-sm text-text-body">
                            <span className="font-medium">Teacher feedback:</span> {sub.feedback}
                          </p>
                        )}
                      </li>
                    );
                  })}
                </ul>
              )}
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>Announcements</CardTitle>
            </CardHeader>
            <CardContent>
              {classroom.announcements.length === 0 ? (
                <p className="text-sm text-text-muted">No announcements yet.</p>
              ) : (
                <ul className="space-y-3">
                  {classroom.announcements.map((an) => (
                    <li key={an.id} className="rounded-card border border-border p-4">
                      <p className="text-sm font-medium text-text-primary">{an.title}</p>
                      <p className="mt-1 text-sm text-text-body">{an.body}</p>
                      <p className="mt-2 text-xs text-text-muted">
                        {an.author.name} · {format(new Date(an.createdAt), "d MMM, HH:mm")}
                      </p>
                    </li>
                  ))}
                </ul>
              )}
            </CardContent>
          </Card>
        </div>

        <Card className="h-fit">
          <CardHeader>
            <CardTitle>Weekly schedule</CardTitle>
          </CardHeader>
          <CardContent>
            {classroom.scheduleSlots.length === 0 ? (
              <p className="text-sm text-text-muted">No schedule published.</p>
            ) : (
              <ul className="space-y-2">
                {[...classroom.scheduleSlots]
                  .sort((a, b) => a.dayOfWeek - b.dayOfWeek || a.startTime.localeCompare(b.startTime))
                  .map((s) => (
                    <li key={s.id} className="flex items-center justify-between rounded-btn bg-surface-alt p-2.5 text-sm">
                      <span className="font-medium text-text-primary">{DAYS[s.dayOfWeek]}</span>
                      <span className="font-mono text-xs text-text-body">
                        {s.startTime}–{s.endTime}
                      </span>
                    </li>
                  ))}
              </ul>
            )}
          </CardContent>
        </Card>
      </div>

      <Dialog open={!!submitting} onOpenChange={(o) => !o && setSubmitting(null)}>
        <DialogContent>
          <DialogTitle>Submit — {submitting?.title}</DialogTitle>
          <form onSubmit={submit} className="mt-4 space-y-4">
            <div className="space-y-1.5">
              <Label htmlFor="sub-text">Answer (text)</Label>
              <Textarea id="sub-text" value={text} onChange={(e) => setText(e.target.value)} />
            </div>
            <div className="space-y-1.5">
              <Label htmlFor="sub-file">Or attach a file</Label>
              <Input id="sub-file" type="file" onChange={(e) => setFile(e.target.files?.[0] ?? null)} />
            </div>
            {error && <p className="text-sm text-error">{error}</p>}
            <Button type="submit" loading={busy} className="w-full">
              Submit
            </Button>
          </form>
        </DialogContent>
      </Dialog>
    </div>
  );
}
