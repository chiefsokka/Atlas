import { PricingPreview } from "@/components/marketing/pricing-preview";
import { Breadcrumbs } from "@/components/seo/breadcrumbs";
import { JsonLd } from "@/components/seo/json-ld";
import { pageMeta } from "@/lib/seo";

export const metadata = pageMeta({
  title: "Pricing: Free, Plus ($30) and Pro ($60) for 6 subjects",
  description: "Start free with 25 questions per subject. Plus is $30 a month for 6 subjects (200 questions each, 2 coursework checks). Pro is $60 a month for 6 subjects with everything unlocked. Save 17% with annual plans ($300 and $600). Cancel any time.",
  path: "/pricing",
});

/** Visible FAQ. The structured data below is built from the same list, so the page and the markup always match. */
const FAQ: { q: string; a: string }[] = [
  { q: "Is Atlas free?", a: "Yes. Every account starts free with 25 questions per subject, flashcards and up to 6 subjects. You only pay if you choose to upgrade a subject." },
  { q: "How does pricing work?", a: "Plus is $5 and Pro is $10 per subject per month, so a full set of 6 subjects is $30 on Plus or $60 on Pro. Annual plans are the best value: $300 for Plus (save $60) and $600 for Pro (save $120), a 17% discount. You can also upgrade only the subjects you need, and each subject has its own plan." },
  { q: "What do I get with Plus and Pro?", a: "Plus ($30 for 6 subjects) gives 200 questions per subject, flashcards, 1 coursework exemplar and 2 AI coursework checks per month. It does not include the AI tutor or consultancy. Pro ($60 for 6 subjects) unlocks everything with no restrictions: the full question bank, unlimited coursework checks and all exemplars, the AI tutor, diagnostics, practice tests, the study planner, video solutions, mock exams, the Personal Project planner and consultancy." },
  { q: "Can I cancel at any time?", a: "Yes. You can cancel a subject's plan whenever you like and it stays active until the end of the period you paid for. See our Terms of Service for the full refund terms." },
  { q: "Do schools pay differently?", a: "Yes. Schools pay per seat and the price scales with enrolment. Email atlasmyp@gmail.com for a quote." },
  { q: "Is Atlas affiliated with the IB?", a: "No. Atlas is an independent platform and is not affiliated with or endorsed by the International Baccalaureate Organization." },
];

export default function PricingPage() {
  const faqLd = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: FAQ.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })),
  };
  return (
    <div className="mx-auto max-w-content px-5 py-16 md:px-6 md:py-24">
      <Breadcrumbs trail={[{ name: "Pricing", href: "/pricing" }]} className="mb-6" />
      <h1 className="text-center font-display text-5xl text-text-primary md:text-7xl">Pricing</h1>
      <p className="mx-auto mt-5 max-w-lg text-center text-lg text-text-body">
        Start free, then add Plus ($30 a month for 6 subjects) or Pro ($60 a month for 6 subjects). Cancel at any time. Schools pay per seat, and the price scales with enrolment.
      </p>
      <div className="mt-14">
        <PricingPreview />
      </div>

      <section aria-labelledby="faq" className="mx-auto mt-24 max-w-3xl">
        <JsonLd data={faqLd} />
        <h2 id="faq" className="font-display text-4xl text-text-primary">Questions, answered</h2>
        <dl className="mt-6 divide-y divide-border">
          {FAQ.map((f) => (
            <div key={f.q} className="py-5">
              <dt className="font-medium text-text-primary">{f.q}</dt>
              <dd className="mt-1.5 leading-relaxed text-text-body">{f.a}</dd>
            </div>
          ))}
        </dl>
      </section>
    </div>
  );
}
