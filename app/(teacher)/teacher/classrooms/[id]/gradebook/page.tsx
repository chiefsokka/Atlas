"use client";

import { useCallback, useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { format } from "date-fns";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input, Label, Textarea } from "@/components/ui/input";
import { Dialog, DialogContent, DialogTitle } from "@/components/ui/dialog";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";

interface Submission {
  id: string;
  submittedAt: string;
  grade: number | null;
  feedback: string | null;
  fileUrl: string | null;
  textAnswer: string | null;
  student: { id: string; name: string | null };
  assignment: { id: string; title: string; points: number | null };
}

export default function GradebookPage() {
  const { id } = useParams<{ id: string }>();
  const [submissions, setSubmissions] = useState<Submission[] | null>(null);
  const [grading, setGrading] = useState<Submission | null>(null);
  const [grade, setGrade] = useState("");
  const [feedback, setFeedback] = useState("");
  const [busy, setBusy] = useState(false);

  const load = useCallback(
    () =>
      fetch(`/api/classrooms/${id}/grades`)
        .then((r) => r.json())
        .then((d: { submissions: Submission[] }) => setSubmissions(d.submissions))
        .catch(() => setSubmissions([])),
    [id]
  );

  useEffect(() => {
    void load();
  }, [load]);

  const saveGrade = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!grading) return;
    setBusy(true);
    await fetch(`/api/classrooms/${id}/grades`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        submissionId: grading.id,
        grade: grade ? Number(grade) : undefined,
        feedback: feedback || undefined,
      }),
    });
    setGrading(null);
    setGrade("");
    setFeedback("");
    await load();
    setBusy(false);
  };

  if (submissions === null) return <LoadingSpinner />;

  return (
    <div>
      {submissions.length === 0 ? (
        <EmptyState title="No submissions yet" description="Student submissions will appear here for grading." />
      ) : (
        <div className="space-y-3">
          {submissions.map((s) => (
            <Card key={s.id}>
              <CardContent className="flex flex-wrap items-center justify-between gap-3 p-4">
                <div className="min-w-0">
                  <p className="text-sm font-medium text-text-primary">
                    {s.student.name ?? "Student"} — {s.assignment.title}
                  </p>
                  <p className="text-xs text-text-muted">
                    Submitted {format(new Date(s.submittedAt), "d MMM, HH:mm")}
                  </p>
                  {s.textAnswer && <p className="mt-1 line-clamp-2 text-sm text-text-body">{s.textAnswer}</p>}
                  {s.fileUrl && (
                    <a href={s.fileUrl} target="_blank" rel="noreferrer" className="text-sm text-accent hover:underline">
                      View attachment
                    </a>
                  )}
                </div>
                <div className="flex items-center gap-2">
                  {s.grade != null ? (
                    <Badge variant="success">
                      <span className="font-mono">
                        {s.grade}{s.assignment.points ? `/${s.assignment.points}` : ""}
                      </span>
                    </Badge>
                  ) : (
                    <Badge variant="warning">Ungraded</Badge>
                  )}
                  <Button
                    size="sm"
                    variant="outline"
                    onClick={() => {
                      setGrading(s);
                      setGrade(s.grade?.toString() ?? "");
                      setFeedback(s.feedback ?? "");
                    }}
                  >
                    {s.grade != null ? "Edit grade" : "Grade"}
                  </Button>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      )}

      <Dialog open={!!grading} onOpenChange={(o) => !o && setGrading(null)}>
        <DialogContent>
          <DialogTitle>
            Grade — {grading?.student.name} · {grading?.assignment.title}
          </DialogTitle>
          <form onSubmit={saveGrade} className="mt-4 space-y-4">
            <div className="space-y-1.5">
              <Label htmlFor="g-score">
                Score{grading?.assignment.points ? ` (out of ${grading.assignment.points})` : ""}
              </Label>
              <Input id="g-score" type="number" min={0} step="0.5" value={grade} onChange={(e) => setGrade(e.target.value)} />
            </div>
            <div className="space-y-1.5">
              <Label htmlFor="g-fb">Written feedback</Label>
              <Textarea id="g-fb" value={feedback} onChange={(e) => setFeedback(e.target.value)} />
            </div>
            <Button type="submit" loading={busy} className="w-full">
              Save grade
            </Button>
          </form>
        </DialogContent>
      </Dialog>
    </div>
  );
}
