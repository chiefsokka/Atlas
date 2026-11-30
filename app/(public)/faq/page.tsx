import Link from "next/link";
import { Breadcrumbs } from "@/components/seo/breadcrumbs";
import { JsonLd } from "@/components/seo/json-ld";
import { CtaBand } from "@/components/marketing/cta-band";
import { FAQ_ITEMS } from "@/lib/ai-facts";
import { pageMeta } from "@/lib/seo";

export const metadata = pageMeta({
  title: "Atlas FAQ: IB MYP revision questions answered",
  description: "Short answers about Atlas: what it is, which MYP subjects it covers, how it helps with criteria A to D, the Personal Project and the MYP 5 eAssessment, and how much it costs.",
  path: "/faq",
});

export default function FaqPage() {
  const ld = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: FAQ_ITEMS.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })),
  };
  return (
    <div className="mx-auto max-w-3xl px-5 py-16 md:px-6 md:py-24">
      <JsonLd data={ld} />
      <Breadcrumbs trail={[{ name: "FAQ", href: "/faq" }]} className="mb-6" />
      <h1 className="font-display text-5xl text-text-primary md:text-6xl">Frequently asked questions</h1>
      <p className="mt-5 text-lg text-text-body">Quick, plain answers about Atlas and IB MYP revision.</p>
      <div className="mt-10 divide-y divide-border">
        {FAQ_ITEMS.map((f) => (
          <div key={f.q} className="py-6">
            <h2 className="text-xl font-medium text-text-primary">{f.q}</h2>
            <p className="mt-2 leading-relaxed text-text-body">{f.a}</p>
          </div>
        ))}
      </div>
      <p className="mt-10 text-text-body">More detail: <Link href="/pricing" className="text-accent hover:underline">pricing</Link>, <Link href="/subjects" className="text-accent hover:underline">subjects</Link>, <Link href="/compare" className="text-accent hover:underline">comparison</Link>.</p>
      <CtaBand />
    </div>
  );
}
