/**
 * Reads the active palette's colours from the CSS custom properties that scripts/gen-themes.py writes
 * (--lx-*), so canvas / SVG visuals can follow the theme. Browser only.
 */
export type RGB = [number, number, number];
export interface PaletteColors {
  dark: boolean;
  bg: RGB; bg2: RGB; ink: RGB; mute: RGB;
  a: RGB; a2: RGB; a3: RGB; on: RGB;
  b1: RGB; b2: RGB; b3: RGB;
}

export const THEME_EVENT = "atlas:theme-applied";

function parse(v: string, fallback: RGB): RGB {
  v = v.trim();
  let m = /^#([0-9a-f]{6})$/i.exec(v);
  if (m) return [parseInt(m[1].slice(0, 2), 16), parseInt(m[1].slice(2, 4), 16), parseInt(m[1].slice(4, 6), 16)];
  m = /^#([0-9a-f]{3})$/i.exec(v);
  if (m) return [0, 1, 2].map((i) => parseInt(m![1][i] + m![1][i], 16)) as RGB;
  const r = /rgba?\(\s*(\d+)[ ,]+(\d+)[ ,]+(\d+)/i.exec(v);
  if (r) return [+r[1], +r[2], +r[3]];
  return fallback;
}

export function readPalette(): PaletteColors {
  const el = document.documentElement;
  const cs = getComputedStyle(el);
  const g = (n: string, f: RGB) => parse(cs.getPropertyValue("--lx-" + n), f);
  return {
    dark: el.classList.contains("dark") || !el.hasAttribute("data-palette"),
    bg: g("bg", [14, 23, 19]), bg2: g("bg2", [18, 31, 25]), ink: g("ink", [237, 231, 216]), mute: g("mute", [157, 176, 165]),
    a: g("a", [196, 166, 114]), a2: g("a2", [127, 181, 154]), a3: g("a3", [227, 201, 143]), on: g("on", [20, 32, 27]),
    b1: g("b1", [31, 74, 59]), b2: g("b2", [107, 90, 44]), b3: g("b3", [39, 75, 62]),
  };
}

/** Calls cb whenever a palette is applied (picker, first-run prompt, restore). Returns an unsubscribe. */
export function onPaletteChange(cb: () => void): () => void {
  window.addEventListener(THEME_EVENT, cb);
  return () => window.removeEventListener(THEME_EVENT, cb);
}

export const rgba = (c: RGB, a: number) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;
export const mixRGB = (a: RGB, b: RGB, t: number): RGB => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t].map(Math.round) as RGB;
export const hex = (c: RGB) => "#" + c.map((x) => Math.max(0, Math.min(255, x)).toString(16).padStart(2, "0")).join("");
