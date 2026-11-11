"use client";

import { useEffect } from "react";

/**
 * Liquid Glass pointer light.
 * The glare itself lives in CSS and exists only while :hover is true, so it can never linger after the pointer leaves.
 * This component only tells CSS where the pointer is (--mx / --my) while it is over a glass surface.
 *
 * Cost control: it does nothing at all on touch devices, caches the surface's rectangle once per entry (no layout reads
 * while moving), and writes at most once per animation frame.
 */
const SELECTOR =
  ".bg-surface:is(.rounded-card, .rounded-btn, .rounded-lg, .rounded-xl, .rounded-2xl, .rounded-3xl), .glass-card, .btn-glass, .lp .btn, .lp .index .row";

export function GlassFx() {
  useEffect(() => {
    if (!window.matchMedia("(hover: hover) and (pointer: fine)").matches) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

    let el: HTMLElement | null = null;
    let rect: DOMRect | null = null;
    let x = 0;
    let y = 0;
    let raf = 0;

    const flush = () => {
      raf = 0;
      if (!el || !rect) return;
      el.style.setProperty("--mx", `${Math.round(x - rect.left)}px`);
      el.style.setProperty("--my", `${Math.round(y - rect.top)}px`);
    };
    const clear = () => {
      if (el) {
        el.style.removeProperty("--mx");
        el.style.removeProperty("--my");
      }
      el = null;
      rect = null;
    };
    const onOver = (e: PointerEvent) => {
      if (e.pointerType !== "mouse") return;
      const t = (e.target as Element | null)?.closest<HTMLElement>(SELECTOR) ?? null;
      if (t === el) return;
      clear();
      if (t) {
        el = t;
        rect = t.getBoundingClientRect();
      }
    };
    const onMove = (e: PointerEvent) => {
      if (!el) return;
      x = e.clientX;
      y = e.clientY;
      if (!raf) raf = requestAnimationFrame(flush);
    };
    const onOut = (e: PointerEvent) => {
      // leaving the surface (or the window): drop the position straight away
      if (!el) return;
      const to = e.relatedTarget as Node | null;
      if (!to || !el.contains(to)) clear();
    };
    const onScroll = () => {
      // the cached rectangle is stale after a scroll; refresh it lazily
      if (el) rect = el.getBoundingClientRect();
    };

    document.addEventListener("pointerover", onOver, { passive: true });
    document.addEventListener("pointermove", onMove, { passive: true });
    document.addEventListener("pointerout", onOut, { passive: true });
    window.addEventListener("scroll", onScroll, { passive: true, capture: true });
    return () => {
      document.removeEventListener("pointerover", onOver);
      document.removeEventListener("pointermove", onMove);
      document.removeEventListener("pointerout", onOut);
      window.removeEventListener("scroll", onScroll, true);
      if (raf) cancelAnimationFrame(raf);
      clear();
    };
  }, []);
  return null;
}
