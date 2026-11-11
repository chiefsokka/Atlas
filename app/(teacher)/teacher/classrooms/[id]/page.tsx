"use client";

import { useCallback, useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { format } from "date-fns";
import { Megaphone } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input, Label, Textarea } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";

interface ClassroomDetail {
  id: string;
  name: string;
  joinCode?: string;
  subject: { name: string; color: string } | null;
  enrollments: { student: { id: string; name: string | null; email: string } }[];
  announcements: { id: string; title: string; body: string; createdAt: string }[];
}

export default function ClassroomOverview() {
  const { id } = useParams<{ id: string }>();
  const [classroom, setClassroom] = useState<ClassroomDetail | null>(null);
  const [title, setTitle] = useState("");
  const [body, setBody] = useState("");
  const [busy, setBusy] = useState(false);

  const load = useCallback(
    () =>
      fetch(`/api/classrooms/${id}`)
        .then((r) => r.json())
        .then((d: { classroom: ClassroomDetail }) => setClassroom(d.classroom)),
    [id]
  );

  useEffect(() => {
    void load().catch(() => {});
  }, [load]);

  const announce = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    await fetch(`/api/classrooms/${id}/announcements`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title, body }),
    });
    setTitle("");
    setBody("");
    await load();
    setBusy(false);
  };

  if (!classroom) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader
        title={classroom.name}
        description={classroom.subject?.name ?? "General"}
        actions={
          classroom.joinCode ? (
            <Badge variant="default" className="px-3 py-1.5 text-sm">
              Join code: <span className="font-mono font-semibold">{classroom.joinCode}</span>
            </Badge>
          ) : undefined
        }
      />

      <div className="grid gap-6 lg:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Megaphone className="h-4 w-4 text-accent" aria-hidden /> New announcement
            </CardTitle>
          </CardHeader>
          <CardContent>
            <form onSubmit={announce} className="space-y-3">
              <div className="space-y-1.5">
                <Label htmlFor="a-title">Title</Label>
                <Input id="a-title" value={title} onChange={(e) => setTitle(e.target.value)} required />
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="a-body">Message</Label>
                <Textarea id="a-body" value={body} onChange={(e) => setBody(e.target.value)} required />
              </div>
              <Button type="submit" loading={busy}>
                Post to class
              </Button>
            </form>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Recent announcements</CardTitle>
          </CardHeader>
          <CardContent>
            {classroom.announcements.length === 0 ? (
              <p className="text-sm text-text-muted">Nothing posted yet.</p>
            ) : (
              <ul className="space-y-3">
                {classroom.announcements.map((a) => (
                  <li key={a.id} className="rounded-card border border-border p-3">
                    <p className="text-sm font-medium text-text-primary">{a.title}</p>
                    <p className="mt-1 text-sm text-text-body">{a.body}</p>
                    <p className="mt-1 text-xs text-text-muted">{format(new Date(a.createdAt), "d MMM, HH:mm")}</p>
                  </li>
                ))}
              </ul>
            )}
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
