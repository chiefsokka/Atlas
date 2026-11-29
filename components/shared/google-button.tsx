"use client";

import { useState } from "react";
import { signIn } from "next-auth/react";
import { cn } from "@/lib/utils";

/** Shown only when Google sign-in is switched on (NEXT_PUBLIC_GOOGLE_ENABLED=1, with GOOGLE_CLIENT_ID/SECRET set on the server). */
export const GOOGLE_ENABLED = process.env.NEXT_PUBLIC_GOOGLE_ENABLED === "1";

/**
 * "Continue with Google". For a new account, pass `requireAgreement` from the sign-up page: it must return true only when the
 * Terms and age boxes are ticked. It then sets a short-lived cookie that the server checks before it creates the account.
 */
export function GoogleButton({
  label = "Continue with Google",
  requireAgreement,
  className,
}: {
  label?: string;
  requireAgreement?: () => boolean;
  className?: string;
}) {
  const [busy, setBusy] = useState(false);
  if (!GOOGLE_ENABLED) return null;

  const go = () => {
    if (requireAgreement) {
      if (!requireAgreement()) return;
      const secure = location.protocol === "https:" ? "; secure" : "";
      document.cookie = `atlas-oauth-terms=1; max-age=600; path=/; SameSite=Lax${secure}`;
    }
    setBusy(true);
    void signIn("google", { callbackUrl: "/welcome" }); // /welcome sends new students through profile setup, everyone else to their dashboard
  };

  return (
    <button
      type="button"
      onClick={go}
      disabled={busy}
      className={cn(
        "flex h-11 w-full items-center justify-center gap-3 rounded-btn border border-border bg-surface text-sm font-medium text-text-primary transition-colors hover:bg-surface-alt disabled:opacity-60",
        className
      )}
    >
      <svg width="18" height="18" viewBox="0 0 48 48" aria-hidden>
        <path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9.1 3.6l6.8-6.8C35.9 2.4 30.4 0 24 0 14.6 0 6.5 5.4 2.6 13.2l7.9 6.1C12.4 13.6 17.7 9.5 24 9.5z" />
        <path fill="#4285F4" d="M46.1 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.4c-.5 2.9-2.2 5.3-4.6 6.9l7.1 5.5c4.2-3.9 7.2-9.6 7.2-16.9z" />
        <path fill="#FBBC05" d="M10.5 28.7c-.5-1.4-.8-2.9-.8-4.7s.3-3.3.8-4.7l-7.9-6.1C.9 16.4 0 20.1 0 24s.9 7.6 2.6 10.8l7.9-6.1z" />
        <path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.1-5.5c-2 1.4-4.9 2.3-8.8 2.3-6.3 0-11.6-4.1-13.5-9.8l-7.9 6.1C6.5 42.6 14.6 48 24 48z" />
      </svg>
      {busy ? "Opening Google…" : label}
    </button>
  );
}

/** "or" divider between the Google button and the email form. */
export function OrDivider() {
  if (!GOOGLE_ENABLED) return null;
  return (
    <div className="my-5 flex items-center gap-3 text-xs text-text-muted" aria-hidden>
      <span className="h-px flex-1 bg-border" /> or <span className="h-px flex-1 bg-border" />
    </div>
  );
}
