"use client";

import { useEffect, useState } from "react";
import { format } from "date-fns";
import { ClipboardCheck, ExternalLink } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Select } from "@/components/ui/input";
import { EmptyState } from "@/components/shared/empty-state";

/*
 * ═══════════════════════════════════════════════════════════════════
 * INTEGRATION POINT: eAssessment simulator
 * Set NEXT_PUBLIC_SIMULATOR_URL to your simulator's URL.
 * Launch flow: POST /api/mock-exams/launch issues a signed launch URL with
 * studentId / examId / token query params; the iframe below loads it.
 * Your simulator should POST results to /api/mock-exams/result on completion
 * (payload + HMAC documented in that route file).
 * ═══════════════════════════════════════════════════════════════════
 */

interface Subject { id: string; name: string }
interface Mock {
  id: string;
  score: number | null;
  maxScore: number | null;
  completedAt: string | null;
  subject: { name: string; color: string } | null;
}

export default function MockExamsPage() {
  const [subjects, setSubjects] = useState<Subject[]>([]);
  const [subjectId, setSubjectId] = useState("");
  const [launchUrl, setLaunchUrl] = useState<string | null>(null);
  const [history, setHistory] = useState<Mock[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [launching, setLaunching] = useState(false);

  useEffect(() => {
    fetch("/api/subjects").then((r) => r.json()).then((d: { subjects: Subject[] }) => setSubjects(d.subjects));
    fetch("/api/student/dashboard")
      .then((r) => (r.ok ? r.json() : null))
      .then((d: { recentMocks?: Mock[] } | null) => setHistory(d?.recentMocks ?? []))
      .catch(() => {});
  }, []);

  const launch = async () => {
    setLaunching(true);
    setError(null);
    try {
      const res = await fetch("/api/mock-exams/launch", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ subjectId: subjectId || undefined }),
      });
      const body = (await res.json()) as { launchUrl?: string; error?: string };
      if (!res.ok || !body.launchUrl) throw new Error(body.error ?? "Could not launch");
      setLaunchUrl(body.launchUrl);
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setLaunching(false);
    }
  };

  return (
    <div>
      <PageHeader mascot="think"
        title="Mock Exams"
        description="On-screen eAssessment practice under real conditions."
        actions={
          <div className="flex flex-wrap items-center gap-2">
            <Select value={subjectId} onChange={(e) => setSubjectId(e.target.value)} aria-label="Subject" className="w-full sm:w-48">
              <option value="">Any subject</option>
              {subjects.map((s) => (
                <option key={s.id} value={s.id}>{s.name}</option>
              ))}
            </Select>
            <Button onClick={launch} loading={launching}>
              <ClipboardCheck className="h-4 w-4" aria-hidden /> Start mock exam
            </Button>
          </div>
        }
      />

      {error && (
        <p className="mb-4 rounded-btn bg-warning/15 px-3 py-2 text-sm text-warning">
          {error} — the eAssessment simulator may not be connected yet.
        </p>
      )}

      {launchUrl ? (
        <Card>
          <CardHeader className="flex-row items-center justify-between">
            <CardTitle>Exam in progress</CardTitle>
            <Button variant="ghost" size="sm" asChild>
              <a href={launchUrl} target="_blank" rel="noreferrer">
                Open full screen <ExternalLink className="h-3 w-3" aria-hidden />
              </a>
            </Button>
          </CardHeader>
          <CardContent>
            {/* INTEGRATION: the simulator renders here. */}
            <iframe
              src={launchUrl}
              title="eAssessment simulator"
              className="h-[70vh] w-full rounded-card border border-border"
              allow="fullscreen"
            />
          </CardContent>
        </Card>
      ) : (
        <>
          <h2 className="mb-3 text-lg font-semibold text-text-primary">Recent results</h2>
          {history.length === 0 ? (
            <EmptyState
              title="No mock exams yet"
              description="Launch a mock exam above. Results sync here automatically when you finish."
            />
          ) : (
            <div className="space-y-2">
              {history.map((m) => (
                <div key={m.id} className="flex items-center justify-between rounded-card border border-border bg-surface p-4">
                  <div>
                    <p className="text-sm font-medium text-text-primary">{m.subject?.name ?? "General"}</p>
                    {m.completedAt && (
                      <p className="text-xs text-text-muted">{format(new Date(m.completedAt), "d MMM yyyy, HH:mm")}</p>
                    )}
                  </div>
                  <p className="font-mono text-lg font-semibold text-text-primary">
                    {m.score ?? "—"}<span className="text-sm text-text-muted">/{m.maxScore ?? "—"}</span>
                  </p>
                </div>
              ))}
            </div>
          )}
        </>
      )}
    </div>
  );
}
