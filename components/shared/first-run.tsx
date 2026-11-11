"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { usePathname } from "next/navigation";
import { useSession } from "next-auth/react";
import { Check } from "lucide-react";
import { PALETTES } from "@/lib/themes";
import { lockScroll } from "@/lib/scroll-lock";
import { readPalette, mixRGB, type RGB } from "@/lib/palette-colors";
import { perfOn } from "@/lib/perf-mode";
import { DashboardBlueprint } from "@/components/shared/dashboard-blueprint";

/**
 * First sign-in experience for new accounts (the signup page sets `atlas-first-run`):
 *   1. "Choose how Atlas looks": a palette chooser (same bubble transition as the picker)
 *   2. a map that logs Atlas in step by step: a line travels from point to point, each stop says what is being
 *      loaded, and the camera finally pulls back to show the whole route before the portal appears.
 * Purely visual. Reads the session only for the first name; nothing is written except the local "seen" flag.
 */
const FLAG = "atlas-first-run";
const PORTALS = ["/student", "/teacher", "/institution"];

type Stage = "off" | "theme" | "build" | "map";

function flag(): string | null { try { return localStorage.getItem(FLAG); } catch { return null; } }
function clearFlag() { try { localStorage.removeItem(FLAG); } catch {} }

export function FirstRun() {
  const path = usePathname() || "";
  const { data } = useSession();
  const [stage, setStage] = useState<Stage>("off");
  const started = useRef(false);

  useEffect(() => {
    if (started.current || !PORTALS.some((p) => path.startsWith(p))) return;
    const forced = new URLSearchParams(location.search).get("firstrun") === "1";
    if (forced || flag() === "1") { started.current = true; setStage("theme"); }
  }, [path]);

  useEffect(() => {
    if (stage === "off") return;
    const release = lockScroll();
    return release;
  }, [stage]);

  if (stage === "off") return null;
  const first = (data?.user?.name || "").split(" ")[0];
  if (stage === "theme") return <ThemeWelcome onDone={() => setStage(perfOn() || matchMedia("(prefers-reduced-motion: reduce)").matches ? "map" : "build")} />;
  if (stage === "build") return <DashboardBlueprint name={first} onDone={() => { clearFlag(); setStage("off"); }} />;
  return <MapLoader name={first} onDone={() => { clearFlag(); setStage("off"); }} />;
}

/* ───────────────────────── 1. Theme chooser ───────────────────────── */

function ThemeWelcome({ onDone }: { onDone: () => void }) {
  const [id, setId] = useState<string>(() => document.documentElement.getAttribute("data-palette") || "classic");
  const choose = (pid: string, e: React.MouseEvent) => {
    const w = window as unknown as { atlasSetPalette?: (id: string, x: number, y: number) => void };
    const b = e.currentTarget.getBoundingClientRect();
    w.atlasSetPalette?.(pid, e.clientX || b.left + b.width / 2, e.clientY || b.top + b.height / 2);
    setId(pid);
  };
  return (
    <div className="fr-theme" role="dialog" aria-modal="true" aria-label="Choose your palette">
      <div className="fr-theme-card">
        <p className="fr-eyebrow">Welcome to Atlas</p>
        <h2>Choose how Atlas looks</h2>
        <p className="fr-sub">Tap a palette and the whole site re-colours. You can change it any time from the orb in the header.</p>
        <div className="fr-grid" role="radiogroup" aria-label="Palettes">
          {PALETTES.map((p) => (
            <button key={p.id} type="button" role="radio" aria-checked={id === p.id} className="fr-pal" onClick={(e) => choose(p.id, e)}>
              <span className="fr-pal-sw" style={{ background: `linear-gradient(135deg, ${p.sw[0]} 0 46%, ${p.sw[1]} 46% 74%, ${p.sw[2]} 74%)` }} aria-hidden />
              <b>{p.name}</b>
              <Check className="fr-pal-tick h-4 w-4" aria-hidden />
            </button>
          ))}
        </div>
        <button type="button" className="fx-btn fx-btn-main fr-go" onClick={onDone}>Continue</button>
      </div>
    </div>
  );
}

/* ───────────────────────── 2. The cinematic log-in ───────────────────────── */

const WW = 2000, WH = 1000;
/** Eight stops placed at random: each one a fair distance from the last and from every other, so no two runs look alike. */
function genStops(): [number, number][] {
  const out: [number, number][] = [[150 + Math.random() * 90, 330 + Math.random() * 340]];
  while (out.length < 8) {
    const q = out[out.length - 1];
    let best: [number, number] | null = null;
    for (let tries = 0; tries < 60 && !best; tries++) {
      const a = Math.random() * Math.PI * 2, d = 260 + Math.random() * 300;
      const x = q[0] + Math.cos(a) * d * 1.15, y = q[1] + Math.sin(a) * d;
      if (x < 130 || x > 1870 || y < 130 || y > 870) continue;
      if (out.every((o) => Math.hypot(o[0] - x, o[1] - y) > 250)) best = [x, y];
    }
    out.push(best || [q[0] + 220, 150 + Math.random() * 700]);
  }
  return out;
}
type P = [number, number];

function rnd(seed: number) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }

/** A lightning bolt between two points: midpoint displacement, so it forks and kinks like real electricity. */
function bolt(a: P, b: P, depth = 5, rough = 0.2, r: () => number = Math.random): P[] {
  let pts: P[] = [a, b];
  let amp = Math.hypot(b[0] - a[0], b[1] - a[1]) * rough;
  for (let d = 0; d < depth; d++) {
    const nx: P[] = [pts[0]];
    for (let i = 0; i < pts.length - 1; i++) {
      const p = pts[i], q = pts[i + 1];
      const dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy) || 1;
      const o = (r() - 0.5) * 2 * amp;
      nx.push([(p[0] + q[0]) / 2 - (dy / l) * o, (p[1] + q[1]) / 2 + (dx / l) * o], q);
    }
    pts = nx; amp *= 0.55;
  }
  return pts;
}

/** Catmull-Rom through the stops, sampled to a dense polyline (kept for reference). */
function sampleRoute(pts: P[], per = 46): P[] {
  const out: P[] = [];
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
    for (let k = 0; k < per; k++) {
      const t = k / per, t2 = t * t, t3 = t2 * t;
      out.push([
        0.5 * (2 * p1[0] + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
        0.5 * (2 * p1[1] + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3),
      ]);
    }
  }
  out.push(pts[pts.length - 1]);
  return out;
}

const GLYPHS = "01ABCDEF#%/\\<>+=*";
function decode(el: HTMLElement | null, text: string, ms: number) {
  if (!el) return;
  const t0 = performance.now();
  const step = () => {
    const k = Math.min(1, (performance.now() - t0) / ms);
    const n = Math.floor(k * text.length);
    let o = text.slice(0, n);
    for (let i = n; i < text.length; i++) o += text[i] === " " ? " " : GLYPHS[(Math.random() * GLYPHS.length) | 0];
    el.textContent = o;
    if (k < 1) requestAnimationFrame(step);
  };
  step();
}

function MapLoader({ name, onDone }: { name: string; onDone: () => void }) {
  const steps = useMemo(
    () => [
      { t: "Authenticating", d: name ? `Session opened for ${name}` : "Secure session opened" },
      { t: "Profile", d: "MYP year, subjects, target grades" },
      { t: "Question bank", d: "Exam-style questions indexed" },
      { t: "Video solutions", d: "Worked solutions linked to topics" },
      { t: "Flashcards", d: "Spaced-repetition decks prepared" },
      { t: "Pip", d: "Mark schemes and criteria loaded" },
      { t: "Study plan", d: "Your week, built around your goals" },
      { t: "Ready", d: "All systems in place" },
    ],
    [name]
  );
  const cv = useRef<HTMLCanvasElement>(null);
  const titleEl = useRef<HTMLSpanElement>(null);
  const descEl = useRef<HTMLSpanElement>(null);
  const [done, setDone] = useState(0);
  const [welcome, setWelcome] = useState(false);
  const [phase, setPhase] = useState<"play" | "out">("play");
  const finish = useRef(onDone);
  finish.current = onDone;
  const skipped = useRef(false);
  const stepsRef = useRef(steps);
  stepsRef.current = steps;

  const leave = useCallback(() => {
    setPhase("out");
    window.setTimeout(() => finish.current(), 620);
  }, []);

  useEffect(() => {
    const c = cv.current;
    const ctx = c?.getContext("2d");
    if (!c || !ctx) { leave(); return; }
    const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const phone = innerWidth < 700;
    const pal = readPalette();
    const A = pal.a, A2 = pal.a2, A3 = pal.a3;
    const rgb = (x: RGB, a = 1) => `rgba(${x[0]},${x[1]},${x[2]},${a})`;
    const hot = mixRGB(A3, [255, 255, 255], 0.55);
    const ink = mixRGB(pal.bg, [0, 0, 0], 0.9);
    const cs = getComputedStyle(document.body);
    const mono = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace";
    const sans = cs.fontFamily || "system-ui, sans-serif";
    let dpr = 1, w = 1, h = 1, kFull = 1;
    const fit = () => {
      dpr = Math.min(devicePixelRatio || 1, phone ? 1.25 : 1.5);
      w = innerWidth; h = innerHeight;
      c.width = Math.round(w * dpr); c.height = Math.round(h * dpr);
      kFull = Math.min(w / 2100, h / 1000);
    };
    fit();

    // the network: random stops joined by one smooth route, with square-cornered feeder traces off every stop
    const STOPS = genStops();
    const route = sampleRoute(STOPS, 40);
    const cum: number[] = [0];
    for (let i = 1; i < route.length; i++) cum.push(cum[i - 1] + Math.hypot(route[i][0] - route[i - 1][0], route[i][1] - route[i - 1][1]));
    const total = cum[cum.length - 1];
    const stopIdx = STOPS.map((q) => { let b = 0, bd = 1e12; route.forEach((r0, i) => { const d = (r0[0] - q[0]) ** 2 + (r0[1] - q[1]) ** 2; if (d < bd) { bd = d; b = i; } }); return b; });
    const r = rnd((Math.random() * 1e9) | 0);
    const branches: { from: number; pts: P[]; at: number }[] = [];
    STOPS.forEach((q, i) => {
      const n = 2 + (i % 2);
      for (let b = 0; b < n; b++) {
        let ang = Math.floor(r() * 8) * (Math.PI / 4), x = q[0], y = q[1];
        const pts: P[] = [[x, y]];
        const legs = 2 + Math.floor(r() * 2);
        for (let k = 0; k < legs; k++) { const L = 60 + r() * 120; x += Math.cos(ang) * L; y += Math.sin(ang) * L; pts.push([x, y]); ang += (r() < 0.5 ? -1 : 1) * (Math.PI / 4); }
        branches.push({ from: i, pts, at: -1 });
      }
    });
    const dust: { x: number; y: number }[] = [];
    for (let gx = -100; gx <= 2100; gx += 100) for (let gy = -100; gy <= 1100; gy += 100) dust.push({ x: gx, y: gy });
    const callout = STOPS.map((_, i) => (i % 2 ? -1 : 1) * (r() < 0.5 ? 1 : 1));

    // timeline
    const INTRO = reduce ? 0 : 1500;
    const segDur = (i: number) => 840 - i * 55;
    const DWELL = 320;
    const starts: number[] = [];
    let tt = INTRO;
    for (let i = 0; i < STOPS.length - 1; i++) { tt += DWELL; starts.push(tt); tt += segDur(i); }
    const arrive = [INTRO, ...starts.map((s0, i) => s0 + segDur(i))];
    const T_TRAVEL_END = tt + 420;
    const T_ZOOM = reduce ? 600 : 1600;
    const T_SLAM = T_TRAVEL_END + T_ZOOM;
    const T_END = T_SLAM + (reduce ? 1000 : 2600);

    const ease3 = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
    const easeIn = (t: number) => t * t * t;
    const easeOut = (t: number) => 1 - Math.pow(1 - t, 4);
    const clamp = (v: number) => Math.max(0, Math.min(1, v));

    let dist = 0;
    const distAtStop = stopIdx.map((i) => cum[i]);
    const distAt = (t: number) => {
      if (t <= INTRO) return 0;
      for (let i = 0; i < STOPS.length - 1; i++) {
        if (t < starts[i]) return distAtStop[i];
        if (t < starts[i] + segDur(i)) { const k = (t - starts[i]) / segDur(i); return distAtStop[i] + (distAtStop[i + 1] - distAtStop[i]) * ease3(clamp(k) * 0.8 + 0.2 * easeIn(clamp(k))); }
      }
      return total;
    };
    const posAt = (d: number): P => {
      let lo = 0, hi = cum.length - 1;
      while (lo < hi) { const m = (lo + hi) >> 1; if (cum[m] < d) lo = m + 1; else hi = m; }
      const i = Math.max(1, lo), k = (d - cum[i - 1]) / Math.max(1e-6, cum[i] - cum[i - 1]);
      return [route[i - 1][0] + (route[i][0] - route[i - 1][0]) * k, route[i - 1][1] + (route[i][1] - route[i - 1][1]) * k];
    };

    let cx = STOPS[0][0], cy = STOPS[0][1], k = kFull * (phone ? 2.4 : 2.6);
    let flash = 0, kick = 0, nextStop = 0, lastT = 0, speed = 0, lastDist = 0, ended = false, titleOn = false;
    const locks: { x: number; t: number; y: number }[] = [];
    const sparks: { x: number; y: number; vx: number; vy: number; t: number }[] = [];
    let t0 = 0, raf = 0;
    const show = (i: number) => { setDone(i + 1); const st = stepsRef.current[i]; decode(titleEl.current, st.t.toUpperCase(), 380); decode(descEl.current, st.d, 560); };
    const txt = (s0: string, x: number, y: number, size: number, col: string, wt = 500, fam = mono, ls = 0) => {
      ctx.font = `${wt} ${size}px ${fam}`; (ctx as unknown as { letterSpacing: string }).letterSpacing = `${ls}px`; ctx.fillStyle = col; ctx.fillText(s0, x, y);
    };

    const frame = (now: number) => {
      if (!t0) t0 = now;
      const t = now - t0, dt = Math.min(48, now - (lastT || now)); lastT = now;
      dist = reduce ? total : distAt(t);
      speed = Math.max(0, (dist - lastDist) / Math.max(1, dt)); lastDist = dist;
      const hp = posAt(dist);
      while (nextStop < STOPS.length && t >= arrive[nextStop]) {
        const s0 = STOPS[nextStop];
        locks.push({ x: s0[0], y: s0[1], t: 0 });
        kick = Math.min(1.1, 0.5 + nextStop * 0.1); flash = nextStop === STOPS.length - 1 ? 0.35 : 0.08;
        branches.forEach((b) => { if (b.from === nextStop) b.at = t; });
        show(nextStop);
        nextStop++;
      }
      // camera
      const zoomOut = clamp((t - T_TRAVEL_END) / T_ZOOM);
      const zk = easeOut(zoomOut);
      const kTravel = kFull * (phone ? 2.3 : 2.5) * (1 - 0.12 * clamp(speed * 5));
      const look = posAt(Math.min(total, dist + 90));
      const tx = look[0] * (1 - zk) + (WW / 2) * zk, ty = look[1] * (1 - zk) + (WH / 2 + 10) * zk;
      cx += (tx - cx) * (zoomOut > 0 ? 1 : 0.1); cy += (ty - cy) * (zoomOut > 0 ? 1 : 0.1);
      k = kTravel * (1 - zk) + kFull * zk;
      kick *= Math.pow(0.003, dt / 1000);
      const build = clamp(t / T_TRAVEL_END);
      const calm = 1 - clamp((t - T_SLAM + 200) / 500);
      const heart = t < INTRO ? 0.3 * Math.pow(Math.max(0, Math.sin((t / 1500) * Math.PI * (2 + 5 * (t / INTRO)))), 6) : 0;
      const shake = ((phone ? 2.5 : 4.5) * (0.15 + 0.85 * build) * clamp(speed * 4) + (phone ? 4 : 7) * kick + heart * 4) * calm;
      const sx = (Math.random() - 0.5) * 2 * shake, sy = (Math.random() - 0.5) * 2 * shake;

      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.globalCompositeOperation = "source-over";
      ctx.fillStyle = rgb(ink); ctx.fillRect(0, 0, w, h);
      ctx.save();
      ctx.translate(w / 2 + sx, h / 2 + sy); ctx.scale(k, k); ctx.translate(-cx, -cy);
      const px = 1 / k;
      ctx.textBaseline = "middle";
      // lattice of faint crosses, brighter near the head
      ctx.lineWidth = 1 * px;
      for (const d of dust) {
        const near = clamp(1 - Math.hypot(d.x - hp[0], d.y - hp[1]) / 420);
        ctx.strokeStyle = rgb(A2, 0.07 + near * 0.3);
        ctx.beginPath(); ctx.moveTo(d.x - 5 * px, d.y); ctx.lineTo(d.x + 5 * px, d.y); ctx.moveTo(d.x, d.y - 5 * px); ctx.lineTo(d.x, d.y + 5 * px); ctx.stroke();
      }
      ctx.lineJoin = "round"; ctx.lineCap = "round";
      // the unlit route
      ctx.strokeStyle = rgb(A, 0.12); ctx.lineWidth = 1.2 * px; ctx.setLineDash([3 * px, 9 * px]);
      ctx.beginPath(); route.forEach((q, i) => (i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]))); ctx.stroke(); ctx.setLineDash([]);
      // the lit route
      ctx.globalCompositeOperation = "lighter";
      const litTo = Math.min(route.length - 1, Math.ceil((dist / total) * (route.length - 1)) + 1);
      const trace = () => { ctx.beginPath(); for (let i = 0; i <= litTo; i++) { const q = i === litTo ? hp : route[i]; i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); } };
      ctx.strokeStyle = rgb(A, 0.12); ctx.lineWidth = 14 * px; trace(); ctx.stroke();
      ctx.strokeStyle = rgb(A2, 0.55); ctx.lineWidth = 3 * px; trace(); ctx.stroke();
      ctx.strokeStyle = rgb(hot, 0.95); ctx.lineWidth = 1.3 * px; trace(); ctx.stroke();
      // feeder traces
      for (const b of branches) {
        if (b.at < 0) continue;
        let len = 0; const seg: number[] = [0];
        for (let i = 1; i < b.pts.length; i++) { len += Math.hypot(b.pts[i][0] - b.pts[i - 1][0], b.pts[i][1] - b.pts[i - 1][1]); seg.push(len); }
        const g = easeOut(clamp((t - b.at) / 700)) * len;
        ctx.beginPath(); ctx.moveTo(b.pts[0][0], b.pts[0][1]);
        let ex = b.pts[0][0], ey = b.pts[0][1];
        for (let i = 1; i < b.pts.length; i++) {
          if (g >= seg[i]) { ctx.lineTo(b.pts[i][0], b.pts[i][1]); ex = b.pts[i][0]; ey = b.pts[i][1]; }
          else { const f = (g - seg[i - 1]) / (seg[i] - seg[i - 1]); ex = b.pts[i - 1][0] + (b.pts[i][0] - b.pts[i - 1][0]) * f; ey = b.pts[i - 1][1] + (b.pts[i][1] - b.pts[i - 1][1]) * f; ctx.lineTo(ex, ey); break; }
        }
        ctx.strokeStyle = rgb(A3, 0.5); ctx.lineWidth = 1.2 * px; ctx.stroke();
        if (g > 4) { ctx.fillStyle = rgb(hot, 0.9); ctx.fillRect(ex - 3 * px, ey - 3 * px, 6 * px, 6 * px); }
      }
      // stops: ring, crosshair, bracket callout
      STOPS.forEach((q, i) => {
        const lit = i < nextStop;
        const age = lit ? (t - arrive[i]) / 1000 : 0;
        ctx.strokeStyle = lit ? rgb(hot, 0.95) : rgb(A, 0.3); ctx.lineWidth = 1.5 * px;
        ctx.beginPath(); ctx.arc(q[0], q[1], 7 * px, 0, 6.3); ctx.stroke();
        if (lit) {
          ctx.fillStyle = rgb(hot, 1); ctx.beginPath(); ctx.arc(q[0], q[1], 2.6 * px, 0, 6.3); ctx.fill();
          ctx.strokeStyle = rgb(A2, 0.6); ctx.lineWidth = 1 * px;
          ctx.beginPath(); ctx.arc(q[0], q[1], 17 * px, age * 1.4, age * 1.4 + 2.2); ctx.stroke();
          ctx.beginPath(); ctx.arc(q[0], q[1], 17 * px, age * 1.4 + Math.PI, age * 1.4 + Math.PI + 2.2); ctx.stroke();
          // callout: leader line + label, fades away as the camera pulls back
          const fade = clamp(age * 3) * (1 - clamp((zoomOut - 0.05) * 3));
          if (fade > 0.01) {
            const dir = callout[i], lx = q[0] + 38 * px * 1.2, ly = q[1] + dir * 34 * px * 1.2;
            ctx.globalAlpha = fade;
            ctx.strokeStyle = rgb(A2, 0.7); ctx.lineWidth = 1 * px;
            ctx.beginPath(); ctx.moveTo(q[0] + 8 * px, q[1] + dir * 6 * px); ctx.lineTo(lx, ly); ctx.lineTo(lx + 22 * px, ly); ctx.stroke();
            const st = stepsRef.current[i];
            txt(st.t.toUpperCase(), lx + 28 * px, ly - 8 * px, 11 * px, rgb([255, 255, 255], 0.95), 600, mono, 1.5 * px);
            txt(st.d, lx + 28 * px, ly + 8 * px, 10 * px, rgb(A3, 0.9), 400, mono, 0.4 * px);
            ctx.globalAlpha = 1;
          }
        }
      });
      // target-lock reticles
      for (let i = locks.length - 1; i >= 0; i--) {
        const g = locks[i]; g.t += dt / 520;
        if (g.t >= 1) { locks.splice(i, 1); continue; }
        const e = easeOut(g.t), rr = 120 - 98 * e, a = 1 - g.t * 0.6, L = 14;
        ctx.strokeStyle = rgb(hot, a); ctx.lineWidth = 1.6 * px;
        ctx.beginPath();
        for (const [sxn, syn] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) {
          const bx = g.x + sxn * rr * px * 0.9, by = g.y + syn * rr * px * 0.9;
          ctx.moveTo(bx - sxn * L * px, by); ctx.lineTo(bx, by); ctx.lineTo(bx, by - syn * L * px);
        }
        ctx.stroke();
        ctx.strokeStyle = rgb(A2, a * 0.5); ctx.beginPath(); ctx.arc(g.x, g.y, (30 + 100 * e) * px, 0, 6.3); ctx.stroke();
      }
      // head: dual rotating reticle + coordinates
      if (dist < total - 1 || t < T_TRAVEL_END) {
        const spin = t / 380;
        const hb = t < INTRO ? 0.5 + 0.5 * Math.pow(Math.max(0, Math.sin((t / INTRO) * Math.PI * (3 + 6 * (t / INTRO)))), 4) : 1;
        const hg = ctx.createRadialGradient(hp[0], hp[1], 0, hp[0], hp[1], 46 * px);
        hg.addColorStop(0, rgb([255, 255, 255], 0.9 * hb)); hg.addColorStop(0.25, rgb(hot, 0.45 * hb)); hg.addColorStop(1, rgb(A, 0));
        ctx.fillStyle = hg; ctx.beginPath(); ctx.arc(hp[0], hp[1], 46 * px, 0, 6.3); ctx.fill();
        ctx.strokeStyle = rgb(hot, 0.85 * hb); ctx.lineWidth = 1.3 * px;
        for (let q = 0; q < 3; q++) { ctx.beginPath(); ctx.arc(hp[0], hp[1], 20 * px, spin + q * 2.09, spin + q * 2.09 + 1.2); ctx.stroke(); }
        ctx.strokeStyle = rgb(A2, 0.6 * hb);
        for (let q = 0; q < 2; q++) { ctx.beginPath(); ctx.arc(hp[0], hp[1], 31 * px, -spin * 0.7 + q * Math.PI, -spin * 0.7 + q * Math.PI + 1.9); ctx.stroke(); }
        if (t > INTRO) {
          ctx.globalAlpha = 0.9;
          txt(`X ${hp[0].toFixed(1).padStart(7, "0")}`, hp[0] + 40 * px, hp[1] + 30 * px, 9.5 * px, rgb(hot, 1), 500, mono, 1 * px);
          txt(`Y ${hp[1].toFixed(1).padStart(7, "0")}`, hp[0] + 40 * px, hp[1] + 42 * px, 9.5 * px, rgb(A3, 1), 500, mono, 1 * px);
          ctx.globalAlpha = 1;
        }
        for (let i = 0; i < 2 && t > INTRO; i++) sparks.push({ x: hp[0], y: hp[1], vx: (Math.random() - 0.5) * 0.25, vy: (Math.random() - 0.5) * 0.25, t: 0 });
      }
      for (let i = sparks.length - 1; i >= 0; i--) {
        const sp = sparks[i]; sp.t += dt / 650; sp.x += sp.vx * dt * 0.4; sp.y += sp.vy * dt * 0.4;
        if (sp.t >= 1 || sparks.length > 100) { sparks.splice(i, 1); continue; }
        ctx.fillStyle = rgb(hot, (1 - sp.t) * 0.7); ctx.fillRect(sp.x, sp.y, 2.2 * px, 2.2 * px);
      }
      ctx.restore();

      // screen space
      ctx.globalCompositeOperation = "source-over";
      const vg = ctx.createRadialGradient(w / 2, h / 2, Math.min(w, h) * 0.3, w / 2, h / 2, Math.max(w, h) * 0.75);
      vg.addColorStop(0, "rgba(0,0,0,0)"); vg.addColorStop(1, "rgba(0,0,0,0.78)");
      ctx.fillStyle = vg; ctx.fillRect(0, 0, w, h);
      if (t >= T_SLAM) {
        // dim the map so the welcome sits on a calm field
        const s = clamp((t - T_SLAM) / 700);
        ctx.fillStyle = `rgba(4,6,10,${0.72 * easeOut(s)})`; ctx.fillRect(0, 0, w, h);
        if (!titleOn) { titleOn = true; setWelcome(true); flash = 0.25; }
      }
      flash *= Math.pow(0.01, dt / 1000);
      if (flash > 0.01) { ctx.fillStyle = rgb(hot, Math.min(0.6, flash)); ctx.fillRect(0, 0, w, h); }

      if (t >= T_END && !ended) { ended = true; leave(); return; }
      if (!skipped.current) raf = requestAnimationFrame(frame);
    };
    raf = requestAnimationFrame(frame);
    const onResize = () => fit();
    window.addEventListener("resize", onResize);
    return () => { cancelAnimationFrame(raf); window.removeEventListener("resize", onResize); };
  }, [leave]);

  const skip = () => { skipped.current = true; leave(); };

  return (
    <div className="fr-map" data-phase={phase} data-welcome={welcome} role="dialog" aria-modal="true" aria-label="Setting up Atlas" aria-live="polite">
      <canvas ref={cv} className="fr-svg" aria-hidden />
      <div className="fr-hud">
        <span className="fr-brand">Atlas</span>
        <span className="fr-pct" aria-hidden>{Math.round((done / 8) * 100)}%</span>
      </div>
      <div className="fr-log" aria-hidden>
        <div className="fr-now"><b ref={titleEl} /><span ref={descEl} /></div>
        <div className="fr-bar"><i style={{ transform: `scaleX(${done / 8})` }} /></div>
      </div>
      <div className="fr-title" aria-hidden={!welcome}>
        <p className="fr-t-eyebrow">Everything is in place</p>
        <h1>{name ? <>Welcome, <em>{name}</em>.</> : <>Welcome to <em>Atlas</em>.</>}</h1>
      </div>
      <button type="button" className="fr-skip" onClick={skip}>Skip</button>
    </div>
  );
}
