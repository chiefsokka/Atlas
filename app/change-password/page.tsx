"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { getSession, useSession } from "next-auth/react";
import { Button } from "@/components/ui/button";
import { Input, Label } from "@/components/ui/input";
import { PasswordInput } from "@/components/ui/password-input";
import { AuthShell } from "@/components/marketing/auth-shell";

export default function ChangePasswordPage() {
  const router = useRouter();
  const { update } = useSession();
  const [current, setCurrent] = useState("");
  const [next, setNext] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    const res = await fetch("/api/auth/change-password", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ currentPassword: current, newPassword: next }),
    });
    if (!res.ok) {
      const body = (await res.json().catch(() => ({}))) as { error?: string };
      setError(body.error ?? "Could not change password.");
      setLoading(false);
      return;
    }
    await update(); // refresh JWT claims (mustChangePassword → false)
    const fresh = await getSession();
    const home: Record<string, string> = {
      STUDENT: "/student/dashboard",
      TEACHER: "/teacher/dashboard",
      ADMIN: "/admin/dashboard",
      INSTITUTION_ADMIN: "/institution/dashboard",
    };
    router.push(home[fresh?.user?.role ?? ""] ?? "/");
  };

  return (
    <AuthShell
      title="Change your password"
      description="For security, set a new password before continuing."
      aside="A password of your own."
      standalone
    >
      <form onSubmit={submit} className="space-y-4">
        <div className="space-y-1.5">
          <Label htmlFor="current">Current password</Label>
          <PasswordInput id="current" value={current} onChange={(e) => setCurrent(e.target.value)} required />
        </div>
        <div className="space-y-1.5">
          <Label htmlFor="next">New password</Label>
          <PasswordInput id="next" value={next} onChange={(e) => setNext(e.target.value)} required minLength={8} />
          <p className="text-xs text-text-muted">At least 8 characters, with a letter and a number.</p>
        </div>
        {error && <p className="text-sm text-error">{error}</p>}
        <Button type="submit" className="w-full" loading={loading}>
          Update password
        </Button>
      </form>
    </AuthShell>
  );
}
