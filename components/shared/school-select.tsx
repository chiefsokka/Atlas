"use client";

import { useEffect, useId, useMemo, useRef, useState } from "react";
import { ChevronDown, Search, Check } from "lucide-react";
import { SCHOOLS } from "@/lib/schools-data";

export type SchoolValue = { school: string; country: string | null } | null;
export const OTHER_SCHOOL = "Other";

// Solid on purpose: the site turns plain "bg-surface" panels into see-through glass, which made the text unreadable.
const SOLID: React.CSSProperties = { background: "rgb(var(--color-surface))", backdropFilter: "none", WebkitBackdropFilter: "none" };

const norm =(s: string) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();

/** Searchable drop-down of IB MYP schools. "Other" is always the first option. */
export function SchoolSelect({ value, onChange, id }: { value: SchoolValue; onChange: (v: SchoolValue) => void; id?: string }) {
  const uid = useId();
  const [open, setOpen] = useState(false);
  const [q, setQ] = useState("");
  const [active, setActive] = useState(0);
  const box = useRef<HTMLDivElement>(null);
  const input = useRef<HTMLInputElement>(null);

  const rows = useMemo(() => {
    const n = norm(q.trim());
    const hit = n ? SCHOOLS.filter(([c, s]) => norm(s).includes(n) || norm(c).includes(n)) : SCHOOLS;
    return hit;
  }, [q]);
  // option 0 is always "Other"
  const total = rows.length + 1;

  useEffect(() => {
    if (!open) return;
    const away = (e: MouseEvent) => { if (!box.current?.contains(e.target as Node)) setOpen(false); };
    document.addEventListener("mousedown", away);
    return () => document.removeEventListener("mousedown", away);
  }, [open]);
  useEffect(() => { setActive(0); }, [q, open]);
  useEffect(() => { if (open) input.current?.focus(); }, [open]);
  useEffect(() => {
    if (!open) return;
    document.getElementById(`${uid}-o${active}`)?.scrollIntoView({ block: "nearest" });
  }, [active, open, uid]);

  const pick = (i: number) => {
    if (i === 0) onChange({ school: OTHER_SCHOOL, country: null });
    else { const [c, s] = rows[i - 1]; onChange({ school: s, country: c }); }
    setOpen(false); setQ("");
  };
  const key = (e: React.KeyboardEvent) => {
    if (e.key === "ArrowDown") { e.preventDefault(); setActive((a) => Math.min(a + 1, total - 1)); }
    else if (e.key === "ArrowUp") { e.preventDefault(); setActive((a) => Math.max(a - 1, 0)); }
    else if (e.key === "Enter") { e.preventDefault(); pick(active); }
    else if (e.key === "Escape") { e.preventDefault(); setOpen(false); }
  };

  let lastCountry = "";
  return (
    <div ref={box} className="relative">
      <button
        type="button" id={id} aria-haspopup="listbox" aria-expanded={open}
        onClick={() => setOpen((o) => !o)}
        className="no-glass flex h-11 w-full items-center justify-between gap-2 rounded-btn border border-border bg-surface px-3 text-left text-base text-text-primary focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent"
        style={SOLID}
      >
        <span className={value ? "truncate" : "truncate text-text-muted"}>
          {value ? (value.country ? `${value.school} · ${value.country}` : value.school) : "Select your school"}
        </span>
        <ChevronDown className="h-4 w-4 shrink-0 text-text-muted" aria-hidden />
      </button>
      {open && (
        <div
          className="no-glass absolute z-50 mt-1 w-full overflow-hidden rounded-card border border-border bg-surface shadow-lg"
          // solid on purpose: the site turns plain "bg-surface" panels into see-through glass, which made the list unreadable
          style={{ background: "rgb(var(--color-surface))", backdropFilter: "none", WebkitBackdropFilter: "none" }}
        >
          <div className="flex items-center gap-2 border-b border-border px-3">
            <Search className="h-4 w-4 text-text-muted" aria-hidden />
            <input
              ref={input} value={q} onChange={(e) => setQ(e.target.value)} onKeyDown={key}
              placeholder="Search school or country"
              role="combobox" aria-expanded aria-controls={`${uid}-list`} aria-activedescendant={`${uid}-o${active}`}
              className="h-11 w-full bg-transparent text-base text-text-primary outline-none placeholder:text-text-muted"
            />
          </div>
          <ul id={`${uid}-list`} role="listbox" className="max-h-64 overflow-y-auto overscroll-contain py-1">
            <li
              id={`${uid}-o0`} role="option" aria-selected={value?.school === OTHER_SCHOOL}
              onMouseEnter={() => setActive(0)} onMouseDown={(e) => { e.preventDefault(); pick(0); }}
              className="flex cursor-pointer items-center justify-between gap-2 px-3 py-2 text-sm font-medium text-text-primary"
              style={{ background: active === 0 ? "rgb(var(--color-surface-alt))" : "rgb(var(--color-surface))" }}
            >
              <span>Other <span className="font-normal text-text-muted">(my school isn&apos;t listed)</span></span>
              {value?.school === OTHER_SCHOOL && <Check className="h-4 w-4 text-accent" aria-hidden />}
            </li>
            {rows.length === 0 && <li className="px-3 py-3 text-sm text-text-muted">No match. Choose &ldquo;Other&rdquo; above.</li>}
            {rows.map(([c, s], i) => {
              const head = c !== lastCountry; lastCountry = c;
              const sel = value?.school === s && value.country === c;
              return (
                <li key={`${c}-${s}`} role="presentation">
                  {head && <div className="px-3 pb-1 pt-2 text-[11px] font-semibold uppercase tracking-wide text-text-muted">{c}</div>}
                  <div
                    id={`${uid}-o${i + 1}`} role="option" aria-selected={sel}
                    onMouseEnter={() => setActive(i + 1)} onMouseDown={(e) => { e.preventDefault(); pick(i + 1); }}
                    className="flex cursor-pointer items-center justify-between gap-2 px-3 py-2 text-sm text-text-body"
                    style={{ background: active === i + 1 ? "rgb(var(--color-surface-alt))" : "rgb(var(--color-surface))" }}
                  >
                    <span className="min-w-0 truncate">{s}</span>
                    {sel && <Check className="h-4 w-4 shrink-0 text-accent" aria-hidden />}
                  </div>
                </li>
              );
            })}
          </ul>
        </div>
      )}
    </div>
  );
}
