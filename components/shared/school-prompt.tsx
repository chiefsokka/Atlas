"use client";

import { useEffect, useState } from "react";
import { usePathname } from "next/navigation";
import { useSession } from "next-auth/react";
import { School } from "lucide-react";
import { ASK_KEY } from "@/lib/perf-mode";
import { SchoolSelect, type SchoolValue } from "@/components/shared/school-select";

const SKIP_KEY = "atlas-school-skip";

/**
 * Asked at login for students who haven't said which school they attend.
 * Waits for the performance-mode pop-up and the first-run chooser so overlays never stack.
 * "Not now" hides it for this browser session only; it asks again next login.
 */
export function SchoolPrompt() {
  const path = usePathname() ?? "";
  const { data: session } = useSession();
  const [open, setOpen] = useState(false);
  const [val, setVal] = useState<SchoolValue>(null);
  const [saving, setSaving] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  const isStudent = session?.user?.role === "STUDENT";
  useEffect(() => {
    if (!isStudent || !path.startsWith("/student")) return;
    try { if (sessionStorage.getItem(SKIP_KEY) === "1") return; } catch {}
    let cancelled = false;
    let timer = 0;
    (async () => {
      const r = await fetch("/api/account").catch(() => null);
      const b = r && r.ok ? ((await r.json().catch(() => null)) as { me?: { school?: string | null } } | null) : null;
      if (cancelled || !b?.me || b.me.school) return;
      timer = window.setInterval(() => {
        let busy = false;
        try { busy = localStorage.getItem("atlas-first-run") === "1" || localStorage.getItem(ASK_KEY) === "1"; } catch {}
        const overlay = document.querySelector(".fr-title, [data-first-run], .mode-scrim");
        if (!busy && !overlay) { window.clearInterval(timer); setOpen(true); }
      }, 600);
    })();
    return () => { cancelled = true; window.clearInterval(timer); };
  }, [isStudent, path]);

  const save = async () => {
    if (!val) { setErr("Pick your school, or choose Other."); return; }
    setSaving(true); setErr(null);
    const r = await fetch("/api/account", { method: "PATCH", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ school: val.school, schoolCountry: val.country }) }).catch(() => null);
    setSaving(false);
    if (!r || !r.ok) { setErr("Couldn't save. Try again."); return; }
    setOpen(false);
  };
  const skip = () => { try { sessionStorage.setItem(SKIP_KEY, "1"); } catch {} setOpen(false); };

  if (!open) return null;
  return (
    <div className="mode-scrim" role="dialog" aria-modal="true" aria-labelledby="school-title">
      <div className="mode-card mode-card-dark" style={{ overflow: "visible" }}>
        <School className="mb-2 h-6 w-6 text-accent" aria-hidden />
        <h2 id="school-title" className="mode-title">Which school are you at?</h2>
        <p className="mode-sub">This only tells us which schools use Atlas. It doesn&apos;t join you to a school account.</p>
        <div className="mt-4 text-left">
          <SchoolSelect value={val} onChange={(v) => { setVal(v); setErr(null); }} />
          {err && <p className="mt-2 text-sm text-error" role="alert">{err}</p>}
        </div>
        <div className="mt-5 flex flex-col gap-2 sm:flex-row-reverse">
          <button type="button" onClick={save} disabled={saving} className="h-11 flex-1 rounded-btn bg-accent px-4 text-sm font-medium text-white disabled:opacity-60">
            {saving ? "Saving…" : "Save"}
          </button>
          <button type="button" onClick={skip} className="h-11 flex-1 rounded-btn px-4 text-sm text-text-muted hover:text-text-primary">Not now</button>
        </div>
      </div>
    </div>
  );
}
