"use client";

import { useCallback, useEffect, useState } from "react";
import { format } from "date-fns";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Textarea, Label } from "@/components/ui/input";
import { Dialog, DialogContent, DialogTitle } from "@/components/ui/dialog";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";

interface ConsultRequest {
  id: string;
  category: string;
  subject: string | null;
  message: string;
  status: string;
  fileUrl: string | null;
  adminResponse: string | null;
  createdAt: string;
  student: { name: string | null; email: string };
  consultant: { name: string | null } | null;
}

const STATUS_VARIANT: Record<string, "default" | "success" | "warning" | "error" | "muted"> = {
  PENDING: "warning",
  ACCEPTED: "default",
  ASSIGNED: "default",
  RESPONDED: "success",
  COMPLETED: "success",
  REJECTED: "error",
  CLOSED: "muted",
};

export default function ConsultancyAdminPage() {
  const [requests, setRequests] = useState<ConsultRequest[] | null>(null);
  const [responding, setResponding] = useState<ConsultRequest | null>(null);
  const [response, setResponse] = useState("");
  const [busy, setBusy] = useState(false);

  const load = useCallback(
    () =>
      fetch("/api/consultancy")
        .then((r) => r.json())
        .then((d: { requests: ConsultRequest[] }) => setRequests(d.requests))
        .catch(() => setRequests([])),
    []
  );

  useEffect(() => {
    void load();
  }, [load]);

  const update = async (id: string, data: Record<string, unknown>) => {
    await fetch(`/api/consultancy/${id}`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });
    await load();
  };

  const respond = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!responding) return;
    setBusy(true);
    await update(responding.id, { adminResponse: response, status: "RESPONDED" });
    setResponding(null);
    setResponse("");
    setBusy(false);
  };

  if (requests === null) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader title="Consultancy Requests" description="Review, respond, accept, reject, and complete student requests." />
      {requests.length === 0 ? (
        <EmptyState title="No requests" description="Student consultancy requests appear here." />
      ) : (
        <div className="space-y-3">
          {requests.map((r) => (
            <Card key={r.id}>
              <CardContent className="p-4">
                <div className="flex flex-wrap items-start justify-between gap-3">
                  <div className="min-w-0">
                    <div className="flex flex-wrap items-center gap-2">
                      <p className="text-sm font-medium text-text-primary">{r.category}</p>
                      <Badge variant={STATUS_VARIANT[r.status] ?? "muted"}>{r.status.toLowerCase()}</Badge>
                      {r.subject && <Badge variant="muted">{r.subject}</Badge>}
                    </div>
                    <p className="mt-1 text-xs text-text-muted">
                      {r.student.name ?? "Student"} · {r.student.email} · {format(new Date(r.createdAt), "d MMM yyyy")}
                    </p>
                    <p className="mt-2 text-sm text-text-body">{r.message}</p>
                    {r.fileUrl && (
                      <a href={r.fileUrl} target="_blank" rel="noreferrer" className="mt-1 inline-block text-sm text-accent hover:underline">
                        View attachment
                      </a>
                    )}
                    {r.adminResponse && (
                      <p className="mt-2 rounded-btn bg-surface-alt p-2.5 text-sm text-text-body">
                        <span className="font-medium">Response:</span> {r.adminResponse}
                      </p>
                    )}
                  </div>
                  <div className="flex shrink-0 flex-wrap gap-1.5">
                    <Button size="sm" onClick={() => { setResponding(r); setResponse(r.adminResponse ?? ""); }}>
                      Respond
                    </Button>
                    {r.status === "PENDING" && (
                      <>
                        <Button size="sm" variant="outline" onClick={() => update(r.id, { status: "ACCEPTED" })}>
                          Accept
                        </Button>
                        <Button size="sm" variant="destructive" onClick={() => update(r.id, { status: "REJECTED" })}>
                          Reject
                        </Button>
                      </>
                    )}
                    {(r.status === "ACCEPTED" || r.status === "RESPONDED" || r.status === "ASSIGNED") && (
                      <Button size="sm" variant="outline" onClick={() => update(r.id, { status: "COMPLETED" })}>
                        Mark complete
                      </Button>
                    )}
                  </div>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      )}

      <Dialog open={!!responding} onOpenChange={(o) => !o && setResponding(null)}>
        <DialogContent>
          <DialogTitle>Respond — {responding?.category}</DialogTitle>
          <form onSubmit={respond} className="mt-4 space-y-4">
            <div className="space-y-1.5">
              <Label htmlFor="resp">Response (emailed to the student)</Label>
              <Textarea id="resp" value={response} onChange={(e) => setResponse(e.target.value)} required className="min-h-[140px]" />
            </div>
            <Button type="submit" loading={busy} className="w-full">
              Send response
            </Button>
          </form>
        </DialogContent>
      </Dialog>
    </div>
  );
}
