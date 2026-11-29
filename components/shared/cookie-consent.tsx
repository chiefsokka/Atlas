"use client";

import { useCallback, useEffect, useState } from "react";
import Link from "next/link";
import { CONSENT_EVENT, CONSENT_OPEN_EVENT, readConsent, saveConsent } from "@/lib/consent";

/**
 * Cookie notice. Shown until the person chooses. "Accept all" and "Essential only" are equally prominent on purpose
 * (rejecting must be as easy as accepting). Reopened from any element with data-cookie-settings, e.g. the footer link.
 */
export function CookieConsent() {
  const [show, setShow] = useState(false);
  const [custom, setCustom] = useState(false);
  const [prefs, setPrefs] = useState(false);
  const [media, setMedia] = useState(false);
  const [analytics, setAnalytics] = useState(false);

  const open = useCallback((customise: boolean) => {
    const c = readConsent();
    setPrefs(c.preferences);
    setMedia(c.media);
    setAnalytics(c.analytics);
    setCustom(customise);
    setShow(true);
  }, []);

  useEffect(() => {
    if (!readConsent().decided) setShow(true);
    const onOpen = () => open(true);
    const onClick = (e: MouseEvent) => {
      const el = (e.target as HTMLElement | null)?.closest?.("[data-cookie-settings]");
      if (el) {
        e.preventDefault();
        open(true);
      }
    };
    window.addEventListener(CONSENT_OPEN_EVENT, onOpen);
    document.addEventListener("click", onClick);
    return () => {
      window.removeEventListener(CONSENT_OPEN_EVENT, onOpen);
      document.removeEventListener("click", onClick);
    };
  }, [open]);

  const choose = (p: boolean, m: boolean, a: boolean) => {
    saveConsent({ preferences: p, media: m, analytics: a });
    setShow(false);
    setCustom(false);
  };

  if (!show) return null;

  const btn =
    "no-glass h-11 flex-1 whitespace-nowrap rounded-md border border-border bg-surface-alt px-4 text-sm font-medium text-text-primary transition-colors hover:bg-border";

  return (
    <div
      role="dialog"
      aria-label="Cookie settings"
      aria-live="polite"
      className="no-glass fixed bottom-3 left-3 right-3 z-[90] mx-auto max-h-[calc(100dvh-1.5rem)] max-w-xl overflow-y-auto rounded-card border border-border bg-surface p-5 shadow-2xl sm:left-4 sm:right-auto sm:mx-0"
      // solid on purpose: the site turns plain "bg-surface" panels into see-through glass, which made this text unreadable
      style={{ paddingBottom: "max(1.25rem, env(safe-area-inset-bottom))", background: "rgb(var(--color-surface))", backdropFilter: "none", WebkitBackdropFilter: "none" }}
    >
      <p className="font-display text-2xl text-text-primary">Cookies on Atlas</p>
      <p className="mt-1.5 text-sm leading-relaxed text-text-body">
        We always use a few essential cookies to keep you signed in and your account secure. With your OK we also remember your
        look and settings, play videos from YouTube, Vimeo and similar sites, and count visits with Google Analytics. We don&apos;t use advertising cookies.{" "}
        <Link href="/cookies" className="text-accent underline-offset-2 hover:underline">Cookie policy</Link>
      </p>

      {custom && (
        <div className="mt-4 space-y-3 border-t border-border pt-4 text-sm">
          <label className="flex items-start gap-3 opacity-80">
            <input type="checkbox" checked disabled className="mt-1 h-4 w-4" />
            <span><b className="text-text-primary">Essential</b><br />Sign-in, security, and keeping your answers and progress. Always on.</span>
          </label>
          <label className="flex items-start gap-3">
            <input type="checkbox" checked={prefs} onChange={(e) => setPrefs(e.target.checked)} className="mt-1 h-4 w-4" />
            <span><b className="text-text-primary">Preferences</b><br />Remember your theme, effects, and Pip&apos;s tour and position.</span>
          </label>
          <label className="flex items-start gap-3">
            <input type="checkbox" checked={media} onChange={(e) => setMedia(e.target.checked)} className="mt-1 h-4 w-4" />
            <span><b className="text-text-primary">External videos</b><br />Load lesson videos from YouTube, Vimeo, Loom and Google Drive, which set their own cookies.</span>
          </label>
          <label className="flex items-start gap-3">
            <input type="checkbox" checked={analytics} onChange={(e) => setAnalytics(e.target.checked)} className="mt-1 h-4 w-4" />
            <span><b className="text-text-primary">Analytics</b><br />Anonymous visit statistics from Google Analytics, so we can see which pages help and which don&apos;t.</span>
          </label>
        </div>
      )}

      <div className="mt-4 flex flex-col gap-2 sm:flex-row">
        {custom ? (
          <button type="button" className={btn} onClick={() => choose(prefs, media, analytics)}>Save choices</button>
        ) : (
          <button type="button" className={btn} onClick={() => open(true)}>Choose</button>
        )}
        <button type="button" className={btn} onClick={() => choose(false, false, false)}>Essential only</button>
        <button type="button" className={btn} onClick={() => choose(true, true, true)}>Accept all</button>
      </div>
    </div>
  );
}

export { CONSENT_EVENT };
