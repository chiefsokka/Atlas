"use client";

import { useEffect, useState } from "react";
import { format } from "date-fns";
import { FileSearch, Upload } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Select, Label, Input, Textarea } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { EmptyState } from "@/components/shared/empty-state";
import { usePaywall } from "@/components/shared/paywall-modal";
import { HoopUpload } from "@/components/shared/hoop-upload";

interface Criterion {
  id: string;
  name: string;
  score: number;
  maxScore: number;
  strengths: string[];
  improvements: string[];
}
interface Submission {
  id: string;
  type: string;
  title: string | null;
  submittedAt: string;
  adminEdited: boolean;
  aiFeedback: { criteria?: Criterion[]; summary?: string; overallEstimate?: string } | null;
}

const TYPES = [
  { value: "PERSONAL_PROJECT", label: "Personal Project" },
  { value: "EPORTFOLIO_DRAMA", label: "ePortfolio — Drama" },
  { value: "EPORTFOLIO_DESIGN", label: "ePortfolio — Design" },
  { value: "EPORTFOLIO_ART", label: "ePortfolio — Art" },
  { value: "COURSEWORK_OTHER", label: "Other coursework" },
];

export default function CourseworkCheckerPage() {
  const [submissions, setSubmissions] = useState<Submission[]>([]);
  const [type, setType] = useState(TYPES[0].value);
  const [title, setTitle] = useState("");
  const [text, setText] = useState("");
  const [file, setFile] = useState<File | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [selected, setSelected] = useState<Submission | null>(null);
  const [tab, setTab] = useState(0);
  const showPaywall = usePaywall((s) => s.show);

  const load = () =>
    fetch("/api/ai/coursework-check")
      .then((r) => (r.ok ? r.json() : { submissions: [] }))
      .then((d: { submissions: Submission[] }) => setSubmissions(d.submissions))
      .catch(() => {});

  useEffect(() => {
    void load();
  }, []);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file && text.trim().length < 50) {
      setError("Upload a PDF or paste at least a few sentences of your work.");
      return;
    }
    setBusy(true);
    setError(null);
    const form = new FormData();
    if (file) form.set("file", file);
    form.set("type", type);
    if (title) form.set("title", title);
    if (text) form.set("textContent", text);
    const res = await fetch("/api/ai/coursework-check", { method: "POST", body: form });
    if (!res.ok) {
      const body = (await res.json().catch(() => ({}))) as { error?: string; paywalled?: boolean };
      if (body.paywalled) showPaywall();
      setError(body.error ?? "Upload failed.");
      setBusy(false);
      return;
    }
    const created = (await res.json().catch(() => null)) as { submission?: Submission } | null;
    setFile(null);
    setTitle("");
    setText("");
    await load();
    if (created?.submission) {
      setSelected(created.submission);
      setTab(0);
      setTimeout(() => document.getElementById("cw-feedback")?.scrollIntoView({ behavior: "smooth", block: "start" }), 100);
    }
    setBusy(false);
  };

  const criteria = selected?.aiFeedback?.criteria ?? [];

  return (
    <div>
      <PageHeader mascot="read"
        title="Coursework Checker"
        description="Criterion-based AI feedback on Personal Projects and ePortfolios."
      />

      <div className="grid gap-6 lg:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Upload className="h-4 w-4 text-accent" aria-hidden /> New submission
            </CardTitle>
          </CardHeader>
          <CardContent>
            <form onSubmit={submit} className="space-y-4">
              <div className="space-y-1.5">
                <Label htmlFor="cw-type">Submission type</Label>
                <Select id="cw-type" value={type} onChange={(e) => setType(e.target.value)}>
                  {TYPES.map((t) => (
                    <option key={t.value} value={t.value}>{t.label}</option>
                  ))}
                </Select>
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="cw-title">Title (optional)</Label>
                <Input id="cw-title" value={title} onChange={(e) => setTitle(e.target.value)} />
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="cw-file">Upload a PDF</Label>
                <HoopUpload id="cw-file" file={file} onFile={setFile} busy={busy} />
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="cw-text">Or paste your text</Label>
                <Textarea
                  id="cw-text"
                  value={text}
                  onChange={(e) => setText(e.target.value)}
                  placeholder="Paste the body of your work here. Use this for Word documents."
                />
                <p className="text-xs text-text-muted">Pick either a PDF or pasted text. Feedback takes about 30 seconds.</p>
              </div>
              {error && <p className="text-sm text-error">{error}</p>}
              <Button type="submit" loading={busy} className="w-full">
                Get AI feedback
              </Button>
            </form>
          </CardContent>
        </Card>

        <div>
          <h2 className="mb-3 text-lg font-semibold text-text-primary">Your submissions</h2>
          {submissions.length === 0 ? (
            <EmptyState icon={FileSearch} title="No submissions yet" description="Upload your first draft to get examiner-style feedback." />
          ) : (
            <div className="space-y-2">
              {submissions.map((s) => (
                <button
                  key={s.id}
                  onClick={() => {
                    setSelected(s);
                    setTab(0);
                  }}
                  className="flex w-full items-center justify-between rounded-card border border-border bg-surface p-4 text-left hover:border-accent/40"
                >
                  <div>
                    <p className="text-sm font-medium text-text-primary">
                      {s.title ?? TYPES.find((t) => t.value === s.type)?.label}
                    </p>
                    <p className="text-xs text-text-muted">{format(new Date(s.submittedAt), "d MMM yyyy")}</p>
                  </div>
                  <div className="flex gap-2">
                    {s.adminEdited && <Badge variant="success">Expert reviewed</Badge>}
                    <Badge variant={s.aiFeedback ? "default" : "muted"}>
                      {s.aiFeedback ? "Feedback ready" : "Processing"}
                    </Badge>
                  </div>
                </button>
              ))}
            </div>
          )}
        </div>
      </div>

      {selected?.aiFeedback && (
        <Card className="mt-8" id="cw-feedback">
          <CardHeader>
            <CardTitle>
              Feedback — {selected.title ?? TYPES.find((t) => t.value === selected.type)?.label}
            </CardTitle>
            {selected.aiFeedback.overallEstimate && (
              <p className="text-sm text-text-muted">Overall estimate: {selected.aiFeedback.overallEstimate}</p>
            )}
          </CardHeader>
          <CardContent>
            {criteria.length > 0 && (
              <>
                <div className="flex flex-wrap gap-1 border-b border-border" role="tablist" aria-label="Criteria">
                  {criteria.map((c, i) => (
                    <button
                      key={c.id}
                      role="tab"
                      aria-selected={tab === i}
                      onClick={() => setTab(i)}
                      className={
                        tab === i
                          ? "border-b-2 border-accent px-4 py-2 text-sm font-medium text-accent"
                          : "px-4 py-2 text-sm text-text-muted hover:text-text-primary"
                      }
                    >
                      Criterion {c.id}
                    </button>
                  ))}
                </div>
                {criteria[tab] && (
                  <div className="pt-5">
                    <div className="flex items-center justify-between">
                      <h3 className="font-semibold text-text-primary">{criteria[tab].name}</h3>
                      <span className="font-mono text-lg font-semibold text-text-primary">
                        {criteria[tab].score}
                        <span className="text-sm text-text-muted">/{criteria[tab].maxScore}</span>
                      </span>
                    </div>
                    <div className="mt-4 grid gap-4 md:grid-cols-2">
                      <div>
                        <p className="text-sm font-medium text-success">Strengths</p>
                        <ul className="mt-2 list-inside list-disc space-y-1 text-sm text-text-body">
                          {criteria[tab].strengths.map((s, i) => <li key={i}>{s}</li>)}
                        </ul>
                      </div>
                      <div>
                        <p className="text-sm font-medium text-warning">Improvements</p>
                        <ul className="mt-2 list-inside list-disc space-y-1 text-sm text-text-body">
                          {criteria[tab].improvements.map((s, i) => <li key={i}>{s}</li>)}
                        </ul>
                      </div>
                    </div>
                  </div>
                )}
              </>
            )}
            {selected.aiFeedback.summary && (
              <p className="mt-6 rounded-card bg-surface-alt p-4 text-sm text-text-body">
                {selected.aiFeedback.summary}
              </p>
            )}
          </CardContent>
        </Card>
      )}
    </div>
  );
}
