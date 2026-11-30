"use client";

import { useEffect, useRef, useState } from "react";
import { usePathname } from "next/navigation";
import { Gauge, Sparkles } from "lucide-react";
import { ASK_KEY, perfOn, setPerf } from "@/lib/perf-mode";

const PORTALS = ["/teacher", "/admin", "/institution"];

/**
 * Asked every time someone logs in or signs up: full experience or performance mode.
 * The page behind is dimmed. Waits for the first-run theme chooser / map to finish so the two never overlap.
 */
export function ModePrompt() {
  const path = usePathname() ?? "";
  const [open, setOpen] = useState(false);
  const [perf, setP] = useState(false);
  const first = useRef<HTMLButtonElement>(null);
  const [lowEnd, setLowEnd] = useState(false);
  useEffect(() => {
    const n = navigator as Navigator & { deviceMemory?: number; connection?: { saveData?: boolean } };
    const small = matchMedia("(max-width: 700px)").matches;
    setLowEnd(Boolean(n.connection?.saveData) || (n.deviceMemory ?? 8) <= 4 || (n.hardwareConcurrency ?? 8) <= 4 || (small && (n.deviceMemory ?? 8) <= 6));
  }, []);

  useEffect(() => {
    document.documentElement.setAttribute("data-perf", perfOn() ? "on" : "off");
  }, []);

  useEffect(() => {
    let asked = false;
    try { asked = localStorage.getItem(ASK_KEY) === "1"; } catch {}
    if (!asked) return;
    if (PORTALS.some((p) => path.startsWith(p))) { try { localStorage.removeItem(ASK_KEY); } catch {} return; }
    if (!path.startsWith("/student")) return; // new accounts pass through /onboarding first
    const t = window.setInterval(() => {
      let busy = false;
      try { busy = localStorage.getItem("atlas-first-run") === "1"; } catch {}
      if (!busy && !document.querySelector(".fr-title, [data-first-run]")) { window.clearInterval(t); setP(perfOn()); setOpen(true); }
    }, 500);
    return () => window.clearInterval(t);
  }, [path]);

  useEffect(() => { if (open) first.current?.focus(); }, [open]);

  const choose = (on: boolean) => {
    setPerf(on);
    try { localStorage.removeItem(ASK_KEY); } catch {}
    setOpen(false);
  };

  if (!open) return null;
  return (
    <div className="mode-scrim" role="dialog" aria-modal="true" aria-labelledby="mode-title">
      <div className="mode-card mode-card-dark">
        <h2 id="mode-title" className="mode-title">How should Atlas feel today?</h2>
        <p className="mode-sub">Pick a mode for this session. You can change it any time from Account &amp; security.</p>
        <div className="mode-opts">
          <button ref={first} type="button" className="mode-opt" data-on={!perf} onClick={() => choose(false)}>
            <Sparkles className="h-5 w-5" aria-hidden />
            <b>Full experience</b>
            <span>Glowing beam, motion and depth. Best on a fast device.</span>
          </button>
          <button type="button" className="mode-opt" data-on={perf} onClick={() => choose(true)}>
            <Gauge className="h-5 w-5" aria-hidden />
            <b>Performance mode{lowEnd && <em className="mode-rec">Recommended for this device</em>}</b>
            <span>Static graphics, beam off, no animations. Smooth first.</span>
          </button>
        </div>
      </div>
    </div>
  );
}
