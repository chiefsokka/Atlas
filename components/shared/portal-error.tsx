"use client";

import { useEffect } from "react";
import Link from "next/link";
import { Button } from "@/components/ui/button";
import { Mascot } from "@/components/shared/mascot";

/** Error boundary body for a portal page: the sidebar and header stay, only this page area shows the problem. */
export function PortalError({ error, reset, home }: { error: Error & { digest?: string }; reset: () => void; home: string }) {
  useEffect(() => { console.error("[page error]", error.digest ?? "", error.message); }, [error]);
  return (
    <div className="flex min-h-[50vh] flex-col items-center justify-center px-6 text-center">
      <Mascot pose="oops" float className="w-24" />
      <h2 className="mt-4 font-display text-2xl text-text-primary">This page hit a problem</h2>
      <p className="mt-2 max-w-md text-sm text-text-muted">Your work is safe. Try again, or head back to your dashboard.</p>
      <div className="mt-5 flex gap-3">
        <Button onClick={reset}>Try again</Button>
        <Button variant="outline" asChild><Link href={home}>Dashboard</Link></Button>
      </div>
    </div>
  );
}
