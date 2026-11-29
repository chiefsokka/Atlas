"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Lock } from "lucide-react";
import { Button } from "@/components/ui/button";
import { LoadingSpinner } from "@/components/shared/loading";

/** Wraps a Pro-only page: free and Plus students see an upgrade card instead of the page (the API enforces it too). */
export function ProGate({ feature, children, allowPlus = false }: { feature: string; children: React.ReactNode; allowPlus?: boolean }) {
  const [state, setState] = useState<"loading" | "yes" | "no">("loading");
  useEffect(() => {
    fetch("/api/subscription/status", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then((d: { hasPro: boolean; hasPlus?: boolean }) => setState(d.hasPro || (allowPlus && d.hasPlus) ? "yes" : "no"))
      .catch(() => setState("yes")); // never lock someone out because the check itself failed; the server still enforces access
  }, [allowPlus]);
  if (state === "loading") return <LoadingSpinner />;
  if (state === "yes") return <>{children}</>;
  return (
    <div className="mx-auto max-w-md py-16 text-center">
      <div className="mx-auto mb-4 grid h-14 w-14 place-items-center rounded-full bg-premium/15"><Lock className="h-6 w-6 text-premium" aria-hidden /></div>
      <h1 className="font-display text-3xl text-text-primary">{feature} is part of {allowPlus ? "Plus and Pro" : "Pro"}</h1>
      <p className="mt-2 text-sm text-text-muted">Pro is $10 per subject per month ($60 for all 6 subjects). It unlocks the full question bank, the AI coursework checker, exemplars, diagnostics, practice tests, the study planner, video solutions, mock exams and more.</p>
      <Button asChild className="mt-6"><Link href="/student/subscription">See plans</Link></Button>
    </div>
  );
}
