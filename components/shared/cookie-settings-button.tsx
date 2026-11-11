"use client";

import { openConsentSettings } from "@/lib/consent";

/** Opens the cookie banner's settings panel so a choice can be changed or withdrawn at any time. */
export function CookieSettingsButton() {
  return (
    <button
      type="button"
      onClick={openConsentSettings}
      className="mt-6 h-11 rounded-md bg-accent px-5 text-sm font-medium text-white transition-colors hover:bg-accent/90"
    >
      Cookie settings
    </button>
  );
}
