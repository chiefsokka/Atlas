/** Public, indexable content for the marketing pages (subjects, guides, comparison). Facts here are the IB's published MYP criteria; no statistics or testimonials are invented. */

export interface Criterion { letter: string; name: string; what: string }
export interface SubjectInfo {
  slug: string;
  name: string;
  group: string;
  blurb: string;
  criteria: Criterion[];
  revise: string[];
  /** A short free worked example so the page carries real, useful content. */
  sample: { question: string; approach: string };
}

export const SUBJECTS: SubjectInfo[] = [
  {
    slug: "mathematics",
    name: "Mathematics",
    group: "Mathematics",
    blurb: "Topical MYP maths questions with mark schemes, organised by unit, from number and algebra to geometry, statistics and probability.",
    criteria: [
      { letter: "A", name: "Knowing and understanding", what: "Select and apply the right mathematics to solve problems in familiar and unfamiliar situations." },
      { letter: "B", name: "Investigating patterns", what: "Spot patterns, describe them as rules and prove or verify them." },
      { letter: "C", name: "Communicating", what: "Use mathematical language and forms of representation, and lay out working clearly." },
      { letter: "D", name: "Applying mathematics in real-life contexts", what: "Choose a strategy for a real situation, solve it and judge whether the answer makes sense." },
    ],
    revise: ["Do short topical sets after each unit instead of one big session before the exam.", "Always write the working: method marks are awarded even when the final answer is wrong.", "Redo every question you got wrong a week later without looking at the mark scheme."],
    sample: { question: "A rectangle's length is 3 cm more than its width, and its area is 40 cm². Find the width.", approach: "Let the width be w, so w(w + 3) = 40. Rearrange to w² + 3w − 40 = 0 and factorise to (w + 8)(w − 5) = 0. Width cannot be negative, so w = 5 cm. State the rejected solution and why: that is the reasoning mark." },
  },
  {
    slug: "sciences",
    name: "Sciences",
    group: "Sciences",
    blurb: "MYP biology, chemistry and physics questions with mark schemes, covering the knowledge, inquiry and evaluation skills the sciences assess.",
    criteria: [
      { letter: "A", name: "Knowing and understanding", what: "Recall and use scientific knowledge, and apply it to solve problems and construct arguments." },
      { letter: "B", name: "Inquiring and designing", what: "Pose a testable question, state variables and design a method that can be repeated." },
      { letter: "C", name: "Processing and evaluating", what: "Present and interpret data, draw conclusions and judge how reliable the method was." },
      { letter: "D", name: "Reflecting on the impacts of science", what: "Discuss how science is applied and its effects on people, society and the environment." },
    ],
    revise: ["For every practical, name the independent, dependent and controlled variables out loud.", "Practise reading graphs and tables: most lost marks come from not using the data in the answer.", "Learn command terms: 'describe' and 'explain' ask for different things."],
    sample: { question: "Explain why a metal spoon feels colder than a wooden spoon at the same room temperature.", approach: "Both are at room temperature, so the difference is conduction. Metal is a good conductor, so it moves heat away from your hand quickly and feels cold; wood is an insulator, so heat leaves your hand slowly. Link cause to effect in one chain: that is what 'explain' rewards." },
  },
  {
    slug: "individuals-and-societies",
    name: "Individuals and Societies",
    group: "Individuals and societies",
    blurb: "Humanities practice for MYP history, geography and integrated humanities, built around source analysis and extended responses.",
    criteria: [
      { letter: "A", name: "Knowing and understanding", what: "Use subject terminology and show understanding of concepts, contexts and processes." },
      { letter: "B", name: "Investigating", what: "Form a focused research question, plan and follow a method, and use sources." },
      { letter: "C", name: "Communicating", what: "Organise information and ideas clearly and reference sources properly." },
      { letter: "D", name: "Thinking critically", what: "Analyse concepts and evidence, compare perspectives and judge the value and limitations of sources." },
    ],
    revise: ["For source questions, always comment on origin, purpose, value and limitation.", "Practise building an argument: point, evidence, explanation, link back to the question.", "Make a one-page timeline or case-study sheet per unit."],
    sample: { question: "How useful is a government poster from a time of war as evidence of public opinion?", approach: "Say what it shows, then judge it: its purpose was to persuade, so it shows what the authorities wanted people to think, not necessarily what they thought. It is more useful for studying propaganda methods than public opinion. Finish with a limited-but-valuable judgement." },
  },
  {
    slug: "language-and-literature",
    name: "Language and Literature",
    group: "Language and literature",
    blurb: "English and Bangla language and literature practice, with analysis and writing tasks marked against the four MYP criteria.",
    criteria: [
      { letter: "A", name: "Analysing", what: "Analyse the content, context, language, structure, technique and style of texts and their relationship to the audience." },
      { letter: "B", name: "Organizing", what: "Organise opinions and ideas in a coherent, logical way, using a structure suited to the task." },
      { letter: "C", name: "Producing text", what: "Produce texts that show personal engagement, imagination and thought, and make stylistic choices." },
      { letter: "D", name: "Using language", what: "Use accurate, varied language and appropriate conventions in speech and writing." },
    ],
    revise: ["Annotate for the writer's choices and their effect, not just for devices.", "Plan every extended response in two minutes: three points, each with a quotation.", "Read your own writing aloud to catch errors in sentence control."],
    sample: { question: "How does the writer create a sense of tension in the opening of the passage?", approach: "Name the choice, quote it, and explain the effect on the reader: for example short sentences that speed the pace, or a delayed reveal that holds attention. Keep each paragraph to one idea and always end on the effect." },
  },
  {
    slug: "language-acquisition",
    name: "Language Acquisition",
    group: "Language acquisition",
    blurb: "Practice for MYP language acquisition, with reading, writing and communication tasks aligned to the four criteria.",
    criteria: [
      { letter: "A", name: "Comprehending spoken and visual text", what: "Understand and respond to spoken and visual texts." },
      { letter: "B", name: "Comprehending written and visual text", what: "Understand and respond to written and visual texts." },
      { letter: "C", name: "Communicating in response to spoken, written and visual text", what: "Interact and express ideas appropriately in the language." },
      { letter: "D", name: "Using language in spoken and written form", what: "Use accurate vocabulary, grammar and conventions." },
    ],
    revise: ["Little and often: ten minutes of vocabulary daily beats one long session.", "Re-use new words in your own sentences the same day.", "Practise answering from the text only: quote the part that proves your answer."],
    sample: { question: "Read the short text and explain two reasons the writer gives for the change.", approach: "Find the two reasons in the text, answer in your own words where the question asks for it, and keep each answer to a clear complete sentence. Do not add outside opinions: only what the text supports." },
  },
  {
    slug: "design",
    name: "Design",
    group: "Design",
    blurb: "MYP design cycle practice: inquiring, developing ideas, creating the solution and evaluating it.",
    criteria: [
      { letter: "A", name: "Inquiring and analysing", what: "Explain the need for a solution, research the problem and write a design brief." },
      { letter: "B", name: "Developing ideas", what: "Write design specifications, develop feasible ideas and present the chosen design." },
      { letter: "C", name: "Creating the solution", what: "Plan the making, follow the plan and justify any changes." },
      { letter: "D", name: "Evaluating", what: "Design testing methods, evaluate success against the specification and explain the impact." },
    ],
    revise: ["Keep every specification measurable so you can test it in criterion D.", "Record changes to your plan as you go, with the reason for each.", "Evaluate against your own specification, not against opinion."],
    sample: { question: "Write one measurable design specification for a school water bottle holder.", approach: "'Must hold a 750 ml bottle and survive being dropped from 1 m without cracking' is measurable and testable. 'Should be strong' is not." },
  },
];

export const SUBJECT_BY_SLUG: Record<string, SubjectInfo> = Object.fromEntries(SUBJECTS.map((s) => [s.slug, s]));

export const COMMAND_TERMS: { term: string; meaning: string }[] = [
  { term: "Analyse", meaning: "Break something down into parts to show how they relate and what they reveal." },
  { term: "Apply", meaning: "Use knowledge or a method in a new situation." },
  { term: "Calculate", meaning: "Work out a numerical answer and show the working." },
  { term: "Compare", meaning: "Give similarities and differences, in the same breath." },
  { term: "Define", meaning: "Give the precise meaning of a term." },
  { term: "Describe", meaning: "Give a detailed account of what something is or looks like, without explaining why." },
  { term: "Discuss", meaning: "Give a balanced review that covers different points of view." },
  { term: "Evaluate", meaning: "Weigh strengths and limitations and reach a judgement." },
  { term: "Explain", meaning: "Give reasons or causes: say how and why." },
  { term: "Identify", meaning: "Pick out or name something from a set." },
  { term: "Justify", meaning: "Give valid reasons or evidence to support an answer." },
  { term: "Outline", meaning: "Give a brief account or summary." },
  { term: "State", meaning: "Give a short, specific answer with no explanation." },
  { term: "Suggest", meaning: "Propose a possible answer or solution." },
];

export const PP_CRITERIA: Criterion[] = [
  { letter: "A", name: "Investigating", what: "Define a clear goal and global context, identify prior learning and show research that informs your project." },
  { letter: "B", name: "Planning", what: "Develop criteria for your product or outcome, plan it, and record your progress with a process journal." },
  { letter: "C", name: "Taking action", what: "Create the product or outcome, show thinking skills, communication and social skills, and self-management." },
  { letter: "D", name: "Reflecting", what: "Evaluate the quality of the product against your criteria, and reflect on your learning and its impact." },
];
