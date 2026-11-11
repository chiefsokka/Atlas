/**
 * Glass tilt: elements matched by `selector` lean toward the pointer like a pane of glass and a soft highlight
 * follows the cursor. One delegated listener on `root`, only for mouse/pen with hover (touch keeps native scrolling),
 * one rAF write per frame, and everything is undone by the returned cleanup. Respects reduced motion.
 */
export function attachTilt(root: HTMLElement | Document, selector: string, opts: { max?: number; lift?: number } = {}): () => void {
  if (typeof matchMedia === "undefined") return () => {};
  if (!matchMedia("(hover: hover) and (pointer: fine)").matches || matchMedia("(prefers-reduced-motion: reduce)").matches) return () => {};
  const max = opts.max ?? 6;
  const lift = opts.lift ?? 3;
  let cur: HTMLElement | null = null;
  let raf = 0;
  let px = 0, py = 0;
  const owned = new WeakSet<HTMLElement>();

  const prep = (el: HTMLElement) => {
    if (owned.has(el)) return;
    owned.add(el);
    if (getComputedStyle(el).position === "static") el.style.position = "relative";
    const g = document.createElement("span");
    g.className = "tl-glare";
    g.setAttribute("aria-hidden", "true");
    el.appendChild(g);
  };

  const paint = () => {
    raf = 0;
    if (!cur) return;
    const r = cur.getBoundingClientRect();
    const x = (px - r.left) / r.width, y = (py - r.top) / r.height;
    const rx = (0.5 - y) * max * 2, ry = (x - 0.5) * max * 2;
    cur.style.transform = `perspective(900px) translate3d(0,${-lift}px,0) rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg)`;
    cur.style.setProperty("--mx", (x * 100).toFixed(1) + "%");
    cur.style.setProperty("--my", (y * 100).toFixed(1) + "%");
  };

  const leave = (el: HTMLElement) => {
    el.removeAttribute("data-tilting");
    el.style.transition = "transform 600ms cubic-bezier(.23,1,.32,1)";
    el.style.transform = "";
    window.setTimeout(() => { if (!el.hasAttribute("data-tilting")) el.style.transition = ""; }, 650);
  };

  const move = (e: Event) => {
    const pe = e as PointerEvent;
    if (pe.pointerType === "touch") return;
    const el = (pe.target as Element).closest<HTMLElement>(selector);
    if (el !== cur) {
      if (cur) leave(cur);
      cur = el;
      if (el) {
        prep(el);
        el.setAttribute("data-tilting", "");
        el.style.transitionDelay = "0ms";
        el.style.transition = "transform 140ms cubic-bezier(.23,1,.32,1), opacity 300ms";
      }
    }
    px = pe.clientX; py = pe.clientY;
    if (cur && !raf) raf = requestAnimationFrame(paint);
  };
  const out = (e: Event) => {
    const rt = (e as PointerEvent).relatedTarget as Node | null;
    if (cur && (!rt || !cur.contains(rt))) { /* handled by next move */ }
    if (!rt && cur) { leave(cur); cur = null; }
  };

  root.addEventListener("pointermove", move, { passive: true });
  document.addEventListener("pointerleave", out, true);
  return () => {
    root.removeEventListener("pointermove", move);
    document.removeEventListener("pointerleave", out, true);
    cancelAnimationFrame(raf);
    if (cur) leave(cur);
    (root instanceof Document ? root : root).querySelectorAll?.(".tl-glare").forEach((n) => n.remove());
  };
}
