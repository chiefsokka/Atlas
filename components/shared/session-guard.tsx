"use client";

import { useEffect } from "react";
import { signOut, useSession } from "next-auth/react";

/**
 * When this account is signed out of this device from another one (the "device limit" screen), the open tab notices
 * within seconds, clears its session and goes to the landing page. Checks every 15 s, and the moment the tab is
 * focused or comes back online.
 */
export function SessionGuard() {
  const { status } = useSession();
  useEffect(() => {
    if (status !== "authenticated") return;
    let gone = false;
    const check = async () => {
      if (gone || document.hidden) return;
      try {
        const r = await fetch("/api/auth/alive", { cache: "no-store" });
        if (r.status === 401 && !gone) {
          gone = true;
          try { sessionStorage.setItem("atlas-signed-out-remote", "1"); } catch {}
          await signOut({ redirect: false }).catch(() => {});
          window.location.replace("/");
        }
      } catch { /* offline: try again later */ }
    };
    const t = window.setInterval(check, 15_000);
    const onVis = () => { if (!document.hidden) void check(); };
    document.addEventListener("visibilitychange", onVis);
    window.addEventListener("focus", check);
    window.addEventListener("online", check);
    void check();
    return () => { window.clearInterval(t); document.removeEventListener("visibilitychange", onVis); window.removeEventListener("focus", check); window.removeEventListener("online", check); };
  }, [status]);
  return null;
}
