"use client";

import { useCallback, useEffect, useState } from "react";
import Link from "next/link";
import { signOut } from "next-auth/react";
import { format } from "date-fns";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { perfOn, setPerf } from "@/lib/perf-mode";
import { OtpVerify } from "@/components/shared/otp-verify";
import { SchoolSelect } from "@/components/shared/school-select";

interface Me {
  email: string; name: string | null; role: string; package: string; deviceLimit: number; school: string | null; schoolCountry: string | null; twoFactorEnabled: boolean; marketingOptOut: boolean; subscriptionStatus: string;
  devices: { id: string; deviceId: string; label: string | null; lastSeenAt: string }[];
}

const HOME: Record<string, string> = { STUDENT: "/student/dashboard", TEACHER: "/teacher/dashboard", ADMIN: "/admin/dashboard", INSTITUTION_ADMIN: "/institution/dashboard" };

function Row({ title, text, children }: { title: string; text?: string; children: React.ReactNode }) {
  return (
    <div className="flex flex-wrap items-center justify-between gap-3 border-t border-border py-4 first:border-t-0">
      <div className="min-w-0 max-w-md">
        <p className="font-medium text-text-primary">{title}</p>
        {text && <p className="mt-0.5 text-sm text-text-muted">{text}</p>}
      </div>
      {children}
    </div>
  );
}

export default function AccountPage() {
  const [me, setMe] = useState<Me | null>(null);
  const [note, setNote] = useState("");
  const [mode, setMode] = useState<null | "off2fa" | "delete">(null);
  const [confirmText, setConfirmText] = useState("");
  const [deleteReady, setDeleteReady] = useState(false);
  const [perf, setPerfState] = useState(false);
  useEffect(() => setPerfState(perfOn()), []);

  const load = useCallback(() => {
    fetch("/api/account").then((r) => r.json()).then((d: { me: Me }) => setMe(d.me)).catch(() => setNote("Couldn't load your account."));
  }, []);
  useEffect(load, [load]);

  const patch = async (body: object) => {
    const r = await fetch("/api/account", { method: "PATCH", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
    return (await r.json().catch(() => ({}))) as { ok?: boolean; needsCode?: boolean; error?: string };
  };

  const toggle2fa = async () => {
    if (!me) return;
    if (!me.twoFactorEnabled) { await patch({ twoFactor: true }); load(); setNote("2-step login is on."); return; }
    const r = await patch({ twoFactor: false });
    if (r.needsCode) setMode("off2fa"); else if (r.error) setNote(r.error); else load();
  };
  const verifyOff = async (code: string): Promise<boolean | string> => {
    const r = await patch({ twoFactor: false, code });
    return r.ok ? true : r.error ?? false;
  };
  const startDelete = async () => {
    const r = await fetch("/api/account/delete", { method: "POST", headers: { "Content-Type": "application/json" }, body: "{}" });
    const b = (await r.json().catch(() => ({}))) as { needsCode?: boolean; error?: string };
    if (b.needsCode) setMode("delete"); else setNote(b.error ?? "Couldn't start deletion.");
  };
  const verifyDelete = async (code: string): Promise<boolean | string> => {
    if (confirmText !== "DELETE") return "Type DELETE in the box first.";
    const r = await fetch("/api/account/delete", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ code, confirm: confirmText }) });
    if (r.ok) return true;
    const b = (await r.json().catch(() => ({}))) as { error?: string };
    return b.error ?? false;
  };
  const unsubscribe = async () => {
    const r = await fetch("/api/account/unsubscribe", { method: "POST" });
    const b = (await r.json().catch(() => ({}))) as { cancelled?: boolean };
    setNote(b.cancelled ? "Unsubscribed. Your plan ends at the close of this billing period and marketing emails are off." : "Marketing emails are off. You have no paid plan to cancel.");
    load();
  };

  return (
    <main className="mx-auto min-h-[100dvh] max-w-2xl px-5 py-10">
      <Link href={me ? HOME[me.role] ?? "/" : "/"} className="text-sm text-accent hover:underline">&larr; Back</Link>
      <h1 className="mt-3 text-3xl font-semibold text-text-primary">Account &amp; security</h1>
      {!me ? <p className="mt-6 text-text-muted">{note || "Loading…"}</p> : (
        <>
          <p className="mt-1 text-text-muted">{me.name ?? "You"} &middot; {me.email} &middot; {me.package} plan</p>
          {note && <p className="mt-4 rounded-btn bg-accent/10 px-3 py-2 text-sm text-text-primary" role="status">{note}</p>}

          {mode ? (
            <div className="mt-6">
              {mode === "delete" && (
                <div className="mb-4 space-y-2">
                  <p className="text-sm text-text-body">This permanently erases your account, progress and files. Type <b>DELETE</b>, then enter the code we emailed you.</p>
                  <Input value={confirmText} onChange={(e) => { setConfirmText(e.target.value); setDeleteReady(e.target.value === "DELETE"); }} placeholder="DELETE" aria-label="Type DELETE" />
                </div>
              )}
              <OtpVerify
                email={me.email}
                title={mode === "delete" ? "Confirm deletion" : "Confirm it's you"}
                successTitle={mode === "delete" ? "Account deleted" : "Done"}
                successText={mode === "delete" ? "Goodbye for now." : "2-step login is off."}
                onVerify={mode === "delete" ? verifyDelete : verifyOff}
                onResend={async () => { if (mode === "delete") await startDelete(); else await patch({ twoFactor: false }); }}
                onSuccess={() => { if (mode === "delete") void signOut({ callbackUrl: "/" }); else { setMode(null); load(); } }}
              />
              <button type="button" className="mt-4 text-sm text-accent hover:underline" onClick={() => { setMode(null); setConfirmText(""); }}>Cancel</button>
              {mode === "delete" && !deleteReady && <span className="sr-only">Type DELETE to enable</span>}
            </div>
          ) : (
            <div className="mt-6 rounded-card border border-border bg-surface px-5">
              {me.role === "STUDENT" && (
                <Row title="My school" text="Only used to see which schools use Atlas. It doesn't join you to a school account.">
                  <div className="w-full max-w-xs">
                    <SchoolSelect
                      value={me.school ? { school: me.school, country: me.schoolCountry } : null}
                      onChange={async (v) => {
                        if (!v) return;
                        const r = await patch({ school: v.school, schoolCountry: v.country });
                        setNote(r.error ?? "School saved."); load();
                      }}
                    />
                  </div>
                </Row>
              )}
              <Row title="2-step login" text="Email a 4-digit code every time you log in.">
                <Button variant="outline" size="sm" onClick={toggle2fa}>{me.twoFactorEnabled ? "Turn off" : "Turn on"}</Button>
              </Row>
              <Row title="Performance mode" text="Static graphics, beam off, no animations. Smoother on slower devices.">
                <Button variant="outline" size="sm" onClick={() => { setPerf(!perf); setPerfState(!perf); }}>{perf ? "Turn off" : "Turn on"}</Button>
              </Row>
              <Row title="Unsubscribe" text="Stop marketing emails and cancel your paid plan at the end of the current period.">
                <Button variant="outline" size="sm" onClick={unsubscribe}>Unsubscribe</Button>
              </Row>
              <Row title="Devices" text="An account can be signed in on a limited number of devices at once.">
                <span className="text-sm text-text-muted">{me.devices.length} / {me.deviceLimit > 0 ? me.deviceLimit : "unlimited"} in use</span>
              </Row>
              {me.devices.map((d) => (
                <div key={d.id} className="flex items-center justify-between gap-3 pb-3 pl-3 text-sm text-text-body">
                  <span className="min-w-0 truncate">{d.label || "Browser"} &middot; last used {format(new Date(d.lastSeenAt), "d MMM, HH:mm")}</span>
                  <button type="button" className="shrink-0 text-accent hover:underline" onClick={async () => { await patch({ revokeDeviceId: d.id }); load(); }}>Sign out</button>
                </div>
              ))}
              <Row title="Cookie settings" text="Change which optional cookies and external videos Atlas may use.">
                <Button variant="outline" size="sm" data-cookie-settings>Cookie settings</Button>
              </Row>
              <Row title="Download my data" text="Get a copy of everything Atlas holds about you (JSON file).">
                <Button variant="outline" size="sm" asChild><a href="/api/account/export" download>Download</a></Button>
              </Row>
              <Row title="Delete account" text="Permanently erase your account, uploaded files and data. We email a code to confirm.">
                <Button variant="outline" size="sm" className="text-error" onClick={startDelete}>Delete account</Button>
              </Row>
            </div>
          )}
        </>
      )}
    </main>
  );
}
