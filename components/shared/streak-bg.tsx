"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { Waves } from "lucide-react";
import { startStreak, type StreakHandle } from "@/lib/streak-gl";

/**
 * The living streak: a few dozen glowing filaments that leave one bright point and fan out across the page,
 * rippling slowly. It follows the palette (reads --lx-* colours), drifts with the pointer, and sweeps as you scroll.
 * One <canvas>, drawn with plain 2D paths at ~30fps; paused when the tab is hidden or the streak is switched off,
 * and a single still frame under reduced motion. Decorative only (aria-hidden, no pointer events).
 */
const KEY = "atlas-streak";
export const STREAK_EVENT = "atlas:streak";

export function streakOn(): boolean {
  try { return localStorage.getItem(KEY) !== "off"; } catch { return true; }
}
export function setStreak(on: boolean) {
  try { localStorage.setItem(KEY, on ? "on" : "off"); } catch {}
  document.documentElement.setAttribute("data-streak", on ? "on" : "off");
  window.dispatchEvent(new CustomEvent(STREAK_EVENT, { detail: on }));
}

export function StreakCanvas({ intensity = 1, className = "", toggleable = true }: { intensity?: number; className?: string; toggleable?: boolean }) {
  const ref = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const cv = ref.current;
    if (!cv) return;
    document.documentElement.setAttribute("data-streak", streakOn() ? "on" : "off");
    const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const phone = matchMedia("(max-width: 700px)").matches;
    let handle: StreakHandle | null = null;
    try { handle = startStreak(cv, { intensity, phone, reduce }); } catch { handle = null; }
    if (!handle) { cv.style.display = "none"; return; }
    if (!toggleable) cv.style.setProperty("opacity", "1", "important");
    handle.setEnabled(toggleable ? streakOn() : true);
    const onToggle = (e: Event) => { if (toggleable) handle?.setEnabled((e as CustomEvent<boolean>).detail); };
    window.addEventListener(STREAK_EVENT, onToggle);
    return () => { window.removeEventListener(STREAK_EVENT, onToggle); handle?.destroy(); };
  }, [intensity, toggleable]);

  return <canvas ref={ref} className={`streak-canvas ${className}`} aria-hidden />;
}

/** Fixed full-page layer for pages that have no ambient layer of their own (the landing page). */
export function StreakLayer({ intensity = 1 }: { intensity?: number }) {
  return (
    <div className="streak-base" aria-hidden>
      <StreakCanvas intensity={intensity} toggleable={false} />
    </div>
  );
}

/** Small switch. Used in the portal header and on the topical-questions page. */
export function StreakToggle({ className = "", label = false }: { className?: string; label?: boolean }) {
  const [on, setOn] = useState(true);
  useEffect(() => {
    setOn(streakOn());
    const h = (e: Event) => setOn((e as CustomEvent<boolean>).detail);
    window.addEventListener(STREAK_EVENT, h);
    return () => window.removeEventListener(STREAK_EVENT, h);
  }, []);
  const flip = useCallback(() => setStreak(!streakOn()), []);
  return (
    <button
      type="button"
      onClick={flip}
      aria-pressed={on}
      aria-label={on ? "Turn the background streak off" : "Turn the background streak on"}
      title={on ? "Background streak: on" : "Background streak: off"}
      className={`streak-toggle ${className}`}
    >
      <Waves className="h-4 w-4" aria-hidden />
      {label && <span>{on ? "Streak on" : "Streak off"}</span>}
    </button>
  );
}
