"use client";

import { useEffect, useRef, useState } from "react";
import Link from "next/link";
import { PART_COUNT, STOPS, segmentCentre, startCompass, type CompassHandle, type FrameState } from "./compass-scene";
import { MASCOT_ART } from "@/components/shared/mascot-art";
import { perfOn, setPerf } from "@/lib/perf-mode";
import { sfx } from "@/lib/sfx";
import "./compass.css";

interface Part { key: string; piece: string; tool: string; line: string; body: string; points: string[]; demo: JSX.Element }

const PARTS: Part[] = [
  {
    key: "lens", piece: "Lens", tool: "Diagnostics", line: "Bring your level into focus.",
    body: "A short diagnostic per subject shows where you stand on each MYP criterion, so you know what to work on before you start.",
    points: ["Achievement level per criterion, A to D", "Weak topics surfaced automatically", "Feeds straight into your study plan"],
    demo: (<div className="cx-demo cx-bars">{[["A", 7], ["B", 5], ["C", 6], ["D", 4]].map(([k, v]) => (<div key={k as string}><span>{k}</span><i><b style={{ width: `${(v as number) * 12.5}%` }} /></i><em>{v}/8</em></div>))}</div>),
  },
  {
    key: "bezel", piece: "Bezel", tool: "Practice tests", line: "Set the timer. Sit the paper.",
    body: "Timed, 100-mark practice tests built from the topics you choose, marked criterion by criterion the way the real paper is.",
    points: ["Unlocks after 20 questions per criterion", "Marked against the mark scheme", "A full breakdown when you finish"],
    demo: (<div className="cx-demo cx-timer"><strong>58:24</strong><span>Question 6 of 8 · 16 marks</span><i><b style={{ width: "68%" }} /></i></div>),
  },
  {
    key: "needle", piece: "Needle", tool: "Pip, your AI tutor", line: "Always pointing at the next step.",
    body: "Pip explains step by step, asks you questions back, and marks your answers against the mark scheme with feedback on every criterion.",
    points: ["Teaches the method instead of handing over answers", "Checks your working, mark by mark", "Knows the MYP criteria for each subject"],
    demo: (<div className="cx-demo cx-chat"><p className="me">Why does the mass number stay the same in beta decay?</p><p>Good question. When a neutron becomes a proton, what happens to the total number of nucleons?</p><p className="me">It stays the same.</p></div>),
  },
  {
    key: "dial", piece: "Dial", tool: "Question bank", line: "Find where the marks are.",
    body: "Exam-style questions for every subject group, written in the shape of the real papers: a context, lettered parts and a worked mark scheme.",
    points: ["4,300+ questions and growing", "Filter by topic, criterion and difficulty", "Write, type maths, or use the calculator"],
    demo: (<div className="cx-demo cx-q"><small>Sciences · Atomic structure · 3 marks</small><p>An atom of sodium has atomic number 11 and mass number 23. State the number of protons, neutrons and electrons.</p><ul><li>Protons = 11 <b>[1]</b></li><li>Neutrons = 23 − 11 = 12 <b>[1]</b></li><li>Electrons = 11 <b>[1]</b></li></ul></div>),
  },
  {
    key: "cards", piece: "Card wheel", tool: "Flashcards", line: "Make it stick.",
    body: "Cards you miss come back sooner and cards you know come back later, so your revision time goes where it is needed.",
    points: ["Spaced repetition, handled for you", "Decks for each unit", "A few minutes a day is enough"],
    demo: (<div className="cx-demo cx-card"><small>Chemistry · Atomic structure</small><strong>What is an isotope?</strong><div><span>Again · 10 min</span><span>Good · 1 day</span><span>Easy · 4 days</span></div></div>),
  },
  {
    key: "papers", piece: "Paper leaves", tool: "Coursework check", line: "See your next improvement.",
    body: "Upload a draft and see how it measures against each criterion for that subject, with notes on exactly what to improve.",
    points: ["Feedback tied to the criterion wording", "Exemplars to compare against", "A planner for the personal project"],
    demo: (<div className="cx-demo cx-note"><p>“…the experiment was repeated three times to improve <mark>reliability</mark>, but the conclusion does not yet explain why the reaction slowed.”</p><span>C · Processing and evaluating — explain the trend using the data</span></div>),
  },
  {
    key: "route", piece: "Route plate", tool: "Study plan", line: "Plot your course.",
    body: "Tell Atlas how many weeks you have and how much time you can give. It draws a route through your subjects and redraws it as your results come in.",
    points: ["Built from your diagnostics", "Adjusts as you improve", "One clear task for today"],
    demo: (<div className="cx-demo cx-plan"><div><span>Weeks until exams</span><b>8</b></div><div><span>Hours per week</span><b>10</b></div><i><u style={{ width: "35%" }} /><u style={{ width: "30%" }} /><u style={{ width: "20%" }} /><u style={{ width: "15%" }} /></i></div>),
  },
  {
    key: "case", piece: "Case", tool: "Your dashboard", line: "Everything, held together.",
    body: "One place for your subjects, your streak, what is due today and how far you have come. Every other part lives inside it.",
    points: ["Only the subjects you take", "Today’s tasks first", "Themes that follow you everywhere"],
    demo: (<div className="cx-demo cx-dash"><div><b>14</b><span>cards due</span></div><div><b>5/8</b><span>Criterion B</span></div><div><b>9</b><span>day streak</span></div></div>),
  },
];

const CINE = ["SIGNAL FOUND", "BEARING 045 / N 23°48′ E 90°24′", "EIGHT INSTRUMENTS LOCATED", "ASSEMBLING THE COMPASS", "ATLAS"];
const GLYPHS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/·";
function scramble(el: HTMLElement, text: string) {
  const start = performance.now(), dur = 420;
  window.clearInterval(Number(el.dataset.iv || 0));
  const iv = window.setInterval(() => {
    const k = Math.min(1, (performance.now() - start) / dur);
    el.textContent = k >= 1 ? text : text.split("").map((ch, i) => (ch === " " || i < k * text.length ? ch : GLYPHS[(Math.random() * GLYPHS.length) | 0])).join("");
    if (k >= 1) window.clearInterval(iv);
  }, 34);
  el.dataset.iv = String(iv);
}

/** Is this a device that will struggle with the full 3D scene? Memory, cores, or a weak/software GPU. */
function liteDevice(): boolean {
  try {
    const force = new URLSearchParams(location.search).get("lite");
    if (force === "1") return true; if (force === "0") return false;
    const n = navigator as Navigator & { deviceMemory?: number };
    if (n.deviceMemory && n.deviceMemory <= 4) return true;
    if (n.hardwareConcurrency && n.hardwareConcurrency <= 4) return true;
    const c = document.createElement("canvas"), g = (c.getContext("webgl2") || c.getContext("webgl")) as WebGLRenderingContext | null;
    const ext = g?.getExtension("WEBGL_debug_renderer_info");
    const name = ext && g ? String(g.getParameter(ext.UNMASKED_RENDERER_WEBGL)) : "";
    g?.getExtension("WEBGL_lose_context")?.loseContext();
    if (/swiftshader|llvmpipe|software|basic render|mali-[34]|adreno \(tm\) [2-5]\d\d|intel\(r\) (hd|uhd) graphics|intel.*(hd|uhd) graphics \d/i.test(name)) return true;
  } catch { /* unknown: assume capable */ }
  return false;
}

export function CompassLanding() {
  const wrap = useRef<HTMLDivElement>(null);
  const canvas = useRef<HTMLCanvasElement>(null);
  const hero = useRef<HTMLDivElement>(null);
  const fin = useRef<HTMLDivElement>(null);
  const labels = useRef<(HTMLDivElement | null)[]>([]);
  const panels = useRef<(HTMLElement | null)[]>([]);
  const lines = useRef<(SVGPolylineElement | null)[]>([]);
  const ticks = useRef<(HTMLButtonElement | null)[]>([]);
  const hint = useRef<HTMLDivElement>(null);
  const rail = useRef<HTMLElement>(null);
  const num = useRef<HTMLDivElement>(null);
  const mega = useRef<HTMLDivElement>(null);
  const cursor = useRef<HTMLDivElement>(null);
  const cine = useRef<HTMLSpanElement>(null);
  const skipRef = useRef<() => void>(() => {});
  const cineRef = useRef(false);
  const jumpRef = useRef<(i: number) => void>((i) => {
    const el = wrap.current; if (!el) return;
    window.scrollTo({ top: el.offsetTop + (el.offsetHeight - window.innerHeight) * segmentCentre(i), behavior: "smooth" });
  });
  const [mode, setMode] = useState<"loading" | "live" | "static">("loading");
  const [soundReady, setSoundReady] = useState(false);
  const [soundMuted, setSoundMuted] = useState(false);
  useEffect(() => {
    setSoundMuted(sfx.muted); setSoundReady(sfx.ready);
    const off = sfx.subscribe(() => { setSoundMuted(sfx.muted); setSoundReady(sfx.ready); if (sfx.ready) sfx.startAmbient(); });
    const go = () => { sfx.unlock(); };
    window.addEventListener("pointerdown", go, { once: true }); window.addEventListener("keydown", go, { once: true }); window.addEventListener("touchend", go, { once: true });
    return () => { off(); window.removeEventListener("pointerdown", go); window.removeEventListener("keydown", go); window.removeEventListener("touchend", go); sfx.stopAmbient(); };
  }, []);
  const [offer, setOffer] = useState(false);
  const closeOffer = () => { setOffer(false); try { localStorage.setItem("atlas-plaza-offered", "1"); } catch { /* private mode */ } };
  const offerRef = useRef(() => { let seen2 = true; try { seen2 = localStorage.getItem("atlas-plaza-offered") === "1"; } catch { seen2 = true; } if (!seen2) window.setTimeout(() => setOffer(true), 1800); });
  const offered = useRef(false);
  const riser = useRef(false);
  const lastHover = useRef(-1);

  useEffect(() => {
    const el = wrap.current, cvs = canvas.current;
    if (!el || !cvs) return;
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let gl = false;
    try { const t = document.createElement("canvas"); gl = !!(t.getContext("webgl2") || t.getContext("webgl")); } catch { gl = false; }
    if (reduce || !gl || perfOn()) { setMode("static"); return; }

    let handle: CompassHandle | null = null, dead = false, active = -1, cx = 0, cy = 0;
    // first visit only: a cinematic arrival before the navigation and headline appear
    let seen = true; try { seen = localStorage.getItem("atlas-cx-intro") === "1"; } catch { seen = true; }
    const cinematic = !seen || new URLSearchParams(location.search).get("intro") === "1";
    let cineOn = cinematic, line = -1;
    const root = document.documentElement; root.classList.add("cx-page"); if (cinematic) { root.classList.add("cx-cine"); root.style.overflow = "hidden"; window.scrollTo(0, 0); }
    cineRef.current = cinematic;
    const endCine = () => { if (!cineOn) return; sfx.hit(); cineOn = false; cineRef.current = false; window.scrollTo(0, 0); root.classList.remove("cx-cine"); root.style.overflow = ""; try { localStorage.setItem("atlas-cx-intro", "1"); } catch { /* private mode */ } };
    skipRef.current = () => handle?.skipIntro();
    const progress = () => { if (cineRef.current) return 0; const r = el.getBoundingClientRect(); const span = r.height - window.innerHeight; return span > 0 ? Math.min(1, Math.max(0, -r.top / span)) : 0; };
    // progress and canvas size are cached: reading layout inside the render loop forces a style recalc every frame
    let prog = 0, cw = cvs.clientWidth, ch = cvs.clientHeight;
    const refresh = () => { prog = progress(); cw = cvs.clientWidth; ch = cvs.clientHeight; };
    refresh();
    const cachedProgress = () => (cineRef.current ? 0 : prog);
    const onScroll = () => { prog = progress(); handle?.setProgress(prog); };
    window.addEventListener("resize", refresh);
    const elRo = new ResizeObserver(refresh); elRo.observe(el);
    // minimal-write helper: skips DOM writes whose value did not change
    const memo = new WeakMap<object, Record<string, string>>();
    const put = (e: HTMLElement | SVGElement, k: string, v: string) => { let m = memo.get(e); if (!m) memo.set(e, (m = {})); if (m[k] === v) return; m[k] = v; (e.style as any)[k] = v; };

    const lo: number[] = new Array(PART_COUNT).fill(-1), po: number[] = new Array(PART_COUNT).fill(-1);
    const onFrame = (s: FrameState) => {
      sfx.setProgress(s.p);
      if (cineOn) {
        if (sfx.live && !riser.current) { riser.current = true; sfx.riser(Math.max(1.5, 9 * (1 - s.intro))); }
        const k = Math.min(CINE.length - 1, Math.floor(s.intro * (CINE.length + 0.6)));
        if (k !== line && cine.current) { line = k; scramble(cine.current, CINE[k]); sfx.scan(); }
        if (s.intro >= 1) endCine();
      }
      const W = cw, H = ch, phone = W < 760;
      if (hero.current) { const o = Math.round((1 - Math.min(1, Math.max(0, (s.p - 0.015) / 0.05))) * Math.min(1, Math.max(0, (s.intro - 0.8) / 0.2)) * 1000) / 1000; put(hero.current, "opacity", String(o)); put(hero.current, "transform", `translate3d(0,${(1 - o) * -30}px,0)`); put(hero.current, "pointerEvents", o > 0.5 ? "auto" : "none"); }
      if (hint.current) put(hint.current, "opacity", String(Math.round(Math.max(0, 1 - s.p / 0.03) * 1000) / 1000));
      if (s.final > 0.95 && !offered.current) { offered.current = true; offerRef.current(); sfx.chime(); }
      if (s.hover !== lastHover.current) { if (s.hover >= 0) sfx.tick(0.06); lastHover.current = s.hover; }
      if (fin.current) { const o = Math.round(Math.min(1, Math.max(0, (s.p - 0.945) / 0.04)) * 1000) / 1000; put(fin.current, "opacity", String(o)); put(fin.current, "transform", `translate3d(0,${(1 - o) * 26}px,0)`); put(fin.current, "pointerEvents", o > 0.5 ? "auto" : "none"); }
      if (rail.current) { put(rail.current, "opacity", String(Math.round(s.side * 1000) / 1000)); put(rail.current, "pointerEvents", s.side > 0.5 ? "auto" : "none"); }
      if (cursor.current) {
        const c = cursor.current, inStage = s.side > 0.05 || s.p < 0.99;
        cx += (s.mx - cx) * 0.22; cy += (s.my - cy) * 0.22;
        const big = s.drag ? 1.5 : s.hover >= 0 ? 1.9 : 1;
        c.style.transform = `translate3d(${cx}px,${cy}px,0) translate(-50%,-50%) scale(${big})`;
        put(c, "opacity", inStage && s.mx + s.my > 0 ? "1" : "0"); const ds = s.drag ? "drag" : s.hover >= 0 ? "open" : ""; if (c.dataset.state !== ds) c.dataset.state = ds;
      }
      const pk = handle ? handle.picked() : -1; if (pk >= 0) jumpRef.current(pk);
      put(document.documentElement, "cursor", s.drag ? "grabbing" : s.hover >= 0 ? "pointer" : "");
      // overview captions with leader lines
      let edge = 0; for (let i = 0; i < PART_COUNT; i++) edge = Math.max(edge, s.anchors[i].x + s.anchors[i].r);
      const lx = phone ? W * 0.6 : Math.min(W - 250, edge + Math.max(70, H * 0.12));
      let prevY = -1e9;
      for (let i = 0; i < PART_COUNT; i++) {
        const a = s.anchors[i], lab = labels.current[i], ln = lines.current[i];
        if (!lab || !ln) continue;
        const y = Math.max(prevY + (phone ? 40 : 46), a.y); prevY = y;
        const o = Math.min(1, Math.max(0, s.overview * 1.5 - 0.25 - i * 0.04));
        if (o === 0 && lo[i] === 0) continue; lo[i] = o;   // hidden and already hidden: no DOM or SVG work
        const r1 = (n: number) => Math.round(n * 10) / 10;
        put(lab, "opacity", String(Math.round(o * 1000) / 1000)); put(lab, "transform", `translate3d(${r1(lx + (1 - o) * 18)}px,${r1(y)}px,0) translateY(-50%)`);
        put(lab, "pointerEvents", o > 0.6 ? "auto" : "none"); const hot = String(s.hover === i); if (lab.dataset.hot !== hot) lab.dataset.hot = hot;
        const sx = a.x + a.r * 0.82;
        ln.setAttribute("points", `${r1(sx)},${r1(a.y)} ${r1(lx - 34)},${r1(a.y)} ${r1(lx - 10)},${r1(y)}`);
        put(ln, "opacity", String(Math.round(o * (s.hover === i ? 1 : 0.7) * 1000) / 1000)); put(ln, "strokeWidth", s.hover === i ? "1.6" : "1");
      }
      // detail panels
      let best = -1, bw = 0.5;
      for (let i = 0; i < PART_COUNT; i++) {
        const w = s.focus[i], el2 = panels.current[i]; if (!el2) continue;
        const o = Math.min(1, Math.max(0, (w - 0.35) / 0.5));
        if (o === 0 && po[i] === 0) continue; po[i] = o;
        const dir = i > (active < 0 ? i : active) ? 1 : -1;
        put(el2, "opacity", String(Math.round(o * 1000) / 1000)); put(el2, "transform", `translate3d(${Math.round((1 - o) * 600) / 10}px,${Math.round((1 - o) * 400 * dir) / 10}px,0) skewY(${Math.round((1 - o) * -20) / 10}deg)`); put(el2, "filter", o < 0.98 ? `blur(${Math.round((1 - o) * 80) / 10}px)` : "none"); put(el2, "visibility", o > 0.01 ? "visible" : "hidden");
        put(el2, "pointerEvents", o > 0.6 ? "auto" : "none");
        if (w > bw) { bw = w; best = i; }
      }
      if (num.current) { const o = Math.min(1, Math.max(0, s.side * 1.2 - 0.2)) * (1 - s.cross * 0.7); put(num.current, "opacity", String(Math.round(o * 900) / 1000)); put(num.current, "transform", `translate3d(${Math.round(s.cross * -800) / 10}px,0,0) scale(${Math.round((1 + s.cross * 0.25) * 1000) / 1000})`); put(num.current, "filter", s.cross > 0.02 ? `blur(${Math.round(s.cross * 140) / 10}px)` : "none"); }
      if (best !== active) {
        active = best;
        if (num.current) num.current.textContent = best >= 0 ? String(best + 1).padStart(2, "0") : "";
        ticks.current.forEach((t, i) => t && (t.dataset.on = String(i === best)));
        if (best >= 0) { sfx.whoosh(0.9, true); sfx.ping(best); }
        if (best >= 0) { const e = panels.current[best]?.querySelector<HTMLElement>("[data-scramble]"); if (e) scramble(e, e.dataset.scramble || ""); }
      }
    };

    // weak hardware gets the lite scene automatically: same look and effects, cheaper to draw (?lite=0 / ?lite=1 overrides, for testing)
    const lite = liteDevice();
    root.dataset.cxLite = lite ? "1" : "0";
    const boot = (safe: boolean) => startCompass(cvs, onFrame, cachedProgress, MASCOT_ART.idle, cinematic, safe, lite).then((h) => {
      if (dead) { h.stop(); return; }
      handle = h; h.setProgress(progress()); setMode("live");
      (window as unknown as { __cxSnap?: (p: number) => void }).__cxSnap = (x) => h.snap(x);
    });
    // never fall back to the flat page on the first failure: try again in safe mode (no MSAA, lighter post) before giving up
    boot(false).catch((e) => {
      console.warn("[atlas] 3D start failed, retrying in safe mode", e);
      if (dead) return;
      return boot(true).catch((e2) => { console.warn("[atlas] 3D safe mode failed too", e2); endCine(); setMode("static"); });
    });
    // page-like navigation on desktop: one wheel gesture or arrow key glides to the next part
    const fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
    let tween = 0, tweening = false, acc = 0, lastWheel = 0, base = 0, relax = 0, coolUntil = 0;
    const span = () => el.offsetHeight - window.innerHeight;
    const pinned = () => { const r = el.getBoundingClientRect(); return r.top <= 1 && r.bottom >= window.innerHeight - 1; };
    const glide = (to: number) => {
      const from = window.scrollY, dest = el.offsetTop + span() * to, t0 = performance.now(), dur = Math.min(1500, 850 + Math.abs(dest - from) * 0.25);
      tweening = true; cancelAnimationFrame(tween);
      const step = (now: number) => {
        const k = Math.min(1, (now - t0) / dur), e = k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
        window.scrollTo({ top: from + (dest - from) * e, behavior: "instant" as ScrollBehavior });
        if (k < 1) tween = requestAnimationFrame(step); else { tweening = false; acc = 0; base = dest; coolUntil = performance.now() + 240; }
      };
      tween = requestAnimationFrame(step);
    };
    const stepTo = (dir: number) => {
      const pr = progress(); let idx = 0; for (let i = 0; i < STOPS.length; i++) if (Math.abs(STOPS[i] - pr) < Math.abs(STOPS[idx] - pr)) idx = i;
      const next = idx + dir; if (next < 0 || next >= STOPS.length) return false;
      glide(STOPS[next]); return true;
    };
    const onWheel = (e: WheelEvent) => {
      if (cineOn) { e.preventDefault(); return; }
      if (!fine || e.ctrlKey || !pinned()) return;
      const pr = progress(), down = e.deltaY > 0;
      if ((down && pr >= 0.995) || (!down && pr <= 0.005)) { if (tweening) e.preventDefault(); return; }   // leave the section natively
      e.preventDefault();
      if (tweening) return;
      const now = performance.now(); if (now < coolUntil) return;
      if (now - lastWheel > 420) { acc = 0; base = window.scrollY; } lastWheel = now; acc += Math.max(-140, Math.min(140, e.deltaY));
      // resistance: the scene leans toward the next part as you scroll, and only commits after a deliberate push
      const lim = span() * 0.012; window.scrollTo({ top: base + Math.max(-lim, Math.min(lim, acc * 0.4)), behavior: "instant" as ScrollBehavior });
      window.clearTimeout(relax); relax = window.setTimeout(() => { if (!tweening && Math.abs(window.scrollY - base) > 1) { acc = 0; stepTo(0); } }, 460);
      if (Math.abs(acc) > 190) { window.clearTimeout(relax); stepTo(acc > 0 ? 1 : -1); acc = 0; }
    };
    const onKey = (e: KeyboardEvent) => {
      if (!pinned() || tweening || (e.target as Element)?.closest?.("input,textarea,select,[contenteditable]")) return;
      const d = e.key === "ArrowDown" || e.key === "PageDown" || e.key === " " ? 1 : e.key === "ArrowUp" || e.key === "PageUp" ? -1 : 0; if (!d) return;
      const pr = progress(); if ((d > 0 && pr >= 0.995) || (d < 0 && pr <= 0.005)) return;
      e.preventDefault(); stepTo(d);
    };
    jumpRef.current = (i: number) => glide(segmentCentre(i));
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("wheel", onWheel, { passive: false }); window.addEventListener("keydown", onKey);
    return () => { dead = true; root.classList.remove("cx-page", "cx-cine"); root.style.overflow = ""; window.clearTimeout(relax); cancelAnimationFrame(tween); document.documentElement.style.cursor = ""; window.removeEventListener("scroll", onScroll); window.removeEventListener("resize", refresh); elRo.disconnect(); window.removeEventListener("wheel", onWheel); window.removeEventListener("keydown", onKey); handle?.stop(); };
  }, []);

  // ATLAS mark: each letter rolls through the alphabet and settles (same behaviour as the live landing page)
  useEffect(() => {
    const m = mega.current; if (!m || m.childElementCount) return;
    const A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    "ATLAS".split("").forEach((L, i) => {
      const cnt = 9 + i * 3; let s = "";
      for (let k = 0; k < cnt; k++) s += "<i>" + A[(Math.random() * 26) | 0] + "</i>";
      s += "<i>" + L + "</i>";
      const ch = document.createElement("span"); ch.className = "ch"; ch.setAttribute("aria-hidden", "true");
      ch.innerHTML = '<span class="col" style="--dl:' + i * 130 + "ms;--d:" + (1500 + i * 220) + 'ms">' + s + "</span>";
      m.appendChild(ch);
    });
    const cols = Array.from(m.querySelectorAll<HTMLElement>(".col"));
    const go = () => cols.forEach((c) => { c.style.transform = "translateY(calc(-" + (c.children.length - 1) + " * 1em))"; });
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) { cols.forEach((c) => (c.style.transition = "none")); go(); return; }
    const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { io.disconnect(); requestAnimationFrame(() => requestAnimationFrame(go)); } }, { threshold: 0.35 });
    io.observe(m);
    return () => io.disconnect();
  }, []);

  const jump = (i: number) => jumpRef.current(i);

  return (
    <div className="lx cx" data-mode={mode}>
      {/* Start fetching the 3D library as soon as the HTML is parsed, instead of after hydration. */}
      <link rel="modulepreload" href="/vendor/three.module.min.js" />
      {offer && (
        <div className="mode-scrim" role="dialog" aria-modal="true" aria-labelledby="tour-title">
          <div className="mode-card mode-card-dark">
            <h2 id="tour-title" className="mode-title">Want to see Atlas in action?</h2>
            <p className="mode-sub">Take a two-minute drive through Atlas Plaza and try each tool yourself. You can come back to the tour any time from the bottom of this page.</p>
            <div className="mode-opts">
              <Link className="mode-opt" data-on="true" href="/plaza" onClick={() => closeOffer()}><em>Recommended</em><b>Take the tour</b><span>Fly across the campus with Pip and stop at five buildings.</span></Link>
              <button type="button" className="mode-opt" data-on="false" onClick={() => closeOffer()}><em>&nbsp;</em><b>Not now</b><span>Stay on this page. The tour stays available.</span></button>
            </div>
          </div>
        </div>
      )}
      <section ref={wrap} className="cx-track" aria-label="The anatomy of Atlas">
        <div className="cx-stage">
          <canvas ref={canvas} className="cx-canvas" aria-hidden />
          <svg className="cx-lines" aria-hidden>{PARTS.map((p, i) => (<polyline key={p.key} ref={(e) => { lines.current[i] = e; }} />))}</svg>

          <div ref={num} className="cx-num" aria-hidden />
          <div className="cx-loader" aria-hidden><span>ATLAS</span><i /><em>charting</em></div>
          <button type="button" className="cx-sound" data-on={soundReady && !soundMuted} aria-pressed={soundReady && !soundMuted} aria-label="Toggle sound"
            onClick={(e) => { e.stopPropagation(); if (!sfx.ready) { sfx.setMuted(false); sfx.unlock(); } else sfx.setMuted(!sfx.muted); }}>
            <i aria-hidden><b /><b /><b /><b /></i><span>{!soundReady ? "Sound · tap to enable" : soundMuted ? "Sound off" : "Sound on"}</span>
          </button>
          <div className="cx-cinebar"><span ref={cine} aria-hidden /><button type="button" onClick={() => skipRef.current()}>Skip intro</button></div>
          <div ref={hero} className="cx-hero">
            <p className="cx-eyebrow"><span>ATLAS / 00</span> Built for IB MYP students</p>
            <h1>The MYP, <em>charted.</em></h1>
            <p className="cx-lede">Every tool an MYP student reaches for, built into one instrument. Scroll to take it apart and see how each piece works.</p>
            <div className="cx-cta"><Link className="cx-btn" href="/signup">Get started free →</Link><span>Free to start. Plus $30, Pro $60 a month for 6 subjects.</span></div>
          </div>
          <div ref={hint} className="cx-hint" aria-hidden><i />Scroll to open the compass · drag to look around</div>

          <div className="cx-labels" aria-hidden={mode === "live" ? undefined : true}>
            {PARTS.map((p, i) => (
              <div key={p.key} ref={(e) => { labels.current[i] = e; }} className="cx-label" onClick={() => jump(i)}>
                <span>{String(i + 1).padStart(2, "0")} / {p.piece.toUpperCase()}</span>
                <strong>{p.tool}</strong>
              </div>
            ))}
          </div>

          <div className="cx-panels">
            {PARTS.map((p, i) => (
              <article key={p.key} ref={(e) => { panels.current[i] = e; }} className="cx-panel">
                <p className="cx-eyebrow"><span data-scramble={`${String(i + 1).padStart(2, "0")} / ${p.piece.toUpperCase()}`}>{String(i + 1).padStart(2, "0")} / {p.piece.toUpperCase()}</span></p>
                <h2>{p.tool}</h2>
                <p className="cx-line"><em>{p.line}</em></p>
                <p className="cx-body">{p.body}</p>
                {p.demo}
                <ul className="cx-points">{p.points.map((t) => (<li key={t}>{t}</li>))}</ul>
              </article>
            ))}
          </div>

          <nav ref={rail} className="cx-rail" aria-label="Parts of the compass">
            {PARTS.map((p, i) => (<button key={p.key} ref={(e) => { ticks.current[i] = e; }} onClick={() => jump(i)} aria-label={`${p.piece}: ${p.tool}`} data-on="false"><i /><span>{p.tool}</span></button>))}
          </nav>

          <div ref={fin} className="cx-final">
            <p className="cx-eyebrow"><span>ATLAS / 09</span> Back together</p>
            <h2>The MYP, <em>charted.</em></h2>
            <p className="cx-lede">Start free with 25 questions per subject and flashcards. Upgrade a subject when you need more.</p>
            <div className="cx-cta"><Link className="cx-btn" href="/signup">Get started free →</Link><Link className="cx-ghost" href="/pricing">See the plans</Link></div>
            <p className="cx-soon">Move your cursor through Pip. · <Link href="/plaza">Take the Atlas Plaza tour</Link></p>
          </div>
        </div>
      </section>
      <footer><div className="wrap">
        <div className="fc4">
          <div><b>Platform</b><Link href="/pricing">Pricing</Link><Link href="/signup">Sign up</Link><Link href="/login">Log in</Link></div>
          <div><b>Revise</b><Link href="/subjects">Subjects</Link><Link href="/personal-project">Personal Project</Link><Link href="/myp-5-eassessment">MYP 5 eAssessment</Link><Link href="/command-terms">Command terms</Link></div>
          <div><b>Company</b><Link href="/about">About</Link><Link href="/compare">Compare</Link><Link href="/faq">FAQ</Link></div>
          <div><b>Legal</b><Link href="/terms">Terms of service</Link><Link href="/privacy">Privacy policy</Link><Link href="/cookies">Cookie policy</Link><Link href="/refunds">Refund policy</Link><a href="#" data-cookie-settings>Cookie settings</a></div>
          <p>Atlas is independent and is not affiliated with the International Baccalaureate Organization.</p>
        </div>
        <div ref={mega} className="mega" role="img" aria-label="Atlas" />
        <p style={{ fontSize: ".8rem", textAlign: "center" }}>© Atlas · <button type="button" className="cx-perf" onClick={() => { setPerf(!perfOn()); location.reload(); }}>{mode === "static" ? "Switch to the full experience" : "Switch to performance mode"}</button> · <Link href="/plaza">Atlas Plaza tour</Link></p>
      </div></footer>
    </div>
  );
}
