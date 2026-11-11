"use client";

import { useCallback, useEffect, useState } from "react";
import { Trash2 } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { LoadingSpinner } from "@/components/shared/loading";
import { Button } from "@/components/ui/button";
import { Input, Textarea, Label, Select } from "@/components/ui/input";
import { useContentTree } from "@/components/admin/use-content-tree";

interface Row {
  id: string;
  unitId: string;
  title: string;
  difficulty: string;
  qType: string;
  maxMarks: number;
}

const BULK_EXAMPLE = `[
  {
    "title": "Photosynthesis inputs",
    "qType": "MCQ",
    "difficulty": "EASY",
    "maxMarks": 1,
    "text": "Which gas do plants take in for photosynthesis?",
    "options": ["Oxygen", "Carbon dioxide", "Nitrogen", "Hydrogen"],
    "answer": "B",
    "explanation": "Plants take in carbon dioxide through their stomata."
  }
]`;

export default function QuestionsAdminPage() {
  const { units, loaded } = useContentTree();
  const [rows, setRows] = useState<Row[] | null>(null);
  const [unitId, setUnitId] = useState("");
  const [mode, setMode] = useState<"one" | "bulk">("one");
  const [msg, setMsg] = useState<{ ok: boolean; text: string } | null>(null);
  const [busy, setBusy] = useState(false);

  const [f, setF] = useState({
    title: "", qType: "SHORT", difficulty: "MEDIUM", maxMarks: "1", text: "", options: "",
    answer: "", markScheme: "", explanation: "", videoSolutionUrl: "", isPremium: false,
  });
  const [bulk, setBulk] = useState("");

  const load = useCallback(() => {
    if (!unitId) return setRows([]);
    fetch(`/api/admin/content/questions?parentId=${unitId}`, { cache: "no-store" })
      .then((r) => r.json())
      .then((d: { items: Row[] }) => setRows(d.items ?? []))
      .catch(() => setRows([]));
  }, [unitId]);

  useEffect(() => {
    setRows(null);
    load();
  }, [load]);

  async function post(body: unknown) {
    const r = await fetch("/api/admin/content/questions", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    if (!r.ok) {
      const d = (await r.json().catch(() => ({}))) as { error?: string };
      throw new Error(d.error ?? "Could not save");
    }
  }

  async function addOne(e: React.FormEvent) {
    e.preventDefault();
    if (!unitId) return setMsg({ ok: false, text: "Pick a unit first." });
    setBusy(true);
    setMsg(null);
    try {
      const options = f.options.split("\n").map((s) => s.trim()).filter(Boolean);
      await post({
        unitId,
        title: f.title,
        qType: f.qType,
        difficulty: f.difficulty,
        maxMarks: Number(f.maxMarks) || 0,
        isPremium: f.isPremium,
        videoSolutionUrl: f.videoSolutionUrl || undefined,
        content: {
          text: f.text,
          ...(options.length ? { options } : {}),
          ...(f.answer ? { answer: f.answer } : {}),
          ...(f.markScheme ? { markScheme: f.markScheme } : {}),
          ...(f.explanation ? { explanation: f.explanation } : {}),
        },
      });
      setF({ ...f, title: "", text: "", options: "", answer: "", markScheme: "", explanation: "", videoSolutionUrl: "" });
      setMsg({ ok: true, text: "Question added." });
      load();
    } catch (err) {
      setMsg({ ok: false, text: (err as Error).message });
    } finally {
      setBusy(false);
    }
  }

  async function addBulk() {
    if (!unitId) return setMsg({ ok: false, text: "Pick a unit first." });
    let list: Record<string, unknown>[];
    try {
      const parsed = JSON.parse(bulk);
      list = Array.isArray(parsed) ? parsed : [parsed];
    } catch {
      return setMsg({ ok: false, text: "That isn't valid JSON. Check the example below the box." });
    }
    setBusy(true);
    setMsg(null);
    let done = 0;
    try {
      for (const q of list) {
        const { title, qType, difficulty, maxMarks, isPremium, videoSolutionUrl, text, options, answer, markScheme, explanation } = q as Record<string, any>;
        await post({
          unitId,
          title: String(title ?? text ?? "").slice(0, 200),
          qType: qType ?? "SHORT",
          difficulty: difficulty ?? "MEDIUM",
          maxMarks: Number(maxMarks) || 0,
          isPremium: !!isPremium,
          videoSolutionUrl: videoSolutionUrl || undefined,
          content: { text, options, answer, markScheme, explanation },
        });
        done++;
      }
      setBulk("");
      setMsg({ ok: true, text: `Added ${done} question${done === 1 ? "" : "s"}.` });
    } catch (err) {
      setMsg({ ok: false, text: `Added ${done} of ${list.length}. Stopped: ${(err as Error).message}` });
    } finally {
      setBusy(false);
      load();
    }
  }

  async function remove(id: string) {
    if (!confirm("Delete this question?")) return;
    const r = await fetch(`/api/admin/content/questions/${id}`, { method: "DELETE" });
    if (!r.ok) return setMsg({ ok: false, text: "Could not delete." });
    load();
  }

  if (!loaded) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader
        title="Question bank"
        description="Add questions to a unit one at a time or paste many. Students see them in the Question bank."
      />

      <div className="mb-5 max-w-xl">
        <Label htmlFor="q-unit">Unit</Label>
        <Select id="q-unit" value={unitId} onChange={(e) => setUnitId(e.target.value)}>
          <option value="">Choose a unit</option>
          {units.map((u) => (
            <option key={u.id} value={u.id}>{u.title}</option>
          ))}
        </Select>
        {units.length === 0 && (
          <p className="mt-1 text-xs text-text-muted">No units yet. Create subjects and units first.</p>
        )}
      </div>

      {msg && (
        <p role="alert" className={`mb-4 text-sm ${msg.ok ? "text-success" : "text-error"}`}>{msg.text}</p>
      )}

      <div role="tablist" className="mb-4 inline-flex rounded-btn border border-border p-1">
        {([["one", "Add one"], ["bulk", "Paste many"]] as const).map(([k, l]) => (
          <button
            key={k}
            role="tab"
            aria-selected={mode === k}
            onClick={() => setMode(k)}
            className={`rounded-[6px] px-3 py-1.5 text-sm font-medium ${mode === k ? "bg-accent text-white" : "text-text-muted hover:text-text-primary"}`}
          >
            {l}
          </button>
        ))}
      </div>

      {mode === "one" ? (
        <form onSubmit={addOne} className="mb-8 grid max-w-3xl gap-3 sm:grid-cols-2">
          <div className="sm:col-span-2">
            <Label htmlFor="q-title">Title</Label>
            <Input id="q-title" required value={f.title} onChange={(e) => setF({ ...f, title: e.target.value })} />
          </div>
          <div>
            <Label htmlFor="q-type">Type</Label>
            <Select id="q-type" value={f.qType} onChange={(e) => setF({ ...f, qType: e.target.value })}>
              <option value="MCQ">Multiple choice</option>
              <option value="SHORT">Short answer</option>
              <option value="STRUCTURED">Structured</option>
            </Select>
          </div>
          <div className="grid grid-cols-2 gap-3">
            <div>
              <Label htmlFor="q-diff">Difficulty</Label>
              <Select id="q-diff" value={f.difficulty} onChange={(e) => setF({ ...f, difficulty: e.target.value })}>
                <option value="EASY">Easy</option>
                <option value="MEDIUM">Medium</option>
                <option value="HARD">Hard</option>
              </Select>
            </div>
            <div>
              <Label htmlFor="q-marks">Marks</Label>
              <Input id="q-marks" type="number" min={0} value={f.maxMarks} onChange={(e) => setF({ ...f, maxMarks: e.target.value })} />
            </div>
          </div>
          <div className="sm:col-span-2">
            <Label htmlFor="q-text">Question</Label>
            <Textarea id="q-text" required rows={4} value={f.text} onChange={(e) => setF({ ...f, text: e.target.value })} />
          </div>
          {f.qType === "MCQ" && (
            <div className="sm:col-span-2">
              <Label htmlFor="q-opts">Options (one per line, in order A, B, C…)</Label>
              <Textarea id="q-opts" rows={4} value={f.options} onChange={(e) => setF({ ...f, options: e.target.value })} />
            </div>
          )}
          <div>
            <Label htmlFor="q-ans">{f.qType === "MCQ" ? "Correct letter (A, B…)" : "Answer"}</Label>
            <Input id="q-ans" value={f.answer} onChange={(e) => setF({ ...f, answer: e.target.value })} />
          </div>
          <div>
            <Label htmlFor="q-vid">Video solution link (optional)</Label>
            <Input id="q-vid" type="url" value={f.videoSolutionUrl} onChange={(e) => setF({ ...f, videoSolutionUrl: e.target.value })} />
          </div>
          <div className="sm:col-span-2">
            <Label htmlFor="q-ms">Mark scheme</Label>
            <Textarea id="q-ms" rows={3} value={f.markScheme} onChange={(e) => setF({ ...f, markScheme: e.target.value })} />
          </div>
          <div className="sm:col-span-2">
            <Label htmlFor="q-ex">Explanation</Label>
            <Textarea id="q-ex" rows={2} value={f.explanation} onChange={(e) => setF({ ...f, explanation: e.target.value })} />
          </div>
          <label className="flex items-center gap-2 text-sm sm:col-span-2">
            <input type="checkbox" checked={f.isPremium} onChange={(e) => setF({ ...f, isPremium: e.target.checked })} />
            Pro only
          </label>
          <div className="sm:col-span-2">
            <Button type="submit" disabled={busy}>{busy ? "Adding…" : "Add question"}</Button>
          </div>
        </form>
      ) : (
        <div className="mb-8 max-w-3xl space-y-3">
          <Label htmlFor="q-bulk">Paste a JSON list</Label>
          <Textarea id="q-bulk" rows={10} value={bulk} onChange={(e) => setBulk(e.target.value)} className="font-mono text-xs" />
          <Button onClick={addBulk} disabled={busy || !bulk.trim()}>{busy ? "Adding…" : "Add all to this unit"}</Button>
          <details className="text-sm text-text-muted">
            <summary className="cursor-pointer">Example format</summary>
            <pre className="mt-2 overflow-x-auto rounded-card bg-surface-alt p-3 text-xs">{BULK_EXAMPLE}</pre>
          </details>
        </div>
      )}

      <h2 className="mb-3 text-lg font-semibold text-text-primary">In this unit</h2>
      {!unitId ? (
        <p className="text-sm text-text-muted">Choose a unit to see its questions.</p>
      ) : rows === null ? (
        <LoadingSpinner />
      ) : rows.length === 0 ? (
        <p className="text-sm text-text-muted">No questions yet.</p>
      ) : (
        <ul className="divide-y divide-border rounded-card border border-border bg-surface">
          {rows.map((r) => (
            <li key={r.id} className="flex items-center gap-3 px-4 py-2.5">
              <span className="min-w-0 flex-1 truncate text-sm text-text-primary">{r.title}</span>
              <span className="text-xs text-text-muted">{r.qType} · {r.difficulty.toLowerCase()}</span>
              <button onClick={() => remove(r.id)} aria-label={`Delete ${r.title}`} className="rounded-btn p-1.5 text-text-muted hover:bg-surface-alt hover:text-error">
                <Trash2 className="h-4 w-4" aria-hidden />
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
