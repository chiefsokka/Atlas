"use client";

import { AdaptiveText } from "@/components/shared/glass-tone";
import { useCallback, useEffect, useLayoutEffect, useRef, useState } from "react";
import { usePathname, useRouter } from "next/navigation";
import { Mascot, type MascotPose } from "@/components/shared/mascot";
import { lockScroll, resetScrollLock } from "@/lib/scroll-lock";
import { cn } from "@/lib/utils";
import { readConsent } from "@/lib/consent";

/**
 * Pip's first-visit experience.
 *
 *   intro      blank screen → Pip crashes out of the sky, says "excuse me", drags the page open from the side
 *   landing    Pip pops out from the edge and walks you round the page (one persistent Pip that flies between corners)
 *   signup     pointers on the account tabs and the form
 *   onboarding tips for year, subjects and target grades ("pip:onboarding" events)
 *   finale     confetti on the first dashboard
 *
 * The intro plays once per browser (flag in localStorage AND a cookie, so webviews that drop one still remember).
 * Everything animated is transform/opacity only. Scroll locking goes through lib/scroll-lock (ref-counted).
 */

const TOUR_KEY = "atlas-tour-v2";
const INTRO_KEY = "atlas-intro-v2";
const INTRO_COOKIE = "atlas_intro";

type Phase = "landing" | "signup" | "onboarding" | "finale" | "done";
interface Saved {
  phase: Phase;
  i: number;
}
/** talk = dimmed page, tap anywhere; tour = spotlight on a section, tap anywhere; tip = non-blocking pointer */
type Mode = "talk" | "tour" | "tip";
interface Step {
  mode: Mode;
  pose: MascotPose;
  text: string;
  target?: string;
  primary?: string;
  secondary?: string;
  action?: "signup";
}

const LANDING: Step[] = [
  { mode: "talk", pose: "wave", text: "Hoot hoot! I'm Pip, the Atlas owl. Welcome!" },
  {
    mode: "talk",
    pose: "read",
    text: "Atlas is where IB MYP students revise: video solutions, flashcards, an AI tutor and more, all in one place. Fancy a quick tour? It takes under a minute.",
    primary: "Show me around",
    secondary: "I'll explore alone",
  },
  { mode: "tour", pose: "cheer", target: "#orb-wrap", text: "This is the question orb. Spin it, then tap it for a real exam-style question. Can you get full marks?" },
  { mode: "tour", pose: "read", target: "#tools", text: "Five tools in one place: coursework check, AI tutor, flashcards, topical questions and video solutions. Tap one to see it after the tour!" },
  { mode: "tour", pose: "read", target: "#subjects", text: "Every MYP subject group lives here. When you sign up, you pick your own subjects from the official IBO list." },
  { mode: "tour", pose: "think", target: "#plan", text: "This planner shows how your revision time could be split. Have a play after the tour!" },
  { mode: "tour", pose: "cheer", target: "#pricing", text: "Starting is free, and every new student gets 7 days of Premium with no card needed." },
  { mode: "tour", pose: "read", target: "#faq-sec", text: "Got questions? These answer the common ones. Or tap me any time and just ask." },
  {
    mode: "talk",
    pose: "cheer",
    text: "That's the tour! Ready to set up your account? It takes about two minutes.",
    primary: "Create my account",
    secondary: "Maybe later",
    action: "signup",
  },
];

const SIGNUP: Step[] = [
  { mode: "tip", pose: "wave", target: '[role="tablist"]', text: "Step 1: tell me who you are. Students start free and can upgrade each subject later." },
  {
    mode: "tip",
    pose: "read",
    target: "form",
    text: "Step 2: your name, email and a password (8+ characters with a letter and a number). Then press Create account.",
    primary: "Got it",
  },
];

const ONBOARDING: Step[] = [
  { mode: "tip", pose: "wave", text: "Step 3: which MYP year are you in? I use it to tune your revision.", primary: "Got it" },
  { mode: "tip", pose: "read", text: "Pick your subjects, up to 12. Tap a card to add it, tap again to remove it.", primary: "Got it" },
  { mode: "tip", pose: "think", text: "Last bit: set a target grade for each subject. Aim high but honest. Then Atlas builds your study plan!", primary: "Got it" },
];

const FINALE: Step[] = [
  {
    mode: "talk",
    pose: "cheer",
    text: "You're all set! Your dashboard is ready. Tap my owl button bottom-right any time you need a hand.",
    primary: "Let's go",
  },
];

const PHASES: Record<Exclude<Phase, "done">, Step[]> = {
  landing: LANDING,
  signup: SIGNUP,
  onboarding: ONBOARDING,
  finale: FINALE,
};

const CONFETTI = Array.from({ length: 30 }, (_, i) => ({
  left: (i * 29) % 100,
  delay: ((i * 7) % 10) / 10,
  dur: 1.8 + ((i * 3) % 8) / 10,
  color: ["#C4A672", "#1C3A31", "#7BD3A4", "#F4F0E8", "#E7B86A"][i % 5],
  rot: (i * 47) % 360,
}));

/* ───────────────────────── storage ───────────────────────── */

// Progress is also mirrored in sessionStorage, so the tour keeps its place within a visit even when the person
// has not allowed "preferences" (the storage guard then blocks the long-lived localStorage copy).
function lsGet(k: string): string | null {
  try {
    const v = localStorage.getItem(k);
    if (v !== null) return v;
  } catch {
    /* storage unavailable */
  }
  try {
    return sessionStorage.getItem(k);
  } catch {
    return null;
  }
}
function lsSet(k: string, v: string) {
  try {
    localStorage.setItem(k, v);
  } catch {
    /* storage unavailable */
  }
  try {
    sessionStorage.setItem(k, v);
  } catch {
    /* storage unavailable */
  }
}
function introSeen(): boolean {
  if (lsGet(INTRO_KEY) === "1") return true;
  try {
    if (sessionStorage.getItem(INTRO_KEY) === "1") return true; // fallback when "preferences" were declined: once per visit
  } catch {}
  try {
    return document.cookie.split("; ").some((c) => c.startsWith(`${INTRO_COOKIE}=`));
  } catch {
    return false;
  }
}
function markIntroSeen() {
  lsSet(INTRO_KEY, "1"); // ignored by the storage guard unless the person allowed "preferences"
  try { sessionStorage.setItem(INTRO_KEY, "1"); } catch {}
  if (!readConsent().preferences) return; // the backup cookie is a preference cookie too
  try {
    document.cookie = `${INTRO_COOKIE}=1; max-age=31536000; path=/; SameSite=Lax`;
  } catch {
    /* cookies blocked */
  }
}
function readTour(): Saved | null {
  const raw = lsGet(TOUR_KEY);
  if (!raw) return null;
  try {
    return JSON.parse(raw) as Saved;
  } catch {
    return null;
  }
}
function writeTour(s: Saved) {
  lsSet(TOUR_KEY, JSON.stringify(s));
}

/* ───────────────────────── typewriter ───────────────────────── */

/**
 * Types its text quickly (two characters per tick). The full text is laid out invisibly first so the bubble never
 * resizes while typing, and only this small component re-renders per tick. `registerSkip` hands the parent a
 * function that reveals everything at once (used by "tap anywhere").
 */
function Typewriter({
  text,
  delay = 200,
  onDone,
  registerSkip,
}: {
  text: string;
  delay?: number;
  onDone?: () => void;
  registerSkip?: (fn: () => void) => void;
}) {
  const [n, setN] = useState(0);
  const timer = useRef(0);
  const doneRef = useRef(onDone);
  doneRef.current = onDone;

  useEffect(() => {
    registerSkip?.(() => setN(text.length));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [text]);

  useEffect(() => {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      setN(text.length);
      return;
    }
    const t = window.setTimeout(() => {
      timer.current = window.setInterval(() => setN((v) => v + 2), 16);
    }, delay);
    return () => {
      clearTimeout(t);
      clearInterval(timer.current);
    };
  }, [text, delay]);

  useEffect(() => {
    if (n >= text.length) {
      clearInterval(timer.current);
      doneRef.current?.();
    }
  }, [n, text.length]);

  const finished = n >= text.length;
  return (
    <span className="relative block">
      <span className="invisible block">{text}</span>
      <span className="absolute inset-0 block">
        <AdaptiveText text={text.slice(0, n)} />
        {!finished && <span className="pip-caret" aria-hidden />}
      </span>
    </span>
  );
}

/* ───────────────────────── cinematic intro ───────────────────────── */

type CineStage = "blank" | "fall" | "impact" | "dizzy" | "up" | "run" | "pull";
const CINE_TIMELINE: [number, CineStage][] = [
  [700, "fall"],
  [1700, "impact"],
  [2250, "dizzy"],
  [3500, "up"],
  [4900, "run"],
];
const CINE_PULL_AT = 5600;
const CINE_END = 6850;

function PipCinema({ calm, onPull, onDone }: { calm: boolean; onPull: () => void; onDone: (quick: boolean) => void }) {
  const [stage, setStage] = useState<CineStage>("blank");
  const cb = useRef({ onPull, onDone });
  cb.current = { onPull, onDone };

  useEffect(() => {
    const release = lockScroll();
    window.scrollTo(0, 0);
    const timers = CINE_TIMELINE.map(([ms, s]) => window.setTimeout(() => setStage(s), ms));
    timers.push(
      window.setTimeout(() => {
        setStage("pull");
        cb.current.onPull();
      }, CINE_PULL_AT),
      window.setTimeout(() => cb.current.onDone(false), CINE_END)
    );
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") cb.current.onDone(true);
    };
    window.addEventListener("keydown", onKey);
    return () => {
      timers.forEach(clearTimeout);
      window.removeEventListener("keydown", onKey);
      release();
    };
  }, []);

  const pose: MascotPose =
    stage === "impact" || stage === "dizzy" ? "oops" : stage === "up" ? "wave" : stage === "run" || stage === "pull" ? "cheer" : "idle";

  return (
    <div className="pip-cine" data-s={stage} data-calm={calm ? "1" : undefined} role="presentation" aria-hidden>
      <div className="pip-cine-panel">
        <div className="pip-cine-world" data-s={stage}>
          <div className="pip-cine-floor" />
          <div className="pip-cine-ground" />
          <div className="pip-cine-spot">
            <span className="pip-cine-trail" />
            <div className="pip-cine-pip">
              <Mascot pose={pose} className="block w-full" />
              <span className="pip-cine-stars">
                <i />
                <i />
                <i />
              </span>
            </div>
            <span className="pip-cine-dust">
              {Array.from({ length: 7 }).map((_, i) => (
                <i key={i} style={{ "--dx": `${(i - 3) * 34}px`, "--dy": `${-(i % 3) * 10}px` } as React.CSSProperties} />
              ))}
            </span>
          </div>
        </div>
        {(stage === "dizzy" || stage === "up" || stage === "run") && (
          <div key={stage === "dizzy" ? "a" : "b"} className="pip-cine-bubble">
            {stage === "dizzy" ? (
              <Typewriter text="Ouch… my wings…" delay={80} />
            ) : (
              <Typewriter text="Oh! Excuse me! I didn't see you there." delay={80} />
            )}
          </div>
        )}
      </div>
      <button type="button" onClick={() => onDone(true)} className="pip-cine-skip">
        Skip intro
      </button>
    </div>
  );
}

/* ───────────────────────── dock placement ───────────────────────── */

type Slot = "bl" | "br" | "tl" | "tr" | "bottom" | "top";
interface Box {
  top: number;
  left: number;
  width: number;
  height: number;
}

function slotBox(slot: Slot, w: number, h: number, vw: number, vh: number): Box {
  const m = vw < 640 ? 10 : 20;
  const right = slot === "br" || slot === "tr";
  const top = slot === "tl" || slot === "tr" || slot === "top";
  return { left: right ? vw - w - m : m, top: top ? m : vh - h - m, width: w, height: h };
}
function overlap(a: Box, b: Box) {
  const x = Math.max(0, Math.min(a.left + a.width, b.left + b.width) - Math.max(a.left, b.left));
  const y = Math.max(0, Math.min(a.top + a.height, b.top + b.height) - Math.max(a.top, b.top));
  return x * y;
}
/** Keep the current corner while it stays clear of the spotlight; otherwise the clearest one. */
function pickSlot(rect: Box | null, w: number, h: number, vw: number, vh: number, prev: Slot): Slot {
  const mobile = vw < 640;
  const order: Slot[] = mobile ? ["bottom", "top"] : ["bl", "br", "tl", "tr"];
  const start = order.includes(prev) ? prev : order[0];
  if (!rect) return start === prev ? prev : order[0];
  const ranked = [start, ...order.filter((s) => s !== start)];
  let best = ranked[0];
  let bestArea = Infinity;
  for (const s of ranked) {
    const area = overlap(slotBox(s, w, h, vw, vh), rect);
    if (area === 0) return s;
    if (area < bestArea) {
      best = s;
      bestArea = area;
    }
  }
  return best;
}

/* ───────────────────────── component ───────────────────────── */

export function PipTour() {
  const pathname = usePathname();
  const router = useRouter();
  const [saved, setSaved] = useState<Saved | null>(null);
  const [doneKey, setDoneKey] = useState("");
  const [cine, setCine] = useState<"off" | "play" | "reveal">("off");
  const [calm, setCalm] = useState(false);
  const [rect, setRect] = useState<Box | null>(null);
  const [collapsed, setCollapsed] = useState(false);
  const [confetti, setConfetti] = useState(0);
  const [slot, setSlot] = useState<Slot>("bl");
  const [size, setSize] = useState({ w: 0, h: 0 });
  const [view, setView] = useState({ w: 0, h: 0 });
  const [flying, setFlying] = useState(false);
  const [ready, setReady] = useState(false);
  const dockRef = useRef<HTMLDivElement>(null);
  const skipRef = useRef<(() => void) | null>(null);
  const reduced = useRef(false);
  const cineGuard = useRef(false);
  const timers = useRef<number[]>([]);

  const later = useCallback((fn: () => void, ms: number) => {
    const id = window.setTimeout(fn, ms);
    timers.current.push(id);
    return id;
  }, []);

  const steps = saved && saved.phase !== "done" ? PHASES[saved.phase] : [];
  const step: Step | undefined = steps.length ? steps[Math.min(saved!.i, steps.length - 1)] : undefined;
  const key = saved ? `${saved.phase}:${saved.i}` : "";

  const update = useCallback((s: Saved | null) => {
    setSaved(s);
    if (s) writeTour(s);
  }, []);

  const finish = useCallback(() => {
    writeTour({ phase: "done", i: 0 });
    setSaved(null);
    setRect(null);
  }, []);

  /* ── which part of the experience runs on this route ── */
  useEffect(() => {
    reduced.current = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    resetScrollLock(true); // a stale lock must never survive a navigation (the intro cover is handled separately)
    const stored = readTour();
    let next: Saved | null = null;
    if (pathname === "/old") {   // the Pip landing tour belongs to the previous landing; the compass landing has its own arrival
      if (!introSeen()) {
        if (!cineGuard.current) {
          cineGuard.current = true;
          setCalm(reduced.current);
          setCine("play");
        }
      } else {
        document.documentElement.classList.remove("pip-cine");
        if (stored?.phase === "landing") next = stored;
      }
    } else {
      document.documentElement.classList.remove("pip-cine");
      if (pathname === "/signup") {
        if (stored && (stored.phase === "landing" || stored.phase === "signup")) next = { phase: "signup", i: 0 };
      } else if (pathname === "/onboarding") {
        if (stored && stored.phase !== "done" && stored.phase !== "finale") next = { phase: "onboarding", i: 0 };
      } else if (pathname.startsWith("/student")) {
        if (stored && (stored.phase === "signup" || stored.phase === "onboarding" || stored.phase === "finale")) {
          next = { phase: "finale", i: 0 };
          setConfetti((n) => n + 1);
        }
      }
    }
    setCollapsed(false);
    setSlot("bl");
    if (next) update(next);
    else if (pathname !== "/old" || introSeen()) {
      setSaved(null);
      setRect(null);
    }
  }, [pathname, update]);

  /* ── intro callbacks ── */
  const onPull = useCallback(() => {
    const root = document.documentElement;
    root.classList.remove("pip-cine"); // pre-hydration cover is long gone, but be sure
    root.classList.add("pip-build");
    later(() => root.classList.remove("pip-build"), 3800);
  }, [later]);

  const onCineDone = useCallback(
    (quick: boolean) => {
      markIntroSeen();
      document.documentElement.classList.remove("pip-cine");
      if (quick) {
        document.documentElement.classList.remove("pip-build");
        setCine("off");
        update({ phase: "landing", i: 0 });
        return;
      }
      setCine("reveal");
      later(() => {
        setCine("off");
        update({ phase: "landing", i: 0 });
      }, 700);
    },
    [later, update]
  );

  // The pre-hydration cover hands over to the cinema as soon as it is mounted.
  useEffect(() => {
    if (cine === "play") document.documentElement.classList.remove("pip-cine");
  }, [cine]);

  // Watchdog: whatever happens, the intro cannot hold the page for more than ~10s.
  useEffect(() => {
    if (cine !== "play") return;
    const id = window.setTimeout(() => onCineDone(true), 10_000);
    return () => clearTimeout(id);
  }, [cine, onCineDone]);

  /* ── replay / onboarding events ── */
  useEffect(() => {
    const onOnboarding = (e: Event) => {
      const i = (e as CustomEvent<{ step: number }>).detail?.step ?? 0;
      setSaved((s) => {
        if (!s || s.phase !== "onboarding") return s;
        const n = { phase: "onboarding" as const, i: Math.max(0, Math.min(i, ONBOARDING.length - 1)) };
        writeTour(n);
        return n;
      });
      setCollapsed(false);
    };
    const onReplay = () => {
      if (window.location.pathname !== "/") return;
      update({ phase: "landing", i: 0 });
    };
    window.addEventListener("pip:onboarding", onOnboarding);
    window.addEventListener("pip:tour", onReplay);
    return () => {
      window.removeEventListener("pip:onboarding", onOnboarding);
      window.removeEventListener("pip:tour", onReplay);
    };
  }, [update]);

  /* ── body flag (hides the help launcher while Pip guides) + cleanup ── */
  const active = Boolean(step) || cine !== "off";
  useEffect(() => {
    document.body.classList.toggle("pip-touring", active);
    return () => document.body.classList.remove("pip-touring");
  }, [active]);
  useEffect(
    () => () => {
      timers.current.forEach(clearTimeout);
      resetScrollLock();
      document.documentElement.classList.remove("pip-build");
    },
    []
  );

  /* ── viewport + dock size ── */
  useEffect(() => {
    const read = () => setView({ w: window.innerWidth, h: window.innerHeight });
    read();
    window.addEventListener("resize", read);
    window.addEventListener("orientationchange", read);
    return () => {
      window.removeEventListener("resize", read);
      window.removeEventListener("orientationchange", read);
    };
  }, []);
  const dockOn = Boolean(step) && cine === "off" && !(step?.mode === "tip" && collapsed);
  useLayoutEffect(() => {
    const el = dockRef.current;
    if (!dockOn || !el) {
      setReady(false);
      return;
    }
    const measure = () => setSize((s) => (s.w === el.offsetWidth && s.h === el.offsetHeight ? s : { w: el.offsetWidth, h: el.offsetHeight }));
    measure();
    const ro = new ResizeObserver(measure);
    ro.observe(el);
    return () => ro.disconnect();
  }, [dockOn]);
  // Reveal (and enable the flight transition) only after Pip has been placed, so he never slides in from (0,0).
  useEffect(() => {
    if (!dockOn || !size.w || ready) return;
    let b = 0;
    const a = requestAnimationFrame(() => {
      b = requestAnimationFrame(() => setReady(true));
    });
    return () => {
      cancelAnimationFrame(a);
      cancelAnimationFrame(b);
    };
  }, [dockOn, size.w, ready]);

  /* ── scroll the target into view and follow it with the spotlight ── */
  useEffect(() => {
    if (!step?.target) {
      setRect(null);
      return;
    }
    const sel = step.target;
    if (step.mode === "tour") {
      later(() => {
        const el = document.querySelector(sel);
        if (!el) return;
        const tall = el.getBoundingClientRect().height > window.innerHeight * 0.75;
        el.scrollIntoView({ behavior: reduced.current ? "auto" : "smooth", block: tall ? "start" : "center" });
      }, 150);
    }
    let raf = 0;
    let last = "";
    const tick = () => {
      const el = document.querySelector(sel);
      if (el) {
        const r = el.getBoundingClientRect();
        const pad = 10;
        const top = Math.max(8, r.top - pad);
        const left = Math.max(8, r.left - pad);
        const bottom = Math.min(window.innerHeight - 8, r.bottom + pad);
        const right = Math.min(window.innerWidth - 8, r.right + pad);
        const k = [top, left, bottom, right].map(Math.round).join();
        if (k !== last) {
          last = k;
          setRect({ top, left, width: Math.max(0, right - left), height: Math.max(0, bottom - top) });
        }
      }
      raf = requestAnimationFrame(tick);
    };
    tick();
    return () => cancelAnimationFrame(raf);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key]);

  // A section taller than most of the screen is described, not spotlighted (nothing sensible to dim).
  const tall = rect ? rect.height > view.h * 0.7 : false;
  const spot = rect && !tall ? rect : null;
  const spotKey = spot ? [spot.top, spot.left, spot.width, spot.height].map(Math.round).join() : "";

  /* ── choose the corner, only once the spotlight has stopped moving, and only change when needed ── */
  useEffect(() => {
    if (!step || !size.w || !view.w) return;
    const id = window.setTimeout(
      () => {
        setSlot((prev) => {
          const next = pickSlot(spot, size.w, size.h, view.w, view.h, prev);
          if (next !== prev) {
            setFlying(true);
            window.setTimeout(() => setFlying(false), 950);
          }
          return next;
        });
      },
      spot && step.mode === "tour" ? 320 : 0
    );
    return () => clearTimeout(id);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [spotKey, size.w, size.h, view.w, view.h, key]);

  /* ── navigation between steps ── */
  const next = useCallback(() => {
    if (!saved || !step) return;
    if (step.action === "signup") {
      setConfetti((n) => n + 1);
      update({ phase: "signup", i: 0 });
      later(() => router.push("/signup"), 450);
      return;
    }
    if (saved.i + 1 >= steps.length) {
      if (step.mode === "tip") setCollapsed(true);
      else finish();
      return;
    }
    update({ ...saved, i: saved.i + 1 });
  }, [saved, step, steps.length, update, router, finish, later]);

  const done = doneKey === key;
  const advance = useCallback(() => {
    if (!step) return;
    if (!done) {
      skipRef.current?.(); // first tap shows the whole sentence...
      return;
    }
    if (step.secondary) return; // ...choices need an explicit button
    next(); // ...second tap moves on
  }, [step, done, next]);

  /* Keyboard: Enter / → = same as a tap, Esc skips. */
  useEffect(() => {
    if (!step || collapsed || cine !== "off") return;
    const onKey = (e: KeyboardEvent) => {
      const tag = (e.target as HTMLElement | null)?.tagName;
      if (e.key === "Escape") finish();
      else if ((e.key === "Enter" || e.key === "ArrowRight") && tag !== "INPUT" && tag !== "TEXTAREA" && tag !== "BUTTON") advance();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [step, collapsed, cine, advance, finish]);

  if (cine === "play") return <PipCinema calm={calm} onPull={onPull} onDone={onCineDone} />;
  if (cine === "reveal") return null;
  if (!saved || !step) return null;

  const label = step.primary ?? (saved.i + 1 >= steps.length ? "Done" : "Next");
  const total = steps.length;
  const blocking = step.mode !== "tip";

  /* Collapsed tip: a small Pip chip that reopens the tip. */
  if (step.mode === "tip" && collapsed) {
    return (
      <button
        type="button"
        onClick={() => setCollapsed(false)}
        aria-label="Show Pip's tip"
        className="pip-chip-fab fixed bottom-4 left-4 z-[80] grid h-16 w-16 place-items-center rounded-full border border-border bg-surface shadow-xl"
      >
        <Mascot pose="idle" float className="w-12" />
      </button>
    );
  }

  const mobile = view.w > 0 && view.w < 640;
  const pos = size.w ? slotBox(slot, size.w, size.h, view.w, view.h) : { left: 0, top: 0, width: 0, height: 0 };

  return (
    <>
      {confetti > 0 && (
        <div key={confetti} className="pointer-events-none fixed inset-0 z-[90] overflow-hidden" aria-hidden>
          {CONFETTI.map((c, i) => (
            <i
              key={i}
              className="pip-confetti"
              style={{ left: `${c.left}%`, background: c.color, animationDelay: `${c.delay}s`, animationDuration: `${c.dur}s`, transform: `rotate(${c.rot}deg)` }}
            />
          ))}
        </div>
      )}

      {step.mode === "talk" && <div className="pip-dim" aria-hidden />}
      {spot && step.mode !== "talk" && (
        <div
          key={`sp${key}`}
          className={cn("pip-spot", step.mode === "tip" && "pip-spot-tip")}
          style={{ transform: `translate3d(${spot.left}px, ${spot.top}px, 0)`, width: spot.width, height: spot.height }}
          aria-hidden
        />
      )}
      {/* Tap anywhere: finish the sentence, then go on. Scrolling still works (touch-action: pan-y). */}
      {blocking && <div className="pip-catcher" onClick={advance} aria-hidden />}

      {/* One persistent Pip. Moving between corners is a flight, never a jump. */}
      <div
        ref={dockRef}
        className={cn("pip-dock", ready ? "pip-dock-ready" : "pip-dock-measuring")}
        style={{
          transform: `translate3d(${pos.left}px, ${pos.top}px, 0)`,
          width: mobile ? view.w - 20 : undefined,
        }}
        role="dialog"
        aria-label="Pip's tour"
        aria-live="polite"
      >
        <div className="pip-peek flex items-end gap-2">
          <div className={cn("pip-owl shrink-0", flying && "pip-flying")}>
            <Mascot pose={flying ? "cheer" : done ? step.pose : "idle"} float={!flying} className="w-16 sm:w-24" />
          </div>
          <div className="pip-bubble-tour relative min-w-0 flex-1 rounded-2xl rounded-bl-sm border border-border bg-surface p-3.5 text-left sm:p-4">
            <button
              type="button"
              onClick={finish}
              aria-label="Close tour"
              className="absolute right-1 top-1 grid h-9 w-9 place-items-center rounded-full text-lg leading-none text-text-muted transition-colors hover:bg-surface-alt hover:text-text-primary"
            >
              ×
            </button>
            <p className="pr-7 text-[15px] leading-relaxed text-text-body">
              <Typewriter
                key={key}
                text={step.text}
                delay={flying ? 450 : 220}
                onDone={() => setDoneKey(key)}
                registerSkip={(fn) => {
                  skipRef.current = fn;
                }}
              />
            </p>
            <div className={cn("mt-3 flex flex-wrap items-center gap-x-2 gap-y-2 transition-opacity duration-200", done ? "opacity-100" : "opacity-0")}>
              <button
                type="button"
                onClick={next}
                disabled={!done}
                className="h-10 whitespace-nowrap rounded-md bg-accent px-4 text-sm font-medium text-white transition-colors hover:bg-accent/90"
              >
                {label}
              </button>
              {step.secondary && (
                <button
                  type="button"
                  onClick={finish}
                  disabled={!done}
                  className="h-10 whitespace-nowrap rounded-md px-3 text-sm text-text-body transition-colors hover:bg-surface-alt hover:text-text-primary"
                >
                  <AdaptiveText text={step.secondary} />
                </button>
              )}
              <span className="ml-auto flex items-center gap-2">
                {saved.phase !== "finale" && total > 2 && (
                  <span className="hidden gap-1 sm:flex" aria-label={`Step ${saved.i + 1} of ${total}`}>
                    {Array.from({ length: total }).map((_, d) => (
                      <i key={d} className={cn("h-1.5 rounded-full transition-[width,background-color] duration-300", d === saved.i ? "w-4 bg-accent" : "w-1.5 bg-text-muted/60")} />
                    ))}
                  </span>
                )}
                {/* Always available, from the very first step: the tour is optional. */}
                <button type="button" onClick={finish} className="h-10 px-2 text-sm text-text-body underline-offset-2 hover:text-text-primary hover:underline">
                  <AdaptiveText text={step.mode === "tip" ? "Skip tips" : "Skip tour"} />
                </button>
              </span>
            </div>
          </div>
        </div>
      </div>
    </>
  );
}
