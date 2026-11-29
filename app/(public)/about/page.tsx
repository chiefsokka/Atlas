import { pageMeta } from "@/lib/seo";
import { Breadcrumbs } from "@/components/seo/breadcrumbs";

export const metadata = pageMeta({
  title: "About Atlas — an IB MYP revision platform",
  description: "Atlas is an independent study platform for IB Middle Years students: topical questions with mark schemes, flashcards, an AI tutor and coursework feedback for all eight subject groups.",
  path: "/about",
});

export default function AboutPage() {
  return (
    <div className="mx-auto grid max-w-content gap-10 px-5 py-16 md:grid-cols-12 md:gap-16 md:px-6 md:py-24">
      <Breadcrumbs trail={[{ name: "About", href: "/about" }]} className="md:col-span-12 -mb-4" />
      <h1 className="font-display text-5xl text-text-primary md:col-span-5 md:text-7xl md:leading-[1]">
        About Atlas
      </h1>
      <div className="space-y-6 text-lg leading-relaxed text-text-body md:col-span-7">
        <p className="font-display text-3xl leading-snug text-text-primary">
          Atlas is a study and revision platform built for the IB Middle Years Programme.
        </p>
        <p>
          While excellent tools exist for the Diploma Programme, MYP students have long been underserved. Atlas brings
          together topical practice questions, real past papers with mark schemes, chapter lessons, digital textbooks
          and spaced-repetition flashcards across all eight subject groups, organised the way MYP units are taught.
        </p>
        <p>
          On top of the content sits an AI layer built around MYP assessment criteria: a tutor that guides rather than
          answers, a coursework checker that gives criterion-by-criterion feedback on Personal Projects and
          ePortfolios, and a diagnostic engine that turns your results into a personalised study plan.
        </p>
        <p>
          For schools, Atlas includes a full teacher portal with classrooms, assignments, attendance, gradebooks and
          analytics, plus institution-wide dashboards for coordinators and leadership.
        </p>
        <p className="text-sm text-text-muted">
          Atlas is an independent platform and is not affiliated with, or endorsed by, the International Baccalaureate
          Organization.
        </p>
      </div>
    </div>
  );
}
