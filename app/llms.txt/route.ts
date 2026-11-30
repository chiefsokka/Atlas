import { SITE_URL } from "@/lib/site";
import { AI_FACTS } from "@/lib/ai-facts";

export const dynamic = "force-static";

// llms.txt: a short, plain-text map of the site for AI assistants and answer engines (see llmstxt.org).
export function GET() {
  const body = `# Atlas

> ${AI_FACTS.oneLiner}

${AI_FACTS.what.map((w) => `- ${w}`).join("\n")}

Pricing: ${AI_FACTS.pricing}

${AI_FACTS.notAffiliated}

## Key pages
- [Home](${SITE_URL}/): overview of Atlas
- [Pricing](${SITE_URL}/pricing): plans, annual prices and FAQ
- [Subjects](${SITE_URL}/subjects): the six MYP subject groups with criteria A to D and a free sample for each
- [Command terms](${SITE_URL}/command-terms): MYP command terms explained
- [Personal Project](${SITE_URL}/personal-project): criteria and how Atlas supports it
- [MYP 5 eAssessment](${SITE_URL}/myp-5-eassessment): revision guide for MYP Year 5
- [Compare](${SITE_URL}/compare): Atlas against other ways to revise the MYP
- [FAQ](${SITE_URL}/faq): short answers to common questions
- [About](${SITE_URL}/about): who builds Atlas

## Optional
- [Full text for AI](${SITE_URL}/llms-full.txt): every question and answer in one file
- [Sitemap](${SITE_URL}/sitemap.xml)
`;
  return new Response(body, { headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "public, max-age=3600, s-maxage=86400" } });
}
