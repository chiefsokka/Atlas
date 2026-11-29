"use client";

import { useRouter } from "next/navigation";
import { Lock, Sparkles } from "lucide-react";
import { Dialog, DialogContent, DialogTitle, DialogDescription } from "@/components/ui/dialog";
import { Button } from "@/components/ui/button";
import { create } from "zustand";

/** Global paywall modal state — any fetch helper can trigger it on 403 { paywalled }. */
interface PaywallStore {
  open: boolean;
  need: "PLUS" | "PRO";
  show: (need?: "PLUS" | "PRO") => void;
  hide: () => void;
}

export const usePaywall = create<PaywallStore>((set) => ({
  open: false,
  need: "PLUS",
  show: (need) => set({ open: true, need: need ?? "PLUS" }),
  hide: () => set({ open: false }),
}));

/**
 * fetch wrapper: throws on errors, opens the paywall modal automatically
 * when the API returns 403 { paywalled: true }.
 */
export async function apiFetch<T>(input: RequestInfo, init?: RequestInit): Promise<T> {
  const res = await fetch(input, init);
  if (!res.ok) {
    const body = (await res.json().catch(() => ({}))) as { error?: string; paywalled?: boolean; need?: "PLUS" | "PRO" };
    if (body.paywalled) usePaywall.getState().show(body.need);
    throw new Error(body.error ?? `Request failed (${res.status})`);
  }
  return res.json() as Promise<T>;
}

export function PaywallModal() {
  const { open, hide, need } = usePaywall();
  const router = useRouter();

  return (
    <Dialog open={open} onOpenChange={(o) => !o && hide()}>
      <DialogContent className="text-center">
        <div className="mx-auto mb-4 flex h-14 w-14 items-center justify-center rounded-full bg-premium/15">
          <Lock className="h-6 w-6 text-premium" aria-hidden />
        </div>
        <DialogTitle className="text-center font-display text-2xl">{need === "PRO" ? "Part of Pro" : "Unlock more"}</DialogTitle>
        <DialogDescription className="text-center">
          {need === "PRO"
            ? "This is part of the Pro plan ($10 per subject per month, or $60 for all 6 subjects): the full question bank, AI coursework checker, exemplars, diagnostics, practice tests, study planner, video solutions, mock exams and more."
            : "Free covers 25 questions per subject. Plus ($5 per subject, or $30 for all 6 subjects) opens 200 questions per subject, and Pro ($10 per subject, or $60 for all 6) opens everything."}
        </DialogDescription>
        <div className="mt-6 flex flex-col gap-2">
          <Button
            size="lg"
            onClick={() => {
              hide();
              router.push("/student/subscription");
            }}
          >
            <Sparkles className="h-4 w-4" aria-hidden /> View plans
          </Button>
          <Button variant="ghost" onClick={hide}>
            Maybe later
          </Button>
        </div>
      </DialogContent>
    </Dialog>
  );
}
