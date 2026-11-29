import Link from "next/link";
import { Breadcrumbs } from "@/components/seo/breadcrumbs";
import { CtaBand } from "@/components/marketing/cta-band";
import { pageMeta } from "@/lib/seo";
import { COMMAND_TERMS } from "@/lib/marketing-content";

export const metadata = pageMeta({
  title: "MYP command terms explained",
  description: "A free guide to the command terms in MYP exams and coursework: what analyse, describe, explain, evaluate, justify and the rest actually ask you to do.",
  path: "/command-terms",
});

export default function CommandTermsPage() {
  return (
    <div className="mx-auto max-w-3xl px-5 py-16 md:px-6 md:py-24">
      <Breadcrumbs trail={[{ name: "Command terms", href: "/command-terms" }]} className="mb-6" />
      <h1 className="font-display text-5xl text-text-primary md:text-6xl">MYP command terms, explained</h1>
      <p className="mt-5 text-lg leading-relaxed text-text-body">Many lost marks come from answering a different question than the one asked. These are the most common command terms and what each one wants. Subject guides can word them slightly differently, so check your own subject guide too.</p>
      <dl className="mt-10 divide-y divide-border">
        {COMMAND_TERMS.map((c) => (
          <div key={c.term} className="py-4">
            <dt className="font-medium text-text-primary">{c.term}</dt>
            <dd className="mt-1 text-text-body">{c.meaning}</dd>
          </div>
        ))}
      </dl>
      <p className="mt-8 text-text-body">Put it into practice with <Link href="/subjects" className="text-accent hover:underline">subject-by-subject revision</Link>.</p>
      <CtaBand />
    </div>
  );
}
