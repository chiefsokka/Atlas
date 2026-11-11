"use client";

import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { useInstitution } from "@/components/institution/use-institution";
import { formatCents } from "@/lib/utils";

export default function InstitutionBillingPage() {
  const { data, error } = useInstitution();
  if (error) return <EmptyState title="Couldn't load" description={error} />;
  if (!data) return <LoadingSpinner />;

  const plan = data.institution?.plan;
  const seats = data.institution?.seats ?? 0;

  return (
    <div>
      <PageHeader title="Billing" description="Your institutional licence and seat usage." />
      <div className="grid gap-6 md:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle>Current plan</CardTitle>
          </CardHeader>
          <CardContent>
            {plan ? (
              <>
                <p className="font-display text-2xl text-text-primary">{plan.name}</p>
                <p className="mt-1 font-mono text-text-body">
                  {plan.pricePerSeatCents === 0 ? "Custom pricing" : `${formatCents(plan.pricePerSeatCents)}/seat/month`}
                </p>
              </>
            ) : (
              <p className="text-sm text-text-muted">
                No plan assigned yet. Contact the platform team to set up institutional billing —
                invoicing is handled directly (Stripe institutional checkout: TODO).
              </p>
            )}
          </CardContent>
        </Card>
        <Card>
          <CardHeader>
            <CardTitle>Seat usage</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="flex items-end justify-between">
              <p className="font-mono text-4xl font-semibold text-text-primary">
                {data.seatsUsed}
                <span className="text-lg text-text-muted">/{seats}</span>
              </p>
              <Badge variant={data.seatsUsed > seats ? "error" : "success"}>
                {data.seatsUsed > seats ? "Over capacity" : "Within licence"}
              </Badge>
            </div>
            <div className="mt-4 h-2 rounded-full bg-surface-alt">
              <div
                className="h-2 rounded-full bg-accent"
                style={{ width: `${Math.min(100, seats ? Math.round((data.seatsUsed / seats) * 100) : 0)}%` }}
                aria-hidden
              />
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
