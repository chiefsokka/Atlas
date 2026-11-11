"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { usePathname } from "next/navigation";
import { Mascot } from "@/components/shared/mascot";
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
 * The Atlas streak, slowed right down: glowing filaments pinch to one bright point in the middle of the screen
 * and fan out on both sides, rippling gently. Colours come from the active theme.
 */
function startStreak(canvas: HTMLCanvasElement, reduced: boolean) {
  const ctx = canvas.getContext("2d");
  if (!ctx) return () => {};
  const bg = themeRgb("--color-bg", [11, 21, 18]);
  const ac = themeRgb("--color-accent", [76, 118, 98]);
  const tx = themeRgb("--color-text-primary", [236, 231, 218]);
  const dark = bg[0] + bg[1] + bg[2] < 380;
  // on a dark theme the lines glow (added light); on a light theme they are drawn as soft ink
  const line = dark ? [0, 1, 2].map((i) => Math.round(ac[i] * 0.55 + tx[i] * 0.45)) : ac;
  const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
  let W = 0, H = 0;
  const size = () => {
    W = window.innerWidth; H = window.innerHeight;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  };
  size();
  window.addEventListener("resize", size);

  const N = W < 700 ? 38 : 64;
  const draw = (t: number) => {
    const cx = W / 2, cy = H / 2;
    ctx.globalCompositeOperation = "source-over";
    ctx.clearRect(0, 0, W, H); // transparent: the page shows through the frosted overlay
    ctx.globalCompositeOperation = dark ? "lighter" : "source-over";
    const fan = Math.min(H * 0.34, W * 0.28);
    for (let k = 0; k < N; k++) {
      const o = (k / (N - 1)) * 2 - 1; // -1..1 across the bundle
      const alpha = (dark ? 0.2 : 0.16) * (1 - Math.abs(o) * 0.55);
      ctx.beginPath();
      for (let x = 0; x <= W; x += 14) {
        const d = (x - cx) / (W / 2); // -1..1
        const spread = Math.pow(Math.abs(d), 0.9);
        const wave = Math.sin(d * 3.2 + t * 0.00055 + k * 0.22) * 0.5 + Math.sin(d * 5.1 - t * 0.0004 + k * 0.4) * 0.25;
        const y = cy + (o * fan + wave * fan * 0.35) * spread + Math.sin(t * 0.0004 + o * 2) * 6 * (1 - spread);
        if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = `rgba(${line[0]},${line[1]},${line[2]},${alpha})`;
      ctx.lineWidth = 1.2;
      ctx.stroke();
    }
    // the bright point the filaments leave from
    const g = ctx.createRadialGradient(cx, cy, 0, cx, cy, Math.max(W, H) * 0.22);
    const pulse = 0.85 + Math.sin(t * 0.0012) * 0.15;
    g.addColorStop(0, `rgba(${line[0]},${line[1]},${line[2]},${(dark ? 0.32 : 0.2) * pulse})`);
    g.addColorStop(1, `rgba(${line[0]},${line[1]},${line[2]},0)`);
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);
  };

  let raf = 0, last = 0;
  const frame = (t: number) => {
    raf = requestAnimationFrame(frame);
    if (t - last < 33) return;
    last = t;
    draw(t);
  };
  if (reduced) draw(0); else raf = requestAnimationFrame(frame);
  return () => { cancelAnimationFrame(raf); window.removeEventListener("resize", size); };
}

/** After five quiet minutes Atlas dims to a water screensaver with Pip asleep; any tap, click or key wakes it. */
export function IdleScreensaver() {
  const path = usePathname() ?? "";
  const [asleep, setAsleep] = useState(false);
  const [shown, setShown] = useState(false);
  const canvasRef = useRef<HTMLCanvasElement>(null);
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
    const stop = canvasRef.current ? startStreak(canvasRef.current, reduced) : () => {};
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
      aria-label="Atlas is sleeping. Press any key or tap to wake it."
      className={cn("fixed inset-0 z-[9999] overflow-hidden bg-bg/70 backdrop-blur-md transition-opacity duration-1000", shown ? "opacity-100" : "opacity-0")}
    >
      <canvas ref={canvasRef} className="absolute inset-0 h-full w-full" aria-hidden />
      <div className="pointer-events-none absolute inset-0 flex flex-col items-center justify-center px-6 text-center">
        <div className="grid h-36 w-36 place-items-center rounded-full border border-border bg-surface shadow-xl ring-8 ring-accent/10 sm:h-44 sm:w-44">
          <Mascot pose="sleep" float className="w-24 sm:w-28" />
        </div>
        <h2 className="mt-7 font-display text-4xl font-medium text-text-primary sm:text-5xl">Atlas is sleeping</h2>
        <p className="mt-3 max-w-sm text-sm text-text-muted sm:text-base">Pip is resting until you are back. Tap or press any key to wake up.</p>
      </div>
    </div>
  );
}
