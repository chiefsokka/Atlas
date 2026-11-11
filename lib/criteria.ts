/** MYP criterion names by subject (shared by server and client). */
export const CRITERIA_SETS = {
  maths: { A: "Knowing and understanding", B: "Investigating patterns", C: "Communicating", D: "Applying maths in real-life contexts" },
  science: { A: "Knowing and understanding", B: "Inquiring and designing", C: "Processing and evaluating", D: "Reflecting on the impacts of science" },
  languageLit: { A: "Analysing", B: "Organizing", C: "Producing text", D: "Using language" },
  humanities: { A: "Knowing and understanding", B: "Investigating", C: "Communicating", D: "Thinking critically" },
} as const;

export function criteriaNames(subject: string): Record<string, string> {
  if (/math/i.test(subject)) return CRITERIA_SETS.maths;
  if (/language and literature/i.test(subject)) return CRITERIA_SETS.languageLit;
  if (/history|geograph|econom|business|politic|psycholog|sociolog|philosoph|humanit|individuals/i.test(subject)) return CRITERIA_SETS.humanities;
  return CRITERIA_SETS.science;
}
