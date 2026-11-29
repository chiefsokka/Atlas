import Link from "next/link";
import { Breadcrumbs } from "@/components/seo/breadcrumbs";
import { CtaBand } from "@/components/marketing/cta-band";
import { pageMeta } from "@/lib/seo";

export const metadata = pageMeta({
  title: "Choosing an MYP revision platform: what to look for",
  description: "Many revision sites are built for the IB Diploma first. Here is what to check for MYP: MYP criteria, mark schemes, coursework feedback and clear pricing, and how Atlas compares.",
  path: "/compare",
});

const ROWS: [string, string, string][] = [
  ["Built for", "Only the IB Middle Years Programme", "Often the Diploma first, with MYP as a smaller section"],
  ["Marked to MYP criteria", "Questions and feedback follow criteria A to D", "Check that the criteria are MYP's, not DP's"],
  ["Mark schemes", "Included with questions", "Check per subject"],
  ["Personal Project and ePortfolio feedback", "AI feedback against the criteria, plus planner and exemplars", "Check whether it exists for MYP"],
  ["Pricing", "Free tier, then $30 (Plus) or $60 (Pro) a month for 6 subjects", "Compare the price for your own number of subjects"],
];

export default function ComparePage() {
  return (
    <div className="mx-auto max-w-3xl px-5 py-16 md:px-6 md:py-24">
      <Breadcrumbs trail={[{ name: "Compare", href: "/compare" }]} className="mb-6" />
      <h1 className="font-display text-5xl text-text-primary md:text-6xl">Choosing an MYP revision platform</h1>
      <p className="mt-5 text-lg leading-relaxed text-text-body">Most big revision sites started with the IB Diploma. If you are in the Middle Years Programme, check these things before you pay for anything, whichever site you pick.</p>
      <div className="mt-10 overflow-x-auto">
        <table className="w-full min-w-[34rem] border-collapse text-left text-[15px]">
          <caption className="sr-only">What to check in an MYP revision platform</caption>
          <thead><tr className="border-b border-border text-text-primary"><th scope="col" className="py-3 pr-4 font-medium">What to check</th><th scope="col" className="px-4 py-3 font-medium">Atlas</th><th scope="col" className="px-4 py-3 font-medium">Diploma-first sites in general</th></tr></thead>
          <tbody className="divide-y divide-border text-text-body">
            {ROWS.map((r) => (
              <tr key={r[0]}><th scope="row" className="py-3 pr-4 font-normal text-text-primary">{r[0]}</th><td className="px-4 py-3">{r[1]}</td><td className="px-4 py-3">{r[2]}</td></tr>
            ))}
          </tbody>
        </table>
      </div>
      <p className="mt-4 text-sm text-text-muted">The right column is a checklist, not a claim about any one company: features and prices change, so verify them on each site. Atlas is independent and not affiliated with the International Baccalaureate Organization.</p>
      <p className="mt-8 text-text-body">See <Link href="/pricing" className="text-accent hover:underline">full pricing</Link> or <Link href="/subjects" className="text-accent hover:underline">try a free sample for your subject</Link>.</p>
      <CtaBand />
    </div>
  );
}
