"use client";

import { useEffect } from "react";
import { CONSENT_EVENT, readConsent } from "@/lib/consent";

/**
 * Google Analytics 4, loaded only when (a) NEXT_PUBLIC_GA_ID is set and (b) the visitor ticked "Analytics" in the cookie
 * banner. IP anonymisation is on by default in GA4; ad personalisation and Google signals are switched off. Signed-in
 * portals (/student, /teacher, /admin, /institution, /account) are never tracked.
 */
const GA_ID = process.env.NEXT_PUBLIC_GA_ID;
const PRIVATE = /^\/(student|teacher|admin|institution|account|onboarding|welcome|change-password|teacher-pending)(\/|$)/;

export function Analytics() {
  useEffect(() => {
    if (!GA_ID || !/^G-[A-Z0-9]+$/.test(GA_ID)) return;
    const load = () => {
      if (!readConsent().analytics || PRIVATE.test(location.pathname)) return;
      if (document.getElementById("ga4-script")) return;
      const w = window as unknown as { dataLayer: unknown[]; gtag: (...a: unknown[]) => void };
      w.dataLayer = w.dataLayer || [];
      w.gtag = function () { w.dataLayer.push(arguments); };
      w.gtag("js", new Date());
      w.gtag("config", GA_ID, { anonymize_ip: true, allow_google_signals: false, allow_ad_personalization_signals: false });
      const s = document.createElement("script");
      s.id = "ga4-script";
      s.async = true;
      s.src = `https://www.googletagmanager.com/gtag/js?id=${GA_ID}`;
      document.head.appendChild(s);
    };
    load();
    window.addEventListener(CONSENT_EVENT, load);
    return () => window.removeEventListener(CONSENT_EVENT, load);
  }, []);
  return null;
}
