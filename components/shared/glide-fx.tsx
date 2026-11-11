"use client";

import { useEffect } from "react";

/**
 * The navbar's liquid-glass lens, everywhere. One delegated listener: when the pointer (or keyboard focus) reaches an item
 * inside a bar, a lens of light springs across to it. Works on any container marked data-glide, every [role=tablist],
 * the portal side rail, and the landing subject / plan grids. Skipped in performance mode and for touch hover.
 */
const CONTAINERS = "[data-glide],[role='tablist'],.lx .subs,.lx .tiers,.lx .il";
const ITEM_FOR: [string, string][] = [
  ["[role='tablist']", "[role='tab']"],
  [".subs", ".sub"],
  [".tiers", ".tier"],
  [".il", "button"],
];

function itemSelector(c: HTMLElement): string {
  if (c.dataset.glide) return c.dataset.glide;
  for (const [cs, is] of ITEM_FOR) if (c.matches(cs)) return is;
  return "a,button";
}

function lensOf(c: HTMLElement): HTMLElement {
  let l = c.querySelector<HTMLElement>(":scope > .glide-lens");
  if (!l) {
    l = document.createElement("span");
    l.className = "glide-lens";
    l.setAttribute("aria-hidden", "true");
    c.appendChild(l);
    if (getComputedStyle(c).position === "static") c.style.position = "relative";
  }
  return l;
}

function place(c: HTMLElement, item: HTMLElement) {
  const l = lensOf(c);
  const cr = c.getBoundingClientRect();
  const ir = item.getBoundingClientRect();
  const x = ir.left - cr.left - c.clientLeft + c.scrollLeft;
  const y = ir.top - cr.top - c.clientTop + c.scrollTop;
  const fresh = l.dataset.on !== "true";
  if (fresh) l.style.transition = "none";
  l.style.width = `${ir.width}px`;
  l.style.height = `${ir.height}px`;
  l.style.borderRadius = getComputedStyle(item).borderRadius;
  l.style.transform = `translate3d(${x}px,${y}px,0)`;
  if (fresh) { void l.offsetWidth; l.style.transition = ""; }
  l.dataset.on = "true";
}

function hide(c: HTMLElement) {
  const l = c.querySelector<HTMLElement>(":scope > .glide-lens");
  if (l) l.dataset.on = "false";
}

function target(e: Event): { c: HTMLElement; item: HTMLElement } | null {
  const t = e.target as HTMLElement | null;
  if (!t || !t.closest) return null;
  const c = t.closest<HTMLElement>(CONTAINERS);
  if (!c) return null;
  const item = t.closest<HTMLElement>(itemSelector(c));
  if (!item || !c.contains(item) || item.hasAttribute("disabled") || item.getAttribute("aria-disabled") === "true") return null;
  return { c, item };
}

export function GlideFx() {
  useEffect(() => {
    const off = () => document.documentElement.getAttribute("data-perf") === "on" || document.documentElement.getAttribute("data-lite") === "on";
    const over = (e: PointerEvent) => {
      if (off() || e.pointerType === "touch") return;
      const t = target(e);
      if (t) place(t.c, t.item);
    };
    const focus = (e: FocusEvent) => {
      if (off()) return;
      const t = target(e);
      if (t && (e.target as HTMLElement).matches(":focus-visible")) place(t.c, t.item);
    };
    const down = (e: PointerEvent) => {
      if (off() || e.pointerType !== "touch") return;
      const t = target(e);
      if (t) { place(t.c, t.item); window.setTimeout(() => hide(t.c), 450); }
    };
    const out = (e: PointerEvent) => {
      const c = (e.target as HTMLElement | null)?.closest?.<HTMLElement>(CONTAINERS);
      if (c && !c.contains(e.relatedTarget as Node | null)) hide(c);
    };
    const blur = (e: FocusEvent) => {
      const c = (e.target as HTMLElement | null)?.closest?.<HTMLElement>(CONTAINERS);
      if (c && !c.contains(e.relatedTarget as Node | null)) hide(c);
    };
    document.addEventListener("pointerover", over, { passive: true });
    document.addEventListener("pointerout", out, { passive: true });
    document.addEventListener("pointerdown", down, { passive: true });
    document.addEventListener("focusin", focus);
    document.addEventListener("focusout", blur);
    return () => {
      document.removeEventListener("pointerover", over);
      document.removeEventListener("pointerout", out);
      document.removeEventListener("pointerdown", down);
      document.removeEventListener("focusin", focus);
      document.removeEventListener("focusout", blur);
    };
  }, []);
  return null;
}
