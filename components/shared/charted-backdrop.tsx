"use client";

import { useEffect, useRef } from "react";
import { readPalette, onPaletteChange, rgba, mixRGB } from "@/lib/palette-colors";
import { perfOn } from "@/lib/perf-mode";

/**
 * The "charted landscape" behind the portals and sign-in pages: contour lines of a slow-moving terrain seen in
 * perspective, fading into fog, with a soft horizon glow. Same world as the landing page, drawn in 2D so it is cheap.
 * Static in performance mode and for reduced motion.
 */
export function ChartedBackdrop({ className = "", strength = 1 }: { className?: string; strength?: number }) {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const c = ref.current, g = c?.getContext("2d"); if (!c || !g) return;
    let W = 1, H = 1, dpr = 1, raf = 0, t = 0, last = 0, pal = readPalette(), run = true;
    const still = () => perfOn() || matchMedia("(prefers-reduced-motion: reduce)").matches;
    const fit = () => { const r = c.getBoundingClientRect(); dpr = Math.min(devicePixelRatio || 1, 1.5); W = Math.max(1, r.width); H = Math.max(1, r.height); c.width = W * dpr; c.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0); draw(); };
    const hgt = (x: number, z: number) => Math.sin(x * 0.9 + z * 0.35 + t * 0.12) * 0.5 + Math.sin(x * 0.37 - z * 0.8 - t * 0.07) * 0.8 + Math.sin(z * 1.7 + x * 0.2) * 0.25;
    function draw() {
      g!.clearRect(0, 0, W, H);
      const hz = H * 0.34, a = pal.a, a2 = pal.a2;
      const glow = g!.createRadialGradient(W * 0.62, hz, 0, W * 0.62, hz, Math.max(W, H) * 0.6);
      glow.addColorStop(0, rgba(mixRGB(pal.b1, a2, 0.35), (pal.dark ? 0.42 : 0.16) * strength)); glow.addColorStop(1, rgba(pal.b1, 0));
      g!.fillStyle = glow; g!.fillRect(0, 0, W, H);
      const rows = W < 700 ? 20 : 30, cols = W < 700 ? 44 : 84;
      for (let r = 0; r < rows; r++) {
        const d = r / (rows - 1), z = 1 + d * d * 13, y0 = hz + (H - hz) * (1 / z) * 1.05, sc = 1 / z;
        g!.beginPath();
        for (let k = 0; k <= cols; k++) {
          const u = k / cols - 0.5, wx = u * 16 * (0.25 + z * 0.3), x = W / 2 + u * W * 1.5, y = y0 - hgt(wx, z * 1.3) * H * 0.085 * sc * 3.2;
          k ? g!.lineTo(x, y) : g!.moveTo(x, y);
        }
        const fog = Math.pow(1 - d, 1.6);
        g!.strokeStyle = rgba(r % 5 === 0 ? a : a2, (r % 5 === 0 ? 0.3 : 0.13) * fog * strength * (pal.dark ? 1 : 0.7)); g!.lineWidth = r % 5 === 0 ? 1.1 : 0.7; g!.stroke();
      }
    }
    const loop = (now: number) => { raf = requestAnimationFrame(loop); if (!run || document.hidden || now - last < 50) return; last = now; t += 0.05; draw(); };
    fit();
    if (!still()) raf = requestAnimationFrame(loop);
    const onPerf = () => { cancelAnimationFrame(raf); if (!still()) raf = requestAnimationFrame(loop); else draw(); };
    const offPal = onPaletteChange(() => { pal = readPalette(); draw(); });
    window.addEventListener("resize", fit); window.addEventListener("atlas:perf", onPerf);
    return () => { run = false; cancelAnimationFrame(raf); offPal(); window.removeEventListener("resize", fit); window.removeEventListener("atlas:perf", onPerf); };
  }, [strength]);
  return <canvas ref={ref} className={`cu-backdrop ${className}`} aria-hidden />;
}
