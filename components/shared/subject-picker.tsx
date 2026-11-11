"use client";

import { useMemo, useState } from "react";
import { Check, Search } from "lucide-react";
import { cn } from "@/lib/utils";
import { subjectColor } from "@/lib/subject-color";
import { MYP_GROUPS } from "@/lib/myp-subjects";

export interface PickerSubject {
  id: string;
  name: string;
  group: string;
  color: string;
}

export const MAX_SUBJECTS = 6;

/**
 * Choose the subjects you actually take, grouped by the eight MYP subject groups.
 * Shared by onboarding and the profile page.
 */
export function SubjectPicker({
  subjects,
  selected,
  onToggle,
  max = MAX_SUBJECTS,
}: {
  subjects: PickerSubject[];
  selected: string[];
  onToggle: (id: string) => void;
  max?: number;
}) {
  const [q, setQ] = useState("");
  const query = q.trim().toLowerCase();

  const groups = useMemo(
    () =>
      MYP_GROUPS.map((g) => ({
        ...g,
        items: subjects.filter(
          (s) => s.group === g.key && (!query || s.name.toLowerCase().includes(query) || g.name.toLowerCase().includes(query))
        ),
      })).filter((g) => g.items.length > 0),
    [subjects, query]
  );

  // Subjects whose group is not in the catalogue (added by an admin) still show up.
  const known = new Set(MYP_GROUPS.map((g) => g.key));
  const extra = subjects.filter((s) => !known.has(s.group) && (!query || s.name.toLowerCase().includes(query)));

  const full = selected.length >= max;

  const chip = (s: PickerSubject) => {
    const on = selected.includes(s.id);
    const blocked = !on && full;
    return (
      <button
        key={s.id}
        type="button"
        onClick={() => onToggle(s.id)}
        aria-pressed={on}
        disabled={blocked}
        className={cn(
          "flex items-center gap-3 rounded-card border px-3.5 py-3 text-left text-sm transition-colors",
          on ? "border-accent bg-accent-light/60 text-text-primary" : "border-border bg-surface text-text-body hover:border-accent/50",
          blocked && "cursor-not-allowed opacity-40"
        )}
      >
        <span className="clip-tab h-3 w-5 shrink-0" style={{ backgroundColor: subjectColor(s.color) }} aria-hidden />
        <span className="flex-1 font-medium">{s.name}</span>
        {on && <Check className="h-4 w-4 text-accent" aria-hidden />}
      </button>
    );
  };

  return (
    <div>
      <div className="sticky top-[var(--portal-top)] z-10 -mx-1 mb-4 flex items-center gap-3 rounded-3xl bg-bg/80 px-3 py-2 backdrop-blur">
        <div className="relative flex-1">
          <Search className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-text-muted" aria-hidden />
          <input
            type="search"
            value={q}
            onChange={(e) => setQ(e.target.value)}
            placeholder="Search subjects, e.g. History, French, Music"
            aria-label="Search subjects"
            className="h-10 w-full rounded-btn border border-border bg-surface pl-9 pr-3 text-sm outline-none focus:border-accent"
          />
        </div>
        <span className={cn("shrink-0 font-mono text-sm", full ? "text-warning" : "text-text-muted")} aria-live="polite">
          {selected.length}/{max}
        </span>
      </div>

      <div className="space-y-7">
        {groups.map((g) => (
          <section key={g.key} aria-labelledby={`grp-${g.key}`}>
            <div className="mb-2.5 flex items-baseline justify-between gap-3">
              <h2 id={`grp-${g.key}`} className="font-display text-xl text-text-primary">{g.name}</h2>
              <p className="hidden text-xs text-text-muted sm:block">{g.blurb}</p>
            </div>
            <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">{g.items.map(chip)}</div>
          </section>
        ))}
        {extra.length > 0 && (
          <section>
            <h2 className="mb-2.5 font-display text-xl text-text-primary">Other</h2>
            <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">{extra.map(chip)}</div>
          </section>
        )}
        {groups.length === 0 && extra.length === 0 && (
          <p className="py-8 text-center text-sm text-text-muted">No subject matches &ldquo;{q}&rdquo;.</p>
        )}
      </div>
      {full && <p className="mt-4 text-xs text-warning">You have picked the maximum of {max}. Remove one to add another.</p>}
    </div>
  );
}
