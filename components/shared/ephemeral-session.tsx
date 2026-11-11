"use client";

import { useEffect } from "react";
import { useSession } from "next-auth/react";

/** Test-account heartbeat. Does nothing for normal users (the server answers 204). */
export function EphemeralSession() {
  const { data: session } = useSession();
  const email = session?.user?.email?.toLowerCase();
  useEffect(() => {
    if (email !== "affantfarhan@gmail.com") return;
    const ping = () => { void fetch("/api/ephemeral", { method: "POST", headers: { "Content-Type": "application/json" }, body: "{}", keepalive: true }).catch(() => {}); };
    ping();
    const t = window.setInterval(ping, 15_000);
    const close = () => { navigator.sendBeacon("/api/ephemeral", new Blob([JSON.stringify({ closing: true })], { type: "application/json" })); };
    window.addEventListener("pagehide", close);
    return () => { window.clearInterval(t); window.removeEventListener("pagehide", close); };
  }, [email]);
  return null;
}
