"use client";

import { useRef } from "react";
import { signOut, useSession } from "next-auth/react";
import { usePoll } from "@/lib/use-poll";

/**
 * When this account is signed out of this device from another one (the "device limit" screen), the open tab notices
 * within about a minute, clears its session and goes to the landing page. The check runs while the tab is visible,
 * immediately when the tab comes back into view, and never while it is hidden.
 */
export function SessionGuard() {
  const { status } = useSession();
  const gone = useRef(false);
  usePoll(
    async () => {
      if (gone.current) return false;
      const r = await fetch("/api/auth/alive", { cache: "no-store" });
      if (r.status === 401 && !gone.current) {
        gone.current = true;
        try { sessionStorage.setItem("atlas-signed-out-remote", "1"); } catch {}
        await signOut({ redirect: false }).catch(() => {});
        window.location.replace("/");
      }
      return false; // a healthy session is "nothing changed", so the interval relaxes up to 2 min
    },
    45_000,
    { maxMs: 120_000, enabled: status === "authenticated" },
  );
  return null;
}
