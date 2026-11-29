"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { useSession } from "next-auth/react";
import { Check, ExternalLink, Sparkles } from "lucide-react";
import { format } from "date-fns";
import { PageHeader } from "@/components/shared/page-header";
import { Button } from "@/components/ui/button";
import { LoadingSpinner } from "@/components/shared/loading";
import { TIER_INFO, TIER_RANK, type Interval, type Tier } from "@/lib/plans";
import { subjectColor } from "@/lib/subject-color";
import { formatCents, cn } from "@/lib/utils";

interface Sub { id: string; name: string; color: string; tier: Tier; status: string | null; renews: string | null }
interface Data {
  trialActive: boolean;
  trialEndsAt: string | null;
  hasBilling: boolean;
  prices: { PLUS: number; PRO: number };
  annualPrices: { PLUS: number; PRO: number };
  annualDiscountPct: number;
  subjects: Sub[];
}

export default function SubscriptionPage() {
  const [data, setData] = useState<Data | null>(null);
  const [want, setWant] = useState<"PLUS" | "PRO" | null>(null);
  const [interval, setInterval] = useState<Interval>("year");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const { update: refreshSession } = useSession();

  const load = () =>
    fetch("/api/subscription/status", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then((d: Data) => setData(d))
      .catch(() => setError("Could not load your plans. Please refresh."));

  useEffect(() => {
    const back = new URLSearchParams(window.location.search).get("success") === "1";
    // Coming back from Checkout: pull the new plans in straight away instead of waiting for the webhook.
    (back ? fetch("/api/stripe/sync", { method: "POST" }).catch(() => {}) : Promise.resolve()).then(() => load()).then(() => void refreshSession());
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // One plan for the whole account: every subject the student has chosen is moved up to the plan they pick.
  const items = useMemo(
    () => (data && want ? data.subjects.filter((s) => TIER_RANK[want] > TIER_RANK[s.tier]).map((s) => ({ subjectId: s.id, tier: want })) : []),
    [data, want]
  );
  const unit = data && want ? (interval === "year" ? data.annualPrices[want] : data.prices[want]) : 0;
  const total = items.length * unit;

  const checkout = async () => {
    setBusy(true);
    setError(null);
    const res = await fetch("/api/stripe/checkout", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ items, interval }),
    });
    const body = (await res.json().catch(() => ({}))) as { url?: string; error?: string };
    if (!res.ok || !body.url) {
      setError(body.error ?? "Checkout is unavailable right now.");
      setBusy(false);
      return;
    }
    window.location.href = body.url;
  };

  const portal = async () => {
    const res = await fetch("/api/stripe/portal");
    const body = (await res.json().catch(() => ({}))) as { url?: string; error?: string };
    if (body.url) window.location.href = body.url;
    else setError(body.error ?? "Billing portal unavailable.");
  };

  if (!data) return error ? <p className="py-16 text-center text-sm text-error">{error}</p> : <LoadingSpinner />;

  return (
    <div>
      <PageHeader title="Plans" description="Pick a plan and it applies to every subject you study. Plus is $30 a month and Pro is $60 a month for 6 subjects. Pay annually ($300 and $600) and save 17%." />

      {data.trialActive && data.trialEndsAt && (
        <p className="mb-6 rounded-card border border-accent/40 bg-accent-light/50 px-4 py-3 text-sm text-text-body">
          <Sparkles className="mr-1.5 inline h-4 w-4 text-accent" aria-hidden />
          Your free week gives you Pro on every subject until {format(new Date(data.trialEndsAt), "d MMM yyyy")}.
        </p>
      )}

      <div className="mb-4 inline-flex rounded-full border border-border p-1" role="group" aria-label="Billing period">
        {(["year", "month"] as Interval[]).map((i) => (
          <button key={i} type="button" aria-pressed={interval === i} onClick={() => setInterval(i)}
            className={cn("rounded-full px-4 py-1.5 text-sm transition-colors", interval === i ? "bg-accent text-on-accent" : "text-text-body hover:text-text-primary")}>
            {i === "year" ? <>Annual <span className="ml-1 text-xs opacity-90">Best value, save {data.annualDiscountPct}%</span></> : "Monthly"}
          </button>
        ))}
      </div>
      <div className="mb-8 grid gap-4 md:grid-cols-3">
        {(["FREE", "PLUS", "PRO"] as Tier[]).map((t) => {
          const current = data.subjects.length > 0 && data.subjects.every((s) => s.tier === t);
          const selectable = t !== "FREE" && !data.trialActive;
          const on = want === t;
          return (
            <button
              key={t}
              type="button"
              disabled={!selectable}
              aria-pressed={on}
              onClick={() => setWant(on ? null : (t as "PLUS" | "PRO"))}
              className={cn(
                "no-glass rounded-card border p-5 text-left transition-colors",
                on ? "border-accent ring-2 ring-accent" : t === "PRO" ? "border-accent/60" : "border-border",
                selectable ? "hover:border-accent" : "cursor-default"
              )}
              style={{ background: "rgb(var(--color-surface))" }}
            >
              <span className="flex items-center justify-between">
                <span className="font-display text-2xl text-text-primary">{TIER_INFO[t].name}</span>
                {t !== "FREE" && interval === "year" && <span className="rounded-full bg-accent px-2 py-0.5 text-xs text-on-accent">Save {data.annualDiscountPct}%</span>}
                {current && <span className="rounded-full bg-success/15 px-2 py-0.5 text-xs text-success">Your plan</span>}
              </span>
              <span className="mt-1 block font-mono text-xl text-text-primary">
                {t === "FREE" ? "$0" : formatCents(interval === "year" ? data.annualPrices[t] : data.prices[t])}
                {t !== "FREE" && <span className="text-sm text-text-muted"> / subject / {interval === "year" ? "year" : "month"}</span>}
              </span>
              <span className="mt-1 block text-sm text-text-muted">{TIER_INFO[t].blurb}</span>
              <ul className="mt-4 space-y-2">
                {TIER_INFO[t].features.map((f) => (
                  <li key={f} className="flex items-start gap-2 text-sm text-text-body">
                    <Check className="mt-0.5 h-4 w-4 shrink-0 text-success" aria-hidden />
                    {f}
                  </li>
                ))}
              </ul>
            </button>
          );
        })}
      </div>

      <h2 className="mb-3 font-display text-2xl text-text-primary">Your subjects</h2>
      {data.subjects.length === 0 ? (
        <p className="text-sm text-text-muted">
          Pick your subjects first in your <Link href="/student/profile" className="text-accent hover:underline">profile</Link> (up to 6).
        </p>
      ) : (
        <>
          <p className="mb-3 text-sm text-text-muted">The plan you choose applies to all of these subjects.</p>
          <ul className="space-y-2">
            {data.subjects.map((s) => {
              const after = want && TIER_RANK[want] > TIER_RANK[s.tier] ? want : s.tier;
              return (
                <li key={s.id} className="no-glass flex items-center gap-3 rounded-card border border-border p-3" style={{ background: "rgb(var(--color-surface))" }}>
                  <span className="h-3 w-3 shrink-0 rounded-full" style={{ background: subjectColor(s.color) }} aria-hidden />
                  <div className="min-w-0 flex-1">
                    <p className="font-medium text-text-primary">{s.name}</p>
                    {s.renews && s.tier !== "FREE" ? <p className="text-xs text-text-muted">renews {format(new Date(s.renews), "d MMM yyyy")}{s.status === "PAST_DUE" ? " · payment overdue" : ""}</p> : null}
                  </div>
                  <span className={cn("rounded-full px-2.5 py-0.5 text-xs", after === s.tier ? "bg-surface-alt text-text-body" : "bg-accent text-on-accent")}>
                    {TIER_INFO[after].name}
                  </span>
                </li>
              );
            })}
          </ul>
        </>
      )}

      {error && <p className="mt-4 text-sm text-error" role="alert">{error}</p>}

      <div className="mt-6 flex flex-wrap items-center justify-between gap-3">
        <div>
          <p className="text-sm text-text-muted">{want ? `${items.length} subject${items.length === 1 ? "" : "s"} × ${formatCents(unit)}, per ${interval === "year" ? "year" : "month"}` : `Total per ${interval === "year" ? "year" : "month"}`}</p>
          <p className="font-mono text-2xl text-text-primary">{formatCents(total)}</p>
        </div>
        <div className="flex gap-2">
          {data.hasBilling && (
            <Button variant="outline" onClick={portal}>
              Manage billing <ExternalLink className="h-3 w-3" aria-hidden />
            </Button>
          )}
          <Button disabled={total === 0} loading={busy} onClick={checkout}>
            Continue to payment
          </Button>
        </div>
      </div>
    </div>
  );
}
