"use client";

import { useEffect } from "react";
import { usePathname } from "next/navigation";

/** Paths where someone signs in or is signed in. Only there is the security cookie needed; casual visitors never get it. */
const NEEDS_DEVICE = ["/login", "/signup", "/forgot-password", "/onboarding", "/change-password", "/account", "/student", "/teacher", "/admin", "/institution"];

/**
 * Gives a browser that is signing in (or signed in) a random id cookie so an account can be limited to 3 devices.
 * It is a security measure for the account, carries no personal data, and is not set for people just browsing.
 */
export function DeviceId() {
  const pathname = usePathname();
  useEffect(() => {
    if (!NEEDS_DEVICE.some((p) => pathname === p || pathname.startsWith(p + "/"))) return;
    try {
      if (/(?:^|; )atlas-did=/.test(document.cookie)) return;
      const bytes = crypto.getRandomValues(new Uint8Array(16));
      const id = Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("");
      document.cookie = `atlas-did=${id}; max-age=${60 * 60 * 24 * 400}; path=/; samesite=lax${location.protocol === "https:" ? "; secure" : ""}`;
    } catch {}
  }, [pathname]);
  return null;
}
