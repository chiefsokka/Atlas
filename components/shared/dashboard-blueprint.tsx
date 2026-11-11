"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";

/**
 * First sign-in: Atlas sketches your dashboard by hand, floating in 3D over a ruled grid, then the camera swings in
 * until the sketch sits exactly on the real dashboard (it is drawn in viewport coordinates, laid out like the real
 * page) and dissolves into it. SVG and CSS only.
 */
const STEPS = [
  { at: 0, t: "Laying the sheet", d: "Sheet 01 · your workspace" },
  { at: 900, t: "Navigation", d: "Every tool, one rail" },
  { at: 1700, t: "Welcome", d: "Written where you'll read it" },
  { at: 3000, t: "Streak and plan", d: "Day one starts now" },
  { at: 3900, t: "Route and subjects", d: "Targets pinned to each one" },
  { at: 4700, t: "Aligning", d: "Closing on your dashboard" },
];
const T_ZOOM = 5400, T_OUT = 7700;

function rng(seed: number) { let s = seed >>> 0 || 1; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
const f = (v: number) => v.toFixed(1);
/** A hand-drawn rounded rectangle: jittered corners, a small overshoot where the pencil lifts. */
function roughRect(x: number, y: number, w: number, h: number, r: number, seed: number) {
  const j = rng(seed), n = (a = 1.6) => (j() - 0.5) * 2 * a;
  const rr = Math.min(r, w / 2, h / 2);
  const p = (px: number, py: number) => `${f(px + n())} ${f(py + n())}`;
  return `M${p(x + rr, y)} L${p(x + w - rr, y)} Q${p(x + w, y)} ${p(x + w, y + rr)} L${p(x + w, y + h - rr)} Q${p(x + w, y + h)} ${p(x + w - rr, y + h)} L${p(x + rr, y + h)} Q${p(x, y + h)} ${p(x, y + h - rr)} L${p(x, y + rr)} Q${p(x, y)} ${p(x + rr + 7, y - 1)}`;
}
function roughLine(x1: number, y1: number, x2: number, y2: number, seed: number) {
  const j = rng(seed), mx = (x1 + x2) / 2 + (j() - 0.5) * 4, my = (y1 + y2) / 2 + (j() - 0.5) * 4;
  return `M${f(x1 + (j() - 0.5) * 2)} ${f(y1 + (j() - 0.5) * 2)} Q${f(mx)} ${f(my)} ${f(x2 + (j() - 0.5) * 2)} ${f(y2 + (j() - 0.5) * 2)}`;
}

export function DashboardBlueprint({ name, onDone }: { name: string; onDone: () => void }) {
  const [step, setStep] = useState(0);
  const [phase, setPhase] = useState<"draw" | "zoom" | "out">("draw");
  const [pct, setPct] = useState(0);
  const [vp] = useState(() => ({ w: Math.max(320, window.innerWidth), h: Math.max(400, window.innerHeight) }));
  const done = useRef(onDone); done.current = onDone;
  const left = useRef(false);
  const leave = useCallback(() => { if (left.current) return; left.current = true; setPhase("out"); window.setTimeout(() => done.current(), 600); }, []);

  useEffect(() => {
    const ids: number[] = [];
    STEPS.forEach((s, i) => ids.push(window.setTimeout(() => setStep(i), s.at)));
    ids.push(window.setTimeout(() => setPhase((p) => (p === "draw" ? "zoom" : p)), T_ZOOM), window.setTimeout(leave, T_OUT));
    const t0 = performance.now();
    const iv = window.setInterval(() => setPct(Math.min(100, Math.round(((performance.now() - t0) / T_ZOOM) * 100))), 60);
    return () => { ids.forEach(clearTimeout); clearInterval(iv); };
  }, [leave]);

  const L = useMemo(() => {
    const { w: W, h: H } = vp;
    const cw = Math.min(768, W - 150), x0 = Math.max(86, (W + 88) / 2 - cw / 2), cwFit = Math.min(cw, W - x0 - 16);
    const items: { d: string; delay: number; dur: number; dim?: boolean }[] = [];
    const add = (d: string, delay: number, dur = 0.7, dim = false) => items.push({ d, delay, dur, dim });
    // the floating sheet and registration marks
    add(roughRect(2, 2, W - 4, H - 4, 14, 1), 0, 1.4, true);
    add(`M0 -14 H${W} M0 -20 V-8 M${W} -20 V-8`, 0.1, 1.2, true);
    // rail
    add(roughRect(10, 10, 56, H - 20, 28, 2), 0.35, 1.0); add(roughRect(11, 12, 56, H - 22, 28, 3), 0.55, 1.0, true);
    [85, 153, 195, 237, 307, 349, 391, 433, 475, 517, 559, 601, 645].filter((y) => y < H - 30).forEach((y, i) => add(roughRect(28, y - 10, 20, 20, 7, 10 + i), 0.9 + i * 0.07, 0.4));
    // top bar and its controls
    add(roughRect(105, 13, W - 136, 46, 23, 4), 0.7, 1.1);
    add(roughRect(W - 306, 24, 124, 24, 12, 5), 1.2, 0.45); [W - 146, W - 103, W - 60].forEach((x, i) => add(roughRect(x - 14, 23, 28, 26, 13, 6 + i), 1.3 + i * 0.07, 0.4));
    add(roughLine(130, 36, 220, 36, 9), 1.3, 0.45, true);
    // streak
    add(roughLine(x0 + cwFit - 120, 176, x0 + cwFit, 176, 20), 3.2, 0.5, true);
    // cards, laid out like the real page
    add(roughRect(x0, 200, cwFit, 92, 22, 30), 2.4, 0.9); add(roughRect(x0 + 1, 201, cwFit, 92, 22, 31), 2.6, 0.8, true);
    add(roughLine(x0 + 24, 226, x0 + 150, 226, 32), 3.0, 0.4, true); add(roughLine(x0 + 24, 250, x0 + cwFit - 80, 250, 33), 3.1, 0.5, true); add(roughLine(x0 + 24, 270, x0 + cwFit - 190, 270, 34), 3.2, 0.5, true);
    add(roughRect(x0, 323, cwFit, 98, 22, 40), 2.8, 0.9);
    add(roughRect(x0 + 14, 341, 62, 62, 31, 41), 3.2, 0.7);
    add(roughLine(x0 + 96, 360, x0 + 230, 360, 42), 3.5, 0.4, true); add(roughLine(x0 + 96, 384, x0 + 320, 384, 43), 3.6, 0.45, true);
    add(roughLine(x0 + 1, 447, x0 + 1, 487, 50), 3.5, 0.4); add(roughLine(x0 + 18, 458, x0 + cwFit - 30, 458, 51), 3.7, 0.5, true); add(roughLine(x0 + 18, 478, x0 + cwFit - 180, 478, 52), 3.8, 0.5, true);
    add(roughLine(x0, 548, x0 + 130, 548, 53), 3.9, 0.45); add(roughLine(x0, 578, x0 + cwFit, 578, 54), 4.0, 0.7, true);
    add(roughLine(x0, 600, x0 + 24, 600, 55), 4.1, 0.3); add(roughLine(x0 + 40, 600, x0 + cwFit - 60, 600, 56), 4.2, 0.5, true);
    add(roughLine(x0 + 40, 622, x0 + cwFit - 150, 622, 57), 4.3, 0.5, true);
    add(roughRect(x0, 664, 190, 70, 18, 60), 4.4, 0.5); add(roughRect(x0 + 205, 664, 190, 70, 18, 61), 4.5, 0.5); add(roughRect(x0 + 410, 664, 190, 70, 18, 62), 4.6, 0.5);
    const tagsRight = x0 + cwFit + 150 < W;
    const tags = tagsRight ? [
      { n: "01", t: "STREAK", y: 146, d: 3.1 }, { n: "02", t: "DAILY FACT", y: 246, d: 3.0 }, { n: "03", t: "YOUR LEVEL", y: 372, d: 3.4 }, { n: "04", t: "TODAY'S ROUTE", y: 590, d: 4.2 },
    ] : [];
    tags.forEach((g, i) => add(roughLine(x0 + cwFit + 6, g.y, x0 + cwFit + 34, g.y, 70 + i), g.d, 0.35));
    return { x0, cwFit, tags, items };
  }, [vp]);

  const s = STEPS[step];
  const greeting = name ? `Welcome, ${name}.` : "Welcome to Atlas.";
  const date = useMemo(() => new Date().toLocaleDateString("en-GB", { weekday: "long", day: "numeric", month: "long" }).toUpperCase(), []);
  const { x0, cwFit, tags, items } = L;

  return (
    <div className="bp" data-phase={phase} role="dialog" aria-modal="true" aria-label="Sketching your dashboard" aria-live="polite">
      <div className="bp-bg" aria-hidden />
      <div className="bp-grid" aria-hidden />
      <div className="bp-flash" aria-hidden />
      <header className="bp-top"><span>Atlas</span><span className="bp-pct">{String(pct).padStart(3, "0")}%</span></header>
      <div className="bp-stage" aria-hidden>
        <svg viewBox={`0 0 ${vp.w} ${vp.h}`} preserveAspectRatio="none">
          <g className="bp-sk">
            {items.map((p, i) => (<path key={i} d={p.d} pathLength={1} className={p.dim ? "bp-l dim" : "bp-l"} style={{ animationDelay: `${p.delay}s`, animationDuration: `${p.dur}s` }} />))}
          </g>
          <text x={x0} y="104" className="bp-date" style={{ animationDelay: "1.6s" }}>{date}</text>
          <text x={x0} y="148" className="bp-write">{greeting}</text>
          <text x={x0 + cwFit} y="152" textAnchor="end" className="bp-write num" style={{ animationDelay: "3s" }}>1</text>
          <text x={x0 + cwFit} y="174" textAnchor="end" className="bp-date" style={{ animationDelay: "3.5s" }}>DAY STREAK</text>
          {tags.map((g) => (<text key={g.n} x={x0 + cwFit + 42} y={g.y + 4} className="bp-date tag" style={{ animationDelay: `${g.d + 0.25}s` }}><tspan className="n">{g.n}</tspan> {g.t}</text>))}
          <text x={x0 + 24} y="236" className="bp-date" style={{ animationDelay: "3.0s" }}>PIP&apos;S FUN FACT</text>
          <text x={x0} y="540" className="bp-date" style={{ animationDelay: "3.9s" }}>TODAY&apos;S ROUTE</text>
        </svg>
      </div>
      <div className="bp-log" aria-hidden>
        <p key={step}><b>{String(step + 1).padStart(2, "0")}</b>{s.t}<span>{s.d}</span></p>
        <div className="bp-bar"><i style={{ transform: `scaleX(${pct / 100})` }} /></div>
      </div>
      <button type="button" className="bp-skip" onClick={leave}>Skip</button>
    </div>
  );
}
