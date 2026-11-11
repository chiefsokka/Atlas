/**
 * Subject colours are stored in the database (hex values from the original palettes) but are drawn from the
 * active theme: each known subject maps to a slot, and a slot is a blend of the theme's accent and text colours,
 * so every subject keeps a distinct shade and the whole set re-colours when the palette changes.
 * Any other (custom) colour an admin has set passes through untouched.
 */
const SLOT: Record<string, number> = {
  // original pastels
  "#A8D8EA": 0, "#A8E6CF": 1, "#F7D6E0": 2, "#FDE8C8": 3, "#D4C5F9": 4, "#FFE0B2": 5, "#C8F0C8": 6, "#FFF0B3": 7, "#7C6FCD": 1,
  // forest palette values (what the legacy rows were mapped to)
  "#9DB1A0": 0, "#4C6F60": 1, "#2B5145": 2, "#8A9A7E": 3, "#C4A672": 4, "#1C3A31": 5, "#7E9887": 6, "#B3A98C": 7,
};

// [accent share %, blended with what]: eight clearly different shades per theme.
const SHADES: [number, "text-primary" | "text-muted" | "bg"][] = [
  [100, "bg"], [72, "text-muted"], [48, "text-muted"], [85, "text-primary"],
  [60, "bg"], [36, "text-primary"], [78, "bg"], [55, "text-primary"],
];

export const SUBJECT_FALLBACK = "rgb(var(--color-accent))";

export function subjectColor(color?: string | null): string {
  if (!color) return SUBJECT_FALLBACK;
  const slot = SLOT[color.toUpperCase()];
  if (slot === undefined) return color;
  const [pct, other] = SHADES[slot];
  return `color-mix(in srgb, rgb(var(--color-accent)) ${pct}%, rgb(var(--color-${other})))`;
}
