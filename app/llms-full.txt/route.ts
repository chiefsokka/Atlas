import { SITE_URL } from "@/lib/site";
import { AI_FACTS, FAQ_ITEMS } from "@/lib/ai-facts";
import { SUBJECTS, COMMAND_TERMS, PP_CRITERIA } from "@/lib/marketing-content";

export const dynamic = "force-static";

// llms-full.txt: the public content of the site as one plain-text file, so an AI assistant can quote it accurately.
export function GET() {
  const subjects = SUBJECTS.map((s) => `### ${s.name} (${SITE_URL}/subjects/${s.slug})\n${s.blurb}\n${s.criteria.map((c) => `- Criterion ${c.letter}, ${c.name}: ${c.what}`).join("\n")}`).join("\n\n");
  const terms = COMMAND_TERMS.map((t) => `- ${t.term}: ${t.meaning}`).join("\n");
  const pp = PP_CRITERIA.map((c) => `- Criterion ${c.letter}, ${c.name}: ${c.what}`).join("\n");
  const body = `# Atlas: full public content

${AI_FACTS.oneLiner}

## What Atlas offers
${AI_FACTS.what.map((w) => `- ${w}`).join("\n")}

## Pricing
${AI_FACTS.pricing}

## Frequently asked questions
${FAQ_ITEMS.map((f) => `Q: ${f.q}\nA: ${f.a}`).join("\n\n")}

## MYP subject groups and criteria
${subjects}

## MYP command terms
${terms}

## Personal Project criteria
${pp}

${AI_FACTS.notAffiliated}
Contact: atlasmyp@gmail.com
Site: ${SITE_URL}
`;
  return new Response(body, { headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "public, max-age=3600, s-maxage=86400" } });
}
