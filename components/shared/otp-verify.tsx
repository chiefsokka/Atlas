"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { Check } from "lucide-react";

/**
 * The one-time-code card. Four boxes: type or paste, focus moves on by itself, and when the last digit lands the
 * code is checked. A wrong code shakes and clears; a right one turns the card green with a check mark.
 * `onVerify` resolves true when the code is accepted. `onResend` asks the server for a fresh code.
 */
export function OtpVerify({
  email,
  title = "Check your email",
  hint,
  successTitle = "Verified successfully",
  successText = "Taking you in…",
  onVerify,
  onResend,
  onSuccess,
}: {
  email: string;
  title?: string;
  hint?: string;
  successTitle?: string;
  successText?: string;
  onVerify: (code: string) => Promise<boolean | string>;
  onResend: () => Promise<string | void>;
  onSuccess: () => void;
}) {
  const [digits, setDigits] = useState(["", "", "", ""]);
  const [state, setState] = useState<"idle" | "checking" | "ok" | "bad">("idle");
  const [msg, setMsg] = useState("");
  const [wait, setWait] = useState(30);
  const refs = useRef<(HTMLInputElement | null)[]>([]);

  useEffect(() => { refs.current[0]?.focus(); }, []);
  useEffect(() => {
    if (wait <= 0) return;
    const t = window.setTimeout(() => setWait((w) => w - 1), 1000);
    return () => window.clearTimeout(t);
  }, [wait]);

  const submit = useCallback(async (code: string) => {
    setState("checking"); setMsg("");
    const r = await onVerify(code);
    if (r === true) {
      setState("ok");
      window.setTimeout(onSuccess, 1300);
    } else {
      setState("bad");
      setMsg(typeof r === "string" ? r : "That code isn't right. Try again.");
      window.setTimeout(() => { setDigits(["", "", "", ""]); setState("idle"); refs.current[0]?.focus(); }, 700);
    }
  }, [onVerify, onSuccess]);

  const set = (i: number, v: string) => {
    const d = v.replace(/\D/g, "");
    if (!d && v !== "") return;
    const next = [...digits];
    if (d.length > 1) { // paste or autofill
      for (let k = 0; k < 4; k++) next[k] = d[k] ?? "";
      setDigits(next);
      refs.current[Math.min(d.length, 3)]?.focus();
      if (d.length >= 4) void submit(next.join(""));
      return;
    }
    next[i] = d;
    setDigits(next);
    if (d && i < 3) refs.current[i + 1]?.focus();
    if (next.every(Boolean)) void submit(next.join(""));
  };

  const key = (i: number, e: React.KeyboardEvent) => {
    if (e.key === "Backspace" && !digits[i] && i > 0) { refs.current[i - 1]?.focus(); }
    if (e.key === "ArrowLeft" && i > 0) refs.current[i - 1]?.focus();
    if (e.key === "ArrowRight" && i < 3) refs.current[i + 1]?.focus();
  };

  const resend = async () => {
    if (wait > 0 || state === "ok") return;
    const err = await onResend();
    setMsg(typeof err === "string" ? err : "A new code is on its way.");
    setWait(30);
  };

  return (
    <div className="otp" data-state={state} role="group" aria-label="One-time code">
      <div className="otp-glow" aria-hidden />
      <h2 className="otp-title">{state === "ok" ? successTitle : title}</h2>
      <p className="otp-sub">
        {state === "ok" ? successText : hint ?? <>We sent a 4-digit code to <b>{email}</b>. It works for 10 minutes.</>}
      </p>
      <div className="otp-row">
        {state === "ok" ? (
          <span className="otp-check" aria-hidden><Check className="h-5 w-5" /></span>
        ) : (
          digits.map((d, i) => (
            <input
              key={i}
              ref={(el) => { refs.current[i] = el; }}
              className="otp-box"
              inputMode="numeric"
              autoComplete={i === 0 ? "one-time-code" : "off"}
              pattern="[0-9]*"
              maxLength={i === 0 ? 4 : 1}
              value={d}
              aria-label={`Digit ${i + 1}`}
              disabled={state === "checking"}
              onChange={(e) => set(i, e.target.value)}
              onKeyDown={(e) => key(i, e)}
              onFocus={(e) => e.currentTarget.select()}
            />
          ))
        )}
      </div>
      <p className="otp-msg" role="status" data-bad={state === "bad"}>{msg}</p>
      <p className="otp-resend">
        Didn&apos;t receive the code?{" "}
        <button type="button" onClick={resend} disabled={wait > 0 || state === "ok"}>
          {wait > 0 ? `Resend in ${wait}s` : "Resend"}
        </button>
      </p>
    </div>
  );
}
