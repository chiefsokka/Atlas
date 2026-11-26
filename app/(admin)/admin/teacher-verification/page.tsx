"use client";

import { useCallback, useEffect, useState } from "react";
import { format } from "date-fns";
import { PageHeader } from "@/components/shared/page-header";
import { LoadingSpinner } from "@/components/shared/loading";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Select } from "@/components/ui/input";

interface Row {
  userId: string;
  name: string | null;
  email: string;
  institution: string | null;
  emailConfirmed: boolean;
  freeMail: boolean;
  status: "PENDING" | "APPROVED" | "REJECTED";
  requestedAt: string;
  decidedAt: string | null;
  note: string | null;
  idResult: "APPROVED" | "SENT_FOR_REVIEW" | null;
  idReason: string | null;
  method: "AI" | "ADMIN" | null;
}

export default function TeacherVerificationPage() {
  const [rows, setRows] = useState<Row[] | null>(null);
  const [filter, setFilter] = useState("PENDING");
  const [msg, setMsg] = useState<Record<string, string>>({});
  const [busy, setBusy] = useState<string | null>(null);

  const load = useCallback(() => {
    fetch(`/api/admin/teacher-verifications?status=${filter}`, { cache: "no-store" })
      .then((r) => r.json())
      .then((d: { teachers: Row[] }) => setRows(d.teachers))
      .catch(() => setRows([]));
  }, [filter]);
  useEffect(load, [load]);

  const act = async (userId: string, body: object) => {
    setBusy(userId);
    setMsg((m) => ({ ...m, [userId]: "" }));
    const r = await fetch("/api/admin/teacher-verifications", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ userId, ...body }),
    });
    const d = (await r.json().catch(() => ({}))) as { error?: string };
    setBusy(null);
    if (!r.ok) return setMsg((m) => ({ ...m, [userId]: d.error ?? "Something went wrong." }));
    load();
  };

  return (
    <div>
      <PageHeader
        title="Teacher verification"
        description="Teachers whose ID the AI couldn't confirm wait here (their photo is emailed to you with a one-click link). Press Verify teacher once you've checked them; they're emailed straight away."
      />
      <div className="mb-4 max-w-[12rem]">
        <Select value={filter} onChange={(e) => setFilter(e.target.value)} aria-label="Show">
          <option value="PENDING">Waiting</option>
          <option value="APPROVED">Approved</option>
          <option value="REJECTED">Not approved</option>
          <option value="ALL">All</option>
        </Select>
      </div>

      {!rows ? (
        <LoadingSpinner />
      ) : rows.length === 0 ? (
        <p className="py-10 text-center text-sm text-text-muted">Nobody here.</p>
      ) : (
        <ul className="space-y-3">
          {rows.map((t) => (
            <li key={t.userId} className="no-glass rounded-card border border-border bg-surface p-4" style={{ background: "rgb(var(--color-surface))" }}>
              <div className="flex flex-wrap items-start justify-between gap-3">
                <div className="min-w-0">
                  <p className="font-medium text-text-primary">{t.name ?? "(no name)"}</p>
                  <p className="break-all text-sm text-text-body">{t.email}</p>
                  <p className="mt-1 text-xs text-text-muted">
                    Signed up {format(new Date(t.requestedAt), "d MMM yyyy, HH:mm")}
                    {t.institution ? ` · ${t.institution}` : ""}
                  </p>
                </div>
                <div className="flex flex-wrap gap-1.5">
                  <Badge variant={t.status === "APPROVED" ? "success" : "muted"}>{t.status === "PENDING" ? "Waiting" : t.status === "APPROVED" ? "Approved" : "Not approved"}</Badge>
                  {!t.emailConfirmed && <Badge variant="muted">Email not confirmed</Badge>}
                  {t.freeMail && <Badge variant="muted">Personal email provider</Badge>}
                  {t.idResult === "SENT_FOR_REVIEW" && t.status === "PENDING" && <Badge variant="muted">ID sent for review</Badge>}
                  {t.status === "APPROVED" && t.method === "AI" && <Badge variant="success">Verified by ID check</Badge>}
                </div>
              </div>
              {t.idReason && t.status === "PENDING" && <p className="mt-2 text-xs text-text-muted">ID check: {t.idReason} The photo was emailed to the review address.</p>}

              {t.status === "PENDING" ? (
                <div className="mt-3 flex flex-wrap items-center gap-2">
                  <Button size="sm" loading={busy === t.userId} disabled={!t.emailConfirmed} onClick={() => act(t.userId, { action: "approve" })}>
                    Verify teacher
                  </Button>
                  <Button size="sm" variant="outline" className="text-error" disabled={busy === t.userId} onClick={() => act(t.userId, { action: "reject" })}>
                    Reject
                  </Button>
                  {!t.emailConfirmed && <span className="text-xs text-text-muted">They need to confirm their email first.</span>}
                </div>
              ) : (
                <div className="mt-3 flex flex-wrap items-center gap-2 text-xs text-text-muted">
                  {t.decidedAt && <span>Decided {format(new Date(t.decidedAt), "d MMM yyyy")}</span>}
                  {t.status === "APPROVED" && (
                    <Button size="sm" variant="outline" className="text-error" disabled={busy === t.userId} onClick={() => act(t.userId, { action: "reject", note: "Verification withdrawn." })}>
                      Withdraw approval
                    </Button>
                  )}
                </div>
              )}
              {msg[t.userId] && <p className="mt-2 text-sm text-error" role="alert">{msg[t.userId]}</p>}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
