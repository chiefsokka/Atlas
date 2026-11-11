"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";
import { startFlow } from "./flow";

/**
 * Behaviour for the server-rendered landing markup (.lp). Everything is scoped to the .lp root and
 * fully cleaned up on unmount. The page is complete and readable without this component.
 */
export function LandingBehavior() {
  const router = useRouter();

  useEffect(() => {
    const root = document.querySelector<HTMLElement>(".lp-landing");
    if (!root) return;
    const $ = <T extends Element = HTMLElement>(s: string) => root.querySelector<T>(s);
    const $$ = <T extends Element = HTMLElement>(s: string) => Array.from(root.querySelectorAll<T>(s));
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const cleanups: Array<() => void> = [];
    const on = <K extends keyof HTMLElementEventMap>(
      el: Element | Window,
      type: K | string,
      fn: (e: any) => void
    ) => {
      el.addEventListener(type, fn);
      cleanups.push(() => el.removeEventListener(type, fn));
    };

    // client-side navigation for internal links (hash links and modified clicks keep native behaviour)
    on(root, "click", (e: MouseEvent) => {
      const a = (e.target as Element).closest<HTMLAnchorElement>("a[href^='/']");
      if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      if (a.target && a.target !== "_self") return;
      e.preventDefault();
      router.push(a.getAttribute("href")!);
    });

    // contour plates: stagger the layers
    $$(".plate svg, .art svg").forEach((s) =>
      Array.from(s.querySelectorAll("path")).forEach((p, i) => (p as SVGElement).style.setProperty("--k", String(i % 12)))
    );

    // subjects: one fixed frame, crossfade
    const rows = $$(".index .row");
    const scenes = $$(".preview .scene");
    const show = (i: number) => {
      scenes.forEach((s, k) => s.classList.toggle("on", k === i));
      rows.forEach((r, k) => r.classList.toggle("on", k === i));
    };
    rows.forEach((r, i) => {
      on(r, "mouseenter", () => show(i));
      on(r, "focus", () => show(i));
    });
    show(0);

    // hero folders: every tab expands in place
    const stack = $(".stack");
    const folders = $$(".folder");
    const openFolder = (k: number) => {
      if (!stack) return;
      const cs = getComputedStyle(stack);
      const H = parseFloat(cs.getPropertyValue("--H")) || 330;
      const S = parseFloat(cs.getPropertyValue("--step")) || 64;
      const F = parseFloat(cs.getPropertyValue("--F")) || 520;
      const n = folders.length;
      folders.forEach((f, j) => {
        f.classList.toggle("open", j === k);
        f.style.setProperty("--shift", j > k ? H + "px" : "0px");
        f.querySelector(".tab")?.setAttribute("aria-expanded", String(j === k));
      });
      // only the open folder is tall; closed ones (including Video solutions) fold down to their band
      stack.style.setProperty("--B", (n - 1) * S + (k === n - 1 ? F : S + H) + "px");
    };
    folders.forEach((f, j) =>
      on(f, "click", (e: MouseEvent) => {
        if (f.classList.contains("open") || (e.target as Element).closest(".front")) return;
        openFolder(j);
      })
    );
    // planner: real arithmetic
    const w = $<HTMLInputElement>("#weeks"),
      h = $<HTMLInputElement>("#hours"),
      s = $<HTMLInputElement>("#subs");
    if (w && h && s) {
      const set = (id: string, v: string) => {
        const el = root.querySelector("#" + id);
        if (el) el.textContent = v;
      };
      const hrs = (x: number) => Math.round(x * 10) / 10 + " h";
      const fmt = (x: number) => {
        const m = Math.round(x * 60);
        const H = Math.floor(m / 60),
          M = m % 60;
        return H ? (M ? `${H} h ${M} min` : `${H} h`) : `${M} min`;
      };
      const calc = () => {
        const W = +w.value,
          Hh = +h.value,
          S = +s.value,
          T = W * Hh;
        set("o-weeks", String(W));
        set("o-hours", String(Hh));
        set("o-subs", String(S));
        set("r-total", hrs(T));
        set("r-per", fmt(Hh / S));
        (
          [
            [0.35, "l1"],
            [0.3, "l2"],
            [0.2, "l3"],
            [0.15, "l4"],
          ] as const
        ).forEach(([p, id]) => set(id, hrs(T * p)));
      };
      [w, h, s].forEach((i) => on(i, "input", calc));
      calc();
    }

    // faq: one card open at a time
    const cards = $$(".card");
    const setCard = (c: HTMLElement, isOn: boolean) => {
      const b = c.querySelector("button")!;
      const a = c.querySelector<HTMLElement>(".ans")!;
      b.setAttribute("aria-expanded", String(isOn));
      a.style.maxHeight = isOn ? a.scrollHeight + "px" : "0px";
    };
    cards.forEach((c) =>
      on(c.querySelector("button")!, "click", () => {
        const wasOpen = c.querySelector("button")!.getAttribute("aria-expanded") === "true";
        cards.forEach((k) => setCard(k, k === c && !wasOpen));
      })
    );
    if (cards[0]) setCard(cards[0], true);
    on(window, "resize", () =>
      cards.forEach((c) => {
        if (c.querySelector("button")!.getAttribute("aria-expanded") === "true") setCard(c, true);
      })
    );

    // flowing contour fields
    cleanups.push(startFlow($$<HTMLCanvasElement>("canvas.flow"), reduce));

    return () => cleanups.forEach((fn) => fn());
  }, [router]);

  return null;
}
