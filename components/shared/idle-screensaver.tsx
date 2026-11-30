"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { usePathname } from "next/navigation";
import { cn } from "@/lib/utils";

/** Minutes of no input before Atlas falls asleep. */
const IDLE_MS = 5 * 60 * 1000;
/** Pages where a sleeping screen would hide a running timer. */
const NEVER_SLEEP = [/\/practice-test/, /\/mock-exams/, /\/diagnostic/];

function themeRgb(name: string, fallback: [number, number, number]): [number, number, number] {
  const v = getComputedStyle(document.documentElement).getPropertyValue(name).trim().split(/\s+/).map(Number);
  return v.length >= 3 && v.every((n) => Number.isFinite(n)) ? [v[0], v[1], v[2]] : fallback;
}

/**
 * A quiet "aura": a few huge, soft pools of the theme's colour drift very slowly across the dark, and a faint light
 * follows the cursor with a long, heavy ease. Nothing flashes or reacts sharply; it is meant to feel like glass and light.
 * Drawn at a fraction of the screen size and scaled up, which keeps it smooth and cheap. `onMove` receives the eased
 * cursor position (-1..1) so the text can drift a few pixels against it.
 */
function startAura(canvas: HTMLCanvasElement, reduced: boolean, onMove: (x: number, y: number) => void) {
  const ctx = canvas.getContext("2d");
  if (!ctx) return () => {};
  const bg = themeRgb("--color-bg", [11, 21, 18]);
  const ac = themeRgb("--color-accent", [76, 118, 98]);
  const tx = themeRgb("--color-text-primary", [236, 231, 218]);
  const dark = bg[0] + bg[1] + bg[2] < 380;
  const mix = (a: number[], b: number[], t: number) => a.map((v, i) => Math.round(v + (b[i] - v) * t));
  const base = dark ? mix(ac, tx, 0.18) : ac;
  const pools = [
    { c: base, sp: 0.7, ph: 0.0, r: 0.78, a: 1 },
    { c: mix(base, tx, 0.38), sp: 0.55, ph: 2.1, r: 0.62, a: 0.7 },
    { c: mix(base, [255, 205, 140], 0.4), sp: 0.9, ph: 4.2, r: 0.5, a: 0.55 },
  ];
  const SCALE = 0.25;
  let W = 0, H = 0;
  const size = () => {
    W = Math.max(2, Math.round(window.innerWidth * SCALE)); H = Math.max(2, Math.round(window.innerHeight * SCALE));
    canvas.width = W; canvas.height = H;
  };
  size();
  window.addEventListener("resize", size);

  // cursor: the target moves instantly, the light that follows it is eased very slowly
  let tx0 = 0.5, ty0 = 0.5, cx = 0.5, cy = 0.5, hasPointer = false;
  const onPointer = (e: PointerEvent) => { tx0 = e.clientX / window.innerWidth; ty0 = e.clientY / window.innerHeight; hasPointer = true; };
  window.addEventListener("pointermove", onPointer, { passive: true });

  const draw = (t: number) => {
    ctx.globalCompositeOperation = "source-over";
    ctx.fillStyle = `rgb(${bg[0]},${bg[1]},${bg[2]})`;
    ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = dark ? "lighter" : "source-over";
    const m = Math.min(W, H);
    const px = (cx - 0.5) * 0.05, py = (cy - 0.5) * 0.05; // the pools lean a hair toward the cursor
    for (const o of pools) {
      const x = W * (0.5 + 0.3 * Math.sin(t * 0.000055 * o.sp + o.ph) + px);
      const y = H * (0.5 + 0.26 * Math.cos(t * 0.00007 * o.sp + o.ph * 1.3) + py);
      const R = m * o.r * (1 + 0.04 * Math.sin(t * 0.00011 + o.ph));
      const a = (dark ? 0.3 : 0.2) * o.a;
      const g = ctx.createRadialGradient(x, y, 0, x, y, R);
      g.addColorStop(0, `rgba(${o.c[0]},${o.c[1]},${o.c[2]},${a})`);
      g.addColorStop(0.45, `rgba(${o.c[0]},${o.c[1]},${o.c[2]},${a * 0.38})`);
      g.addColorStop(1, `rgba(${o.c[0]},${o.c[1]},${o.c[2]},0)`);
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    }
    if (hasPointer) {
      const lx = cx * W, ly = cy * H, R = m * 0.42;
      const g = ctx.createRadialGradient(lx, ly, 0, lx, ly, R);
      const c = dark ? tx : ac;
      g.addColorStop(0, `rgba(${c[0]},${c[1]},${c[2]},${dark ? 0.085 : 0.1})`);
      g.addColorStop(1, `rgba(${c[0]},${c[1]},${c[2]},0)`);
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    }
  };

  let raf = 0, last = 0;
  const frame = (t: number) => {
    raf = requestAnimationFrame(frame);
    if (t - last < 33) return;
    const dt = Math.min(0.1, (t - last) / 1000 || 0.033); last = t;
    const k = 1 - Math.pow(0.04, dt); // heavy ease: roughly a second to catch up
    cx += (tx0 - cx) * k * 0.55; cy += (ty0 - cy) * k * 0.55;
    onMove((cx - 0.5) * 2, (cy - 0.5) * 2);
    draw(t);
  };
  if (reduced) draw(0); else raf = requestAnimationFrame(frame);
  return () => { cancelAnimationFrame(raf); window.removeEventListener("resize", size); window.removeEventListener("pointermove", onPointer); };
}

/** A tiny tile of fine noise, made once. Laid over the gradients it stops colour banding and gives the glass a soft grain. */
let grainUrl = "";
function grain() {
  if (grainUrl || typeof document === "undefined") return grainUrl;
  const c = document.createElement("canvas"); c.width = c.height = 128;
  const g = c.getContext("2d"); if (!g) return "";
  const img = g.createImageData(128, 128);
  for (let i = 0; i < img.data.length; i += 4) { const v = (Math.random() * 255) | 0; img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255; }
  g.putImageData(img, 0, 0);
  grainUrl = c.toDataURL("image/png");
  return grainUrl;
}

function useClock() {
  const fmt = () => {
    const d = new Date();
    return {
      time: new Intl.DateTimeFormat(undefined, { hour: "numeric", minute: "2-digit" }).format(d).replace(/\s?(am|pm)$/i, ""),
      date: new Intl.DateTimeFormat(undefined, { weekday: "long", month: "long", day: "numeric" }).format(d),
    };
  };
  const [now, setNow] = useState(fmt);
  useEffect(() => {
    const id = setInterval(() => setNow((p) => { const n = fmt(); return n.time === p.time && n.date === p.date ? p : n; }), 5000);
    return () => clearInterval(id);
  }, []);
  return now;
}

/** After five quiet minutes Atlas settles into a calm aura screen (clock, Pip asleep); any tap, click or key wakes it. */
export function IdleScreensaver() {
  const path = usePathname() ?? "";
  const [asleep, setAsleep] = useState(false);
  const [shown, setShown] = useState(false);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const driftRef = useRef<HTMLDivElement>(null);
  const sceneRef = useRef<HTMLCanvasElement>(null);
  const [sceneOn, setSceneOn] = useState(false);
  const clock = useClock();
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const blocked = NEVER_SLEEP.some((r) => r.test(path));

  const arm = useCallback(() => {
    if (timer.current) clearTimeout(timer.current);
    if (blocked) return;
    timer.current = setTimeout(() => setAsleep(true), IDLE_MS);
  }, [blocked]);

  useEffect(() => {
    if (asleep) return;
    arm();
    const ev = ["pointerdown", "pointermove", "keydown", "wheel", "touchstart", "scroll"] as const;
    let lastReset = 0;
    const onAct = () => {
      const now = Date.now();
      if (now - lastReset < 1000) return; // throttle: one reset per second is enough
      lastReset = now;
      arm();
    };
    ev.forEach((e) => window.addEventListener(e, onAct, { passive: true, capture: true }));
    return () => {
      ev.forEach((e) => window.removeEventListener(e, onAct, { capture: true } as EventListenerOptions));
      if (timer.current) clearTimeout(timer.current);
    };
  }, [asleep, arm]);

  useEffect(() => {
    if (!asleep) { setShown(false); return; }
    const id = requestAnimationFrame(() => setShown(true));
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const cvs = canvasRef.current;
    const stopAura = cvs
      ? startAura(cvs, reduced, (x, y) => { if (driftRef.current) driftRef.current.style.transform = `translate3d(${(x * -7).toFixed(2)}px, ${(y * -5).toFixed(2)}px, 0)`; })
      : () => {};
    // The real thing: the same 3D compass as the landing page, in its quiet hero state, floating in fog and light, with a
    // very slow camera breath and the usual cursor tilt. Reduced motion and performance mode keep the calm aura instead.
    let cancelled = false, handle: { stop(): void } | null = null, auraStopped = false;
    const perf = document.documentElement.getAttribute("data-perf") === "on";
    const sc = sceneRef.current;
    if (sc && !reduced && !perf) {
      const lite = (navigator.hardwareConcurrency || 8) <= 4 || ((navigator as Navigator & { deviceMemory?: number }).deviceMemory ?? 8) <= 4 || window.innerWidth < 700;
      sc.width = Math.round(window.innerWidth); sc.height = Math.round(window.innerHeight);
      import("@/components/marketing/compass/compass-scene")
        .then((m) => m.startCompass(sc, () => {}, () => 0.003 + 0.004 * (1 - Math.cos(performance.now() / 16000)), undefined, false, false, lite))
        .then((h) => {
          if (cancelled) { h.stop(); return; }
          handle = h; setSceneOn(true);
          setTimeout(() => { if (!cancelled && !auraStopped) { auraStopped = true; stopAura(); } }, 1800); // the aura stays underneath until the scene has faded in
        })
        .catch(() => { /* keep the aura */ });
    }
    const stop = () => { cancelled = true; handle?.stop(); handle = null; if (!auraStopped) { auraStopped = true; stopAura(); } setSceneOn(false); };
    const wake = (e: Event) => {
      e.preventDefault();
      setAsleep(false);
      // swallow the click that follows this press so it does not hit the page underneath
      const eat = (c: Event) => { c.stopPropagation(); c.preventDefault(); };
      window.addEventListener("click", eat, true);
      setTimeout(() => window.removeEventListener("click", eat, true), 400);
    };
    const t = setTimeout(() => {
      // short grace period so the click that happens to be in flight does not wake it immediately
      window.addEventListener("pointerdown", wake, true);
      window.addEventListener("keydown", wake, true);
      window.addEventListener("touchstart", wake, true);
      window.addEventListener("wheel", wake, true);
    }, 600);
    return () => {
      cancelAnimationFrame(id);
      clearTimeout(t);
      stop();
      window.removeEventListener("pointerdown", wake, true);
      window.removeEventListener("keydown", wake, true);
      window.removeEventListener("touchstart", wake, true);
      window.removeEventListener("wheel", wake, true);
    };
  }, [asleep]);

  if (!asleep) return null;
  return (
    <div
      role="status"
      aria-label="Atlas is resting. Press any key or click to wake it."
      className={cn("fixed inset-0 z-[9999] overflow-hidden bg-bg transition-opacity duration-[1600ms] ease-out", shown ? "opacity-100" : "opacity-0")}
    >
      <canvas ref={canvasRef} className="absolute inset-0 h-full w-full" aria-hidden />
      <canvas ref={sceneRef} className={cn("absolute inset-0 h-full w-full transition-opacity duration-[2200ms] ease-out", sceneOn ? "opacity-100" : "opacity-0")} aria-hidden />
      {/* fine grain + a soft vignette: the part that makes it feel like a surface instead of a screen */}
      <div className="pointer-events-none absolute inset-0 mix-blend-soft-light opacity-[0.12]" style={{ backgroundImage: `url(${grain()})`, backgroundSize: "128px 128px" }} aria-hidden />
      <div className="pointer-events-none absolute inset-0" style={{ background: "radial-gradient(ellipse at 50% 48%, transparent 40%, rgb(var(--color-bg) / 0.6) 100%)" }} aria-hidden />
      <div ref={driftRef} className="pointer-events-none absolute inset-0 flex flex-col items-center justify-between px-6 pb-[9vh] pt-[10vh] text-center will-change-transform">
        <div className="[text-shadow:0_2px_40px_rgba(0,0,0,0.35)]">
          <p className="font-display text-[clamp(4rem,12vw,8rem)] font-light leading-none tracking-tight text-text-primary tabular-nums" style={{ opacity: 0.95 }}>{clock.time}</p>
          <p className="mt-3 text-[0.9rem] font-medium tracking-[0.02em] text-text-primary/70 sm:text-lg">{clock.date}</p>
        </div>
        <div className="[text-shadow:0_2px_30px_rgba(0,0,0,0.4)]">
          <p className="text-[0.68rem] font-medium uppercase tracking-[0.34em] text-text-primary/55">Atlas is resting</p>
          <p className="mt-4 text-xs tracking-[0.08em] text-text-primary/40 motion-safe:animate-[idle-hint_5s_ease-in-out_infinite]">Click or press any key to wake</p>
        </div>
      </div>
    </div>
  );
}
