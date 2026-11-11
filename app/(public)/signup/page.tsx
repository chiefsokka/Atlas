"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { signIn } from "next-auth/react";
import { signupSchema } from "@/lib/validation";
import { Button } from "@/components/ui/button";
import { Input, Label } from "@/components/ui/input";
import { PasswordInput } from "@/components/ui/password-input";
import { GoogleButton, OrDivider } from "@/components/shared/google-button";
import { AuthShell } from "@/components/marketing/auth-shell";
import { cn } from "@/lib/utils";
import { askModeNextTime } from "@/lib/perf-mode";
import { OtpVerify } from "@/components/shared/otp-verify";
import { SchoolSelect, type SchoolValue } from "@/components/shared/school-select";

// The checkboxes live outside react-hook-form; the server schema still requires them.
const formSchema = signupSchema.omit({ acceptTerms: true, ageConfirmed: true, twoFactor: true });
type SignupForm = z.infer<typeof formSchema>;
type Tab = "STUDENT" | "TEACHER" | "INSTITUTION_ADMIN";

const TABS: { key: Tab; label: string }[] = [
  { key: "STUDENT", label: "Student" },
  { key: "TEACHER", label: "Teacher" },
  { key: "INSTITUTION_ADMIN", label: "Institution" },
];

export default function SignupPage() {
  const router = useRouter();
  const [tab, setTab] = useState<Tab>("STUDENT");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [pending, setPending] = useState<{ email: string; password: string } | null>(null);

  const { register, handleSubmit, formState } = useForm<SignupForm>({
    resolver: zodResolver(formSchema),
  });

  const [terms, setTerms] = useState(false);
  const [age, setAge] = useState(false);
  const [twoFactor, setTwoFactor] = useState(false);
  const [school, setSchool] = useState<SchoolValue>(null);

  // Sent back here by the server when Google sign-in was started without the Terms / age boxes ticked.
  useEffect(() => {
    if (new URLSearchParams(window.location.search).get("error") === "google_terms") {
      setError("Please accept the Terms and confirm your age, then choose “Sign up with Google” again.");
    }
  }, []);

  const onSubmit = async (data: SignupForm) => {
    if (!terms || !age) { setError("Please accept the Terms and confirm your age to continue."); return; }
    setLoading(true);
    setError(null);
    const res = await fetch("/api/auth/signup", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ...data, role: tab, acceptTerms: true, ageConfirmed: true, twoFactor, ...(tab === "STUDENT" && school ? { school: school.school, schoolCountry: school.country } : {}) }),
    });
    if (!res.ok) {
      const body = (await res.json().catch(() => ({}))) as { error?: string };
      setError(body.error ?? "Sign up failed.");
      setLoading(false);
      return;
    }
    setPending({ email: data.email, password: data.password });
    setLoading(false);
  };

  const verify = async (code: string): Promise<boolean | string> => {
    if (!pending) return false;
    const r = await fetch("/api/auth/otp/verify", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email: pending.email, code }),
    });
    if (r.ok) return true;
    const b = (await r.json().catch(() => ({}))) as { error?: string };
    return b.error ?? false;
  };
  const resend = async (): Promise<string | void> => {
    if (!pending) return;
    const r = await fetch("/api/auth/otp/send", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email: pending.email }),
    });
    if (!r.ok) { const b = (await r.json().catch(() => ({}))) as { error?: string }; return b.error ?? "Couldn't resend. Try again shortly."; }
  };
  const finish = async () => {
    if (!pending) return;
    let res = await signIn("credentials", { email: pending.email, password: pending.password, redirect: false });
    if (res?.error === "CredentialsSignin" || res?.error === "AccessDenied") { // one retry: the account was only just unlocked
      await new Promise((r) => setTimeout(r, 600));
      res = await signIn("credentials", { email: pending.email, password: pending.password, redirect: false });
    }
    if (res?.error?.toLowerCase() === "device_limit" || res?.url?.includes("device_limit")) { window.location.href = "/login?error=device_limit"; return; }
    if (res?.error) { window.location.href = "/login?verified=1"; return; } // e.g. 2-step login is on: finish on the login page
    askModeNextTime();
    try { localStorage.setItem("atlas-first-run", "1"); } catch {} // new account: show the palette chooser + login map once
    router.push(tab === "STUDENT" ? "/onboarding" : tab === "TEACHER" ? "/teacher/dashboard" : "/institution/dashboard");
  };

  if (pending) {
    return (
      <AuthShell title="Verify your email" description="One quick step to protect your account." aside="Almost there.">
        <OtpVerify email={pending.email} onVerify={verify} onResend={resend} onSuccess={finish} />
        <p className="mt-4 text-center text-sm text-text-muted">
          Wrong address?{" "}
          <button type="button" className="text-accent hover:underline" onClick={() => setPending(null)}>Go back</button>
        </p>
      </AuthShell>
    );
  }

  return (
    <AuthShell
      title="Create your account"
      description="Free to start. Add Plus or Pro per subject when you need more."
      aside="Start free."
    >
        <div>
          <div className="cu-tabs mb-6" role="tablist" aria-label="Account type">
            {TABS.map((t) => (
              <button
                key={t.key}
                type="button"
                role="tab"
                aria-selected={tab === t.key}
                onClick={() => setTab(t.key)}
                className="cu-tab"
              >
                {t.label}
              </button>
            ))}
          </div>

          <form onSubmit={handleSubmit(onSubmit)} className="space-y-4" noValidate>
            <div className="space-y-1.5">
              <Label htmlFor="name">Full name</Label>
              <Input id="name" autoComplete="name" {...register("name")} />
              {formState.errors.name && <p className="text-xs text-error">{formState.errors.name.message}</p>}
            </div>
            <div className="space-y-1.5">
              <Label htmlFor="email">Email</Label>
              <Input id="email" type="email" autoComplete="email" {...register("email")} />
              {formState.errors.email && <p className="text-xs text-error">{formState.errors.email.message}</p>}
            </div>
            <div className="space-y-1.5">
              <Label htmlFor="password">Password</Label>
              <PasswordInput id="password" autoComplete="new-password" {...register("password")} />
              {formState.errors.password ? (
                <p className="text-xs text-error">{formState.errors.password.message}</p>
              ) : (
                <p className="text-xs text-text-muted">At least 8 characters, with a letter and a number.</p>
              )}
            </div>

            {tab === "STUDENT" && (
              <div className="space-y-1.5">
                <Label htmlFor="school">Your school</Label>
                <SchoolSelect id="school" value={school} onChange={setSchool} />
                <p className="text-xs text-text-muted">Optional. Helps us know which schools use Atlas. It doesn&apos;t join you to any school account.</p>
              </div>
            )}

            {tab === "TEACHER" && (
              <div className="space-y-1.5">
                <Label htmlFor="institutionCode">Institution code (optional)</Label>
                <Input id="institutionCode" placeholder="e.g. AB3K9XQ2" {...register("institutionCode")} />
                <p className="text-xs text-text-muted">
                  Ask your institution admin for the join code, or leave blank to work independently.
                </p>
                <p className="mt-2 rounded-btn bg-surface-alt px-3 py-2 text-xs text-text-body">
                  <b>Teacher accounts are verified.</b> After you confirm your email you&apos;ll get a personal code. Send it to us from your school or work email and we&apos;ll approve your account. Until then you can&apos;t create classrooms or open premium content.
                </p>
              </div>
            )}

            {tab === "INSTITUTION_ADMIN" && (
              <div className="space-y-1.5">
                <Label htmlFor="institutionName">Institution name</Label>
                <Input id="institutionName" placeholder="e.g. International School of …" {...register("institutionName")} />
              </div>
            )}

            <div className="cu-checks space-y-2.5 pt-1 text-sm text-text-body">
              <label className="flex cursor-pointer items-start gap-2.5">
                <input type="checkbox" className="mt-0.5 h-4 w-4 shrink-0 accent-[rgb(var(--color-accent))]" checked={twoFactor} onChange={(e) => setTwoFactor(e.target.checked)} />
                <span>Turn on 2-step login <span className="text-text-muted">(we email a code every time you log in)</span></span>
              </label>
              <label className="flex cursor-pointer items-start gap-2.5">
                <input type="checkbox" className="mt-0.5 h-4 w-4 shrink-0 accent-[rgb(var(--color-accent))]" checked={age} onChange={(e) => setAge(e.target.checked)} />
                <span>I am 13 or older, or I have a parent or guardian&apos;s permission to use Atlas.</span>
              </label>
              <label className="flex cursor-pointer items-start gap-2.5">
                <input type="checkbox" className="mt-0.5 h-4 w-4 shrink-0 accent-[rgb(var(--color-accent))]" checked={terms} onChange={(e) => setTerms(e.target.checked)} />
                <span>
                  I agree to the{" "}
                  <Link href="/terms" className="text-accent hover:underline" target="_blank">Terms of Service</Link> and{" "}
                  <Link href="/privacy" className="text-accent hover:underline" target="_blank">Privacy Policy</Link>, including the safety and acceptable-use rules.
                </span>
              </label>
            </div>

            {error && <p className="text-sm text-error">{error}</p>}
            <Button type="submit" className="w-full" loading={loading}>
              Create account
            </Button>
            <p className="text-center text-xs text-text-muted">
              We&apos;ll email a 4-digit code to confirm your address. One account per email, usable on up to 3 devices.
            </p>
          </form>
          {tab === "STUDENT" && (
            <>
              <OrDivider />
              <GoogleButton
                label="Sign up with Google"
                requireAgreement={() => {
                  if (terms && age) return true;
                  setError("Please accept the Terms and confirm your age above to continue with Google.");
                  return false;
                }}
              />
            </>
          )}
          <p className="mt-4 text-center text-sm text-text-muted">
            Already have an account?{" "}
            <Link href="/login" className="text-accent hover:underline">
              Log in
            </Link>
          </p>
        </div>
    </AuthShell>
  );
}
