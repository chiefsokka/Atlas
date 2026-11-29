import Link from "next/link";
import { Breadcrumbs } from "@/components/seo/breadcrumbs";
import { JsonLd } from "@/components/seo/json-ld";
import { CtaBand } from "@/components/marketing/cta-band";
import { pageMeta } from "@/lib/seo";
import { PP_CRITERIA } from "@/lib/marketing-content";

export const metadata = pageMeta({
  title: "MYP Personal Project guide: criteria A to D, planner and feedback",
  description: "How the MYP Personal Project is assessed, how to choose an idea, structure the report and use a process journal, plus Atlas's planner and AI feedback against the criteria.",
  path: "/personal-project",
});

const STEPS = [
  { t: "Choose a goal you care about", d: "Pick something you can finish in the time you have and that you will enjoy working on. A clear goal is the base of criterion A." },
  { t: "Pick a global context", d: "Say why it matters beyond you. Your supervisor can help you choose the context that fits your goal." },
  { t: "Research and keep a process journal", d: "Record sources, decisions and problems as they happen. The journal is your evidence for criteria A to D." },
  { t: "Plan against your own success criteria", d: "Write measurable criteria for your product or outcome before you start making it." },
  { t: "Make it, adjusting as you go", d: "Show your skills and keep notes on what changed and why." },
  { t: "Evaluate and reflect", d: "Judge the result against your criteria, then reflect on what you learned and how you grew." },
];

export default function PersonalProjectPage() {
  const faq = [
    { q: "How is the MYP Personal Project assessed?", a: "Against four criteria: A Investigating, B Planning, C Taking action and D Reflecting. Each is marked from 0 to 7, for a total out of 28." },
    { q: "Can Atlas check my Personal Project?", a: "Yes. The AI coursework checker gives criterion-by-criterion feedback on your Personal Project. Plus includes 2 checks per month and Pro is unlimited." },
  ];
  const faqLd = { "@context": "https://schema.org", "@type": "FAQPage", mainEntity: faq.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })) };
  return (
    <div className="mx-auto max-w-3xl px-5 py-16 md:px-6 md:py-24">
      <Breadcrumbs trail={[{ name: "Personal Project", href: "/personal-project" }]} className="mb-6" />
      <JsonLd data={faqLd} />
      <h1 className="font-display text-5xl text-text-primary md:text-6xl">The MYP Personal Project, step by step</h1>
      <p className="mt-5 text-lg leading-relaxed text-text-body">The Personal Project is the biggest piece of independent work in MYP year 5. Here is how it is assessed and a simple order to work in. Always follow your school's own guide and deadlines.</p>

      <h2 className="mt-14 font-display text-3xl text-text-primary">The four criteria</h2>
      <dl className="mt-5 divide-y divide-border">
        {PP_CRITERIA.map((c) => (
          <div key={c.letter} className="py-4">
            <dt className="font-medium text-text-primary">Criterion {c.letter}: {c.name}</dt>
            <dd className="mt-1 text-text-body">{c.what}</dd>
          </div>
        ))}
      </dl>

      <h2 className="mt-14 font-display text-3xl text-text-primary">A simple order to work in</h2>
      <ol className="mt-5 space-y-4">
        {STEPS.map((s, i) => (
          <li key={s.t} className="flex gap-4">
            <span className="font-display text-3xl leading-none text-accent">{i + 1}</span>
            <div><p className="font-medium text-text-primary">{s.t}</p><p className="text-text-body">{s.d}</p></div>
          </li>
        ))}
      </ol>

      <h2 className="mt-14 font-display text-3xl text-text-primary">What Atlas adds</h2>
      <ul className="mt-4 list-disc space-y-2 pl-5 text-text-body">
        <li>A Personal Project planner with an idea generator to get you started (Pro).</li>
        <li>AI feedback on your draft, criterion by criterion (2 checks a month on Plus, unlimited on Pro).</li>
        <li>Coursework exemplars to see what the levels look like (1 on Free and Plus, all on Pro).</li>
      </ul>
      <p className="mt-4 text-sm text-text-muted">AI feedback is a guide, not a grade: your supervisor and the IB decide the final result.</p>

      <h2 className="mt-14 font-display text-3xl text-text-primary">Questions</h2>
      <dl className="mt-4 divide-y divide-border">
        {faq.map((f) => (
          <div key={f.q} className="py-4"><dt className="font-medium text-text-primary">{f.q}</dt><dd className="mt-1 text-text-body">{f.a}</dd></div>
        ))}
      </dl>
      <CtaBand title="Plan your Personal Project with Atlas" />
      <p className="mt-8 text-sm text-text-muted">See also the <Link href="/command-terms" className="hover:text-accent hover:underline">command terms guide</Link> and the <Link href="/myp-5-eassessment" className="hover:text-accent hover:underline">MYP 5 eAssessment guide</Link>.</p>
    </div>
  );
}
