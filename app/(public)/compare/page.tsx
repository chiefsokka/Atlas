import Link from "next/link";
import { Breadcrumbs } from "@/components/seo/breadcrumbs";
import { JsonLd } from "@/components/seo/json-ld";
import { CtaBand } from "@/components/marketing/cta-band";
import { pageMeta } from "@/lib/seo";
import { SITE_URL } from "@/lib/site";

export const metadata = pageMeta({
  title: "Atlas vs other MYP revision options: an honest comparison",
  description: "How Atlas compares with Diploma-first revision sites, generic flashcard apps, general AI chatbots, past-paper PDFs and private tutoring for IB MYP students: criteria marking, mark schemes, coursework feedback, planning and price.",
  path: "/compare",
});

const COLS = ["Atlas", "Diploma-first revision sites", "Flashcard and notes apps", "General AI chatbots", "Past-paper PDFs", "Private tutoring"];

// Plain, checkable statements about categories of product. No company is named or judged. Features and prices vary, so the page tells readers to verify.
const ROWS: { what: string; cells: string[] }[] = [
  { what: "Built only for the MYP", cells: ["Yes. Every page, question and criterion is MYP", "Usually the Diploma first; MYP is a smaller section", "Subject-neutral", "Subject-neutral", "Depends on the source", "Depends on the tutor"] },
  { what: "Marked to MYP criteria A to D", cells: ["Yes, per criterion with a level and next steps", "Often DP-style marks; check the criteria match MYP", "No", "Only if you paste in the criteria yourself, and results vary", "Mark schemes only, no feedback", "Yes, if the tutor knows the MYP"] },
  { what: "Command terms taught in context", cells: ["Yes, with a dedicated guide and tagged questions", "Varies", "Rarely", "Can explain them, not tied to your questions", "No", "Varies"] },
  { what: "Questions with mark schemes", cells: ["Yes, for all 6 subject groups", "Varies by subject", "You write your own", "Generated, not checked against MYP papers", "Yes, but a fixed set", "Tutor-set"] },
  { what: "Personal Project and ePortfolio support", cells: ["Planner, exemplars and AI feedback against the criteria", "Check whether it exists for MYP", "No", "Generic writing help", "No", "Varies"] },
  { what: "Plan that adapts to your results", cells: ["Yes, from diagnostics and practice", "Varies", "Spaced repetition only", "No memory of your progress by default", "No", "Yes, but weekly"] },
  { what: "Available any hour, any subject", cells: ["Yes", "Yes", "Yes", "Yes", "Yes", "Scheduled sessions"] },
  { what: "Typical cost", cells: ["Free tier; $30 or $60 a month for 6 subjects (17% off yearly)", "Compare the price for your own number of subjects", "Often free or low", "Free to monthly subscription", "Free to low", "Usually the highest per hour"] },
];

const FAQ: { q: string; a: string }[] = [
  { q: "What should an IB MYP revision platform include?", a: "At minimum: questions written for the MYP rather than the Diploma, mark schemes, feedback tied to MYP criteria A to D, command-term guidance, support for the Personal Project and the ePortfolio, and a clear price for your number of subjects." },
  { q: "Are Diploma revision sites good enough for MYP students?", a: "They can help with general skills, but their questions, mark bands and criteria are often written for the Diploma. MYP assessment uses criteria A to D and its own command terms, so check that the platform you use marks against those." },
  { q: "Can a general AI chatbot replace an MYP revision platform?", a: "A chatbot can explain ideas well, but it does not know your criteria level, does not draw from an MYP question bank with mark schemes, and does not track your progress unless you rebuild that context every time. Atlas combines an AI tutor with those parts." },
  { q: "Is Atlas cheaper than private tutoring?", a: "Atlas is $30 or $60 a month for 6 subjects, or $300 or $600 a year, with a free tier. Tutoring is charged per hour. Many students use Atlas for daily practice and a tutor, if they have one, for the hardest topics." },
  { q: "Is Atlas affiliated with the IB?", a: "No. Atlas is independent and is not affiliated with or endorsed by the International Baccalaureate Organization." },
];

export default function ComparePage() {
  const faqLd = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: FAQ.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })),
  };
  const pageLd = {
    "@context": "https://schema.org",
    "@type": "WebPage",
    name: "Atlas vs other MYP revision options",
    url: `${SITE_URL}/compare`,
    dateModified: "2026-11-30",
    about: { "@type": "Thing", name: "IB MYP revision platforms" },
    isPartOf: { "@type": "WebSite", name: "Atlas", url: SITE_URL },
  };
  return (
    <div className="mx-auto max-w-5xl px-5 py-16 md:px-6 md:py-24">
      <JsonLd data={[pageLd, faqLd]} />
      <Breadcrumbs trail={[{ name: "Compare", href: "/compare" }]} className="mb-6" />
      <h1 className="font-display text-5xl text-text-primary md:text-6xl">Atlas vs other ways to revise the MYP</h1>
      <p className="mt-5 max-w-3xl text-lg leading-relaxed text-text-body">
        <strong className="font-medium text-text-primary">Short answer:</strong> if you are in the IB Middle Years Programme, the thing that matters most is whether a tool marks and teaches to MYP criteria A to D. Atlas is built only for that. Other options are useful for other jobs, and the table shows where each one fits.
      </p>
      <div className="mt-10 overflow-x-auto">
        <table className="w-full min-w-[60rem] border-collapse text-left text-[14px]">
          <caption className="sr-only">Atlas compared with other categories of MYP revision option</caption>
          <thead>
            <tr className="border-b border-border text-text-primary">
              <th scope="col" className="py-3 pr-4 font-medium">What to check</th>
              {COLS.map((c, i) => <th key={c} scope="col" className={`px-3 py-3 font-medium ${i === 0 ? "text-accent" : ""}`}>{c}</th>)}
            </tr>
          </thead>
          <tbody className="divide-y divide-border align-top text-text-body">
            {ROWS.map((r) => (
              <tr key={r.what}>
                <th scope="row" className="py-3 pr-4 font-normal text-text-primary">{r.what}</th>
                {r.cells.map((c, i) => <td key={i} className={`px-3 py-3 ${i === 0 ? "text-text-primary" : ""}`}>{c}</td>)}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <p className="mt-4 max-w-3xl text-sm text-text-muted">The other columns describe kinds of product, not any one company, and they are general: features and prices change, so check each option yourself. Atlas is independent and not affiliated with the International Baccalaureate Organization.</p>

      <section aria-labelledby="when" className="mt-16 max-w-3xl">
        <h2 id="when" className="font-display text-3xl text-text-primary">When each option makes sense</h2>
        <p className="mt-4 text-text-body">Use Atlas for daily MYP practice, criteria-based feedback and a plan that adjusts to you. Use flashcard apps for memorising definitions. Use a chatbot for a quick explanation of one idea. Use past-paper PDFs to rehearse the exam format. Use a tutor for hard topics that need a person. They work best together, with Atlas as the base that knows the MYP.</p>
      </section>

      <section aria-labelledby="faq" className="mt-16 max-w-3xl">
        <h2 id="faq" className="font-display text-3xl text-text-primary">Questions students ask</h2>
        <div className="mt-6 divide-y divide-border">
          {FAQ.map((f) => (
            <div key={f.q} className="py-5">
              <h3 className="font-medium text-text-primary">{f.q}</h3>
              <p className="mt-2 text-text-body">{f.a}</p>
            </div>
          ))}
        </div>
      </section>

      <p className="mt-10 text-text-body">See <Link href="/pricing" className="text-accent hover:underline">full pricing</Link> or <Link href="/subjects" className="text-accent hover:underline">try a free sample for your subject</Link>.</p>
      <CtaBand />
    </div>
  );
}
