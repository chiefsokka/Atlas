"use client";

import { useState } from "react";
import Link from "next/link";
import { Check } from "lucide-react";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import { CONTACT_EMAIL } from "@/components/marketing/legal-page";

const STUDENT_PLANS = [
  {
    name: "Free",
    price: "$0",
    cadence: "",
    features: ["25 questions per subject", "Flashcards", "Up to 6 subjects", "Join classrooms"],
    cta: "Get started",
    highlighted: false,
  },
  {
    name: "Plus",
    price: "$30",
    cadence: "per month for 6 subjects ($5 each)",
    features: ["200 questions per subject", "Flashcards", "1 coursework exemplar", "2 AI coursework checks per month", "No AI tutor or consultancy"],
    cta: "Get started",
    highlighted: false,
  },
  {
    name: "Pro",
    price: "$60",
    cadence: "per month for 6 subjects ($10 each)",
    features: ["Everything on the site, with no restrictions", "The full question bank for every subject", "Unlimited AI coursework checks and all exemplars", "The AI tutor, practice tests, study planner and mock exams", "Personal Project planner and human consultancy"],
    cta: "Get started",
    highlighted: true,
  },
];

/** Same limits the server enforces (lib/plans.ts and lib/entitlement.ts). */
const COMPARE: [string, string, string, string][] = [
  ["Price", "$0", "$30 per month for 6 subjects", "$60 per month for 6 subjects"],
  ["Questions per subject", "25", "200", "All"],
  ["Mark schemes and flashcards", "Yes", "Yes", "Yes"],
  ["Coursework exemplars", "1", "1", "All"],
  ["AI coursework checks", "None", "2 per month", "Unlimited"],
  ["AI tutor", "No", "No", "Yes"],
  ["Diagnostics, practice tests, study planner, mock exams", "No", "No", "Yes"],
  ["Personal Project planner and consultancy", "No", "No", "Yes"],
];

const INSTITUTION_PLANS = [
  {
    name: "Starter School",
    price: "$5",
    cadence: "per seat, per month",
    features: ["Up to 50 students", "Teacher portal", "Classroom analytics"],
    cta: "Contact us",
    highlighted: false,
  },
  {
    name: "Growth School",
    price: "$4",
    cadence: "per seat, per month",
    features: ["Up to 200 students", "Institution dashboard", "Priority support"],
    cta: "Contact us",
    highlighted: true,
  },
  {
    name: "Enterprise",
    price: "Custom",
    cadence: "",
    features: ["Unlimited students", "SSO readiness", "Dedicated onboarding"],
    cta: "Contact sales",
    highlighted: false,
  },
];

export function PricingPreview() {
  const [tab, setTab] = useState<"student" | "institution">("student");
  const plans = tab === "student" ? STUDENT_PLANS : INSTITUTION_PLANS;

  return (
    <div>
      {/* Index tabs: the Atlas thumb-tab shape */}
      <div className="flex justify-center gap-1" role="tablist" aria-label="Plan type">
        {(["student", "institution"] as const).map((t) => (
          <button
            key={t}
            role="tab"
            aria-selected={tab === t}
            onClick={() => setTab(t)}
            className={cn(
              "clip-tab h-10 min-w-[8.5rem] px-6 text-[15px] font-medium capitalize transition-colors focus-visible:ring-offset-0",
              tab === t
                ? "bg-accent text-white"
                : "bg-surface-alt text-text-body hover:bg-border hover:text-text-primary"
            )}
          >
            {t}
          </button>
        ))}
      </div>

      <div className="mt-0 grid gap-px bg-border md:grid-cols-3" key={tab}>
        {plans.map((p, i) => (
          <article
            key={p.name}
            style={{ animationDelay: `${i * 70}ms` }}
            className={cn(
              "flex animate-fade-up flex-col p-8 md:p-10",
              p.highlighted ? "bg-accent text-white" : "bg-surface text-text-body"
            )}
          >
            <h3 className={cn("font-display text-3xl", p.highlighted ? "text-white" : "text-text-primary")}>
              {p.name}
            </h3>
            <p className="mt-6 flex flex-wrap items-baseline gap-x-2">
              <span
                className={cn(
                  "font-display text-6xl leading-none tabular-nums",
                  p.highlighted ? "text-white" : "text-text-primary"
                )}
              >
                {p.price}
              </span>
              <span className={cn("text-sm", p.highlighted ? "text-white/75" : "text-text-muted")}>{p.cadence}</span>
            </p>
            <ul className="mt-8 flex-1 space-y-3">
              {p.features.map((f) => (
                <li key={f} className="flex items-start gap-3 text-[15px]">
                  <Check
                    className={cn("mt-1 h-4 w-4 shrink-0", p.highlighted ? "text-accent" : "text-success")}
                    aria-hidden
                  />
                  {f}
                </li>
              ))}
            </ul>
            <Button
              className={cn(
                "mt-10 w-full",
                p.highlighted && "bg-accent text-[rgb(var(--color-on-accent))] hover:brightness-110"
              )}
              variant={p.highlighted ? "default" : "outline"}
              size="lg"
              asChild
            >
              {p.cta.startsWith("Contact") ? (
                <a href={`mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent(`Atlas for schools: ${p.name}`)}`}>{p.cta}</a>
              ) : (
                <Link href="/signup">{p.cta}</Link>
              )}
            </Button>
          </article>
        ))}
      </div>
      {tab === "student" && (
        <div className="mt-12 overflow-x-auto">
          <table className="w-full min-w-[34rem] border-collapse text-left text-[15px]">
            <caption className="sr-only">What is included in each student plan</caption>
            <thead>
              <tr className="border-b border-border text-text-primary">
                <th scope="col" className="py-3 pr-4 font-medium">What you get</th>
                <th scope="col" className="px-4 py-3 font-medium">Free</th>
                <th scope="col" className="px-4 py-3 font-medium">Plus</th>
                <th scope="col" className="px-4 py-3 font-medium">Pro</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-border text-text-body">
              {COMPARE.map((r) => (
                <tr key={r[0]}>
                  <th scope="row" className="py-3 pr-4 font-normal text-text-primary">{r[0]}</th>
                  <td className="px-4 py-3">{r[1]}</td>
                  <td className="px-4 py-3">{r[2]}</td>
                  <td className="px-4 py-3">{r[3]}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      <p className="mt-6 text-center text-xs text-text-muted">
        Prices are in US dollars. You can cancel at any time. Schools: email {CONTACT_EMAIL} for a quote.
      </p>
    </div>
  );
}
