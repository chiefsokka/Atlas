"use client";

import { useCallback, useState } from "react";
import { useRouter } from "next/navigation";
import { signOut, useSession } from "next-auth/react";
import { Button } from "@/components/ui/button";
import { usePoll } from "@/lib/use-poll";
import { AuthShell } from "@/components/marketing/auth-shell";
import { CONTACT_EMAIL } from "@/components/marketing/legal-page";

interface Status {
  status: "PENDING" | "APPROVED" | "REJECTED";
  code?: string;
  note?: string;
  idResult?: "APPROVED" | "SENT_FOR_REVIEW";
}

/** Where an unverified teacher lands. Shows their personal code and what to do with it. */
export default function TeacherPendingPage() {
  const router = useRouter();
  const { data: session, update } = useSession();
  const [s, setS] = useState<Status | null>(null);
  const [copied, setCopied] = useState(false);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");
  const [review, setReview] = useState(false);

  async function uploadId(file: File | undefined) {
    if (!file) return;
    setBusy(true); setErr("");
    try {
      const fd = new FormData();
      fd.append("file", file);
      const r = await fetch("/api/teacher/verification/id", { method: "POST", body: fd });
      const d = (await r.json().catch(() => ({}))) as { result?: string; error?: string };
      if (!r.ok) { setErr(d.error ?? "Something went wrong. Please try again."); return; }
      if (d.result === "APPROVED") {
        await update();
        router.push("/teacher/dashboard");
      } else setReview(true);
    } catch {
      setErr("Could not upload. Check your connection and try again.");
    } finally {
      setBusy(false);
    }
  }

  const load = useCallback(async () => {
    const r = await fetch("/api/teacher/verification", { cache: "no-store" });
    if (!r.ok) return;
    const d = (await r.json()) as Status;
    setS(d);
    if (d.status === "APPROVED") {
      await update(); // pull the new status into the session, then go in
      router.push("/teacher/dashboard");
    }
  }, [router, update]);

  // keep checking while they wait for a person to look at their ID: they are taken in as soon as they're approved
  usePoll(load, 10_000, { maxMs: 20 * 60_000 });

  const name = session?.user?.name ?? "";
  const subject = `Atlas teacher verification ${s?.code ?? ""}`.trim();
  const body = `Hello,\n\nPlease verify my Atlas teacher account.\n\nVerification code: ${s?.code ?? ""}\nName: ${name}\nSchool / organisation: \nMy role: \n\nThank you.`;
  const mailto = `mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;

  return (
    <AuthShell
      standalone
      title={s?.status === "REJECTED" ? "Not verified" : "Verify you're a teacher"}
      description={
        s?.status === "REJECTED"
          ? "We couldn't verify this account as a teacher."
          : "Teacher accounts are checked by our team before they can create classrooms."
      }
      aside="One quick check."
    >
      {!s && <p className="text-sm text-text-muted">Loading…</p>}

      {s?.status === "REJECTED" && (
        <div className="space-y-4 text-sm text-text-body">
          {s.note && <p className="rounded-btn bg-error/10 px-3 py-2 text-error" role="alert">{s.note}</p>}
          <p>
            If you think this is a mistake, email <a className="text-accent hover:underline" href={`mailto:${CONTACT_EMAIL}`}>{CONTACT_EMAIL}</a> from your school or work address.
          </p>
        </div>
      )}

      {s?.status === "PENDING" && (
        <div className="mb-6 space-y-3 text-sm text-text-body">
          {review || s.idResult === "SENT_FOR_REVIEW" ? (
            <p className="rounded-btn bg-surface-alt px-3 py-3" role="status">
              Thanks. The automatic check couldn&apos;t confirm your ID, so our team will look at it. This page updates by itself once you&apos;re approved.
            </p>
          ) : (
            <>
              <p>Upload a clear photo of your <b>school or work ID card</b>. If it checks out you get access straight away.</p>
              <label className={`flex w-full cursor-pointer items-center justify-center rounded-btn border border-dashed border-border px-4 py-5 text-center ${busy ? "opacity-60" : "hover:bg-surface-alt"}`}>
                <input
                  type="file"
                  accept="image/jpeg,image/png,image/webp"
                  capture="environment"
                  className="sr-only"
                  disabled={busy}
                  onChange={(e) => { void uploadId(e.target.files?.[0]); e.target.value = ""; }}
                />
                {busy ? "Checking your ID…" : "Choose or take a photo of your ID"}
              </label>
              {err && <p className="text-error" role="alert">{err}</p>}
              <p className="text-xs text-text-muted">
                Your photo is read once to check it&apos;s a real staff ID and is not stored. If the check is unsure, it is sent to our team for review.
              </p>
            </>
          )}
        </div>
      )}

      {s?.status === "PENDING" && s.code && (
        <div className="space-y-5 text-sm text-text-body">
          <p className="text-text-muted">Prefer email? You can still verify with your code instead:</p>
          <div>
            <p className="text-text-muted">Your verification code</p>
            <div className="mt-1.5 flex items-center gap-3">
              <code className="rounded-btn border border-border bg-surface-alt px-4 py-2 font-mono text-2xl tracking-widest text-text-primary" aria-label={`Verification code ${s.code}`}>
                {s.code}
              </code>
              <button
                type="button"
                className="text-accent hover:underline"
                onClick={() => {
                  void navigator.clipboard?.writeText(s.code ?? "").then(() => { setCopied(true); setTimeout(() => setCopied(false), 2000); });
                }}
              >
                {copied ? "Copied" : "Copy"}
              </button>
            </div>
          </div>

          <ol className="list-decimal space-y-2 pl-5">
            <li>Open your <b>school or work email</b> (not a personal address such as Gmail).</li>
            <li>Send an email to <a className="text-accent hover:underline" href={mailto}>{CONTACT_EMAIL}</a> with the code above, your name, your school and your role.</li>
            <li>We confirm the email really comes from your school or workplace, then approve your account. This page updates by itself.</li>
          </ol>

          <Button asChild className="w-full"><a href={mailto}>Write the email</a></Button>
          <p className="text-xs text-text-muted">
            Keep this code private: it proves the email came from the person who owns this account. Until you&apos;re approved you can&apos;t create classrooms or open premium content.
          </p>
        </div>
      )}

      <p className="mt-6 text-center text-sm text-text-muted">
        <button type="button" className="text-accent hover:underline" onClick={() => void signOut({ callbackUrl: "/login" })}>Sign out</button>
      </p>
    </AuthShell>
  );
}
