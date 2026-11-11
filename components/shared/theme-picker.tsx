"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { useTheme } from "next-themes";
import { Check } from "lucide-react";
import { PALETTES, type PaletteDef } from "@/lib/themes";
import { THEME_EVENT } from "@/lib/palette-colors";

const KEY = "atlas-palette";
const PREV = "atlas-prev-theme";
export const OPEN_EVENT = "atlas:open-themes";

function currentId(): string {
  try { return document.documentElement.getAttribute("data-palette") || "classic"; } catch { return "classic"; }
}

/**
 * Palette picker. Mounted once in the root layout; anything can open it with openThemePicker().
 * Choosing a palette re-colours the whole page in one expanding circle (View Transitions API),
 * without a reload. Browsers without it get a plain, instant swap.
 */
export function ThemePicker() {
  const { setTheme } = useTheme();
  const [open, setOpen] = useState(false);
  const [id, setId] = useState("classic");
  const panel = useRef<HTMLDivElement>(null);

  useEffect(() => {
    setId(currentId());
    const on = () => { setId(currentId()); setOpen(true); };
    window.addEventListener(OPEN_EVENT, on);
    return () => window.removeEventListener(OPEN_EVENT, on);
  }, []);

  useEffect(() => {
    if (!open) return;
    const away = (e: MouseEvent) => {
      const t = e.target as HTMLElement | null;
      if (panel.current && t && !panel.current.contains(t) && !t.closest("[data-theme-trigger]")) setOpen(false);
    };
    const esc = (e: KeyboardEvent) => { if (e.key === "Escape") setOpen(false); };
    document.addEventListener("mousedown", away);
    document.addEventListener("keydown", esc);
    return () => { document.removeEventListener("mousedown", away); document.removeEventListener("keydown", esc); };
  }, [open]);

  const apply = useCallback((p: PaletteDef) => {
    const el = document.documentElement;
    const prevId = currentId();
    let mode: "light" | "dark";
    if (p.mode === "auto") {
      let prev: string | null = null;
      try { prev = localStorage.getItem(PREV); } catch {}
      prev = prev || "system";
      mode = prev === "dark" || (prev === "system" && matchMedia("(prefers-color-scheme: dark)").matches) ? "dark" : "light";
      el.removeAttribute("data-palette");
      el.classList.toggle("dark", mode === "dark");
      try { localStorage.removeItem(KEY); localStorage.setItem("atlas-classic", "1"); } catch {}
      setTheme(prev);
    } else {
      if (prevId === "classic") { try { localStorage.setItem(PREV, localStorage.getItem("theme") || "system"); } catch {} }
      mode = p.mode;
      el.setAttribute("data-palette", p.id);
      el.classList.toggle("dark", mode === "dark");
      try { localStorage.setItem(KEY, p.id); localStorage.removeItem("atlas-classic"); } catch {}
      setTheme(mode);
    }
    setId(p.id);
    window.dispatchEvent(new CustomEvent(THEME_EVENT, { detail: { id: p.id, name: p.name, user: true } }));
  }, [setTheme]);

  const pick = useCallback((p: PaletteDef, x: number, y: number) => {
    if (p.id === currentId()) return;
    const el = document.documentElement;
    const r = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
    el.style.setProperty("--tp-x", x + "px"); el.style.setProperty("--tp-y", y + "px"); el.style.setProperty("--tp-r", r + "px");
    const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const vt = (document as unknown as { startViewTransition?: (cb: () => void) => unknown }).startViewTransition;
    if (reduce || !vt) { apply(p); return; }
    const ring = document.createElement("div");
    ring.className = "tp-ring";
    ring.style.cssText = `left:${x}px;top:${y}px;width:${r * 2}px;height:${r * 2}px;border-color:${p.sw[1]};box-shadow:0 0 60px ${p.sw[1]}`;
    document.body.appendChild(ring);
    const a = ring.animate(
      [{ transform: "translate(-50%,-50%) scale(0)", opacity: 1 }, { transform: "translate(-50%,-50%) scale(1)", opacity: 0.9, offset: 0.85 }, { transform: "translate(-50%,-50%) scale(1)", opacity: 0 }],
      { duration: 1000, easing: "cubic-bezier(.62,0,.2,1)" }
    );
    a.onfinish = () => ring.remove();
    vt.call(document, () => apply(p));
  }, [apply]);

  // Lets the first-run chooser (ThemeWelcome) use exactly the same apply + bubble transition.
  useEffect(() => {
    (window as unknown as { atlasSetPalette?: (id: string, x: number, y: number) => void }).atlasSetPalette = (pid, x, y) => {
      const p = PALETTES.find((q) => q.id === pid);
      if (p) pick(p, x, y);
    };
    return () => { delete (window as unknown as { atlasSetPalette?: unknown }).atlasSetPalette; };
  }, [pick]);

  return (
    <div ref={panel} className="tp-panel" data-open={open} role="radiogroup" aria-label="Colour palette" aria-hidden={!open}>
      <h2>Choose your palette</h2>
      <p className="tp-sub">The whole page re-colours from the point you tap.</p>
      {PALETTES.map((p) => (
        <button
          key={p.id}
          type="button"
          role="radio"
          aria-checked={id === p.id}
          tabIndex={open ? 0 : -1}
          className="tp-opt"
          onClick={(e) => {
            const b = e.currentTarget.getBoundingClientRect();
            pick(p, e.clientX || b.left + b.width / 2, e.clientY || b.top + b.height / 2);
          }}
        >
          <span className="tp-sw" aria-hidden>
            {p.sw.map((c, i) => <i key={i} style={{ background: c }} />)}
          </span>
          <span>
            <b>{p.name}</b>
            <small>{p.note}</small>
          </span>
          <Check className="tp-tick h-4 w-4" aria-hidden />
        </button>
      ))}
    </div>
  );
}

export function openThemePicker() {
  window.dispatchEvent(new Event(OPEN_EVENT));
}

/** A small trigger. Use inside menus and headers. */
export function ThemeButton({ className = "", children }: { className?: string; children?: React.ReactNode }) {
  return (
    <button type="button" data-theme-trigger className={className} onClick={openThemePicker} aria-haspopup="dialog" aria-label="Colour palette">
      {children ?? (<span className="tp-orb" aria-hidden><i /><i /></span>)}
    </button>
  );
}
