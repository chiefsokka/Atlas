import Link from "next/link";
import { Breadcrumbs } from "@/components/seo/breadcrumbs";
import { CtaBand } from "@/components/marketing/cta-band";
import { pageMeta } from "@/lib/seo";
import { SUBJECTS } from "@/lib/marketing-content";

export const metadata = pageMeta({
  title: "IB MYP revision by subject",
  description: "MYP revision for maths, sciences, individuals and societies, language and literature, language acquisition and design: criteria explained, revision tips and free sample questions.",
  path: "/subjects",
});

export default function SubjectsPage() {
  return (
    <div className="mx-auto max-w-content px-5 py-16 md:px-6 md:py-24">
      <Breadcrumbs trail={[{ name: "Subjects", href: "/subjects" }]} className="mb-6" />
      <h1 className="font-display text-5xl text-text-primary md:text-7xl">MYP revision by subject</h1>
      <p className="mt-5 max-w-2xl text-lg text-text-body">Atlas is built only for the IB Middle Years Programme. Pick a subject to see how it is assessed, how to revise it and a free sample question.</p>
      <ul className="mt-12 grid gap-px bg-border md:grid-cols-2">
        {SUBJECTS.map((s) => (
          <li key={s.slug} className="bg-surface">
            <Link href={`/subjects/${s.slug}`} className="block p-8 transition-colors hover:bg-surface-alt">
              <h2 className="font-display text-3xl text-text-primary">{s.name}</h2>
              <p className="mt-3 text-text-body">{s.blurb}</p>
              <span className="mt-4 inline-block text-sm text-accent">See how it is assessed →</span>
            </Link>
          </li>
        ))}
      </ul>
      <CtaBand />
    </div>
  );
}
