/**
 * Atlas climb levels. A student's "ascent score" (0 to 100) blends how well they score (mastery) with how much
 * evidence there is (confidence), so a lucky streak on three questions cannot reach the summit.
 */
export interface Level {
  index: number;
  name: string;
  min: number;
  blurb: string;
}

export const LEVELS: Level[] = [
  { index: 0, name: "Trailhead", min: 0, blurb: "You are at the start of the path. Every question you answer lights the way." },
  { index: 1, name: "Base Camp", min: 8, blurb: "Camp is set. You know the basics and you are getting your bearings." },
  { index: 2, name: "Foothills", min: 20, blurb: "The climb has begun. Core ideas are sticking, and gaps are starting to show." },
  { index: 3, name: "Ridgeline", min: 34, blurb: "You are on the ridge: steady marks, with a few criteria holding you back." },
  { index: 4, name: "High Pass", min: 48, blurb: "Strong, consistent work across most criteria. The air is getting thin in the hard questions." },
  { index: 5, name: "Cloud Line", min: 62, blurb: "Above the clouds: reliable accuracy and clear methods, even on tougher questions." },
  { index: 6, name: "Summit Push", min: 76, blurb: "Almost there. Only small slips in method and communication stand between you and the top." },
  { index: 7, name: "Atlas Peak", min: 90, blurb: "The summit. Excellent, secure marks across criteria. Keep sharpening so you stay here." },
];

export function levelForScore(score: number): Level {
  let cur = LEVELS[0];
  for (const l of LEVELS) if (score >= l.min) cur = l;
  return cur;
}

export function nextLevel(index: number): Level | null {
  return LEVELS[index + 1] ?? null;
}

/** 0 to 1 progress through the current level toward the next. */
export function progressInLevel(score: number): number {
  const cur = levelForScore(score);
  const nxt = nextLevel(cur.index);
  if (!nxt) return 1;
  return Math.min(1, Math.max(0, (score - cur.min) / (nxt.min - cur.min)));
}
