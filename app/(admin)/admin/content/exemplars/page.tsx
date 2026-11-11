"use client";

import { useEffect, useRef, useState } from "react";
import { Trash2, Upload } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input, Label, Select, Textarea } from "@/components/ui/input";
import { LoadingSpinner } from "@/components/shared/loading";

interface Item { id: string; title: string; kind: string; subjectName: string; grade: number; description: string | null; fileUrl: string; fileName: string | null }
const KINDS = [["ARTS", "Arts e-portfolio"], ["PERSONAL_PROJECT", "Personal project"], ["OTHER", "Other coursework"]] as const;

export default function ExemplarsAdminPage() {
  const [items, setItems] = useState<Item[] | null>(null);
  const [subjects, setSubjects] = useState<string[]>([]);
  const [title, setTitle] = useState("");
  const [kind, setKind] = useState<string>("ARTS");
  const [subjectName, setSubjectName] = useState("");
  const [grade, setGrade] = useState(7);
  const [description, setDescription] = useState("");
  const [link, setLink] = useState("");
  const [file, setFile] = useState<File | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const fileRef = useRef<HTMLInputElement>(null);

  const load = () =>
    fetch("/api/admin/exemplars", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : { items: [] }))
      .then((d: { items: Item[] }) => setItems(d.items))
      .catch(() => setItems([]));
  useEffect(() => {
    void load();
    fetch("/api/subjects", { cache: "no-store" }).then((r) => r.json()).then((d: { subjects: { name: string }[] }) => setSubjects((d.subjects ?? []).map((s) => s.name))).catch(() => {});
  }, []);

  const add = async () => {
    setError(null);
    if (!title.trim() || !subjectName.trim()) return setError("Add a title and a subject.");
    if (!file && !link.trim()) return setError("Upload a file or paste a link.");
    setBusy(true);
    try {
      let fileUrl = link.trim();
      let fileName: string | undefined = file?.name;
      if (file) {
        const form = new FormData();
        form.append("file", file);
        form.append("folder", "exemplars");
        const up = await fetch("/api/admin/upload", { method: "POST", body: form });
        const ub = (await up.json().catch(() => ({}))) as { url?: string; error?: string };
        if (!up.ok || !ub.url) throw new Error(ub.error ?? "Upload failed. Files over about 4 MB cannot be uploaded here; paste a link instead.");
        fileUrl = ub.url;
      }
      const res = await fetch("/api/admin/exemplars", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title: title.trim(), kind, subjectName: subjectName.trim(), grade, description: description.trim() || undefined, fileUrl, fileName }),
      });
      if (!res.ok) {
        const b = (await res.json().catch(() => ({}))) as { error?: string };
        throw new Error(b.error ?? "Could not save the exemplar.");
      }
      setTitle(""); setDescription(""); setLink(""); setFile(null);
      if (fileRef.current) fileRef.current.value = "";
      await load();
    } catch (e) {
      setError(e instanceof Error ? e.message : "Something went wrong.");
    } finally {
      setBusy(false);
    }
  };

  const remove = async (id: string) => {
    if (!confirm("Remove this exemplar?")) return;
    await fetch(`/api/admin/exemplars/${id}`, { method: "DELETE" });
    await load();
  };

  return (
    <div>
      <PageHeader title="Coursework exemplars" description="Upload Arts e-portfolio and personal project exemplars. Students filter them by subject and grade achieved." />
      <div className="grid gap-6 lg:grid-cols-[24rem_minmax(0,1fr)]">
        <Card>
          <CardHeader><CardTitle>Add an exemplar</CardTitle></CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-1.5"><Label htmlFor="ex-title">Title</Label><Input id="ex-title" value={title} onChange={(e) => setTitle(e.target.value)} placeholder="e.g. Year 5 Visual Arts e-portfolio" /></div>
            <div className="grid grid-cols-2 gap-3">
              <div className="space-y-1.5">
                <Label htmlFor="ex-kind">Type</Label>
                <Select id="ex-kind" value={kind} onChange={(e) => setKind(e.target.value)}>{KINDS.map(([v, l]) => (<option key={v} value={v}>{l}</option>))}</Select>
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="ex-grade">Grade achieved</Label>
                <Select id="ex-grade" value={grade} onChange={(e) => setGrade(Number(e.target.value))}>{[7, 6, 5, 4, 3, 2, 1].map((g) => (<option key={g} value={g}>{g}</option>))}</Select>
              </div>
            </div>
            <div className="space-y-1.5">
              <Label htmlFor="ex-subject">Subject</Label>
              <Input id="ex-subject" list="ex-subjects" value={subjectName} onChange={(e) => setSubjectName(e.target.value)} placeholder="Visual Arts, Personal Project…" />
              <datalist id="ex-subjects">{subjects.map((s) => (<option key={s} value={s} />))}<option value="Personal Project" /></datalist>
            </div>
            <div className="space-y-1.5"><Label htmlFor="ex-desc">Description (optional)</Label><Textarea id="ex-desc" rows={3} value={description} onChange={(e) => setDescription(e.target.value)} /></div>
            <div className="space-y-1.5">
              <Label htmlFor="ex-file">File (PDF, image or Word, under about 4 MB)</Label>
              <input id="ex-file" ref={fileRef} type="file" accept=".pdf,.png,.jpg,.jpeg,.webp,.docx,.doc" onChange={(e) => setFile(e.target.files?.[0] ?? null)} className="block w-full text-sm text-text-body file:mr-3 file:rounded-lg file:border-0 file:bg-accent file:px-3 file:py-2 file:text-sm file:font-medium file:text-white" />
            </div>
            <div className="space-y-1.5"><Label htmlFor="ex-link">…or a link (Drive, YouTube, Behance)</Label><Input id="ex-link" value={link} onChange={(e) => setLink(e.target.value)} placeholder="https://" /></div>
            {error && <p className="text-sm text-error">{error}</p>}
            <Button onClick={add} loading={busy}><Upload className="h-4 w-4" aria-hidden /> Add exemplar</Button>
          </CardContent>
        </Card>

        <div>
          <h2 className="mb-3 text-lg font-semibold text-text-primary">Uploaded exemplars</h2>
          {items === null ? (
            <LoadingSpinner />
          ) : items.length === 0 ? (
            <p className="rounded-card border border-dashed border-border p-6 text-sm text-text-muted">Nothing uploaded yet.</p>
          ) : (
            <ul className="space-y-2">
              {items.map((it) => (
                <li key={it.id} className="flex items-center gap-3 rounded-card border border-border bg-surface p-3">
                  <span className="grid h-9 w-9 shrink-0 place-items-center rounded-lg bg-accent-light font-mono text-sm font-semibold text-accent">{it.grade}</span>
                  <span className="min-w-0 flex-1">
                    <a href={it.fileUrl} target="_blank" rel="noreferrer" className="block truncate text-sm font-medium text-text-primary hover:underline">{it.title}</a>
                    <span className="block truncate text-xs text-text-muted">{it.subjectName} · {KINDS.find((k) => k[0] === it.kind)?.[1] ?? it.kind}</span>
                  </span>
                  <button onClick={() => remove(it.id)} aria-label={`Remove ${it.title}`} className="grid h-8 w-8 place-items-center rounded-lg text-text-muted hover:bg-surface-alt hover:text-error"><Trash2 className="h-4 w-4" /></button>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>
    </div>
  );
}
