"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { ClipboardPaste, Copy, Redo2, Scissors, Undo2, X } from "lucide-react";
import { cn } from "@/lib/utils";
import { loadKatex, loadMathLive, renderLatex, type KatexLike } from "@/components/answer/math-assets";
import { TABS, type PBtn } from "@/components/answer/math-palettes";

/* eslint-disable @typescript-eslint/no-explicit-any */

function Icon({ katex, latex, className }: { katex: KatexLike | null; latex: string; className?: string }) {
  if (!katex) return <span className={cn("inline-block h-4 w-4", className)} />;
  return <span className={cn("pointer-events-none leading-none", className)} dangerouslySetInnerHTML={{ __html: renderLatex(katex, latex) }} />;
}

/** Hand-and-squiggle glyph of the handwriting strip. */
function HandIcon() {
  return (
    <svg width="26" height="40" viewBox="0 0 26 40" fill="none" aria-hidden>
      <path d="M3 8c4-6 9-5 10-1s-6 6-8 9 4 3 9 0" stroke="var(--t-on)" strokeWidth="1.6" strokeLinecap="round" />
      <path d="M12 20c0-2 3-2 3 0v6l2-1c2-1 3 1 2 3l-3 7c-1 2-3 3-6 3-3 0-5-2-6-4l-2-5c-1-2 1-3 3-2l2 2V20c0-2 3-2 3 0" fill="var(--t-on)" />
    </svg>
  );
}

/**
 * Atlas equation editor. A tabbed symbol ribbon sits above an equation box; the student builds an equation,
 * then presses Paste to drop it into their answer. Editing itself (fractions, roots, brackets, placeholders,
 * cursor navigation) is handled by MathLive; the ribbon, tabs and layout are Atlas's own.
 */
export function EquationEditor({
  onPaste,
  onClose,
}: {
  onPaste: (latex: string, opts: { keepSize: boolean }) => void;
  onClose: () => void;
}) {
  const hostRef = useRef<HTMLDivElement>(null);
  const mfRef = useRef<any>(null);
  const [katex, setKatex] = useState<KatexLike | null>(null);
  const [ready, setReady] = useState(false);
  const [failed, setFailed] = useState(false);
  const [tab, setTab] = useState(TABS[0].id);
  const [empty, setEmpty] = useState(true);
  const [keepSize, setKeepSize] = useState(true);
  const [note, setNote] = useState(false);

  useEffect(() => {
    let dead = false;
    Promise.all([loadKatex(), loadMathLive()])
      .then(([k]) => {
        if (dead) return;
        setKatex(k);
        const host = hostRef.current;
        if (!host) return;
        const mf: any = document.createElement("math-field");
        mf.setAttribute("aria-label", "Equation");
        mf.mathVirtualKeyboardPolicy = "manual";
        try { mf.menuItems = []; } catch { /* optional */ }
        mf.smartFence = true;
        mf.className = "atlas-mathfield";
        mf.addEventListener("input", () => setEmpty(!mf.value || !String(mf.value).trim()));
        host.appendChild(mf);
        mfRef.current = mf;
        setReady(true);
        setTimeout(() => mf.focus?.(), 60);
      })
      .catch(() => !dead && setFailed(true));
    return () => {
      dead = true;
      mfRef.current?.remove();
      mfRef.current = null;
    };
  }, []);

  const insert = useCallback((b: PBtn) => {
    const mf = mfRef.current;
    if (!mf) return;
    mf.focus();
    mf.insert(b.ins, { format: "latex", selectionMode: "placeholder", focus: true });
    setEmpty(false);
  }, []);
  const cmd = (c: string | [string, unknown]) => {
    const mf = mfRef.current;
    if (!mf) return;
    mf.focus();
    mf.executeCommand(c);
    setEmpty(!mf.value || !String(mf.value).trim());
  };
  const style = (s: Record<string, string>) => cmd(["applyStyle", s]);

  const paste = () => {
    const mf = mfRef.current;
    if (!mf) return;
    const latex = String(mf.getValue ? mf.getValue("latex") : mf.value).trim();
    if (!latex) return;
    onPaste(latex, { keepSize });
    mf.setValue("");
    setEmpty(true);
    mf.focus();
  };

  const active = TABS.find((t) => t.id === tab) ?? TABS[0];

  const small = "grid h-7 w-7 place-items-center rounded text-[var(--t-body)] hover:bg-[color-mix(in_srgb,var(--t-field)_70%,transparent)] disabled:opacity-40";

  return (
    <div
      className="atlas-mt overflow-hidden rounded-xl border border-[var(--t-line)] bg-[var(--t-bg)] text-[var(--t-ink)] shadow-lg"
      role="group"
      aria-label="Equation editor"
      onKeyDown={(e) => {
        if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); paste(); }
        if (e.key === "Escape") { e.stopPropagation(); onClose(); }
      }}
    >
      {/* tabs */}
      <div className="flex items-end gap-1 overflow-x-auto bg-[var(--t-bg2)] px-2 pt-2 [scrollbar-width:none]" role="tablist" aria-label="Symbol groups">
        {TABS.map((t) => (
          <button
            key={t.id}
            role="tab"
            aria-selected={tab === t.id}
            title={t.tip}
            onMouseDown={(e) => e.preventDefault()}
            onClick={() => setTab(t.id)}
            className={cn(
              "relative -mb-px h-8 shrink-0 rounded-t-lg border border-b-0 px-3 text-sm transition-colors",
              t.accent
                ? tab === t.id ? "border-[var(--t-err)] bg-[var(--t-err-bg)] text-[var(--t-err)]" : "border-[var(--t-err)] bg-[var(--t-err-bg)] text-[var(--t-err)] hover:bg-[var(--t-err-bg)]"
                : tab === t.id ? "border-[var(--t-line)] bg-[var(--t-bg)] text-[var(--t-ink)]" : "border-[var(--t-line2)] bg-[var(--t-head)] text-[var(--t-on)] hover:bg-[#4d7367]"
            )}
          >
            <Icon katex={katex} latex={t.label} className={cn("text-[15px]", tab === t.id || t.accent ? "" : "[&_*]:!text-[var(--t-on)]")} />
          </button>
        ))}
      </div>

      {/* ribbon */}
      <div className="border-y border-[var(--t-line)] bg-gradient-to-b from-[var(--t-bg)] via-[var(--t-bg2)] to-[var(--t-key)]">
        <div className="flex min-h-[96px] items-stretch gap-0 overflow-x-auto px-2 py-2 [scrollbar-width:thin]">
          {active.groups.map((g, gi) => (
            <div key={gi} className="flex shrink-0 items-center border-r border-[color-mix(in_srgb,var(--t-line)_80%,transparent)] px-1.5 last:border-r-0">
              <div className="grid gap-x-0.5 gap-y-0.5" style={{ gridTemplateColumns: `repeat(${Math.max(...g.map((r) => r.length))}, minmax(0, auto))` }}>
                {g.flatMap((row, ri) =>
                  row.map((btn, ci) => (
                    <button
                      key={`${ri}-${ci}`}
                      type="button"
                      title={btn.tip}
                      aria-label={btn.tip}
                      disabled={!ready}
                      onMouseDown={(e) => e.preventDefault()}
                      onClick={() => insert(btn)}
                      style={{ gridRow: ri + 1, gridColumn: ci + 1 }}
                      className="grid min-h-[30px] min-w-[30px] place-items-center rounded px-1.5 py-1 text-[17px] text-[var(--t-ink)] transition hover:bg-[var(--t-field)] hover:shadow-[0_0_0_1px_var(--t-line2)] active:bg-[var(--t-key)] disabled:opacity-40"
                    >
                      <Icon katex={katex} latex={btn.i ?? btn.ins.replace(/#[?@]/g, SLOT_FALLBACK)} />
                    </button>
                  ))
                )}
              </div>
            </div>
          ))}

          {/* clipboard + style tools (always visible) */}
          <div className="ml-auto flex shrink-0 items-center gap-2 border-l border-[color-mix(in_srgb,var(--t-line)_80%,transparent)] pl-2">
            <div className="grid grid-cols-3 gap-0.5">
              <button className={small} title="Copy" onMouseDown={(e) => e.preventDefault()} onClick={() => cmd("copyToClipboard")}><Copy className="h-4 w-4" /></button>
              <button className={small} title="Undo" onMouseDown={(e) => e.preventDefault()} onClick={() => cmd("undo")}><Undo2 className="h-4 w-4" /></button>
              <button className={small} title="Redo" onMouseDown={(e) => e.preventDefault()} onClick={() => cmd("redo")}><Redo2 className="h-4 w-4" /></button>
              <button className={small} title="Cut" onMouseDown={(e) => e.preventDefault()} onClick={() => cmd("cutToClipboard")}><Scissors className="h-4 w-4" /></button>
              <button className={small} title="Paste" onMouseDown={(e) => e.preventDefault()} onClick={() => cmd("pasteFromClipboard")}><ClipboardPaste className="h-4 w-4" /></button>
            </div>
            <div className="grid grid-cols-2 gap-0.5">
              <button className={cn(small, "font-serif text-base font-bold")} title="Bold" onMouseDown={(e) => e.preventDefault()} onClick={() => style({ fontSeries: "b" })}>B</button>
              <button className={cn(small, "font-serif text-sm")} title="Text style" onMouseDown={(e) => e.preventDefault()} onClick={() => cmd(["insert", "\\text{#?}"])}><span className="italic">T</span><span className="text-[9px]">I</span></button>
              <button className={cn(small, "font-serif text-sm italic font-bold")} title="Italic" onMouseDown={(e) => e.preventDefault()} onClick={() => style({ fontShape: "it" })}>1<span className="text-[11px]">b</span></button>
              <button className={cn(small, "text-sm")} title="Greek letters" onMouseDown={(e) => e.preventDefault()} onClick={() => setTab("greek")}>Ω</button>
            </div>
            <div className="hidden flex-col gap-1 sm:flex">
              <select disabled aria-label="Font" className="h-6 w-[88px] rounded border border-[var(--t-line)] bg-[var(--t-bg)] px-1.5 text-xs text-[var(--t-mute)]"><option>Classic</option></select>
              <select disabled aria-label="Size" className="h-6 w-[88px] rounded border border-[var(--t-line)] bg-[var(--t-bg)] px-1.5 text-xs text-[var(--t-mute)]"><option>16px</option></select>
            </div>
          </div>
        </div>
      </div>

      {/* equation box + handwriting strip */}
      <div className="flex gap-1 bg-[var(--t-bg2)] p-1.5">
        <div ref={hostRef} className="relative min-h-[150px] flex-1 overflow-auto rounded-sm border border-[var(--t-line2)] bg-[var(--t-field)] p-3 text-[var(--t-ink)] sm:min-h-[190px]">
          {!ready && !failed && <p className="text-sm text-slate-400">Loading the equation editor…</p>}
          {failed && <p className="text-sm text-rose-600">Could not load the equation editor. Check your connection and try again.</p>}
        </div>
        <button
          type="button"
          onClick={() => setNote((v) => !v)}
          title="Handwriting"
          aria-label="Handwriting"
          className="grid w-7 shrink-0 place-items-center rounded-sm bg-[var(--t-key-hi)] transition hover:bg-[var(--t-key)] sm:w-9"
        >
          <HandIcon />
        </button>
      </div>
      {note && <p className="bg-[var(--t-bg2)] px-3 pb-2 text-xs text-[var(--t-mute)]">Handwriting input is not available in Atlas yet. Type, or tap the symbols above.</p>}

      {/* footer */}
      <div className="flex flex-wrap items-center gap-3 bg-[var(--t-bg)] px-3 py-2.5">
        <label className="flex cursor-pointer items-center gap-2 text-sm text-[var(--t-ink)]">
          <input type="checkbox" checked={keepSize} onChange={(e) => setKeepSize(e.target.checked)} className="h-4 w-4 accent-[var(--t-accent)]" />
          Use by default current font and size
        </label>
        <div className="ml-auto flex items-center gap-2">
          <button type="button" onClick={onClose} className="h-9 rounded-lg bg-[var(--t-bg2)] px-4 text-sm font-medium text-[var(--t-ink)] transition hover:bg-[var(--t-key)]">
            Cancel
          </button>
          <button
            type="button"
            onClick={paste}
            disabled={empty || !ready}
            className="h-9 rounded-lg bg-[var(--t-accent)] px-5 text-sm font-semibold text-[var(--t-on)] shadow-sm transition hover:bg-[var(--t-accent-hi)] disabled:opacity-45"
          >
            Paste
          </button>
          <button type="button" onClick={onClose} aria-label="Close equation editor" className="grid h-9 w-9 place-items-center rounded-lg text-[var(--t-mute)] hover:bg-[var(--t-bg2)] sm:hidden">
            <X className="h-4 w-4" />
          </button>
        </div>
      </div>
    </div>
  );
}

const SLOT_FALLBACK = "\\square";
