/**
 * The MYP subject catalogue, following the eight subject groups on
 * https://www.ibo.org/programmes/middle-years-programme/curriculum/
 *
 * Students pick the specific subjects they actually take. Schools choose how each group is
 * taught (discrete, integrated or modular), so every common discipline is offered here.
 * Shared by the seed script, the signup/onboarding picker and the profile page.
 */

export interface MypGroup {
  key: string;
  name: string;
  /** one-line description shown in the picker */
  blurb: string;
  color: string;
  icon: string;
  order: number;
  subjects: string[];
}

export const MYP_GROUPS: MypGroup[] = [
  {
    key: "language-acquisition",
    name: "Language acquisition",
    blurb: "An additional language, taught in six phases.",
    color: "#B3A98C",
    icon: "languages",
    order: 1,
    subjects: [
      "Language Acquisition: English",
      "Language Acquisition: French",
      "Language Acquisition: Spanish",
      "Language Acquisition: German",
      "Language Acquisition: Mandarin",
      "Language Acquisition: Arabic",
      "Language Acquisition: Hindi",
      "Language Acquisition: Bengali",
      "Language Acquisition: Japanese",
      "Language Acquisition: Italian",
    ],
  },
  {
    key: "language-literature",
    name: "Language and literature",
    blurb: "Your first language: texts, writing and analysis.",
    color: "#2B5145",
    icon: "book-open",
    order: 2,
    subjects: [
      "Language and Literature: English",
      "Language and Literature: French",
      "Language and Literature: Spanish",
      "Language and Literature: German",
      "Language and Literature: Mandarin",
      "Language and Literature: Arabic",
      "Language and Literature: Hindi",
      "Language and Literature: Bengali",
    ],
  },
  {
    key: "individuals-societies",
    name: "Individuals and societies",
    blurb: "Humanities and social sciences.",
    color: "#8A9A7E",
    icon: "globe",
    order: 3,
    subjects: [
      "History",
      "Geography",
      "Economics",
      "Business Management",
      "Global Politics",
      "Psychology",
      "Sociology",
      "Philosophy",
      "Integrated Humanities",
    ],
  },
  {
    key: "sciences",
    name: "Sciences",
    blurb: "Inquiry into the natural world.",
    color: "#4C6F60",
    icon: "flask-conical",
    order: 4,
    subjects: ["Biology", "Chemistry", "Physics", "Integrated Sciences"],
  },
  {
    key: "mathematics",
    name: "Mathematics",
    blurb: "Standard or extended, depending on your school.",
    color: "#9DB1A0",
    icon: "calculator",
    order: 5,
    subjects: ["Mathematics", "Mathematics: Extended"],
  },
  {
    key: "arts",
    name: "Arts",
    blurb: "Creating, performing and presenting.",
    color: "#C4A672",
    icon: "palette",
    order: 6,
    subjects: ["Visual Arts", "Music", "Theatre", "Dance", "Media Arts"],
  },
  {
    key: "physical-health-education",
    name: "Physical and health education",
    blurb: "Movement, health and wellbeing.",
    color: "#7E9887",
    icon: "heart-pulse",
    order: 7,
    subjects: ["Physical and Health Education"],
  },
  {
    key: "design",
    name: "Design",
    blurb: "Design thinking and making.",
    color: "#1C3A31",
    icon: "pen-tool",
    order: 8,
    subjects: ["Design"],
  },
];

/** Flat list with a stable sort order, ready for upserting. */
export function allMypSubjects() {
  let n = 0;
  return MYP_GROUPS.flatMap((g) =>
    g.subjects.map((name) => ({ name, group: g.key, color: g.color, icon: g.icon, order: ++n }))
  );
}

/** Legacy group-level rows from the first version of the seed. */
export const LEGACY_GROUP_SUBJECT_NAMES = [
  "Mathematics",
  "Sciences",
  "Language & Literature",
  "Individuals & Societies",
  "Arts",
  "Design",
  "Physical & Health Education",
  "Language Acquisition",
];
