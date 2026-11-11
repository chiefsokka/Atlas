"use client";

import { useCallback, useEffect, useState } from "react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input, Label } from "@/components/ui/input";
import { Dialog, DialogContent, DialogTitle } from "@/components/ui/dialog";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { formatCents } from "@/lib/utils";

interface StudentPlan {
  id: string;
  name: string;
  priceCents: number;
  interval: string;
  trialDays: number;
  stripePriceId: string | null;
  isActive: boolean;
}
interface InstPlan {
  id: string;
  name: string;
  pricePerSeatCents: number;
  minSeats: number;
  maxSeats: number | null;
  isActive: boolean;
}

export default function SubscriptionsAdminPage() {
  const [studentPlans, setStudentPlans] = useState<StudentPlan[] | null>(null);
  const [instPlans, setInstPlans] = useState<InstPlan[]>([]);
  const [editing, setEditing] = useState<StudentPlan | null>(null);
  const [price, setPrice] = useState("");
  const [stripePriceId, setStripePriceId] = useState("");
  const [trialDays, setTrialDays] = useState("");
  const [busy, setBusy] = useState(false);

  const load = useCallback(
    () =>
      fetch("/api/admin/plans")
        .then((r) => r.json())
        .then((d: { studentPlans: StudentPlan[]; institutionPlans: InstPlan[] }) => {
          setStudentPlans(d.studentPlans);
          setInstPlans(d.institutionPlans);
        })
        .catch(() => setStudentPlans([])),
    []
  );

  useEffect(() => {
    void load();
  }, [load]);

  const save = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editing) return;
    setBusy(true);
    await fetch("/api/admin/plans", {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        planId: editing.id,
        kind: "student",
        priceCents: price ? Math.round(Number(price) * 100) : undefined,
        stripePriceId: stripePriceId || null,
        trialDays: trialDays ? Number(trialDays) : undefined,
      }),
    });
    setEditing(null);
    await load();
    setBusy(false);
  };

  if (studentPlans === null) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader
        title="Subscription Plans"
        description="Set pricing and link plans to Stripe products. Create the products in Stripe, then paste the price IDs here."
      />

      <h2 className="mb-3 text-lg font-semibold text-text-primary">Student plans</h2>
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        {studentPlans.map((p) => (
          <Card key={p.id}>
            <CardHeader className="pb-2">
              <CardTitle className="text-base">{p.name}</CardTitle>
            </CardHeader>
            <CardContent>
              <p className="font-mono text-2xl font-semibold text-text-primary">
                {p.priceCents === 0 ? "Free" : formatCents(p.priceCents)}
                {p.priceCents > 0 && <span className="text-sm text-text-muted">/{p.interval}</span>}
              </p>
              <div className="mt-2 flex flex-wrap gap-1.5">
                <Badge variant={p.isActive ? "success" : "muted"}>{p.isActive ? "Active" : "Inactive"}</Badge>
                <Badge variant={p.stripePriceId ? "default" : "warning"}>
                  {p.stripePriceId ? "Stripe linked" : "Not linked"}
                </Badge>
                {p.trialDays > 0 && <Badge variant="muted">{p.trialDays}d trial</Badge>}
              </div>
              <Button
                variant="outline"
                size="sm"
                className="mt-4 w-full"
                onClick={() => {
                  setEditing(p);
                  setPrice((p.priceCents / 100).toString());
                  setStripePriceId(p.stripePriceId ?? "");
                  setTrialDays(String(p.trialDays));
                }}
              >
                Edit
              </Button>
            </CardContent>
          </Card>
        ))}
      </div>

      <h2 className="mb-3 mt-10 text-lg font-semibold text-text-primary">Institution plans</h2>
      <div className="overflow-hidden rounded-card border border-border bg-surface">
        <table className="w-full text-sm">
          <thead className="bg-surface-alt text-left text-xs uppercase tracking-wide text-text-muted">
            <tr>
              <th className="px-4 py-3">Plan</th>
              <th className="px-4 py-3">Per seat</th>
              <th className="px-4 py-3">Seats</th>
              <th className="px-4 py-3">Status</th>
            </tr>
          </thead>
          <tbody>
            {instPlans.map((p) => (
              <tr key={p.id} className="border-t border-border">
                <td className="px-4 py-3 font-medium text-text-primary">{p.name}</td>
                <td className="px-4 py-3 font-mono text-text-body">
                  {p.pricePerSeatCents === 0 ? "Custom" : `${formatCents(p.pricePerSeatCents)}/mo`}
                </td>
                <td className="px-4 py-3 font-mono text-text-body">
                  {p.minSeats}–{p.maxSeats ?? "∞"}
                </td>
                <td className="px-4 py-3">
                  <Badge variant={p.isActive ? "success" : "muted"}>{p.isActive ? "Active" : "Inactive"}</Badge>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <Dialog open={!!editing} onOpenChange={(o) => !o && setEditing(null)}>
        <DialogContent>
          <DialogTitle>Edit — {editing?.name}</DialogTitle>
          <form onSubmit={save} className="mt-4 space-y-4">
            <div className="space-y-1.5">
              <Label htmlFor="pl-price">Price (USD)</Label>
              <Input id="pl-price" type="number" min={0} step="0.01" value={price} onChange={(e) => setPrice(e.target.value)} />
            </div>
            <div className="space-y-1.5">
              <Label htmlFor="pl-stripe">Stripe price ID</Label>
              <Input id="pl-stripe" placeholder="price_..." value={stripePriceId} onChange={(e) => setStripePriceId(e.target.value)} className="font-mono" />
              <p className="text-xs text-text-muted">From the Stripe dashboard → Products → your price.</p>
            </div>
            <div className="space-y-1.5">
              <Label htmlFor="pl-trial">Trial days</Label>
              <Input id="pl-trial" type="number" min={0} max={90} value={trialDays} onChange={(e) => setTrialDays(e.target.value)} />
            </div>
            <Button type="submit" loading={busy} className="w-full">
              Save plan
            </Button>
          </form>
        </DialogContent>
      </Dialog>
    </div>
  );
}
