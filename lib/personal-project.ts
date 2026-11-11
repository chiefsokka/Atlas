/**
 * The MYP Personal Project planner. Sections follow the structure of a real report:
 * Criterion A (planning), B (applying skills) and C (reflecting).
 */

export const GLOBAL_CONTEXTS = [
  { id: "identities", name: "Identities and relationships", blurb: "Who we are: beliefs, values, health, family, friends, communities, what it means to be human." },
  { id: "space-time", name: "Orientation in space and time", blurb: "Where and when: history, discoveries, journeys, migration, how the personal and the global connect." },
  { id: "expression", name: "Personal and cultural expression", blurb: "How we create and express ideas, feelings, culture and beliefs, and appreciate the arts." },
  { id: "innovation", name: "Scientific and technical innovation", blurb: "How we use the natural world, technology and the scientific method to solve problems." },
  { id: "globalization", name: "Globalization and sustainability", blurb: "How everything is connected: the environment, economies, resources, communities worldwide." },
  { id: "fairness", name: "Fairness and development", blurb: "Rights, justice, equality, peace, access and the sharing of finite resources." },
] as const;

export const ATL_CATEGORIES = [
  { id: "thinking", name: "Thinking", skills: ["Critical thinking", "Creative thinking", "Transfer"] },
  { id: "research", name: "Research", skills: ["Information literacy", "Media literacy"] },
  { id: "communication", name: "Communication", skills: ["Communication", "Collaboration"] },
  { id: "self-management", name: "Self-management", skills: ["Organisation", "Affective skills", "Reflection"] },
  { id: "social", name: "Social", skills: ["Collaboration", "Empathy and ethics"] },
] as const;

export interface PlanRow { id: string; start: string; end: string; objectives: string; resources: string }
export interface SuccessRow { id: string; spec: string; low: string; mid: string; high: string }
export interface ResearchRow { id: string; question: string; guiding: string }
export interface JournalRow { id: string; date: string; entry: string; atl: string; evidence: string }

export interface PPData {
  /* A: planning */
  idea: string;
  problem: string;
  product: string;
  learningGoal: string;
  interest: string;
  productGoal: string;
  audience: string;
  globalContext: string;
  gcExplain: string;
  strandNote: string;
  atlSkills: string[];
  atlLearning: string;
  atlProduct: string;
  actionPlan: PlanRow[];
  success: SuccessRow[];
  /* B: applying skills */
  research: ResearchRow[];
  journal: JournalRow[];
  sources: string;
  /* C: reflecting */
  impact: string;
  reflectLearning: string;
  reflectProduct: string;
  evidence: string;
  gibbs: { description: string; feelings: string; evaluation: string; analysis: string; conclusion: string; action: string };
}

export const EMPTY_PP: PPData = {
  idea: "", problem: "", product: "", learningGoal: "", interest: "", productGoal: "", audience: "",
  globalContext: "", gcExplain: "", strandNote: "", atlSkills: [], atlLearning: "", atlProduct: "",
  actionPlan: [], success: [], research: [], journal: [], sources: "",
  impact: "", reflectLearning: "", reflectProduct: "", evidence: "",
  gibbs: { description: "", feelings: "", evaluation: "", analysis: "", conclusion: "", action: "" },
};

/** Merge saved data over the empty shape, so older saves and missing keys never break the page. */
export function normalizePP(raw: unknown): PPData {
  const r = (raw && typeof raw === "object" ? raw : {}) as Partial<PPData>;
  const str = (v: unknown) => (typeof v === "string" ? v : "");
  const arr = <T,>(v: unknown): T[] => (Array.isArray(v) ? (v as T[]) : []);
  return {
    ...EMPTY_PP,
    idea: str(r.idea), problem: str(r.problem), product: str(r.product), learningGoal: str(r.learningGoal), interest: str(r.interest),
    productGoal: str(r.productGoal), audience: str(r.audience), globalContext: str(r.globalContext), gcExplain: str(r.gcExplain),
    strandNote: str(r.strandNote), atlSkills: arr<string>(r.atlSkills).filter((x) => typeof x === "string").slice(0, 20),
    atlLearning: str(r.atlLearning), atlProduct: str(r.atlProduct),
    actionPlan: arr<PlanRow>(r.actionPlan).slice(0, 60), success: arr<SuccessRow>(r.success).slice(0, 30),
    research: arr<ResearchRow>(r.research).slice(0, 30), journal: arr<JournalRow>(r.journal).slice(0, 200),
    sources: str(r.sources), impact: str(r.impact), reflectLearning: str(r.reflectLearning), reflectProduct: str(r.reflectProduct), evidence: str(r.evidence),
    gibbs: { ...EMPTY_PP.gibbs, ...(r.gibbs && typeof r.gibbs === "object" ? r.gibbs : {}) },
  };
}

/** The sections every project must have. `done` says whether the student has filled it in. */
export const REQUIRED: { key: string; label: string; step: "idea" | "plan" | "skills" | "reflect"; done: (d: PPData) => boolean }[] = [
  { key: "idea", label: "Idea", step: "idea", done: (d) => d.idea.trim().length > 3 },
  { key: "problem", label: "Problem tackled", step: "idea", done: (d) => d.problem.trim().length > 10 },
  { key: "product", label: "Product", step: "idea", done: (d) => d.product.trim().length > 3 },
  { key: "learningGoal", label: "Learning goal", step: "plan", done: (d) => d.learningGoal.trim().length > 10 },
  { key: "interest", label: "Link to personal interest", step: "plan", done: (d) => d.interest.trim().length > 10 },
  { key: "productGoal", label: "Product goal", step: "plan", done: (d) => d.productGoal.trim().length > 10 },
  { key: "audience", label: "Target audience", step: "plan", done: (d) => d.audience.trim().length > 3 },
  { key: "globalContext", label: "Global context", step: "plan", done: (d) => !!d.globalContext && d.gcExplain.trim().length > 20 },
  { key: "atl", label: "ATL skills", step: "skills", done: (d) => d.atlSkills.length > 0 && (d.atlLearning.trim().length > 10 || d.atlProduct.trim().length > 10) },
  { key: "actionPlan", label: "Action plan", step: "plan", done: (d) => d.actionPlan.filter((r) => r.objectives.trim()).length >= 3 },
  { key: "success", label: "Success criteria", step: "plan", done: (d) => d.success.filter((r) => r.spec.trim()).length >= 2 },
];

export function completion(d: PPData) {
  const items = REQUIRED.map((r) => ({ key: r.key, label: r.label, step: r.step, done: r.done(d) }));
  const done = items.filter((i) => i.done).length;
  return { items, done, total: items.length, pct: Math.round((done / items.length) * 100) };
}

/** What Pip returns for each idea. */
export interface PPIdea {
  title: string;
  pitch: string;
  problem: string;
  product: string;
  learningGoal: string;
  productGoal: string;
  audience: string;
  globalContext: string;
  whyContext: string;
  atlSkills: string[];
  firstSteps: string[];
  whyYou: string;
}

/** Pip's questions about the student's life and interests. */
export const PIP_QUESTIONS: { id: string; q: string; hint: string; options?: string[] }[] = [
  { id: "free", q: "What do you love doing when nobody is telling you what to do?", hint: "Hobbies, things you binge, rabbit holes you fall into." },
  { id: "good", q: "What are you good at, or what do friends and family ask your help with?", hint: "It can be small: explaining things, drawing, fixing, organising, listening." },
  { id: "problem", q: "Is there something around you that bothers you or feels unfair or broken?", hint: "At school, at home, in your town, online, in the world." },
  { id: "learn", q: "What would you like to learn or get much better at this year?", hint: "A skill, a subject, a craft, a language, a sport." },
  { id: "who", q: "Who would you most like to help, or reach, with your project?", hint: "Younger students, your community, people like you, a cause." },
  { id: "make", q: "What do you most enjoy making?", hint: "Pick any that fit.", options: ["Writing", "Art or design", "Film or photos", "Music or performance", "Building or crafting", "Code or apps", "Events or campaigns", "Research or experiments", "Teaching or tutoring", "Food or sport"] },
  { id: "time", q: "How much time and what resources do you realistically have?", hint: "Hours per week, a budget, tools, a mentor you could ask.", options: ["Under 2 hours a week", "2 to 4 hours a week", "5 or more hours a week", "Almost no budget", "Some budget", "I have a mentor"] },
];
