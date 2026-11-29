"use client";

import { Suspense, useState } from "react";
import { signIn, getSession } from "next-auth/react";
import { useRouter, useSearchParams } from "next/navigation";
import Link from "next/link";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { loginSchema } from "@/lib/validation";
import { Button } from "@/components/ui/button";
import { Input, Label } from "@/components/ui/input";
import { PasswordInput } from "@/components/ui/password-input";
import { GoogleButton, OrDivider } from "@/components/shared/google-button";
import { AuthShell } from "@/components/marketing/auth-shell";
import { askModeNextTime } from "@/lib/perf-mode";
import { format } from "date-fns";
import { OtpVerify } from "@/components/shared/otp-verify";

type LoginForm = z.infer<typeof loginSchema>;

const PORTAL: Record<string, string> = {
  STUDENT: "/student/dashboard",
  TEACHER: "/teacher/dashboard",
  ADMIN: "/admin/dashboard",
  INSTITUTION_ADMIN: "/institution/dashboard",
};

function LoginInner() {
  const router = useRouter();
  const params = useSearchParams();
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [step, setStep] = useState<null | { kind: "signup" | "login"; email: string; password: string }>(null);
  const [limit, setLimit] = useState<null | { email: string; password: string; devices: { id: string; label: string | null; lastSeenAt: string }[]; max: number }>(null);
  const errCode = params.get("error") ?? "";
  const deviceLimit = errCode.toLowerCase() === "device_limit";
  const OAUTH_ERRORS: Record<string, string> = {
    OAuthAccountNotLinked: "An account with this email already exists. Log in with your email and password instead.",
    google_unverified: "Google couldn't confirm that email address, so we can't sign you in with it.",
    AccessDenied: "Google sign-in was cancelled or isn't allowed for this account.",
    OAuthCallback: "Google sign-in didn't complete. Please try again.",
    OAuthSignin: "Google sign-in didn't start. Please try again.",
    google_terms: "Please create your account on the sign-up page first.",
    Callback: "Google sign-in didn't complete. Please try again.",
  };
  const oauthError = OAUTH_ERRORS[errCode] ?? null;

  const { register, handleSubmit, formState } = useForm<LoginForm>({
    resolver: zodResolver(loginSchema),
  });

  const proceed = async () => {
    askModeNextTime();
    const session = await getSession();
    const role = session?.user?.role ?? "STUDENT";
    // honour ?callbackUrl= (set when a protected page bounced them here), but only same-site paths
    const cb = params.get("callbackUrl");
    const safeCb = cb && /^\/[A-Za-z0-9_~.%?=&#:@+,;!$'()*\/-]*$/.test(cb) && !cb.startsWith("//") && !cb.startsWith("/login") ? cb : null;
    router.push(session?.user?.mustChangePassword ? "/change-password" : safeCb ?? PORTAL[role] ?? "/");
  };

  const attempt = async (email: string, password: string, otp?: string): Promise<string | null> => {
    let res;
    try { res = await signIn("credentials", { email, password, ...(otp ? { otp } : {}), redirect: false }); } catch { return "NETWORK"; }
    if (res?.error?.toLowerCase() === "device_limit" || (res?.url && res.url.includes("device_limit"))) return "DEVICE_LIMIT";
    return res?.error ? res.error : null;
  };

  const onSubmit = async (data: LoginForm) => {
    setLoading(true);
    setError(null);
    const err = await attempt(data.email, data.password);
    setLoading(false);
    if (!err) return proceed();
    if (err === "EMAIL_NOT_VERIFIED") {
      await fetch("/api/auth/otp/send", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ email: data.email }) });
      return setStep({ kind: "signup", ...data });
    }
    if (err === "OTP_REQUIRED") return setStep({ kind: "login", ...data });
    if (err === "DEVICE_LIMIT") return showLimit(data.email, data.password);
    if (err === "OTP_LIMIT") return setError("Too many codes requested. Please wait a little and try again.");
    if (err === "RATE_LIMITED") return setError("Too many sign-in attempts. Please wait about 15 minutes and try again, or reset your password.");
    setError(err === "CredentialsSignin" ? "Invalid email or password." : `Couldn't sign you in (${err}). Please try again.`);
  };

  const showLimit = async (email: string, password: string, revokeId?: string) => {
    const r = await fetch("/api/auth/devices", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ email, password, revokeId }) });
    const b = (await r.json().catch(() => ({}))) as { devices?: { id: string; label: string | null; lastSeenAt: string }[]; limit?: number };
    const max = b.limit && b.limit > 0 ? b.limit : 3;
    const devices = b.devices ?? [];
    if (revokeId && devices.length < max) { // a seat is free now: sign in on this device
      const err = await attempt(email, password);
      if (!err) { setLimit(null); return proceed(); }
    }
    setLimit({ email, password, devices, max });
  };

  const verify = async (code: string): Promise<boolean | string> => {
    if (!step) return false;
    if (step.kind === "signup") {
      const r = await fetch("/api/auth/otp/verify", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ email: step.email, code }) });
      if (!r.ok) { const b = (await r.json().catch(() => ({}))) as { error?: string }; return b.error ?? false; }
    }
    const err = await attempt(step.email, step.password, step.kind === "login" ? code : undefined);
    if (err === "DEVICE_LIMIT") return "Already signed in on 3 devices. Sign out of one first.";
    if (!err) return true;
    if (err === "OTP_INVALID") return "That code isn't right. Try again.";
    if (err === "OTP_LIMIT") return "Too many attempts. Request a new code.";
    return false;
  };
  const resend = async (): Promise<string | void> => {
    if (!step) return;
    if (step.kind === "signup") {
      const r = await fetch("/api/auth/otp/send", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ email: step.email }) });
      if (!r.ok) return "Couldn't resend. Try again shortly.";
    } else {
      const err = await attempt(step.email, step.password);
      if (err && err !== "OTP_REQUIRED") return "Couldn't resend. Try again shortly.";
    }
  };

  if (limit) {
    return (
      <AuthShell title="Device limit reached" description={`This account can be signed in on ${limit.max} devices at once.`} aside="One seat, one device.">
        <p className="rounded-btn bg-error/10 px-3 py-2 text-sm text-error" role="alert">
          Maximum devices reached ({limit.devices.length} of {limit.max}). Sign out of one below to log in here.
        </p>
        <ul className="mt-4 divide-y divide-border rounded-card border border-border bg-surface">
          {limit.devices.map((d) => (
            <li key={d.id} className="flex items-center justify-between gap-3 px-4 py-3 text-sm">
              <span className="min-w-0">
                <span className="block truncate font-medium text-text-primary">{d.label || "Unknown device"}</span>
                <span className="block text-xs text-text-muted">Last active {format(new Date(d.lastSeenAt), "d MMM yyyy, HH:mm")}</span>
              </span>
              <button type="button" className="shrink-0 text-accent hover:underline" onClick={() => showLimit(limit.email, limit.password, d.id)}>Sign out</button>
            </li>
          ))}
        </ul>
        <p className="mt-4 text-center text-sm text-text-muted">
          <button type="button" className="text-accent hover:underline" onClick={() => setLimit(null)}>Back to log in</button>
        </p>
      </AuthShell>
    );
  }

  if (step) {
    return (
      <AuthShell title="Check your email" description={step.kind === "login" ? "2-step login is on for this account." : "Confirm your email to continue."} aside="Nearly there.">
        <OtpVerify email={step.email} onVerify={verify} onResend={resend} onSuccess={proceed} />
        <p className="mt-4 text-center text-sm text-text-muted">
          <button type="button" className="text-accent hover:underline" onClick={() => setStep(null)}>Back to log in</button>
        </p>
      </AuthShell>
    );
  }

  return (
    <AuthShell
      title="Welcome back"
      description="Log in to your Atlas account."
      aside="Pick up where you left off."
    >
        <div>
          {params.get("verified") === "1" && (
            <p className="mb-4 rounded-btn bg-success/15 px-3 py-2 text-sm text-success">
              Email verified. You can log in now.
            </p>
          )}
          {deviceLimit && (
            <p className="mb-4 rounded-btn bg-error/10 px-3 py-2 text-sm text-error">
              This account is already signed in on 3 devices. Sign out of one, or use a device you&apos;ve used before.
            </p>
          )}
          {oauthError && <p className="mb-4 rounded-btn bg-error/10 px-3 py-2 text-sm text-error" role="alert">{oauthError}</p>}
          <GoogleButton />
          <OrDivider />
          <form onSubmit={handleSubmit(onSubmit)} className="space-y-4" noValidate>
            <div className="space-y-1.5">
              <Label htmlFor="email">Email</Label>
              <Input id="email" type="email" autoComplete="email" {...register("email")} />
              {formState.errors.email && (
                <p className="text-xs text-error">{formState.errors.email.message}</p>
              )}
            </div>
            <div className="space-y-1.5">
              <div className="flex items-center justify-between">
                <Label htmlFor="password">Password</Label>
                <Link href="/forgot-password" className="text-xs text-accent hover:underline">Forgot password?</Link>
              </div>
              <PasswordInput id="password" autoComplete="current-password" {...register("password")} />
              {formState.errors.password && (
                <p className="text-xs text-error">{formState.errors.password.message}</p>
              )}
            </div>
            {error && <p className="text-sm text-error">{error}</p>}
            <Button type="submit" className="w-full" loading={loading}>
              Log in
            </Button>
          </form>
          <p className="mt-4 text-center text-sm text-text-muted">
            No account?{" "}
            <Link href="/signup" className="text-accent hover:underline">
              Sign up free
            </Link>
          </p>
        </div>
    </AuthShell>
  );
}

export default function LoginPage() {
  return (
    <Suspense>
      <LoginInner />
    </Suspense>
  );
}
