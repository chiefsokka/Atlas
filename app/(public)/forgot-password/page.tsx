"use client";

import { useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { Button } from "@/components/ui/button";
import { Input, Label } from "@/components/ui/input";
import { PasswordInput } from "@/components/ui/password-input";
import { AuthShell } from "@/components/marketing/auth-shell";
import { OtpVerify } from "@/components/shared/otp-verify";

const post = async (url: string, body: object) => {
  const r = await fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  return { ok: r.ok, data: (await r.json().catch(() => ({}))) as { error?: string } };
};

export default function ForgotPasswordPage() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [step, setStep] = useState<"email" | "reset">("email");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const send = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    if (!/^\S+@\S+\.\S+$/.test(email)) return setError("Enter a valid email.");
    setLoading(true);
    const r = await post("/api/auth/password/forgot", { email });
    setLoading(false);
    if (!r.ok) return setError(r.data.error ?? "Couldn't send the code. Try again shortly.");
    setStep("reset");
  };

  const verify = async (code: string): Promise<boolean | string> => {
    if (password.length < 8 || !/[a-zA-Z]/.test(password) || !/[0-9]/.test(password)) return "Choose a password with 8+ characters, a letter and a number.";
    const r = await post("/api/auth/password/reset", { email, code, password });
    return r.ok ? true : r.data.error ?? false;
  };
  const resend = async (): Promise<string | void> => {
    const r = await post("/api/auth/password/forgot", { email });
    if (!r.ok) return r.data.error ?? "Couldn't resend. Try again shortly.";
  };

  if (step === "reset") {
    return (
      <AuthShell title="Set a new password" description="Enter the code we emailed you and choose a new password." aside="Back in a moment.">
        <div className="mb-5 space-y-1.5">
          <Label htmlFor="np">New password</Label>
          <PasswordInput id="np" autoComplete="new-password" value={password} onChange={(e) => setPassword(e.target.value)} />
          <p className="text-xs text-text-muted">At least 8 characters, with a letter and a number.</p>
        </div>
        <OtpVerify
          email={email}
          successTitle="Password updated"
          successText="You can log in now."
          onVerify={verify}
          onResend={resend}
          onSuccess={() => router.push("/login")}
        />
        <p className="mt-4 text-center text-sm text-text-muted">
          <button type="button" className="text-accent hover:underline" onClick={() => setStep("email")}>Use a different email</button>
        </p>
      </AuthShell>
    );
  }

  return (
    <AuthShell title="Forgot your password?" description="We'll email you a 4-digit code to reset it." aside="It happens to everyone.">
      <form onSubmit={send} className="space-y-4" noValidate>
        <div className="space-y-1.5">
          <Label htmlFor="email">Email</Label>
          <Input id="email" type="email" autoComplete="email" value={email} onChange={(e) => setEmail(e.target.value)} />
        </div>
        {error && <p className="text-sm text-error">{error}</p>}
        <Button type="submit" className="w-full" loading={loading}>Send code</Button>
      </form>
      <p className="mt-4 text-center text-sm text-text-muted">
        <Link href="/login" className="text-accent hover:underline">Back to log in</Link>
      </p>
    </AuthShell>
  );
}
