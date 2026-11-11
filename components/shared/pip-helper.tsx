"use client";

import { AdaptiveText } from "@/components/shared/glass-tone";
import { useCallback, useEffect, useRef, useState } from "react";
import { usePathname } from "next/navigation";
import { Mascot, type MascotPose } from "@/components/shared/mascot";
import { cn } from "@/lib/utils";

type Msg = { role: "user" | "assistant"; content: string };

const GREETING: Msg = {
  role: "assistant",
  content: "Hoot hoot! I'm Pip. Ask me how Atlas works, or throw an MYP question at me and we'll figure it out together.",
};

const SUGGESTIONS = [
  "How do I get started?",
  "What's in each plan?",
  "Explain a topic to me",
  "Help me plan my revision",
];

/** **bold** and line breaks only; everything else stays plain text (no HTML injection). */
function Rich({ text }: { text: string }) {
  return (
    <>
      {text.split("\n").map((line, i) => (
        <span key={i} className="block min-h-[1em]">
          {line.split(/(\*\*[^*]+\*\*)/g).map((part, k) =>
            part.startsWith("**") && part.endsWith("**") ? (
              <strong key={k} className="font-semibold text-text-primary">
                {part.slice(2, -2)}
              </strong>
            ) : (
              <span key={k}>{part}</span>
            )
          )}
        </span>
      ))}
    </>
  );
}

const TOUR_CHIP = "Show me around";

export function PipHelper() {
  const pathname = usePathname();
  const [open, setOpen] = useState(false);
  const [msgs, setMsgs] = useState<Msg[]>([GREETING]);
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const [pose, setPose] = useState<MascotPose>("idle");
  const [bubble, setBubble] = useState(false);
  const [burst, setBurst] = useState(0);
  const [hasInteracted, setHasInteracted] = useState(false);
  const listRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);
  const abortRef = useRef<AbortController | null>(null);

  /* Launcher position (distance from the right / bottom edge). Draggable, remembered, and hideable. */
  const portal = /^\/(student|teacher|institution|admin)/.test(pathname);
  const [off, setOff] = useState<{ r: number; b: number } | null>(null);
  const [hidden, setHidden] = useState(false);
  const [narrow, setNarrow] = useState(false);
  const drag = useRef<{ sx: number; sy: number; r: number; b: number; moved: boolean } | null>(null);
  const justDragged = useRef(false);

  useEffect(() => {
    const mq = window.matchMedia("(max-width: 1023px)");
    const sync = () => setNarrow(mq.matches);
    sync();
    mq.addEventListener("change", sync);
    return () => mq.removeEventListener("change", sync);
  }, []);
  useEffect(() => {
    try {
      const raw = localStorage.getItem("pip-pos");
      if (raw) setOff(JSON.parse(raw));
      setHidden(localStorage.getItem("pip-hidden") === "1");
    } catch {
      /* storage unavailable */
    }
  }, []);
  // Without a saved spot, sit above the phone tab bar on portal pages.
  const pos = off ?? { r: 16, b: portal && narrow ? 76 : 16 };
  const setHide = (v: boolean) => {
    setHidden(v);
    if (v) setOpen(false);
    try {
      localStorage.setItem("pip-hidden", v ? "1" : "0");
    } catch {
      /* ignore */
    }
  };
  const onDown = (e: React.PointerEvent) => {
    drag.current = { sx: e.clientX, sy: e.clientY, r: pos.r, b: pos.b, moved: false };
    (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId);
  };
  const onMove = (e: React.PointerEvent) => {
    const d = drag.current;
    if (!d) return;
    const dx = e.clientX - d.sx;
    const dy = e.clientY - d.sy;
    if (!d.moved && Math.hypot(dx, dy) < 7) return;
    d.moved = true;
    const size = 72;
    setOff({
      r: Math.min(Math.max(8, d.r - dx), window.innerWidth - size - 8),
      b: Math.min(Math.max(8, d.b - dy), window.innerHeight - size - 8),
    });
  };
  const onUp = () => {
    const d = drag.current;
    drag.current = null;
    if (d?.moved) {
      justDragged.current = true;
      window.setTimeout(() => (justDragged.current = false), 60);
      setOff((o) => {
        try {
          if (o) localStorage.setItem("pip-pos", JSON.stringify(o));
        } catch {
          /* ignore */
        }
        return o;
      });
    }
  };

  /* Launcher life: a greeting bubble shortly after load (once per tab), and a wave every so often. */
  useEffect(() => {
    let seen = false;
    try {
      seen = sessionStorage.getItem("pip-greeted") === "1";
    } catch {
      /* storage unavailable */
    }
    const timers: number[] = [];
    if (!seen) {
      timers.push(
        window.setTimeout(() => {
          setBubble(true);
          try {
            sessionStorage.setItem("pip-greeted", "1");
          } catch {
            /* ignore */
          }
        }, 3500),
        window.setTimeout(() => setBubble(false), 11000)
      );
    }
    return () => timers.forEach(clearTimeout);
  }, []);

  useEffect(() => {
    if (open || busy) return;
    const id = window.setInterval(() => {
      setPose("wave");
      window.setTimeout(() => setPose("idle"), 1800);
    }, 14000);
    return () => clearInterval(id);
  }, [open, busy]);

  useEffect(() => {
    listRef.current?.scrollTo({ top: listRef.current.scrollHeight, behavior: "smooth" });
  }, [msgs, busy]);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") closePanel();
    };
    window.addEventListener("keydown", onKey);
    const t = window.setTimeout(() => inputRef.current?.focus(), 350);
    return () => {
      window.removeEventListener("keydown", onKey);
      clearTimeout(t);
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open]);

  const openPanel = () => {
    setBubble(false);
    setOpen(true);
    setPose("wave");
    setBurst((n) => n + 1);
    window.setTimeout(() => setPose("idle"), 1600);
  };
  const closePanel = useCallback(() => {
    setOpen(false);
    setPose("idle");
  }, []);

  const send = async (raw?: string) => {
    const text = (raw ?? input).trim();
    if (!text || busy) return;
    if (text === TOUR_CHIP) {
      closePanel();
      window.dispatchEvent(new Event("pip:tour"));
      return;
    }
    setInput("");
    setHasInteracted(true);
    const next: Msg[] = [...msgs, { role: "user", content: text }];
    setMsgs([...next, { role: "assistant", content: "" }]);
    setBusy(true);
    setPose("think");
    const ctrl = new AbortController();
    abortRef.current = ctrl;
    try {
      const res = await fetch("/api/help/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ messages: next.slice(-12) }),
        signal: ctrl.signal,
      });
      if (!res.ok || !res.body) {
        const err = (await res.json().catch(() => ({}))) as { error?: string };
        throw new Error(res.status === 429 ? "I'm getting a lot of questions! Give me a minute and ask again." : err.error ?? "failed");
      }
      const reader = res.body.getReader();
      const dec = new TextDecoder();
      let acc = "";
      for (;;) {
        const { done, value } = await reader.read();
        if (done) break;
        acc += dec.decode(value, { stream: true });
        setMsgs((m) => [...m.slice(0, -1), { role: "assistant", content: acc }]);
      }
      if (!acc.trim()) throw new Error("empty");
      setPose("cheer");
      window.setTimeout(() => setPose("idle"), 1800);
    } catch (e) {
      if ((e as Error).name === "AbortError") return;
      const msg = e instanceof Error && e.message !== "failed" && e.message !== "empty" ? e.message : "Oops, I tripped over a branch. Please try again.";
      setMsgs((m) => [...m.slice(0, -1), { role: "assistant", content: msg }]);
      setPose("oops");
      window.setTimeout(() => setPose("idle"), 2200);
    } finally {
      setBusy(false);
    }
  };

  const reset = () => {
    abortRef.current?.abort();
    setBusy(false);
    setMsgs([GREETING]);
    setHasInteracted(false);
    setPose("wave");
    window.setTimeout(() => setPose("idle"), 1400);
  };

  return (
    <div className="pip-root" data-open={open}>
      {/* Chat panel */}
      {open && (
        <section
          role="dialog"
          aria-label="Chat with Pip"
          style={{ bottom: pos.b + 80, right: Math.min(pos.r, 20) }}
          className="pip-panel fixed z-[70] flex h-[min(34rem,calc(100dvh-9rem-var(--pip-lift,0px)))] w-[calc(100vw-1.5rem)] max-w-[24rem] flex-col overflow-hidden rounded-card border border-border bg-surface shadow-2xl"
        >
          <header className="relative flex items-center gap-3 bg-[var(--t-head)] px-4 py-3 text-[var(--t-on)]">
            <div className="pip-head-owl relative h-12 w-12 shrink-0">
              <Mascot pose={pose} className="h-12 w-12 [&_svg]:h-full [&_svg]:w-full" />
              {burst > 0 && (
                <span key={burst} className="pip-sparks" aria-hidden>
                  {Array.from({ length: 8 }).map((_, i) => (
                    <i key={i} style={{ "--a": `${i * 45}deg` } as React.CSSProperties} />
                  ))}
                </span>
              )}
            </div>
            <div className="min-w-0 flex-1">
              <p className="font-display text-xl leading-none">Pip</p>
              <p className="mt-1 flex items-center gap-1.5 text-xs text-[color-mix(in_srgb,var(--t-on)_70%,transparent)]">
                <span className="pip-dot" /> {busy ? "Thinking…" : "Here to help"}
              </p>
            </div>
            <button
              type="button"
              onClick={reset}
              className="rounded px-2 py-1 text-xs text-[color-mix(in_srgb,var(--t-on)_70%,transparent)] transition-colors hover:bg-[color-mix(in_srgb,var(--t-on)_12%,transparent)] hover:text-[var(--t-on)]"
              aria-label="Start a new chat"
            >
              New chat
            </button>
            <button
              type="button"
              onClick={closePanel}
              className="grid h-8 w-8 place-items-center rounded text-[color-mix(in_srgb,var(--t-on)_80%,transparent)] transition-colors hover:bg-[color-mix(in_srgb,var(--t-on)_12%,transparent)] hover:text-[var(--t-on)]"
              aria-label="Close chat"
            >
              <svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round">
                <path d="M2 2l10 10M12 2L2 12" />
              </svg>
            </button>
          </header>
          <div className="h-[3px] bg-premium" />

          <div ref={listRef} className="flex-1 space-y-3 overflow-y-auto bg-surface-alt/50 px-4 py-4" aria-live="polite">
            {msgs.map((m, i) => (
              <div key={i} className={cn("pip-msg flex", m.role === "user" ? "justify-end" : "justify-start")}>
                <div
                  className={cn(
                    "max-w-[85%] rounded-2xl px-3.5 py-2 text-sm leading-relaxed",
                    m.role === "user"
                      ? "rounded-br-sm bg-accent text-white"
                      : "rounded-bl-sm border border-border bg-surface text-text-body"
                  )}
                >
                  {m.content ? (
                    <Rich text={m.content} />
                  ) : (
                    <span className="pip-typing" aria-label="Pip is typing">
                      <i />
                      <i />
                      <i />
                    </span>
                  )}
                </div>
              </div>
            ))}

            {!hasInteracted && (
              <div className="flex flex-wrap gap-2 pt-1">
                {(pathname === "/" ? [TOUR_CHIP, ...SUGGESTIONS.slice(0, 3)] : SUGGESTIONS).map((s, i) => (
                  <button
                    key={s}
                    type="button"
                    onClick={() => send(s)}
                    style={{ animationDelay: `${0.25 + i * 0.08}s` }}
                    className="pip-chip rounded-full border border-border bg-surface px-3 py-1.5 text-xs text-text-body transition-colors hover:border-accent hover:bg-accent hover:text-white"
                  >
                    {s}
                  </button>
                ))}
              </div>
            )}
          </div>

          <form
            onSubmit={(e) => {
              e.preventDefault();
              void send();
            }}
            className="flex items-center gap-2 border-t border-border bg-surface p-3"
          >
            <input
              ref={inputRef}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              maxLength={2000}
              placeholder="Ask Pip anything…"
              aria-label="Message Pip"
              className="h-10 min-w-0 flex-1 rounded-md border border-border bg-surface-alt px-3 text-sm text-text-primary outline-none transition-colors placeholder:text-text-muted focus:border-accent"
            />
            <button
              type="submit"
              disabled={busy || !input.trim()}
              aria-label="Send"
              className="grid h-10 w-10 shrink-0 place-items-center rounded-md bg-accent text-white transition-colors hover:bg-accent/90 disabled:cursor-not-allowed disabled:opacity-40"
            >
              <svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
                <path d="M2 8h11M9 3.5L13.5 8 9 12.5" />
              </svg>
            </button>
          </form>
        </section>
      )}

      {/* Greeting bubble */}
      {!open && bubble && !hidden && (
        <button type="button" onClick={openPanel} style={{ bottom: pos.b + 84, right: pos.r }} className="pip-bubble fixed z-[70] max-w-[15rem] rounded-2xl rounded-br-sm border border-border bg-surface px-4 py-2.5 text-left text-sm text-text-body shadow-lg">
          <span className="font-medium text-text-primary">Hoot!</span><AdaptiveText text=" Need a hand with Atlas or your revision?" />
        </button>
      )}

      {/* Launcher: drag to move, x to hide */}
      {hidden ? (
        <button
          type="button"
          onClick={() => setHide(false)}
          aria-label="Show Pip"
          style={{ bottom: pos.b + 8 }}
          className="fixed right-0 z-[70] flex h-9 items-center gap-1 rounded-l-full border border-r-0 border-border bg-surface pl-2.5 pr-1.5 text-xs font-medium text-text-body shadow-lg"
        >
          <Mascot pose="idle" className="h-6 w-6 [&_svg]:h-full [&_svg]:w-full" /> Pip
        </button>
      ) : (
        <div className="fixed z-[70]" style={{ right: pos.r, bottom: pos.b }}>
          <button
            type="button"
            onClick={() => {
              if (justDragged.current) return;
              open ? closePanel() : openPanel();
            }}
            onPointerDown={onDown}
            onPointerMove={onMove}
            onPointerUp={onUp}
            onPointerCancel={onUp}
            onMouseEnter={() => !open && !busy && setPose("cheer")}
            onMouseLeave={() => !open && !busy && setPose("idle")}
            aria-label={open ? "Close help chat" : "Open help chat with Pip"}
            aria-expanded={open}
            style={{ touchAction: "none" }}
            className="pip-launcher relative grid h-[4.5rem] w-[4.5rem] cursor-grab place-items-center rounded-full border border-border bg-surface shadow-xl active:cursor-grabbing"
          >
            <span className="pip-launcher-owl">
              <Mascot pose={open ? "idle" : pose} float className="h-14 w-14 [&_svg]:h-full [&_svg]:w-full" />
            </span>
            {!open && !hasInteracted && <span className="pip-badge" aria-hidden>1</span>}
          </button>
          {!open && (
            <button
              type="button"
              onClick={() => setHide(true)}
              aria-label="Hide Pip"
              className="absolute -left-1 -top-1 grid h-6 w-6 place-items-center rounded-full border border-border bg-surface text-text-muted shadow hover:text-text-primary"
            >
              <svg width="10" height="10" viewBox="0 0 14 14" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round">
                <path d="M2 2l10 10M12 2L2 12" />
              </svg>
            </button>
          )}
        </div>
      )}
    </div>
  );
}
