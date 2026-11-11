/**
 * Flowing contour lines drawn on a <canvas>. Shared by the landing page and the auth pages.
 * Pauses when off-screen, draws one static frame under reduced motion, and cleans up fully.
 */
type Tone = "dark" | "light";

import { readPalette, onPaletteChange } from "@/lib/palette-colors";

// Colours follow the active palette (read from --lx-* variables); refreshed whenever a palette is applied.
const TONES: Record<Tone, [string, string]> = {
  dark: ["rgba(157,177,160,", "rgba(196,166,114,"],
  light: ["rgba(28,58,49,", "rgba(140,110,58,"],
};
function refreshTones() {
  try {
    const p = readPalette();
    TONES.dark = [`rgba(${p.mute.join(",")},`, `rgba(${p.a.join(",")},`];
    TONES.light = [`rgba(${p.ink.join(",")},`, `rgba(${p.a.join(",")},`];
  } catch {}
}

interface Field {
  c: HTMLCanvasElement;
  ctx: CanvasRenderingContext2D;
  tone: Tone;
  seed: number;
  w: number;
  h: number;
  d: number;
  visible: boolean;
}

export function startFlow(canvases: HTMLCanvasElement[], reduce: boolean): () => void {
  const fields: Field[] = [];
  for (const c of canvases) {
    const ctx = c.getContext("2d");
    if (!ctx) continue;
    fields.push({
      c,
      ctx,
      tone: (c.dataset.tone as Tone) === "light" ? "light" : "dark",
      seed: Math.random() * 10,
      w: 0,
      h: 0,
      d: 1,
      visible: true,
    });
  }

  const fit = (f: Field) => {
    const r = f.c.getBoundingClientRect();
    // Lines are 1px strokes on a decorative field: 1x is plenty on phones and 1.5x caps the cost on dense screens.
    const d = Math.min(window.devicePixelRatio || 1, window.innerWidth < 700 ? 1 : 1.5);
    f.c.width = Math.max(1, Math.round(r.width * d));
    f.c.height = Math.max(1, Math.round(r.height * d));
    f.w = r.width;
    f.h = r.height;
    f.d = d;
  };

  const draw = (f: Field, time: number) => {
    const { ctx, w, h, d } = f;
    ctx.setTransform(d, 0, 0, d, 0, 0);
    ctx.clearRect(0, 0, w, h);
    const n = Math.max(1, Math.round(h / (w < 700 ? 34 : 26)));
    const [a, b] = TONES[f.tone];
    for (let i = 0; i < n; i++) {
      const y0 = (i / n) * h;
      const amp = 14 + 22 * Math.sin(i * 0.37 + f.seed);
      ctx.beginPath();
      for (let px = 0; px <= w; px += 16) {
        const y =
          y0 +
          Math.sin(px * 0.006 + time * 0.00035 + i * 0.21 + f.seed) * amp +
          Math.sin(px * 0.013 - time * 0.0005 + i * 0.5) * amp * 0.4;
        if (px) ctx.lineTo(px, y);
        else ctx.moveTo(px, y);
      }
      const hi = i % 9 === 0;
      ctx.strokeStyle = (hi ? b : a) + (hi ? 0.32 : 0.1 + 0.05 * Math.sin(i)) + ")";
      ctx.lineWidth = hi ? 1.4 : 1;
      ctx.stroke();
    }
  };

  const redraw = () => {
    fields.forEach((f) => {
      fit(f);
      draw(f, 0);
    });
  };
  refreshTones();
  redraw();
  const offTheme = onPaletteChange(() => { refreshTones(); redraw(); });
  // Phones fire resize when the URL bar slides; only re-fit when the width really changed, and debounce.
  let lastW = window.innerWidth;
  let resizeTimer = 0;
  const onResize = () => {
    window.clearTimeout(resizeTimer);
    resizeTimer = window.setTimeout(() => {
      if (window.innerWidth === lastW) return;
      lastW = window.innerWidth;
      redraw();
    }, 150);
  };
  window.addEventListener("resize", onResize);

  let raf = 0;
  let io: IntersectionObserver | null = null;
  if (!reduce && fields.length) {
    io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        const f = fields.find((x) => x.c === e.target);
        if (f) f.visible = e.isIntersecting;
      });
    });
    fields.forEach((f) => io!.observe(f.c));
    // ~20fps is smooth for slow drifting lines and frees the main thread. Nothing is drawn while the tab is
    // hidden or while Pip's intro owns the screen (the field is covered anyway).
    const frame = window.innerWidth < 700 ? 66 : 48;
    let last = 0;
    const loop = (t: number) => {
      raf = requestAnimationFrame(loop);
      if (t - last < frame) return;
      last = t;
      if (document.hidden || document.documentElement.classList.contains("pip-lock")) return;
      fields.forEach((f) => f.visible && draw(f, t));
    };
    raf = requestAnimationFrame(loop);
  }

  return () => {
    window.removeEventListener("resize", onResize);
    offTheme();
    window.clearTimeout(resizeTimer);
    cancelAnimationFrame(raf);
    io?.disconnect();
  };
}
