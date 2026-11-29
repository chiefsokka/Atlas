import Link from "next/link";
import { Breadcrumbs } from "@/components/seo/breadcrumbs";
import { CtaBand } from "@/components/marketing/cta-band";
import { pageMeta } from "@/lib/seo";

export const metadata = pageMeta({
  title: "MYP 5 eAssessment: how to prepare",
  description: "A practical guide to preparing for MYP year 5 on-screen exams and coursework: how to revise, practise with exam-style questions and mark schemes, and manage your time.",
  path: "/myp-5-eassessment",
});

const PLAN = [
  { t: "Know what you are sitting", d: "Check with your coordinator which subjects have on-screen exams and which have coursework such as ePortfolios or the Personal Project. This differs between schools and exam sessions." },
  { t: "Practise in exam conditions", d: "Do timed, exam-style questions and then mark them against the mark scheme. Atlas topical questions come with mark schemes for exactly this." },
  { t: "Learn the command terms", d: "Many marks are lost by answering a different question than the one asked. Start with the free command terms guide." },
  { t: "Fix weak topics first", d: "Use results to see which units lose you marks, then spend your time there instead of re-reading what you already know." },
  { t: "Keep coursework moving", d: "Finish Personal Project and ePortfolio work early so exam revision is not squeezed. See the Personal Project guide." },
];

export default function Myp5Page() {
  return (
    <div className="mx-auto max-w-3xl px-5 py-16 md:px-6 md:py-24">
      <Breadcrumbs trail={[{ name: "MYP 5 eAssessment", href: "/myp-5-eassessment" }]} className="mb-6" />
      <h1 className="font-display text-5xl text-text-primary md:text-6xl">Preparing for MYP 5 eAssessment</h1>
      <p className="mt-5 text-lg leading-relaxed text-text-body">MYP year 5 combines on-screen exams with coursework. This is a practical plan to prepare for both. Atlas is independent, so always confirm dates and requirements with your school.</p>
      <ol className="mt-10 space-y-5">
        {PLAN.map((s, i) => (
          <li key={s.t} className="flex gap-4">
            <span className="font-display text-3xl leading-none text-accent">{i + 1}</span>
            <div><p className="font-medium text-text-primary">{s.t}</p><p className="text-text-body">{s.d}</p></div>
          </li>
        ))}
      </ol>
      <p className="mt-10 text-text-body">Start with <Link href="/subjects" className="text-accent hover:underline">your subject</Link>, the <Link href="/command-terms" className="text-accent hover:underline">command terms</Link> and the <Link href="/personal-project" className="text-accent hover:underline">Personal Project guide</Link>.</p>
      <CtaBand title="Practise for MYP 5 on Atlas" />
    </div>
  );
}
