import { SCHOOLS } from "@/lib/schools-data";

export const OTHER_SCHOOL = "Other";

/** A school choice is valid if it is "Other" or an exact entry in the IB list. Returns the clean pair, or null. */
export function cleanSchool(school?: string | null, country?: string | null): { school: string; schoolCountry: string | null } | null {
  if (!school) return null;
  if (school === OTHER_SCHOOL) return { school: OTHER_SCHOOL, schoolCountry: null };
  const hit = SCHOOLS.find(([c, s]) => s === school && (!country || c === country));
  return hit ? { school: hit[1], schoolCountry: hit[0] } : null;
}
