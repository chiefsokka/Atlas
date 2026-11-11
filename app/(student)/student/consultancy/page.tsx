"use client";

import { useEffect, useState } from "react";
import { format } from "date-fns";
import { MessageCircleQuestion } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input, Label, Select, Textarea } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { EmptyState } from "@/components/shared/empty-state";

interface ConsultRequest {
  id: string;
  category: string;
  subject: string | null;
  message: string;
  status: string;
  adminResponse: string | null;
  createdAt: string;
}

const CATEGORIES = [
  "Personal Project guidance",
  "Subject tutoring",
  "ePortfolio review",
  "Exam preparation",
  "University / DP pathway advice",
  "Other",
];

const STATUS_VARIANT: Record<string, "default" | "success" | "warning" | "error" | "muted"> = {
  PENDING: "warning",
  ACCEPTED: "default",
  ASSIGNED: "default",
  RESPONDED: "success",
  COMPLETED: "success",
  REJECTED: "error",
  CLOSED: "muted",
};

export default function ConsultancyPage() {
  const [requests, setRequests] = useState<ConsultRequest[]>([]);
  const [category, setCategory] = useState(CATEGORIES[0]);
  const [subject, setSubject] = useState("");
  const [message, setMessage] = useState("");
  const [file, setFile] = useState<File | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const load = () =>
    fetch("/api/consultancy")
      .then((r) => (r.ok ? r.json() : { requests: [] }))
      .then((d: { requests: ConsultRequest[] }) => setRequests(d.requests))
      .catch(() => {});

  useEffect(() => {
    void load();
  }, []);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    const form = new FormData();
    form.set("category", category);
    if (subject) form.set("subject", subject);
    form.set("message", message);
    if (file) form.set("file", file);
    const res = await fetch("/api/consultancy", { method: "POST", body: form });
    if (!res.ok) {
      const body = (await res.json().catch(() => ({}))) as { error?: string };
      setError(body.error ?? "Could not submit request.");
    } else {
      setMessage("");
      setSubject("");
      setFile(null);
      await load();
    }
    setBusy(false);
  };

  return (
    <div>
      <PageHeader
        title="Consultancy"
        description="Request one-on-one expert help — our team responds by email and in-app."
      />

      <div className="grid gap-6 lg:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle>New request</CardTitle>
          </CardHeader>
          <CardContent>
            <form onSubmit={submit} className="space-y-4">
              <div className="space-y-1.5">
                <Label htmlFor="cat">Category</Label>
                <Select id="cat" value={category} onChange={(e) => setCategory(e.target.value)}>
                  {CATEGORIES.map((c) => (
                    <option key={c}>{c}</option>
                  ))}
                </Select>
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="subj">Subject (optional)</Label>
                <Input id="subj" value={subject} onChange={(e) => setSubject(e.target.value)} placeholder="e.g. Sciences" />
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="msg">How can we help?</Label>
                <Textarea id="msg" value={message} onChange={(e) => setMessage(e.target.value)} required minLength={10} />
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="cfile">Attachment (optional)</Label>
                <Input id="cfile" type="file" onChange={(e) => setFile(e.target.files?.[0] ?? null)} />
              </div>
              {error && <p className="text-sm text-error">{error}</p>}
              <Button type="submit" loading={busy} className="w-full">
                Submit request
              </Button>
            </form>
          </CardContent>
        </Card>

        <div>
          <h2 className="mb-3 text-lg font-semibold text-text-primary">Your requests</h2>
          {requests.length === 0 ? (
            <EmptyState icon={MessageCircleQuestion} title="No requests yet" />
          ) : (
            <div className="space-y-2">
              {requests.map((r) => (
                <Card key={r.id}>
                  <CardContent className="p-4">
                    <div className="flex items-center justify-between">
                      <p className="text-sm font-medium text-text-primary">{r.category}</p>
                      <Badge variant={STATUS_VARIANT[r.status] ?? "muted"}>{r.status.toLowerCase()}</Badge>
                    </div>
                    <p className="mt-1 line-clamp-2 text-sm text-text-body">{r.message}</p>
                    {r.adminResponse && (
                      <p className="mt-2 rounded-btn bg-surface-alt p-2.5 text-sm text-text-body">
                        <span className="font-medium">Response:</span> {r.adminResponse}
                      </p>
                    )}
                    <p className="mt-2 text-xs text-text-muted">{format(new Date(r.createdAt), "d MMM yyyy")}</p>
                  </CardContent>
                </Card>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
