"use client";

import { useEffect } from "react";

const FOCUSABLE = 'a[href],button:not([disabled]),input:not([disabled]),select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex="-1"])';

/**
 * Accessibility for every modal overlay (mode prompt, school prompt, first-run, dialogs) in one place:
 * while a [role=dialog][aria-modal=true] is on screen the page behind cannot scroll, Tab stays inside the
 * top-most dialog, and focus returns to where it was when the dialog closes.
 */
export function OverlayGuard() {
  useEffect(() => {
    let lastFocus: HTMLElement | null = null;
    let open = false;
    const top = () => {
      const all = document.querySelectorAll<HTMLElement>('[role="dialog"][aria-modal="true"]');
      return all.length ? all[all.length - 1] : null;
    };
    const sync = () => {
      const d = top();
      if (d && !open) {
        open = true;
        lastFocus = document.activeElement as HTMLElement | null;
        document.documentElement.style.overflow = "hidden";
        if (!d.contains(document.activeElement)) (d.querySelector<HTMLElement>(FOCUSABLE) ?? d).focus?.({ preventScroll: true });
      } else if (!d && open) {
        open = false;
        document.documentElement.style.overflow = "";
        if (lastFocus && document.contains(lastFocus)) lastFocus.focus?.({ preventScroll: true });
        lastFocus = null;
      }
    };
    const mo = new MutationObserver(sync);
    mo.observe(document.body, { childList: true, subtree: true });
    const onKey = (e: KeyboardEvent) => {
      if (e.key !== "Tab") return;
      const d = top();
      if (!d) return;
      const items = Array.from(d.querySelectorAll<HTMLElement>(FOCUSABLE)).filter((el) => el.offsetParent !== null);
      if (!items.length) { e.preventDefault(); return; }
      const first = items[0], last = items[items.length - 1];
      if (e.shiftKey && (document.activeElement === first || !d.contains(document.activeElement))) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && (document.activeElement === last || !d.contains(document.activeElement))) { e.preventDefault(); first.focus(); }
    };
    document.addEventListener("keydown", onKey);
    sync();
    return () => { mo.disconnect(); document.removeEventListener("keydown", onKey); document.documentElement.style.overflow = ""; };
  }, []);
  return null;
}
