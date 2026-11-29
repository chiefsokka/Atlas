"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";
import { askModeNextTime } from "@/lib/perf-mode";

/**
 * Runs the same hand-off the email sign-up does after verification, for an account that arrived through Google:
 * show the palette chooser + login map once (`atlas-first-run`), ask the performance-mode question, then go to the
 * profile setup (year, subjects, target grades) where Pip's walkthrough continues.
 */
export function WelcomeRedirect({ to, firstRun }: { to: string; firstRun: boolean }) {
  const router = useRouter();
  useEffect(() => {
    if (firstRun) {
      askModeNextTime();
      try { localStorage.setItem("atlas-first-run", "1"); } catch {}
    }
    router.replace(to);
  }, [router, to, firstRun]);
  return (
    <div className="grid min-h-[100dvh] place-items-center bg-bg text-sm text-text-muted" role="status">
      Setting things up…
    </div>
  );
}
