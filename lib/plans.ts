/** Plan catalogue (shared by server and client). Prices are per subject, per month, in cents. */
export type Tier = "FREE" | "PLUS" | "PRO";

export const PLAN_PRICE_CENTS: Record<"PLUS" | "PRO", number> = { PLUS: 500, PRO: 1000 };
/** Annual billing: per subject, per year, in cents. Six subjects is $300 (Plus) or $600 (Pro), saving $60 and $120 against 12 monthly payments. */
export const PLAN_ANNUAL_CENTS: Record<"PLUS" | "PRO", number> = { PLUS: 5000, PRO: 10000 };
export type Interval = "month" | "year";
/** Percentage saved by paying annually (12 months of monthly price vs the annual price), rounded: 17%. */
export const ANNUAL_DISCOUNT_PCT = Math.round((1 - PLAN_ANNUAL_CENTS.PRO / (PLAN_PRICE_CENTS.PRO * 12)) * 100);
/** How many questions of a subject each tier can open (in topic order). */
export const QUESTION_LIMIT: Record<Tier, number> = { FREE: 25, PLUS: 200, PRO: Infinity };
/** Plus students get this many AI coursework checks per calendar month (Pro is unlimited, Free has none). */
export const PLUS_COURSEWORK_CHECKS = 2;
/** Students can choose up to this many subjects, so a full set is 6x the per-subject price. */
export const MAX_SUBJECTS = 6;

export const TIER_INFO: Record<Tier, { name: string; blurb: string; features: string[] }> = {
  FREE: { name: "Free", blurb: "Try Atlas on every subject you pick.", features: ["25 questions per subject", "Flashcards", "1 coursework exemplar"] },
  PLUS: { name: "Plus", blurb: "Serious question practice.", features: ["200 questions per subject", "Flashcards", "1 coursework exemplar", "2 AI coursework checks per month"] },
  PRO: {
    name: "Pro",
    blurb: "Everything Atlas does, for that subject.",
    features: [
      "The full question bank",
      "AI coursework checker and all exemplars",
      "Diagnostic tests, custom practice tests and study planner",
      "Video solutions and mock exams",
      "Personal Project planner and human consultancy",
      "The AI tutor, with no usage restrictions on student features",
    ],
  },
};

export const TIER_RANK: Record<Tier, number> = { FREE: 0, PLUS: 1, PRO: 2 };
