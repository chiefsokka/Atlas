"use client";

import { useEffect, useState } from "react";
import { CONSENT_EVENT, openConsentSettings, readConsent, saveConsent } from "@/lib/consent";

/** True once the person has allowed external videos. Updates live when they change their choice. */
export function useMediaConsent(): boolean {
  const [ok, setOk] = useState(false);
  useEffect(() => {
    const sync = () => setOk(readConsent().media);
    sync();
    window.addEventListener(CONSENT_EVENT, sync);
    return () => window.removeEventListener(CONSENT_EVENT, sync);
  }, []);
  return ok;
}

/** An embedded video that only loads after the person allows external videos (the host sets its own cookies). */
export function ConsentIframe({ src, title, className, allow }: { src: string; title?: string; className?: string; allow?: string }) {
  const ok = useMediaConsent();
  // Only ever embed real https pages: a "javascript:" or "data:" address would run inside our own origin.
  let safe = false;
  try { safe = new URL(src).protocol === "https:"; } catch {}
  if (!safe) return <p className="p-6 text-sm text-text-muted">This video link can&apos;t be shown.</p>;
  if (ok) return <iframe src={src} title={title} className={className} allow={allow} allowFullScreen referrerPolicy="strict-origin-when-cross-origin" />;
  let host = "an external site";
  try { host = new URL(src).hostname.replace(/^www\./, ""); } catch {}
  return (
    <div className="flex h-full w-full flex-col items-center justify-center gap-3 bg-surface-alt p-6 text-center">
      <p className="max-w-sm text-sm text-text-body">
        This video is hosted by <b>{host}</b>, which sets its own cookies and sees your IP address when it loads.
      </p>
      <div className="flex flex-wrap justify-center gap-2">
        <button
          type="button"
          className="h-10 rounded-md bg-accent px-4 text-sm font-medium text-white hover:bg-accent/90"
          onClick={() => {
            const c = readConsent();
            saveConsent({ preferences: c.preferences, media: true, analytics: c.analytics });
          }}
        >
          Allow external videos
        </button>
        <button type="button" className="h-10 rounded-md px-3 text-sm text-text-body hover:bg-border" onClick={openConsentSettings}>
          Cookie settings
        </button>
      </div>
    </div>
  );
}
