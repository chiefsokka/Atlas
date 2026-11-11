"use client";

import { useCallback, useEffect, useState } from "react";
import { Lock, LockOpen } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Select } from "@/components/ui/input";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { Badge } from "@/components/ui/badge";
import { cn } from "@/lib/utils";

const TYPES = [
  { value: "lessons", label: "Lessons" },
  { value: "questions", label: "Topical Questions" },
  { value: "past-papers", label: "Past Papers" },
  { value: "decks", label: "Flashcard Decks" },
  { value: "books", label: "Books" },
];

interface Item { id: string; title?: string; isPremium: boolean }

/** Per-item Free ↔ Pro toggles across all content types. */
export default function PaywallAdminPage() {
  const [type, setType] = useState(TYPES[0].value);
  const [items, setItems] = useState<Item[] | null>(null);

  const load = useCallback(() => {
    setItems(null);
    fetch(`/api/admin/content/${type}`)
      .then((r) => r.json())
      .then((d: { items: Item[] }) => setItems(d.items ?? []))
      .catch(() => setItems([]));
  }, [type]);

  useEffect(() => {
    void load();
  }, [load]);

  const toggle = async (item: Item) => {
    // Optimistic toggle.
    setItems((prev) => prev!.map((i) => (i.id === item.id ? { ...i, isPremium: !i.isPremium } : i)));
    const res = await fetch(`/api/admin/content/${type}/${item.id}`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ isPremium: !item.isPremium }),
    });
    if (!res.ok) load(); // revert on failure
  };

  return (
    <div>
      <PageHeader
        title="Pro content"
        description="Mark resources as Pro-only. Pro-only items need the Pro plan for their subject; everything else stays open to every student. (Question limits are set by plan: Free 25, Plus 200 per subject.)"
        actions={
          <Select value={type} onChange={(e) => setType(e.target.value)} className="w-52" aria-label="Content type">
            {TYPES.map((t) => (
              <option key={t.value} value={t.value}>{t.label}</option>
            ))}
          </Select>
        }
      />

      {items === null ? (
        <LoadingSpinner />
      ) : items.length === 0 ? (
        <EmptyState title="No content of this type yet" description="Upload content first, then configure its paywall here." />
      ) : (
        <div className="space-y-2">
          {items.map((item) => (
            <button
              key={item.id}
              onClick={() => toggle(item)}
              className="flex w-full items-center justify-between rounded-card border border-border bg-surface p-3.5 text-left transition-colors hover:border-accent/40"
              aria-pressed={item.isPremium}
            >
              <span className="text-sm font-medium text-text-primary">{item.title ?? item.id}</span>
              <Badge variant={item.isPremium ? "premium" : "success"}>
                {item.isPremium ? (
                  <span className={cn("flex items-center gap-1")}><Lock className="h-3 w-3" /> Pro</span>
                ) : (
                  <span className="flex items-center gap-1"><LockOpen className="h-3 w-3" /> Free</span>
                )}
              </Badge>
            </button>
          ))}
        </div>
      )}
    </div>
  );
}
