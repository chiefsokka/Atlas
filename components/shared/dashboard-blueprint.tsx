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
  { at: 1700, t: "Your panel", d: "Welcome, streak, level and the day's numbers" },
  { at: 3000, t: "Today's route", d: "A plan you can tick off" },
  { at: 3900, t: "Subjects and tools", d: "Targets pinned to each one" },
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

  // Geometry mirrors the real Today page (components/student/dash/today-view.tsx inside the portal shell), in viewport pixels:
  // rail 64/88px, floating top bar, main column max 1100 wide, hero panel, a four-number strip, then route/subjects beside the aside.
  const L = useMemo(() => {
    const { w: W, h: H } = vp;
    const lg = W >= 1024, railW = lg ? 88 : 64;
    const avail = W - railW, pad = W >= 1024 ? 32 : W >= 768 ? 24 : 12;
    const cw = Math.max(240, Math.min(1100, Math.min(1280, avail) - pad * 2));
    const x0 = railW + (avail - cw) / 2, cwFit = cw;
    const y0 = lg ? 92 : 80;
    const wide = cw >= 900;
    const cols4 = cw >= 640;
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

    // ── hero panel: greeting + route ring, then the strip of four numbers ──
    const strip = y0 + (cols4 ? 177 : 150);
    const heroH = cols4 ? 316 : 150 + 2 * 112;
    add(roughRect(x0, y0, cw, heroH, 28, 30), 2.0, 1.1); add(roughRect(x0 + 1, y0 + 1, cw, heroH, 28, 31), 2.2, 1.0, true);
    add(roughRect(x0 + cw - 40 - 72, y0 + 38, 72, 72, 36, 32), 2.9, 0.7);              // route ring
    add(roughLine(x0 + 8, strip, x0 + cw - 8, strip, 33), 3.0, 0.6, true);
    const cells = cols4 ? 4 : 2, cellW = cw / cells;
    for (let c = 1; c < cells; c++) add(roughLine(x0 + cellW * c, strip + 4, x0 + cellW * c, y0 + heroH - 4, 34 + c), 3.1, 0.5, true);
    if (!cols4) add(roughLine(x0 + 8, strip + 112, x0 + cw - 8, strip + 112, 38), 3.2, 0.5, true);
    for (let c = 0; c < (cols4 ? 4 : 4); c++) {
      const cx = x0 + (c % cells) * cellW + 40, cy = strip + (cols4 ? 0 : Math.floor(c / 2) * 112);
      if (c > 0) add(roughLine(cx, cy + 66, cx + 56, cy + 66, 40 + c), 3.2 + c * 0.1, 0.4);   // numeral placeholder
      add(roughLine(cx, cy + 90, cx + Math.min(120, cellW - 80), cy + 90, 44 + c), 3.4 + c * 0.1, 0.45, true);  // caption
    }
    for (let i = 0; i < 7; i++) add(roughLine(x0 + 40 + i * 19, strip + 80, x0 + 40 + i * 19 + 14, strip + 80, 50 + i), 3.5 + i * 0.04, 0.2);  // streak bars

    // ── Pip's fun fact ──
    const fy = y0 + heroH + 20;
    add(roughRect(x0, fy, cw, 92, 22, 60), 3.4, 0.9); add(roughRect(x0 + 1, fy + 1, cw, 92, 22, 61), 3.6, 0.8, true);
    add(roughLine(x0 + 24, fy + 52, x0 + cw - 90, fy + 52, 62), 3.8, 0.5, true); add(roughLine(x0 + 24, fy + 72, x0 + cw * 0.55, fy + 72, 63), 3.9, 0.5, true);

    // ── two columns: route + subjects, beside level / advice / jump links ──
    const gy = fy + 92 + 40;
    const mainW = wide ? cw - 340 - 48 : cw;
    const sec = (y: number, w: number, seed: number, d: number) => add(roughLine(x0 + 190, y + 6, x0 + w, y + 6, seed), d, 0.6, true);
    sec(gy, mainW, 70, 3.9);
    add(roughRect(x0, gy + 40, mainW, 72, 18, 71), 4.0, 0.8, true);                          // "nothing planned yet" / first stops
    add(roughLine(x0 + 24, gy + 76, x0 + Math.min(mainW - 40, 300), gy + 76, 72), 4.2, 0.5, true);
    const sy = gy + 112 + 52;
    sec(sy, mainW, 73, 4.2);
    const two = mainW >= 560, cardW = two ? (mainW - 12) / 2 : mainW;
    for (let i = 0; i < 6; i++) {
      const cx = x0 + (two ? (i % 2) * (cardW + 12) : 0), cy = sy + 40 + (two ? Math.floor(i / 2) : i) * 94;
      if (cy > H - 30) break;
      const dly = 4.3 + i * 0.07;
      add(roughRect(cx, cy, cardW, 82, 18, 80 + i), dly, 0.6);
      add(roughRect(cx + 15, cy + 28, 9, 9, 4.5, 90 + i), dly + 0.2, 0.25);
      add(roughLine(cx + 38, cy + 30, cx + Math.min(cardW - 90, 180), cy + 30, 100 + i), dly + 0.25, 0.4, true);
      add(roughLine(cx + 38, cy + 52, cx + Math.min(cardW - 130, 120), cy + 52, 110 + i), dly + 0.3, 0.4, true);
      add(roughLine(cx + cardW - 58, cy + 38, cx + cardW - 24, cy + 38, 120 + i), dly + 0.3, 0.3);
      add(roughLine(cx + 1, cy + 80, cx + cardW * 0.6, cy + 80, 130 + i), dly + 0.35, 0.5, true);
    }
    if (wide) {
      const ax = x0 + cw - 340;
      add(roughRect(ax, gy, 340, 98, 20, 140), 4.0, 0.8); add(roughRect(ax + 18, gy + 17, 64, 64, 32, 141), 4.2, 0.6);
      add(roughLine(ax + 100, gy + 38, ax + 250, gy + 38, 142), 4.3, 0.4, true); add(roughLine(ax + 100, gy + 62, ax + 300, gy + 62, 143), 4.4, 0.4, true);
      add(roughRect(ax, gy + 122, 340, 112, 18, 144), 4.3, 0.8); add(roughRect(ax + 18, gy + 144, 18, 18, 9, 145), 4.5, 0.3);
      [168, 190, 212].forEach((o, i) => add(roughLine(ax + 52, gy + o, ax + 322 - i * 60, gy + o, 146 + i), 4.5 + i * 0.08, 0.4, true));
      add(roughLine(ax, gy + 262, ax + 80, gy + 262, 150), 4.5, 0.4); add(roughLine(ax + 96, gy + 262, ax + 340, gy + 262, 151), 4.55, 0.4, true);
      [0, 1, 2, 3].forEach((i) => {
        const jy = gy + 284 + i * 62;
        add(roughLine(ax, jy, ax + 340, jy, 152 + i), 4.6 + i * 0.05, 0.4, true);
        add(roughLine(ax + 4, jy + 24, ax + 130, jy + 24, 156 + i), 4.65 + i * 0.05, 0.35); add(roughLine(ax + 4, jy + 44, ax + 200, jy + 44, 160 + i), 4.7 + i * 0.05, 0.35, true);
      });
    }
    const tagsRight = x0 + cwFit + 150 < W;
    const tags = tagsRight ? [
      { n: "01", t: "YOUR PANEL", y: y0 + 60, d: 3.1 }, { n: "02", t: "DAILY FACT", y: fy + 46, d: 3.6 }, { n: "03", t: "YOUR LEVEL", y: gy + 48, d: 4.2 }, { n: "04", t: "TODAY'S ROUTE", y: gy + 78, d: 4.2 },
    ] : [];
    tags.forEach((g, i) => add(roughLine(x0 + cwFit + 6, g.y, x0 + cwFit + 34, g.y, 170 + i), g.d, 0.35));
    return { x0, cwFit, tags, items, y0, strip, cols4, cells, cellW, fy, gy, sy, mainW, wide, two, cardW };
  }, [vp]);

  const s = STEPS[step];
  const greeting = name ? `Welcome, ${name}.` : "Welcome to Atlas.";
  const date = useMemo(() => new Date().toLocaleDateString("en-GB", { weekday: "long", day: "numeric", month: "long" }).toUpperCase(), []);
  const { x0, cwFit, tags, items, y0, strip, cells, cellW, cols4, fy, gy, sy, wide, cw } = { ...L, cw: L.cwFit };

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
          <text x={x0 + 40} y={y0 + 50} className="bp-date" style={{ animationDelay: "2.2s" }}>{date}</text>
          <text x={x0 + 40} y={y0 + 108} className="bp-write" style={{ fontSize: Math.min(52, Math.max(30, cw / 14)) }}>{greeting}</text>
          <text x={x0 + cw - 40 - 36} y={y0 + 78} textAnchor="middle" className="bp-date" style={{ animationDelay: "3.0s" }}>0/0</text>
          <text x={x0 + 40} y={strip + 28} className="bp-date" style={{ animationDelay: "3.3s" }}>STREAK</text>
          <text x={x0 + 40} y={strip + 62} className="bp-write num" style={{ animationDelay: "3s", fontSize: 48 }}>1</text>
          <text x={x0 + 40 + 44} y={strip + 62} className="bp-date" style={{ animationDelay: "3.5s" }}>DAY</text>
          {["ASCENT", "TODAY", "DUE SOON"].map((t, i) => (
            <text key={t} x={x0 + ((i + 1) % cells) * cellW + 40} y={strip + (cols4 ? 28 : Math.floor((i + 1) / 2) * 112 + 28)} className="bp-date" style={{ animationDelay: `${3.4 + i * 0.1}s` }}>{t}</text>
          ))}
          {tags.map((g) => (<text key={g.n} x={x0 + cwFit + 42} y={g.y + 4} className="bp-date tag" style={{ animationDelay: `${g.d + 0.25}s` }}><tspan className="n">{g.n}</tspan> {g.t}</text>))}
          <text x={x0 + 24} y={fy + 36} className="bp-date" style={{ animationDelay: "3.8s" }}>PIP&apos;S FUN FACT</text>
          <text x={x0} y={gy + 10} className="bp-date" style={{ animationDelay: "4.0s" }}><tspan className="n">01</tspan>  TODAY&apos;S ROUTE</text>
          <text x={x0} y={sy + 10} className="bp-date" style={{ animationDelay: "4.3s" }}><tspan className="n">02</tspan>  YOUR SUBJECTS</text>
          {wide && <text x={x0 + cw - 340} y={gy + 266} className="bp-date" style={{ animationDelay: "4.6s" }}>JUMP TO</text>}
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
