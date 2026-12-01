"use client";

import { useEffect, useRef, useState } from "react";
import { format } from "date-fns";
import { ClipboardCheck, ExternalLink, ShieldCheck } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { EmptyState } from "@/components/shared/empty-state";

/*
 * Mock exams are run by Launchpad, our separate exam simulator. This page only lists the bundle (read live from Launchpad)
 * and sends the student there: Atlas signs them in, links their Launchpad account by email, and the exam opens in
 * Safe Exam Browser when it requires it. Finished, released results are pulled back into "Recent results".
 */

interface BundleExam { assignmentId: string; title: string; subject: string; durationMinutes: number; requireSeb: boolean }
interface Mock {
  id: string;
  score: number | null;
  maxScore: number | null;
  completedAt: string | null;
  subject: { name: string; color: string } | null;
}

export default function MockExamsPage() {
  const [exams, setExams] = useState<BundleExam[] | null>(null);
  const [history, setHistory] = useState<Mock[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [launching, setLaunching] = useState<string | null>(null);
  const [verify, setVerify] = useState<{ assignmentId: string; sent: boolean; code: string; busy: boolean } | null>(null);

  const verifyRef = useRef<HTMLDivElement>(null);
  const verifyOpen = verify !== null;
  // Bring the confirmation card into view (and the page to the top) as soon as it appears.
  useEffect(() => {
    if (!verifyOpen) return;
    window.scrollTo({ top: 0, behavior: "smooth" });
    verifyRef.current?.scrollIntoView({ behavior: "smooth", block: "start" });
  }, [verifyOpen]);

  const loadHistory = () =>
    fetch("/api/student/dashboard")
      .then((r) => (r.ok ? r.json() : null))
      .then((d: { recentMocks?: Mock[] } | null) => setHistory(d?.recentMocks ?? []))
      .catch(() => {});

  useEffect(() => {
    fetch("/api/mock-exams/launchpad/bundle")
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then((d: { exams: BundleExam[] }) => setExams(d.exams))
      .catch(() => { setExams([]); setError("Launchpad could not be reached right now."); });
    // Bring any newly released Launchpad results into Atlas, then show them.
    fetch("/api/mock-exams/launchpad/sync", { method: "POST" }).catch(() => {}).finally(loadHistory);
  }, []);

  const launch = async (assignmentId: string) => {
    setLaunching(assignmentId);
    setError(null);
    try {
      const res = await fetch("/api/mock-exams/launchpad/launch", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ assignmentId }),
      });
      const body = (await res.json()) as { launchUrl?: string; error?: string; needVerify?: boolean };
      if (res.status === 403 && body.needVerify) {
        setVerify({ assignmentId, sent: false, code: "", busy: false });
        setLaunching(null);
        return;
      }
      if (!res.ok || !body.launchUrl) throw new Error(body.error ?? "Could not open Launchpad");
      window.location.assign(body.launchUrl);
    } catch (e) {
      setError((e as Error).message);
      setLaunching(null);
    }
  };

  const verifyStep = async () => {
    if (!verify) return;
    setVerify({ ...verify, busy: true });
    setError(null);
    const res = await fetch("/api/mock-exams/launchpad/verify-email", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(verify.sent ? { code: verify.code } : {}),
    });
    const body = (await res.json()) as { error?: string; verified?: boolean; sent?: boolean };
    if (!res.ok) {
      setError(body.error ?? "Could not confirm your email.");
      setVerify({ ...verify, busy: false });
    } else if (body.verified) {
      const id = verify.assignmentId;
      setVerify(null);
      void launch(id);
    } else {
      setVerify({ ...verify, sent: true, busy: false });
    }
  };

  return (
    <div>
      <PageHeader mascot="think" title="Mock Exams" description="On-screen practice exams under real conditions, run by Launchpad." />

      {error && <p className="mb-4 rounded-btn bg-warning/15 px-3 py-2 text-sm text-warning">{error}</p>}

      {verify && (
        <Card ref={verifyRef} className="mb-6 scroll-mt-4">
          <CardHeader><CardTitle className="text-base">Confirm your email to open Launchpad</CardTitle></CardHeader>
          <CardContent className="space-y-3 text-sm text-text-body">
            <p>Launchpad links your exam account to your Atlas email, so we need to confirm it is yours first. This only happens once.</p>
            {verify.sent && (
              <input
                inputMode="numeric"
                maxLength={4}
                value={verify.code}
                onChange={(e) => setVerify({ ...verify, code: e.target.value.replace(/\D/g, "") })}
                placeholder="4-digit code"
                aria-label="4-digit code from your email"
                className="h-10 w-40 rounded-btn border border-border bg-surface px-3 text-text-primary"
              />
            )}
            <div className="flex gap-2">
              <Button size="sm" onClick={verifyStep} loading={verify.busy} disabled={verify.sent && verify.code.length !== 4}>
                {verify.sent ? "Confirm and open Launchpad" : "Email me a code"}
              </Button>
              <Button size="sm" variant="ghost" onClick={() => setVerify(null)}>Cancel</Button>
            </div>
          </CardContent>
        </Card>
      )}

      <h2 className="mb-3 text-lg font-semibold text-text-primary">Exam bundle</h2>
      {exams === null ? (
        <p className="text-sm text-text-muted">Loading exams…</p>
      ) : exams.length === 0 ? (
        <EmptyState title="No exams in the bundle yet" description="New mock exams appear here as soon as they are added to Launchpad." />
      ) : (
        <div className="grid gap-3 sm:grid-cols-2">
          {exams.map((e) => (
            <Card key={e.assignmentId}>
              <CardHeader><CardTitle className="text-base">{e.title}</CardTitle></CardHeader>
              <CardContent className="flex items-center justify-between gap-3">
                <div className="text-sm text-text-muted">
                  <p>{e.subject} · {e.durationMinutes} min</p>
                  {e.requireSeb && <p className="mt-1 flex items-center gap-1 text-xs"><ShieldCheck className="h-3 w-3" aria-hidden /> Opens in Safe Exam Browser</p>}
                </div>
                <Button size="sm" onClick={() => launch(e.assignmentId)} loading={launching === e.assignmentId}>
                  <ClipboardCheck className="h-4 w-4" aria-hidden /> Open in Launchpad <ExternalLink className="h-3 w-3" aria-hidden />
                </Button>
              </CardContent>
            </Card>
          ))}
        </div>
      )}

      <h2 className="mb-3 mt-10 text-lg font-semibold text-text-primary">Recent results</h2>
      {history.length === 0 ? (
        <EmptyState title="No mock exams yet" description="Open an exam above. Results appear here once they are marked and released." />
      ) : (
        <div className="space-y-2">
          {history.map((m) => (
            <div key={m.id} className="flex items-center justify-between rounded-card border border-border bg-surface p-4">
              <div>
                <p className="text-sm font-medium text-text-primary">{m.subject?.name ?? "General"}</p>
                {m.completedAt && <p className="text-xs text-text-muted">{format(new Date(m.completedAt), "d MMM yyyy, HH:mm")}</p>}
              </div>
              <p className="font-mono text-lg font-semibold text-text-primary">
                {m.score ?? "—"}<span className="text-sm text-text-muted">/{m.maxScore ?? "—"}</span>
              </p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
