"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { ClipboardPaste, Redo2, Undo2, Wrench, X } from "lucide-react";
import { cn } from "@/lib/utils";
import { loadKatex, loadMathLive, renderLatex, type KatexLike } from "@/components/answer/math-assets";
import { evalRow, type Scope } from "@/lib/calc-eval";

/* eslint-disable @typescript-eslint/no-explicit-any */

export interface CalcLine {
  latex: string;
  result: string | null;
}

interface Row {
  id: number;
  latex: string;
}

type Key = { l: string; ins?: string; run?: string; cls?: "num" | "op" | "enter" | "gray" | "wide"; text?: string; tip?: string };

const K = (l: string, ins: string, tip?: string, cls?: Key["cls"]): Key => ({ l, ins, tip, cls });

/* main tab: left (functions), centre (digits), right (editing) */
const MAIN_LEFT: Key[] = [
  K("a^{2}", "^{2}", "Square"), K("a^{b}", "^{#?}", "Power"), K("|a|", "\\left|#?\\right|", "Absolute value"),
  K("\\sqrt{\\ }", "\\sqrt{#?}", "Square root"), K("\\sqrt[n]{\\ }", "\\sqrt[#?]{#?}", "nth root"), K("\\pi", "\\pi", "Pi"),
  K("\\sin", "\\sin\\left(#?\\right)"), K("\\cos", "\\cos\\left(#?\\right)"), K("\\tan", "\\tan\\left(#?\\right)"),
  K("(", "(", "Open bracket"), K(")", ")", "Close bracket"), K(",", ",", "Comma"),
];
const MAIN_NUM: Key[] = [
  K("7", "7", undefined, "num"), K("8", "8", undefined, "num"), K("9", "9", undefined, "num"), K("\\div", "\\div", "Divide"),
  K("4", "4", undefined, "num"), K("5", "5", undefined, "num"), K("6", "6", undefined, "num"), K("\\times", "\\times", "Multiply"),
  K("1", "1", undefined, "num"), K("2", "2", undefined, "num"), K("3", "3", undefined, "num"), K("-", "-", "Subtract"),
  K("0", "0", undefined, "num"), K(".", ".", undefined, "num"), K("\\mathrm{ans}", "\\mathrm{ans}", "Previous answer"), K("+", "+", "Add"),
];

const ROW1 = "qwertyuiop".split("");
const ROW2 = "asdfghjkl".split("");
const ROW3 = "zxcvbnm".split("");

const FUNC_LEFT: Key[] = [
  K("\\sin", "\\sin\\left(#?\\right)"), K("\\cos", "\\cos\\left(#?\\right)"), K("\\tan", "\\tan\\left(#?\\right)"),
  K("\\sin^{-1}", "\\sin^{-1}\\left(#?\\right)", "Inverse sine"), K("\\cos^{-1}", "\\cos^{-1}\\left(#?\\right)", "Inverse cosine"), K("\\tan^{-1}", "\\tan^{-1}\\left(#?\\right)", "Inverse tangent"),
  K("\\mathrm{mean}", "\\operatorname{mean}\\left(#?\\right)", "Mean of a list"), K("\\mathrm{stdev}", "\\operatorname{stdev}\\left(#?\\right)", "Sample standard deviation"), K("\\mathrm{stdevp}", "\\operatorname{stdevp}\\left(#?\\right)", "Population standard deviation"),
  K("\\mathrm{nPr}", "\\operatorname{nPr}", "Permutations"), K("\\mathrm{nCr}", "\\operatorname{nCr}", "Combinations"), K("!", "!", "Factorial"),
];
const FUNC_RIGHT: Key[] = [
  K("a^{b}", "^{#?}", "Power"), K("\\sqrt{\\ }", "\\sqrt{#?}", "Square root"), K("\\sqrt[n]{\\ }", "\\sqrt[#?]{#?}", "nth root"),
  K("e^{x}", "e^{#?}", "Exponential"), K("\\mathrm{abs}", "\\left|#?\\right|", "Absolute value"), K("\\mathrm{round}", "\\operatorname{round}\\left(#?\\right)", "Round (value, decimals)"),
  K("\\ln", "\\ln\\left(#?\\right)", "Natural log"), K("\\log", "\\log\\left(#?\\right)", "Log base 10"),
];

function Glyph({ katex, latex }: { katex: KatexLike | null; latex: string }) {
  if (!katex) return <span className="inline-block h-4 w-4" />;
  return <span className="pointer-events-none leading-none" dangerouslySetInnerHTML={{ __html: renderLatex(katex, latex) }} />;
}

/** One calculation row: an editable maths field with its result on the right. */
function CalcRow({
  row,
  active,
  result,
  register,
  onChange,
  onFocus,
  onEnter,
  onBackspaceEmpty,
}: {
  row: Row;
  active: boolean;
  result: string;
  register: (id: number, mf: any | null) => void;
  onChange: (id: number, latex: string) => void;
  onFocus: (id: number) => void;
  onEnter: (id: number) => void;
  onBackspaceEmpty: (id: number) => void;
}) {
  const host = useRef<HTMLDivElement>(null);
  const cb = useRef({ onChange, onFocus, onEnter, onBackspaceEmpty });
  cb.current = { onChange, onFocus, onEnter, onBackspaceEmpty };

  useEffect(() => {
    let dead = false;
    let mf: any = null;
    loadMathLive().then(() => {
      if (dead || !host.current) return;
      mf = document.createElement("math-field");
      mf.mathVirtualKeyboardPolicy = "manual";
      try { mf.menuItems = []; } catch { /* optional */ }
      mf.smartFence = true;
      mf.className = "atlas-mathfield atlas-calcfield";
      mf.setAttribute("aria-label", "Calculation");
      if (row.latex) mf.value = row.latex;
      mf.addEventListener("input", () => cb.current.onChange(row.id, String(mf.getValue ? mf.getValue("latex") : mf.value)));
      mf.addEventListener("focus", () => cb.current.onFocus(row.id));
      mf.addEventListener(
        "keydown",
        (e: KeyboardEvent) => {
          if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); e.stopPropagation(); cb.current.onEnter(row.id); }
          else if (e.key === "Backspace" && !String(mf.value || "").trim()) { e.preventDefault(); cb.current.onBackspaceEmpty(row.id); }
        },
        true
      );
      host.current.appendChild(mf);
      register(row.id, mf);
      if (active) setTimeout(() => mf.focus?.(), 40);
    }).catch(() => { /* panel shows its own error */ });
    return () => {
      dead = true;
      register(row.id, null);
      mf?.remove();
    };
    // the field is created once per row
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [row.id]);

  return (
    <div className={cn("flex items-center gap-3 border-b border-[var(--t-key)] px-3 transition-colors", active ? "bg-[var(--t-bg)] shadow-[inset_3px_0_0_var(--t-accent)]" : "bg-[var(--t-field)]")}>
      <div ref={host} className="min-h-[52px] min-w-0 flex-1 py-1" />
      <p className="max-w-[45%] shrink-0 truncate text-right text-[19px] text-[var(--t-ink)]" aria-live="polite">
        {result && <><span className="text-[var(--t-mute)]">= </span>{result}</>}
      </p>
    </div>
  );
}

/**
 * Atlas scientific calculator. Expression rows (MathLive) with live results, and a three-tab keypad
 * (main / abc / func), RAD/DEG, undo, redo, clear all. "Paste calculations" sends every row, with its result,
 * into the answer in one tap.
 */
export function CalculatorPanel({ onPaste, onClose }: { onPaste: (lines: CalcLine[]) => void; onClose: () => void }) {
  const nextId = useRef(2);
  const fields = useRef(new Map<number, any>());
  const [rows, setRows] = useState<Row[]>([{ id: 1, latex: "" }]);
  const [activeId, setActiveId] = useState(1);
  const [tab, setTab] = useState<"main" | "abc" | "func">("main");
  const [deg, setDeg] = useState(false);
  const [shift, setShift] = useState(false);
  const [katex, setKatex] = useState<KatexLike | null>(null);
  const [failed, setFailed] = useState(false);
  const [menu, setMenu] = useState(false);
  const [sig, setSig] = useState(10);
  const [hint, setHint] = useState(false);

  useEffect(() => {
    let dead = false;
    Promise.all([loadKatex(), loadMathLive()]).then(([k]) => !dead && setKatex(k)).catch(() => !dead && setFailed(true));
    return () => { dead = true; };
  }, []);

  // results, top to bottom: variables defined above are available below, and `ans` is the previous numeric result
  const results = useMemo(() => {
    const scope: Scope = {};
    let ans: number | null = null;
    return rows.map((r) => {
      const res = evalRow(r.latex, { deg, scope, ans }, sig);
      if (res.defines && res.value !== null) scope[res.defines] = res.value;
      else if (res.value !== null) ans = res.value;
      return res;
    });
  }, [rows, deg, sig]);

  const active = () => fields.current.get(activeId) ?? [...fields.current.values()][0];

  const insert = useCallback((ins: string) => {
    const mf = fields.current.get(activeId) ?? [...fields.current.values()].pop();
    if (!mf) return;
    mf.focus();
    mf.insert(ins, { format: "latex", selectionMode: "placeholder", focus: true });
    setRows((rs) => rs.map((r) => (r.id === activeId ? { ...r, latex: String(mf.getValue("latex")) } : r)));
  }, [activeId]);

  const command = (c: string) => {
    const mf = active();
    if (!mf) return;
    mf.focus();
    mf.executeCommand(c);
    setRows((rs) => rs.map((r) => (r.id === activeId ? { ...r, latex: String(mf.getValue("latex")) } : r)));
  };

  const focusRow = (id: number) => setTimeout(() => fields.current.get(id)?.focus?.(), 30);

  const addRowAfter = (id: number) => {
    const nid = nextId.current++;
    setRows((rs) => {
      const i = rs.findIndex((r) => r.id === id);
      const copy = rs.slice();
      copy.splice(i + 1, 0, { id: nid, latex: "" });
      return copy;
    });
    setActiveId(nid);
  };

  const enter = (id: number) => {
    const i = rows.findIndex((r) => r.id === id);
    const cur = rows[i];
    if (!cur?.latex.trim()) { const nx = rows[i + 1]; if (nx) { setActiveId(nx.id); focusRow(nx.id); } return; }
    const nx = rows[i + 1];
    if (nx && !nx.latex.trim()) { setActiveId(nx.id); focusRow(nx.id); return; }
    addRowAfter(id);
  };

  const backspaceEmpty = (id: number) => {
    if (rows.length <= 1) return;
    const i = rows.findIndex((r) => r.id === id);
    const prev = rows[i - 1] ?? rows[i + 1];
    setRows((rs) => rs.filter((r) => r.id !== id));
    if (prev) { setActiveId(prev.id); focusRow(prev.id); }
  };

  const clearAll = () => {
    fields.current.forEach((mf) => { try { mf.setValue(""); } catch { /* ignore */ } });
    const first = rows[0];
    setRows([{ id: first?.id ?? 1, latex: "" }]);
    setActiveId(first?.id ?? 1);
    focusRow(first?.id ?? 1);
  };

  const filled = rows
    .map((r, i) => ({ r, res: results[i] }))
    .filter(({ r }) => r.latex.trim() && !r.latex.includes("\\placeholder"));

  const paste = () => {
    if (!filled.length) { setHint(true); return; }
    setHint(false);
    onPaste(filled.map(({ r, res }) => ({ latex: r.latex.trim(), result: res.text && res.text !== "undefined" ? res.text : res.text === "undefined" ? "undefined" : null })));
  };

  /* ---------- keypad pieces ---------- */
  const keyBase = "grid min-h-[40px] place-items-center rounded-[5px] border text-[17px] text-[var(--t-ink)] transition active:translate-y-px sm:min-h-[44px]";
  const keyCls = (c?: Key["cls"]) =>
    c === "num" ? "border-[var(--t-line)] bg-[var(--t-key)] hover:bg-[var(--t-key)]"
    : c === "gray" ? "border-[var(--t-line)] bg-[var(--t-key)] hover:bg-[var(--t-key)]"
    : c === "enter" ? "border-[var(--t-accent)] bg-[var(--t-accent)] text-[var(--t-on)] hover:bg-[var(--t-accent-hi)]"
    : "border-[var(--t-key)] bg-[var(--t-bg)] hover:bg-[var(--t-field)] hover:shadow-[0_0_0_1px_var(--t-line2)]";

  const keyBtn = (k: Key, className?: string, key?: number) => (
    <button
      key={key}
      type="button"
      title={k.tip}
      aria-label={k.tip ?? k.l}
      onMouseDown={(e) => e.preventDefault()}
      onClick={() => insert(k.ins!)}
      className={cn(keyBase, keyCls(k.cls), className)}
    >
      <Glyph katex={katex} latex={k.l} />
    </button>
  );

  const act = (label: string, cls: Key["cls"] | undefined, children: React.ReactNode, onClick: () => void, className?: string) => (
    <button key={label} type="button" title={label} aria-label={label} onMouseDown={(e) => e.preventDefault()} onClick={onClick} className={cn(keyBase, keyCls(cls), className)}>
      {children}
    </button>
  );

  const backspace = (className?: string) =>
    act("Backspace", "gray",
      <svg width="22" height="16" viewBox="0 0 22 16" aria-hidden><path d="M7 1h12a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H7L1 8z" fill="var(--t-ink)" /><path d="M10 5l6 6M16 5l-6 6" stroke="var(--t-key)" strokeWidth="1.8" strokeLinecap="round" /></svg>,
      () => command("deleteBackward"), className);
  const ret = (className?: string) =>
    act("Enter: next line", "enter",
      <svg width="22" height="16" viewBox="0 0 22 16" aria-hidden><path d="M19 2v6a2 2 0 0 1-2 2H4M4 10l4-4M4 10l4 4" fill="none" stroke="var(--t-on)" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg>,
      () => enter(activeId), className);

  const letterKey = (ch: string) => (
    <button key={ch} type="button" aria-label={ch} onMouseDown={(e) => e.preventDefault()} onClick={() => { insert(shift ? ch.toUpperCase() : ch); if (shift) setShift(false); }}
      className={cn(keyBase, keyCls(), "font-serif italic")}>
      {shift ? ch.toUpperCase() : ch}
    </button>
  );

  const tabBtn = (id: typeof tab, label: string) => (
    <button
      key={id}
      type="button"
      role="tab"
      aria-selected={tab === id}
      onMouseDown={(e) => e.preventDefault()}
      onClick={() => setTab(id)}
      className={cn("relative h-9 flex-1 text-[15px] transition-colors", tab === id ? "font-medium text-[var(--t-ink)]" : "text-[var(--t-mute)] hover:text-[var(--t-ink)]")}
    >
      {label}
      <span className={cn("absolute inset-x-1 bottom-0 h-[3px] rounded-full transition-colors", tab === id ? "bg-[var(--t-accent)]" : "bg-transparent")} />
    </button>
  );

  const toolBtn = "grid h-8 place-items-center rounded px-2 text-[var(--t-mute)] transition hover:bg-[color-mix(in_srgb,var(--t-field)_70%,transparent)] hover:text-[var(--t-ink)] disabled:opacity-35";

  return (
    <div
      className="atlas-mt overflow-hidden rounded-xl border border-[var(--t-line)] bg-[var(--t-bg)] text-[var(--t-ink)] shadow-lg"
      role="group"
      aria-label="Calculator"
      onKeyDown={(e) => { if (e.key === "Escape") { e.stopPropagation(); onClose(); } }}
    >
      {/* title bar */}
      <div className="flex items-center gap-2 bg-[var(--t-head)] px-3 py-2 text-[var(--t-on)]">
        <p className="text-sm font-semibold">Calculator</p>
        <span className="hidden truncate text-xs text-[color-mix(in_srgb,var(--t-on)_75%,transparent)] sm:block">{hint ? "Type a calculation first." : filled.length ? `${filled.length} calculation${filled.length === 1 ? "" : "s"}` : "Calculate, then paste your working"}</span>
        <button type="button" onClick={paste} title="Paste every calculation, with its result, into your answer"
          className="ml-auto inline-flex h-8 items-center gap-1.5 rounded-lg bg-[var(--t-bg)] px-3 text-sm font-semibold text-[var(--t-ink)] transition hover:bg-[var(--t-field)]">
          <ClipboardPaste className="h-4 w-4" aria-hidden /> Paste calculations
        </button>
        <button type="button" onClick={onClose} aria-label="Close calculator" className="grid h-8 w-8 place-items-center rounded-lg text-[color-mix(in_srgb,var(--t-on)_85%,transparent)] hover:bg-[color-mix(in_srgb,var(--t-on)_15%,transparent)]">
          <X className="h-4 w-4" />
        </button>
      </div>

      {/* expression list */}
      <div className="relative h-[190px] overflow-y-auto bg-[var(--t-field)] sm:h-[210px]" onMouseDown={(e) => { if (e.target === e.currentTarget) focusRow(activeId); }}>
        {failed ? (
          <p className="grid h-full place-items-center px-6 text-center text-sm text-rose-600">Could not load the calculator. Check your connection and try again.</p>
        ) : (
          <>
            {rows.map((r, i) => (
              <CalcRow
                key={r.id}
                row={r}
                active={r.id === activeId}
                result={results[i]?.text ?? ""}
                register={(id, mf) => { if (mf) fields.current.set(id, mf); else fields.current.delete(id); }}
                onChange={(id, latex) => setRows((rs) => rs.map((x) => (x.id === id ? { ...x, latex } : x)))}
                onFocus={setActiveId}
                onEnter={enter}
                onBackspaceEmpty={backspaceEmpty}
              />
            ))}
            {rows.length === 1 && !rows[0].latex && (
              <p className="pointer-events-none absolute right-4 top-14 max-w-[200px] text-right text-sm leading-snug text-[var(--t-mute)]">Your answers show up on this side.</p>
            )}
          </>
        )}
      </div>

      {/* keypad */}
      <div className="border-t border-[var(--t-line)] bg-[var(--t-bg2)]">
        <div className="flex items-center gap-1 px-2 pt-1" role="tablist" aria-label="Keypad">
          <div className="flex min-w-0 flex-[3]">{tabBtn("main", "main")}{tabBtn("abc", "abc")}{tabBtn("func", "func")}</div>
          <div className="flex shrink-0 overflow-hidden rounded border border-[var(--t-line2)] text-[13px]" role="group" aria-label="Angle unit">
            <button type="button" onMouseDown={(e) => e.preventDefault()} onClick={() => setDeg(false)} aria-pressed={!deg} className={cn("px-2 py-1 transition-colors", !deg ? "bg-[var(--t-tint)] text-[var(--t-ink)]" : "bg-[var(--t-field)] text-[var(--t-mute)]")}>RAD</button>
            <button type="button" onMouseDown={(e) => e.preventDefault()} onClick={() => setDeg(true)} aria-pressed={deg} className={cn("border-l border-[var(--t-line2)] px-2 py-1 transition-colors", deg ? "bg-[var(--t-tint)] text-[var(--t-ink)]" : "bg-[var(--t-field)] text-[var(--t-mute)]")}>DEG</button>
          </div>
          <button type="button" className={toolBtn} title="Undo" aria-label="Undo" onMouseDown={(e) => e.preventDefault()} onClick={() => command("undo")}><Undo2 className="h-4 w-4" /></button>
          <button type="button" className={toolBtn} title="Redo" aria-label="Redo" onMouseDown={(e) => e.preventDefault()} onClick={() => command("redo")}><Redo2 className="h-4 w-4" /></button>
          <button type="button" className={cn(toolBtn, "hidden text-[13px] sm:grid")} onMouseDown={(e) => e.preventDefault()} onClick={clearAll} disabled={rows.length === 1 && !rows[0].latex}>clear all</button>
          <div className="relative">
            <button type="button" className={toolBtn} title="Settings" aria-label="Settings" aria-expanded={menu} onMouseDown={(e) => e.preventDefault()} onClick={() => setMenu((v) => !v)}><Wrench className="h-4 w-4" /></button>
            {menu && (
              <div className="absolute bottom-full right-0 z-20 mb-1 w-48 rounded-lg border border-[var(--t-line)] bg-[var(--t-field)] p-2 text-sm shadow-lg">
                <p className="px-1 pb-1 text-xs font-semibold uppercase tracking-wide text-[var(--t-mute)]">Significant digits</p>
                {[6, 8, 10, 12].map((n) => (
                  <button key={n} type="button" onClick={() => { setSig(n); setMenu(false); }} className={cn("flex w-full items-center justify-between rounded px-2 py-1.5 text-left hover:bg-[var(--t-bg2)]", sig === n && "bg-[var(--t-bg2)] font-medium")}>
                    {n}{sig === n && <span aria-hidden>✓</span>}
                  </button>
                ))}
                <button type="button" onClick={() => { clearAll(); setMenu(false); }} className="mt-1 block w-full rounded border-t border-[var(--t-bg2)] px-2 pb-1 pt-2 text-left text-[var(--t-err)] hover:bg-[var(--t-err-bg)] sm:hidden">Clear all</button>
              </div>
            )}
          </div>
        </div>

        <div className="p-1.5">
          {tab === "main" && (
            <div className="grid grid-cols-[3fr_4fr_2fr] gap-2 sm:gap-3">
              <div className="grid grid-cols-3 gap-1">{MAIN_LEFT.map((k, i) => keyBtn(k, undefined, i))}</div>
              <div className="grid grid-cols-4 gap-1">{MAIN_NUM.map((k, i) => keyBtn(k, undefined, i))}</div>
              <div className="grid grid-cols-2 gap-1">
                {keyBtn(K("\\%", "\\%", "Percent"))}
                {keyBtn(K("\\frac{a}{b}", "\\frac{#?}{#?}", "Fraction"))}
                {act("Move left", "gray", <span className="text-lg">←</span>, () => command("moveToPreviousChar"))}
                {act("Move right", "gray", <span className="text-lg">→</span>, () => command("moveToNextChar"))}
                {backspace("col-span-2")}
                {ret("col-span-2")}
              </div>
            </div>
          )}

          {tab === "abc" && (
            <div className="space-y-1">
              <div className="grid grid-cols-10 gap-1">{ROW1.map(letterKey)}</div>
              <div className="grid grid-cols-10 gap-1"><span />{ROW2.map(letterKey)}</div>
              <div className="grid grid-cols-10 gap-1">
                {act("Equals", "gray", <span>=</span>, () => insert("="))}
                {ROW3.map(letterKey)}
                {act("Comma", undefined, <span>,</span>, () => insert(","))}
                {backspace()}
              </div>
              <div className="grid grid-cols-12 gap-1">
                {act("Shift", "gray", <svg width="18" height="18" viewBox="0 0 18 18" aria-hidden><path d="M9 2l7 8h-4v6H6v-6H2z" fill={shift ? "var(--t-on)" : "var(--t-ink)"} /></svg>, () => setShift((v) => !v), cn("col-span-2", shift && "!border-[var(--t-accent)] !bg-[var(--t-accent)]"))}
                {act("Open bracket", undefined, <span>(</span>, () => insert("("))}
                {act("Close bracket", undefined, <span>)</span>, () => insert(")"))}
                {act("Open square bracket", undefined, <span>[</span>, () => insert("["))}
                {act("Close square bracket", undefined, <span>]</span>, () => insert("]"))}
                {act("Factorial", undefined, <span>!</span>, () => insert("!"))}
                {act("Prime", undefined, <span>′</span>, () => insert("'"))}
                {keyBtn(K("\\pi", "\\pi", "Pi"))}
                {ret("col-span-3")}
              </div>
            </div>
          )}

          {tab === "func" && (
            <div className="grid grid-cols-2 gap-2 sm:gap-3">
              <div className="grid grid-cols-3 gap-1">{FUNC_LEFT.map((k, i) => keyBtn(k, undefined, i))}</div>
              <div className="grid grid-cols-3 gap-1">
                {FUNC_RIGHT.map((k, i) => keyBtn(k, undefined, i))}
                {backspace()}
                {keyBtn(K("e", "e", "Euler's number"))}
                {keyBtn(K("\\pi", "\\pi", "Pi"))}
                {ret()}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
