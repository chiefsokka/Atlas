"use client";

import { useEffect, useRef, useState } from "react";
import { startCompass, type CompassHandle, type FrameState } from "@/components/marketing/compass/compass-scene";

const STEPS = [
  ["SESSION OPENED", "Signing you in"],
  ["CHARTING YOUR SUBJECTS", "MYP year, subjects and target grades"],
  ["STOCKING THE QUESTION BANK", "Exam-style questions and mark schemes"],
  ["SHUFFLING FLASHCARDS", "Spaced-repetition decks"],
  ["WAKING PIP", "Mark schemes and criteria loaded"],
  ["PLOTTING YOUR STUDY PLAN", "Your week, built around your goals"],
  ["DASHBOARD READY", "Everything is in place"],
];
const GLYPHS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/";

/**
 * First sign-in: "Atlas is building your dashboard". The compass from the landing page assembles out of the fog
 * while each part of the account is prepared, then the dashboard is revealed. Purely visual.
 * Falls back (via onUnsupported) to the older 2D map loader when WebGL is unavailable.
 */
export function DashboardAssembly({ name, onDone, onUnsupported }: { name: string; onDone: () => void; onUnsupported: () => void }) {
  const canvas = useRef<HTMLCanvasElement>(null), line = useRef<HTMLSpanElement>(null), sub = useRef<HTMLSpanElement>(null), bar = useRef<HTMLElement>(null), pct = useRef<HTMLSpanElement>(null);
  const [phase, setPhase] = useState<"play" | "welcome" | "out">("play");
  const handle = useRef<CompassHandle | null>(null);
  const done = useRef(onDone); done.current = onDone;
  const unsupported = useRef(onUnsupported); unsupported.current = onUnsupported;

  useEffect(() => {
    const cvs = canvas.current; if (!cvs) return;
    let gl = false; try { gl = !!document.createElement("canvas").getContext("webgl2"); } catch { gl = false; }
    if (!gl) { unsupported.current(); return; }
    let dead = false, step = -1, ended = false, iv = 0;
    const timers: number[] = [];
    const scramble = (el: HTMLElement, text: string) => {
      const t0 = performance.now(); window.clearInterval(iv);
      iv = window.setInterval(() => { const k = Math.min(1, (performance.now() - t0) / 380); el.textContent = k >= 1 ? text : text.split("").map((ch, i) => (ch === " " || i < k * text.length ? ch : GLYPHS[(Math.random() * GLYPHS.length) | 0])).join(""); if (k >= 1) window.clearInterval(iv); }, 34);
    };
    const end = () => {
      if (ended) return; ended = true; setPhase("welcome");
      timers.push(window.setTimeout(() => setPhase("out"), 2300), window.setTimeout(() => done.current(), 3000));
    };
    const onFrame = (s: FrameState) => {
      const k = Math.min(STEPS.length - 1, Math.floor(s.intro * STEPS.length));
      if (k !== step) { step = k; if (line.current) scramble(line.current, STEPS[k][0]); if (sub.current) sub.current.textContent = STEPS[k][1]; }
      if (bar.current) bar.current.style.transform = `scaleX(${s.intro})`;
      if (pct.current) pct.current.textContent = `${Math.round(s.intro * 100)}%`;
      if (s.intro >= 1) end();
    };
    startCompass(cvs, onFrame, () => 0, undefined, true).then((h) => { if (dead) { h.stop(); return; } handle.current = h; }).catch(() => unsupported.current());
    timers.push(window.setTimeout(() => { if (!handle.current && !dead) unsupported.current(); }, 12000));   // never leave a new user stuck on a loader
    return () => { dead = true; window.clearInterval(iv); timers.forEach((t) => window.clearTimeout(t)); handle.current?.stop(); handle.current = null; };
  }, []);

  return (
    <div className="da" data-phase={phase} data-first-run role="dialog" aria-modal="true" aria-label="Setting up Atlas" aria-live="polite">
      <canvas ref={canvas} className="da-canvas" aria-hidden />
      <div className="da-top"><span className="da-brand">Atlas</span><span ref={pct} className="da-pct" aria-hidden>0%</span></div>
      <div className="da-log" aria-hidden>
        <p><span ref={line} /></p><p className="da-sub"><span ref={sub} /></p>
        <div className="da-bar"><i ref={bar} /></div>
      </div>
      <div className="da-welcome fr-title" aria-hidden={phase === "play"}>
        <p>ATLAS / 00 <span>Your dashboard is ready</span></p>
        <h1>{name ? <>Welcome, <em>{name}</em>.</> : <>Welcome to <em>Atlas</em>.</>}</h1>
      </div>
      <button type="button" className="da-skip" onClick={() => { if (phase === "play") handle.current?.skipIntro(); else done.current(); }}>Skip</button>
    </div>
  );
}
