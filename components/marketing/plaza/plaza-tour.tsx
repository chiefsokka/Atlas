"use client";

import { useEffect, useRef, useState } from "react";
import Link from "next/link";
import { perfOn } from "@/lib/perf-mode";
import { sfx } from "@/lib/sfx";
import { STOP_COUNT, startPlaza, type PlazaHandle, type PlazaState } from "./plaza-scene";
import { startCampus } from "./campus-scene";
import { MASCOT_ART } from "@/components/shared/mascot-art";
import "./plaza.css";

const TOWN_PLACES = [
  { name: "Question Quarry", tool: "Question bank", where: "Student dashboard → Question bank" },
  { name: "Memory Gardens", tool: "Flashcards", where: "Student dashboard → Flashcards" },
  { name: "Pip’s Observatory", tool: "Pip, your AI tutor", where: "The owl in the corner of every page" },
  { name: "Coursework Foundry", tool: "Coursework check", where: "Student dashboard → Coursework checker" },
  { name: "Routeworks", tool: "Study plan", where: "Student dashboard → Study plan" },
];
const CAMPUS_PLACES = [
  { name: "The Library", tool: "Question bank", where: "Student dashboard → Question bank" },
  { name: "Memory Conservatory", tool: "Flashcards", where: "Student dashboard → Flashcards" },
  { name: "Pip’s Clock Tower", tool: "Pip, your AI tutor", where: "The owl in the corner of every page" },
  { name: "Coursework Studio", tool: "Coursework check", where: "Student dashboard → Coursework checker" },
  { name: "The Map Room", tool: "Study plan", where: "Student dashboard → Study plan" },
];
/** Wording for the two versions of the tour: Pip crossing the campus (default) and the original night-town drive (backup). */
const COPY = {
  campus: { places: CAMPUS_PLACES, loader: "waking Pip", hint: "Hold to move. Pip hops, takes off, and lands by himself at each building.", go: "W ↑ Hold to fly", back: "S ↓", on: "Fly on →", last: "Fly to the quad →", again: "Fly again", unit: "KM/H", sub: "Campus", staticLead: "The tour, without the flight", seen: "You have seen the campus" },
  town: { places: TOWN_PLACES, loader: "starting the engine", hint: "Hold to drive. The car stops by itself at each place.", go: "W ↑ Hold to drive", back: "S ↓", on: "Drive on →", last: "Drive to the plaza →", again: "Drive again", unit: "KM/H", sub: "Plaza", staticLead: "The tour, without the drive", seen: "You have seen the town" },
};

/* ───────── the five try-it-yourself panels (sample content, nothing is saved) ───────── */
function TryQuestion() {
  const [pick, setPick] = useState(-1);
  const opts = ["Protons 11, neutrons 12, electrons 11", "Protons 12, neutrons 11, electrons 12", "Protons 11, neutrons 23, electrons 11"];
  return (<div className="pz-try">
    <small>Sciences · Atomic structure · 3 marks</small>
    <p>An atom of sodium has atomic number 11 and mass number 23. State the number of protons, neutrons and electrons.</p>
    <div className="pz-opts">{opts.map((o, i) => (<button key={o} type="button" data-state={pick < 0 ? "" : i === 0 ? "right" : i === pick ? "wrong" : "dim"} onClick={() => setPick(i)}>{o}</button>))}</div>
    {pick >= 0 && (<ul className="pz-ms"><li>Protons = 11 <b>[1]</b></li><li>Neutrons = 23 − 11 = 12 <b>[1]</b></li><li>Electrons = 11 <b>[1]</b></li><li className="pz-note">{pick === 0 ? "Full marks. In the real question bank you write your answer and Pip marks it against this mark scheme." : "Not quite: neutrons are the mass number minus the atomic number. Every question shows the worked mark scheme like this."}</li></ul>)}
  </div>);
}
function TryCard() {
  const [flip, setFlip] = useState(false), [rate, setRate] = useState("");
  return (<div className="pz-try">
    <button type="button" className="pz-card" data-flip={flip} onClick={() => setFlip(!flip)}>
      <span><small>Chemistry · Atomic structure</small><b>What is an isotope?</b><i>Tap to flip</i></span>
      <span><small>Answer</small><b>Atoms of the same element with the same number of protons but different numbers of neutrons.</b></span>
    </button>
    {flip && (<div className="pz-rate">{[["Again", "10 minutes"], ["Good", "1 day"], ["Easy", "4 days"]].map(([k, v]) => (<button key={k} type="button" data-on={rate === k} onClick={() => setRate(k)}>{k}</button>))}</div>)}
    {rate && <p className="pz-note">This card comes back in {rate === "Again" ? "10 minutes" : rate === "Good" ? "1 day" : "4 days"}. Cards you miss return sooner.</p>}
  </div>);
}
function TryPip() {
  const Q = [["Why does the mass number stay the same in beta decay?", "A neutron turns into a proton, so the total number of nucleons does not change. Now you try: what happens to the atomic number?"], ["How do I structure an ‘evaluate’ answer?", "Give strengths, then limitations, then a judgement that follows from both. Want to practise on a 4-mark question?"], ["I keep losing marks in Criterion B.", "Let’s look at where: is it the research question, the variables, or the method? Tell me about your last investigation."]];
  const [i, setI] = useState(-1), [n, setN] = useState(0);
  useEffect(() => { if (i < 0) return; setN(0); const t = window.setInterval(() => setN((x) => { if (x >= Q[i][1].length) { window.clearInterval(t); return x; } return x + 2; }), 22); return () => window.clearInterval(t); }, [i]); // eslint-disable-line react-hooks/exhaustive-deps
  return (<div className="pz-try">
    <small>Sample conversation</small>
    <div className="pz-chips">{Q.map((q, k) => (<button key={q[0]} type="button" data-on={i === k} onClick={() => setI(k)}>{q[0]}</button>))}</div>
    {i >= 0 && (<div className="pz-chat"><p className="me">{Q[i][0]}</p><p>{Q[i][1].slice(0, n)}</p></div>)}
  </div>);
}
function TryCoursework() {
  const [on, setOn] = useState(false);
  return (<div className="pz-try">
    <small>Sample draft · Sciences</small>
    <p>“…the experiment was repeated three times to improve reliability, but <button type="button" className="pz-mark" data-on={on} onClick={() => setOn(true)}>the conclusion does not yet explain why the reaction slowed</button>.”</p>
    {on ? (<p className="pz-note"><b>C · Processing and evaluating.</b> Explain the trend using your data: quote two values and link them to the science. This is the kind of note you get on every criterion.</p>) : (<p className="pz-hint">Tap the highlighted phrase to see the feedback.</p>)}
  </div>);
}
function TryPlan() {
  const [w, setW] = useState(8), [h, setH] = useState(10);
  const tot = w * h, split = [35, 30, 20, 15];
  return (<div className="pz-try">
    <label>Weeks until exams <b>{w}</b><input type="range" min={1} max={20} value={w} onChange={(e) => setW(+e.target.value)} /></label>
    <label>Study hours per week <b>{h}</b><input type="range" min={1} max={30} value={h} onChange={(e) => setH(+e.target.value)} /></label>
    <div className="pz-bars">{["Questions", "Flashcards", "Coursework", "Review"].map((k, i) => (<div key={k}><span>{k}</span><i><u style={{ width: `${split[i] * 2.4}%` }} /></i><em>{Math.round((tot * split[i]) / 100)} h</em></div>))}</div>
    <p className="pz-note">{tot} hours in total. Your real plan starts from your diagnostics and adjusts as your results come in.</p>
  </div>);
}
const TRY = [TryQuestion, TryCard, TryPip, TryCoursework, TryPlan];

export function PlazaTour({ variant = "campus" }: { variant?: "campus" | "town" }) {
  const C = COPY[variant], PLACES = C.places, campus = variant === "campus";
  const canvas = useRef<HTMLCanvasElement>(null);
  const handle = useRef<PlazaHandle | null>(null);
  const speedEl = useRef<HTMLSpanElement>(null), nearEl = useRef<HTMLSpanElement>(null), bar = useRef<HTMLElement>(null);
  const [mode, setMode] = useState<"loading" | "live" | "static">("loading");
  const [soundReady, setSoundReady] = useState(false), [soundMuted, setSoundMuted] = useState(false);
  const [parked, setParked] = useState(-1), [visited, setVisited] = useState<boolean[]>(new Array(STOP_COUNT).fill(false)), [done, setDone] = useState(false), [moved, setMoved] = useState(false);

  useEffect(() => {
    const cvs = canvas.current; if (!cvs) return;
    let gl = false; try { const t = document.createElement("canvas"); gl = !!(t.getContext("webgl2")); } catch { gl = false; }
    if (!gl || perfOn() || window.matchMedia("(prefers-reduced-motion: reduce)").matches) { setMode("static"); return; }
    let dead = false, lp = -2, ld = false;
    let ls = "", ln = "", lu = -1, mv = false, lf = 0;
    const onState = (s: PlazaState) => {
      const sp = String(Math.round(s.speed)).padStart(2, "0"); if (sp !== ls && speedEl.current) { ls = sp; speedEl.current.textContent = sp; }
      const nr = s.parked >= 0 || s.done ? "ARRIVED" : `${Math.round(s.near)} M`; if (nr !== ln && nearEl.current) { ln = nr; nearEl.current.textContent = nr; }
      if (Math.abs(s.u - lu) > 0.0004 && bar.current) { lu = s.u; bar.current.style.transform = `scaleX(${s.u})`; }
      if (s.speed > 2 && !mv) { mv = true; setMoved(true); }
      if (campus) { sfx.setWind(Math.min(1, s.speed / 38)); if ((s.flaps ?? 0) !== lf) { lf = s.flaps ?? 0; sfx.flap(); } } else sfx.setEngine(Math.min(1, s.speed / 48));
      if (s.parked !== lp) { if (s.parked >= 0) sfx.arrive(s.parked); else if (lp >= 0) sfx.depart(); lp = s.parked; setParked(s.parked); setVisited([...s.visited]); }
      if (s.done !== ld) { if (s.done) sfx.finale(); ld = s.done; setDone(s.done); setVisited([...s.visited]); }
    };
    (campus ? startCampus(cvs, onState, MASCOT_ART.idle) : startPlaza(cvs, onState)).then((h) => { if (dead) { h.stop(); return; } handle.current = h; setMode("live"); }).catch(() => setMode("static"));
    const keys = new Set<string>();
    const sync = () => handle.current?.drive(keys.has("f") ? 1 : keys.has("b") ? -1 : 0);
    const map = (e: KeyboardEvent) => (e.key === "w" || e.key === "W" || e.key === "ArrowUp" ? "f" : e.key === "s" || e.key === "S" || e.key === "ArrowDown" ? "b" : "");
    const kd = (e: KeyboardEvent) => { const k = map(e); if (!k || (e.target as Element)?.closest?.("input,textarea")) return; e.preventDefault(); keys.add(k); sync(); };
    const ku = (e: KeyboardEvent) => { const k = map(e); if (!k) return; keys.delete(k); sync(); };
    const blur = () => { keys.clear(); sync(); };
    window.addEventListener("keydown", kd); window.addEventListener("keyup", ku); window.addEventListener("blur", blur);
    // sound: starts at the first click / key press (browser rule); engine hum, night ambience, a tick on every button
    const startSound = () => { if (!sfx.ready) return; sfx.startAmbient(); if (campus) sfx.startWind(); else sfx.startEngine(); sfx.startNight(); };
    const unlock = () => { sfx.unlock(); };
    const offSfx = sfx.subscribe(() => { setSoundMuted(sfx.muted); setSoundReady(sfx.ready); startSound(); });
    const tickBtn = (e: Event) => { if ((e.target as Element)?.closest?.("button,a")) sfx.tick(0.06); };
    window.addEventListener("pointerdown", unlock); window.addEventListener("keydown", unlock); window.addEventListener("pointerdown", tickBtn);
    setSoundMuted(sfx.muted); setSoundReady(sfx.ready); startSound();
    document.documentElement.classList.add("pz-page");
    return () => { dead = true; offSfx(); window.removeEventListener("pointerdown", unlock); window.removeEventListener("keydown", unlock); window.removeEventListener("pointerdown", tickBtn); sfx.stopEngine(); sfx.stopWind(); sfx.stopNight(); sfx.stopAmbient(); document.documentElement.classList.remove("pz-page"); window.removeEventListener("keydown", kd); window.removeEventListener("keyup", ku); window.removeEventListener("blur", blur); handle.current?.stop(); handle.current = null; };
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const hold = (v: number) => ({ onPointerDown: (e: React.PointerEvent) => { e.preventDefault(); handle.current?.drive(v); }, onPointerUp: () => handle.current?.drive(0), onPointerLeave: () => handle.current?.drive(0), onPointerCancel: () => handle.current?.drive(0) });
  const go = () => { handle.current?.resume(); setParked(-1); };
  const Try = parked >= 0 ? TRY[parked] : null;

  if (mode === "static") return (
    <div className="lx pz pz-static"><div className="pz-wrap">
      <p className="pz-eyebrow"><span>ATLAS PLAZA</span> {C.staticLead}</p>
      <h1>Five places, <em>five tools.</em></h1>
      {PLACES.map((p, i) => { const T = TRY[i]; return (<section key={p.name}><p className="pz-eyebrow"><span>{String(i + 1).padStart(2, "0")} / {p.name.toUpperCase()}</span></p><h2>{p.tool}</h2><T /><p className="pz-where">{p.where}</p></section>); })}
      <div className="pz-end"><Link className="pz-btn" href="/signup">Get started free →</Link><Link href="/">Back to Atlas</Link></div>
    </div></div>
  );

  return (
    <div className="lx pz" data-mode={mode}>
      <canvas ref={canvas} className="pz-canvas" aria-hidden />
      <div className="pz-loader" aria-hidden><span>ATLAS PLAZA</span><i /><em>{C.loader}</em></div>
      <header className="pz-top">
        <Link href="/" className="pz-brand">Atlas <span>{C.sub}</span></Link>
        <ol className="pz-dots" aria-label="Places on the tour">{PLACES.map((p, i) => (<li key={p.name} data-on={visited[i]} data-now={parked === i}><i /><span>{p.name}</span></li>))}</ol>
        <button type="button" className="pz-sound" data-on={soundReady && !soundMuted} aria-pressed={soundReady && !soundMuted} aria-label="Toggle sound"
          onClick={() => { if (!sfx.ready) { sfx.setMuted(false); sfx.unlock(); } else sfx.setMuted(!sfx.muted); }}><i aria-hidden><b /><b /><b /><b /></i><span>{!soundReady ? "Sound · tap" : soundMuted ? "Sound off" : "Sound on"}</span></button>
        <Link href="/" className="pz-exit">Exit tour</Link>
      </header>
      <i ref={bar} className="pz-progress" aria-hidden />

      {!moved && mode === "live" && parked < 0 && (<div className="pz-hint-big"><kbd>W</kbd><span>or</span><kbd>↑</kbd><p>{C.hint}</p></div>)}

      {Try && (
        <article className="pz-panel" role="dialog" aria-label={PLACES[parked].tool}>
          <p className="pz-eyebrow"><span>{String(parked + 1).padStart(2, "0")} / {PLACES[parked].name.toUpperCase()}</span></p>
          <h2>{PLACES[parked].tool}</h2>
          <Try />
          <p className="pz-where">Where it lives: {PLACES[parked].where}</p>
          <button type="button" className="pz-btn" onClick={go}>{parked === STOP_COUNT - 1 ? C.last : C.on}</button>
        </article>
      )}

      {done && (
        <article className="pz-panel pz-finish" role="dialog" aria-label="End of the tour">
          <p className="pz-eyebrow"><span>ATLAS PLAZA</span> {C.seen}</p>
          <h2>The MYP, <em>charted.</em></h2>
          <p>Every place you stopped at is waiting in your dashboard. Start free with 25 questions per subject and flashcards.</p>
          <div className="pz-end"><Link className="pz-btn" href="/signup">Get started free →</Link><button type="button" onClick={() => { handle.current?.restart(); setDone(false); setVisited(new Array(STOP_COUNT).fill(false)); }}>{C.again}</button></div>
        </article>
      )}

      <footer className="pz-hud">
        <div className="pz-speed"><span ref={speedEl}>00</span><small>KM/H</small></div>
        <div className="pz-keys">
          <button type="button" aria-label="Go back" {...hold(-1)}>{C.back}</button>
          <button type="button" className="pz-drive" aria-label="Go forward" {...hold(1)}>{C.go}</button>
        </div>
        <div className="pz-next"><small>NEXT STOP</small><span ref={nearEl}>—</span></div>
      </footer>
    </div>
  );
}
