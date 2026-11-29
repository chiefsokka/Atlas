import Link from "next/link";
import { notFound } from "next/navigation";
import { Breadcrumbs } from "@/components/seo/breadcrumbs";
import { JsonLd } from "@/components/seo/json-ld";
import { CtaBand } from "@/components/marketing/cta-band";
import { pageMeta } from "@/lib/seo";
import { SUBJECTS, SUBJECT_BY_SLUG } from "@/lib/marketing-content";

export const dynamicParams = false;
export function generateStaticParams() {
  return SUBJECTS.map((s) => ({ slug: s.slug }));
}

export function generateMetadata({ params }: { params: { slug: string } }) {
  const s = SUBJECT_BY_SLUG[params.slug];
  if (!s) return {};
  return pageMeta({
    title: `MYP ${s.name} revision: criteria, tips and practice questions`,
    description: `${s.blurb} See the four MYP criteria explained and try a free sample question.`.slice(0, 300),
    path: `/subjects/${s.slug}`,
  });
}

export default function SubjectPage({ params }: { params: { slug: string } }) {
  const s = SUBJECT_BY_SLUG[params.slug];
  if (!s) notFound();
  const others = SUBJECTS.filter((o) => o.slug !== s.slug);
  const faq = [
    { q: `How is MYP ${s.name} assessed?`, a: `Against four criteria: ${s.criteria.map((c) => `${c.letter} ${c.name}`).join(", ")}.` },
    { q: `Can I practise MYP ${s.name} for free on Atlas?`, a: "Yes. Every account includes 25 questions per subject with mark schemes and flashcards. Plus opens 200 questions per subject and Pro opens the full bank." },
  ];
  const faqLd = { "@context": "https://schema.org", "@type": "FAQPage", mainEntity: faq.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })) };
  return (
    <div className="mx-auto max-w-3xl px-5 py-16 md:px-6 md:py-24">
      <Breadcrumbs trail={[{ name: "Subjects", href: "/subjects" }, { name: s.name, href: `/subjects/${s.slug}` }]} className="mb-6" />
      <JsonLd data={faqLd} />
      <h1 className="font-display text-5xl text-text-primary md:text-6xl">MYP {s.name} revision</h1>
      <p className="mt-5 text-lg leading-relaxed text-text-body">{s.blurb}</p>

      <h2 className="mt-14 font-display text-3xl text-text-primary">How MYP {s.name} is assessed</h2>
      <dl className="mt-5 divide-y divide-border">
        {s.criteria.map((c) => (
          <div key={c.letter} className="py-4">
            <dt className="font-medium text-text-primary">Criterion {c.letter}: {c.name}</dt>
            <dd className="mt-1 text-text-body">{c.what}</dd>
          </div>
        ))}
      </dl>

      <h2 className="mt-14 font-display text-3xl text-text-primary">How to revise it</h2>
      <ul className="mt-4 list-disc space-y-2 pl-5 text-text-body">
        {s.revise.map((r) => <li key={r}>{r}</li>)}
      </ul>

      <h2 className="mt-14 font-display text-3xl text-text-primary">Free sample question</h2>
      <div className="mt-4 border-l-2 border-accent bg-surface-alt p-5">
        <p className="font-medium text-text-primary">{s.sample.question}</p>
        <p className="mt-3 text-text-body"><span className="font-medium text-text-primary">How to approach it: </span>{s.sample.approach}</p>
      </div>
      <p className="mt-4 text-sm text-text-muted">Sample for practice only, written by Atlas. Atlas is independent and not affiliated with the International Baccalaureate Organization.</p>

      <h2 className="mt-14 font-display text-3xl text-text-primary">Questions</h2>
      <dl className="mt-4 divide-y divide-border">
        {faq.map((f) => (
          <div key={f.q} className="py-4">
            <dt className="font-medium text-text-primary">{f.q}</dt>
            <dd className="mt-1 text-text-body">{f.a}</dd>
          </div>
        ))}
      </dl>

      <CtaBand title={`Practise MYP ${s.name} on Atlas`} />

      <p className="mt-10 text-sm text-text-muted">
        More subjects:{" "}
        {others.map((o, i) => (
          <span key={o.slug}>{i > 0 && ", "}<Link href={`/subjects/${o.slug}`} className="hover:text-accent hover:underline">{o.name}</Link></span>
        ))}
        . Also see the <Link href="/command-terms" className="hover:text-accent hover:underline">command terms guide</Link> and the <Link href="/personal-project" className="hover:text-accent hover:underline">Personal Project guide</Link>.
      </p>
    </div>
  );
}
