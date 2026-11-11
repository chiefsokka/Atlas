"use client";

/**
 * Generic admin content manager.
 * Drives the /admin/content/* pages against the generic CRUD API
 * (/api/admin/content/[type]). Field definitions are declarative, so adding
 * a new content type means adding a config — not a new UI.
 */
import { useCallback, useEffect, useMemo, useState } from "react";
import { Plus, Pencil, Trash2, Upload } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input, Label, Select, Textarea } from "@/components/ui/input";
import { Dialog, DialogContent, DialogTitle } from "@/components/ui/dialog";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { MYP_GROUPS } from "@/lib/myp-subjects";

type Opt = { value: string; label: string; group?: string };

/** <option>s, grouped under the MYP subject group when options carry one. */
function renderOptions(opts: Opt[] | undefined) {
  if (!opts) return null;
  if (!opts.some((o) => o.group)) return opts.map((o) => <option key={o.value} value={o.value}>{o.label}</option>);
  const names = new Map(MYP_GROUPS.map((g) => [g.key, g.name]));
  const keys = Array.from(new Set(opts.map((o) => o.group ?? "")));
  return keys.map((k) => (
    <optgroup key={k} label={names.get(k) ?? "Other"}>
      {opts.filter((o) => (o.group ?? "") === k).map((o) => <option key={o.value} value={o.value}>{o.label}</option>)}
    </optgroup>
  ));
}

export interface FieldDef {
  key: string;
  label: string;
  type: "text" | "textarea" | "number" | "checkbox" | "select" | "file" | "url" | "video";
  options?: { value: string; label: string; group?: string }[];
  uploadFolder?: string; // for type "file" / "video": upload then store URL
  required?: boolean;
  /** select only: adds a blank "None" choice and starts empty */
  optional?: boolean;
  help?: string;
}

interface Item extends Record<string, unknown> {
  id: string;
  isPremium?: boolean;
}

export function ContentManager({
  type,
  fields,
  titleKey = "title",
  parentLabel,
  parentOptions,
  parentField,
  emptyHint,
  fixed,
  onChanged,
  subtitleKey,
}: {
  type: string; // API type slug
  fields: FieldDef[];
  titleKey?: string;
  parentLabel?: string;
  parentOptions?: { value: string; label: string; group?: string }[];
  parentField?: string;
  emptyHint: string;
  /** values merged into every create and used to filter the list (e.g. { kind: "SOLUTION" }) */
  fixed?: Record<string, string>;
  /** called after an item was created, changed or deleted, so sibling pickers can refresh */
  onChanged?: () => void;
  /** a second line under each item's title */
  subtitleKey?: string;
}) {
  const [parentId, setParentId] = useState("");
  const [items, setItems] = useState<Item[] | null>(null);
  const [editing, setEditing] = useState<Item | "new" | null>(null);
  const [form, setForm] = useState<Record<string, unknown>>({});
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (parentOptions?.length && !parentId) setParentId(parentOptions[0].value);
  }, [parentOptions, parentId]);

  // `fixed` is usually an inline object; key it by value so a new object each render does not refetch forever.
  const fixedKey = JSON.stringify(fixed ?? {});
  const query = useMemo(() => {
    const qs = new URLSearchParams();
    if (parentId) qs.set("parentId", parentId);
    for (const [k, v] of Object.entries(JSON.parse(fixedKey) as Record<string, string>)) qs.set(k, v);
    const str = qs.toString();
    return str ? `?${str}` : "";
  }, [parentId, fixedKey]);

  const load = useCallback(() => {
    if (parentOptions && !parentId) return;
    setItems(null);
    fetch(`/api/admin/content/${type}${query}`, { cache: "no-store" })
      .then((r) => r.json())
      .then((d: { items: Item[] }) => setItems(d.items ?? []))
      .catch(() => setItems([]));
  }, [type, query, parentOptions, parentId]);

  useEffect(() => {
    void load();
  }, [load]);

  const openEditor = (item: Item | "new") => {
    setError(null);
    setEditing(item);
    if (item === "new") {
      // A <select> shows its first option, so the form state must start there too,
      // otherwise the value is never sent and the API reports a validation error.
      const defaults: Record<string, unknown> = {};
      for (const f of fields) {
        if (f.type === "select" && !f.optional && f.options?.[0]) defaults[f.key] = f.options[0].value;
      }
      setForm(defaults);
    } else {
      setForm({ ...item });
    }
  };

  const uploadFile = async (file: File, folder: string): Promise<string> => {
    const fd = new FormData();
    fd.set("file", file);
    fd.set("folder", folder);
    const res = await fetch("/api/admin/upload", { method: "POST", body: fd });
    if (res.status === 413) {
      throw new Error("That file is bigger than this host accepts in one request (about 4 MB). Host it elsewhere (YouTube, Vimeo, Drive) and paste the link instead.");
    }
    const body = (await res.json().catch(() => ({}))) as { url?: string; error?: string };
    if (!res.ok || !body.url) throw new Error(body.error ?? "Upload failed");
    return body.url;
  };

  const save = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const payload: Record<string, unknown> = {};
      for (const f of fields) {
        let v = form[f.key];
        if (f.type === "number" && v !== undefined && v !== "") v = Number(v);
        if (f.type === "checkbox") v = Boolean(v);
        if (v !== undefined && v !== "") payload[f.key] = v;
      }
      if (parentField && parentId) payload[parentField] = parentId;
      if (editing === "new") Object.assign(payload, fixed ?? {});

      const isNew = editing === "new";
      const url = isNew
        ? `/api/admin/content/${type}`
        : `/api/admin/content/${type}/${(editing as Item).id}`;
      const res = await fetch(url, {
        method: isNew ? "POST" : "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (!res.ok) {
        const body = (await res.json().catch(() => ({}))) as {
          error?: string;
          details?: { fieldErrors?: Record<string, string[]> };
        };
        const fe = Object.entries(body.details?.fieldErrors ?? {})
          .map(([k, v]) => `${k}: ${v.join(", ")}`)
          .join("; ");
        throw new Error(fe ? `${body.error ?? "Save failed"} (${fe})` : (body.error ?? "Save failed"));
      }
      setEditing(null);
      load();
      onChanged?.();
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  };

  const remove = async (item: Item) => {
    if (!window.confirm(`Delete "${String(item[titleKey] ?? item.id)}"? This cannot be undone.`)) return;
    const res = await fetch(`/api/admin/content/${type}/${item.id}`, { method: "DELETE" });
    if (!res.ok) {
      const body = (await res.json().catch(() => ({}))) as { error?: string };
      window.alert(body.error ?? "Could not delete.");
      return;
    }
    load();
    onChanged?.();
  };

  return (
    <div>
      <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
        {parentOptions ? (
          <div className="flex items-center gap-2">
            <span className="text-sm text-text-muted">{parentLabel}:</span>
            <Select value={parentId} onChange={(e) => setParentId(e.target.value)} className="w-72" aria-label={parentLabel}>
              {renderOptions(parentOptions)}
            </Select>
          </div>
        ) : (
          <span />
        )}
        <Button onClick={() => openEditor("new")} disabled={Boolean(parentOptions && !parentId)}>
          <Plus className="h-4 w-4" aria-hidden /> Add
        </Button>
      </div>

      {parentOptions && parentOptions.length === 0 ? (
        <EmptyState title="Nothing to attach to yet" description={emptyHint} />
      ) : items === null ? (
        <LoadingSpinner />
      ) : items.length === 0 ? (
        <EmptyState title="No items yet" description={emptyHint} />
      ) : (
        <div className="space-y-2">
          {items.map((item) => (
            <div key={item.id} className="flex items-center justify-between gap-3 rounded-card border border-border bg-surface p-3.5">
              <div className="flex min-w-0 items-center gap-2">
                <div className="min-w-0">
                  <p className="truncate text-sm font-medium text-text-primary">
                    {String(item[titleKey] ?? item.front ?? item.id)}
                  </p>
                  {subtitleKey && item[subtitleKey] ? (
                    <p className="truncate text-xs text-text-muted">{String(item[subtitleKey])}</p>
                  ) : null}
                </div>
                {item.isPremium && <Badge variant="premium">Pro</Badge>}
              </div>
              <div className="flex shrink-0 gap-1">
                <Button variant="ghost" size="icon" onClick={() => openEditor(item)} aria-label="Edit">
                  <Pencil className="h-4 w-4" />
                </Button>
                <Button variant="ghost" size="icon" className="text-error" onClick={() => remove(item)} aria-label="Delete">
                  <Trash2 className="h-4 w-4" />
                </Button>
              </div>
            </div>
          ))}
        </div>
      )}

      <Dialog open={!!editing} onOpenChange={(o) => !o && setEditing(null)}>
        <DialogContent className="max-h-[85vh] overflow-y-auto">
          <DialogTitle>{editing === "new" ? "Add item" : "Edit item"}</DialogTitle>
          <form onSubmit={save} className="mt-4 space-y-4">
            {fields.map((f) => (
              <div key={f.key} className="space-y-1.5">
                {f.type !== "checkbox" && <Label htmlFor={`f-${f.key}`}>{f.label}</Label>}
                {f.type === "text" || f.type === "url" ? (
                  <Input
                    id={`f-${f.key}`}
                    value={String(form[f.key] ?? "")}
                    required={f.required}
                    onChange={(e) => setForm((p) => ({ ...p, [f.key]: e.target.value }))}
                  />
                ) : f.type === "textarea" ? (
                  <Textarea
                    id={`f-${f.key}`}
                    value={String(form[f.key] ?? "")}
                    onChange={(e) => setForm((p) => ({ ...p, [f.key]: e.target.value }))}
                  />
                ) : f.type === "number" ? (
                  <Input
                    id={`f-${f.key}`}
                    type="number"
                    value={String(form[f.key] ?? "")}
                    onChange={(e) => setForm((p) => ({ ...p, [f.key]: e.target.value }))}
                  />
                ) : f.type === "select" ? (
                  <Select
                    id={`f-${f.key}`}
                    value={String(form[f.key] ?? (f.optional ? "" : f.options?.[0]?.value) ?? "")}
                    onChange={(e) => setForm((p) => ({ ...p, [f.key]: e.target.value }))}
                  >
                    {f.optional && <option value="">None</option>}
                    {renderOptions(f.options)}
                  </Select>
                ) : f.type === "checkbox" ? (
                  <label className="flex items-center gap-2 text-sm text-text-primary">
                    <input
                      type="checkbox"
                      checked={Boolean(form[f.key])}
                      onChange={(e) => setForm((p) => ({ ...p, [f.key]: e.target.checked }))}
                      className="accent-[#4C6F60]"
                    />
                    {f.label}
                  </label>
                ) : f.type === "video" ? (
                  <div className="space-y-2">
                    <Input
                      id={`f-${f.key}`}
                      value={String(form[f.key] ?? "")}
                      required={f.required}
                      placeholder="Paste a YouTube, Vimeo, Loom or Google Drive link"
                      onChange={(e) => setForm((p) => ({ ...p, [f.key]: e.target.value }))}
                    />
                    <div className="flex flex-wrap items-center gap-2 text-xs text-text-muted">
                      <span>or upload a short clip (mp4, webm):</span>
                      <Input
                        type="file"
                        accept="video/mp4,video/webm,video/quicktime"
                        className="h-9 w-auto max-w-[16rem] text-xs"
                        onChange={async (e) => {
                          const file = e.target.files?.[0];
                          if (!file) return;
                          setError(null);
                          try {
                            const url = await uploadFile(file, f.uploadFolder ?? "videos");
                            setForm((p) => ({ ...p, [f.key]: url }));
                          } catch (err) {
                            setError((err as Error).message);
                          }
                        }}
                      />
                    </div>
                  </div>
                ) : f.type === "file" ? (
                  <div className="flex items-center gap-2">
                    <Input
                      id={`f-${f.key}`}
                      type="file"
                      onChange={async (e) => {
                        const file = e.target.files?.[0];
                        if (!file) return;
                        try {
                          const url = await uploadFile(file, f.uploadFolder ?? "content");
                          setForm((p) => ({ ...p, [f.key]: url }));
                        } catch (err) {
                          setError((err as Error).message);
                        }
                      }}
                    />
                    {form[f.key] ? <Badge variant="success"><Upload className="h-3 w-3" /> Uploaded</Badge> : null}
                  </div>
                ) : null}
                {f.help && <p className="text-xs text-text-muted">{f.help}</p>}
              </div>
            ))}
            {error && <p className="text-sm text-error" role="alert">{error}</p>}
            <Button type="submit" loading={busy} className="w-full">
              Save
            </Button>
          </form>
        </DialogContent>
      </Dialog>
    </div>
  );
}
