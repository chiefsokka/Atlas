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
    price: "$5",
    cadence: "per subject, per month",
    features: ["200 questions per subject", "Flashcards", "Everything in Free"],
    cta: "Get started",
    highlighted: false,
  },
  {
    name: "Pro",
    price: "$10",
    cadence: "per subject, per month",
    features: ["The full question bank", "AI coursework checker and exemplars", "Diagnostic tests, practice tests and study planner", "Video solutions and mock exams", "Personal Project planner and human consultancy"],
    cta: "Get started",
    highlighted: true,
  },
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
      <p className="mt-6 text-center text-xs text-text-muted">
        Prices are in US dollars. You can cancel at any time. Schools: email {CONTACT_EMAIL} for a quote.
      </p>
    </div>
  );
}
