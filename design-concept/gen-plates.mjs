// Generates the contour "plates" (layered relief shapes) used as the page's pictures.
// Deterministic: same seed, same shapes. Output: plates.json  { name: "<svg inner markup>" }
import { writeFileSync } from "node:fs";

function rng(seed) {
  let s = seed >>> 0;
  return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
}

// closed smooth path through points (Catmull-Rom -> cubic Bezier)
function smooth(pts) {
  const n = pts.length;
  let d = `M${pts[0][0].toFixed(1)},${pts[0][1].toFixed(1)}`;
  for (let i = 0; i < n; i++) {
    const p0 = pts[(i - 1 + n) % n], p1 = pts[i], p2 = pts[(i + 1) % n], p3 = pts[(i + 2) % n];
    const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
    const c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    d += `C${c1[0].toFixed(1)},${c1[1].toFixed(1)} ${c2[0].toFixed(1)},${c2[1].toFixed(1)} ${p2[0].toFixed(1)},${p2[1].toFixed(1)}`;
  }
  return d + "Z";
}

// one island: nested layers sharing a drifting centre, so it reads as relief rather than concentric rings
function island({ cx, cy, rx, ry, layers, colors, seed, drift = 0.1, rough = 0.2, n = 11 }) {
  const r = rng(seed);
  const base = Array.from({ length: n }, () => 1 + (r() - 0.5) * 2 * rough);
  const out = [];
  for (let k = 0; k < layers; k++) {
    const t = 1 - k / layers; // 1 -> small
    const scale = 0.18 + 0.82 * t;
    const ox = (k / layers) * rx * drift * 2.2, oy = -(k / layers) * ry * drift * 1.6;
    const pts = base.map((b, i) => {
      const a = (i / n) * Math.PI * 2;
      const wob = 1 + (r() - 0.5) * 0.08;
      return [cx + ox + Math.cos(a) * rx * scale * b * wob, cy + oy + Math.sin(a) * ry * scale * b * wob];
    });
    out.push(`<path d="${smooth(pts)}" fill="${colors[Math.min(k, colors.length - 1)]}"/>`);
  }
  return out.join("");
}

const sea = ["#0E3A4A", "#14566A", "#1F6F82", "#2F8594", "#5BA9B3", "#8FC6CC", "#CFE7E6", "#D9E2D2", "#EEF2E6"];

const plates = {};

plates.hero =
  island({ cx: 760, cy: 250, rx: 330, ry: 190, layers: 9, colors: sea.slice(0, 9), seed: 7, drift: 0.12 }) +
  island({ cx: 250, cy: 330, rx: 170, ry: 110, layers: 6, colors: sea.slice(2, 9), seed: 31, drift: 0.1 }) +
  `<circle cx="822" cy="196" r="13" fill="#F2B134"/>`;

plates.cta =
  island({ cx: 430, cy: 470, rx: 420, ry: 380, layers: 10, colors: ["#14566A", "#1F6F82", "#2F8594", "#4B9EAA", "#7FBFC6", "#A7D3D4", "#CFE7E6", "#D9E2D2", "#E6EDDC", "#F1F4E8"], seed: 91, drift: 0.14, rough: 0.22, n: 13 }) +
  `<circle cx="505" cy="372" r="20" fill="#F2B134"/>`;

plates.t1 = island({ cx: 80, cy: 60, rx: 70, ry: 46, layers: 5, colors: ["#14566A", "#2F8594", "#7FBFC6", "#CFE7E6", "#EEF2E6"], seed: 3, drift: 0.12 });
plates.t2 = island({ cx: 80, cy: 60, rx: 66, ry: 50, layers: 5, colors: ["#7FBFC6", "#CFE7E6", "#D9E2D2", "#EEF2E6", "#F2B134"], seed: 17, drift: 0.12 });
plates.t3 = island({ cx: 80, cy: 60, rx: 72, ry: 44, layers: 5, colors: ["#0E3A4A", "#14566A", "#2F8594", "#8FC6CC", "#CFE7E6"], seed: 44, drift: 0.12 });

// small relief used behind the live planner result and the accordion fragments
plates.field = island({ cx: 300, cy: 200, rx: 280, ry: 160, layers: 7, colors: ["#8FC6CC", "#A7D3D4", "#BDDDDC", "#CFE7E6", "#DCEBE3", "#D9E2D2", "#E6EDDC"], seed: 58, drift: 0.1 });

writeFileSync(new URL("./plates.json", import.meta.url), JSON.stringify(plates));
console.log("plates:", Object.keys(plates).map((k) => `${k} ${plates[k].length}b`).join(", "));
