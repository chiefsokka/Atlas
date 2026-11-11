/**
 * Arts subjects (Visual Arts, Music, Drama, Dance, Design and the like) are assessed through portfolios and
 * performances, so they have no topical questions. They go to Exemplars instead of the question bank.
 */
const ARTS = /^(visual\s*arts?|arts?\b|music|drama|dance|theat(re|er)|media(\s*arts?)?|film|performing|design|digital\s*design|product\s*design)/i;

export function isArtsSubject(name: string | null | undefined): boolean {
  return !!name && ARTS.test(name.trim());
}

/** Exemplar subject labels that belong in the filter: arts subjects and the Personal Project. */
export function isExemplarSubject(name: string | null | undefined): boolean {
  return isArtsSubject(name) || /personal\s*project/i.test(name ?? "");
}
