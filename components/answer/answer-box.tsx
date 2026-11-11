"use client";

import { forwardRef, useCallback, useEffect, useImperativeHandle, useRef, useState } from "react";
import { Bold, Calculator, Italic, List, ListOrdered, RemoveFormatting, Strikethrough, Subscript, Superscript, Underline } from "lucide-react";
import { cn } from "@/lib/utils";
import { loadKatex, renderLatex } from "@/components/answer/math-assets";
import { EquationEditor } from "@/components/answer/equation-editor";
import { CalculatorPanel, type CalcLine } from "@/components/answer/calculator-panel";

export interface AnswerBoxHandle {
  /** plain-text version of the answer; equations are written as $latex$ */
  getText: () => string;
  clear: () => void;
  focus: () => void;
}

interface Props {
  storageKey?: string;
  placeholder?: string;
  minHeight?: number;
  onChange?: (text: string) => void;
  disabled?: boolean;
  className?: string;
}

/** Serialise the editor's DOM to plain text. Equations become $latex$, sub/superscripts become _{..} and ^{..}. */
export function toPlainText(root: HTMLElement): string {
  let out = "";
  const block = new Set(["DIV", "P", "LI", "UL", "OL", "BR"]);
  const walk = (n: Node) => {
    if (n.nodeType === Node.TEXT_NODE) { out += (n.textContent ?? "").replace(/ /g, " "); return; }
    if (!(n instanceof HTMLElement)) return;
    if (n.classList.contains("eq")) { out += ` $${n.dataset.latex ?? ""}$ `; return; }
    if (n.tagName === "BR") { out += "\n"; return; }
    const isBlock = block.has(n.tagName);
    if (isBlock && out && !out.endsWith("\n")) out += "\n";
    if (n.tagName === "LI") out += n.parentElement?.tagName === "OL" ? `${Array.from(n.parentElement.children).indexOf(n) + 1}. ` : "- ";
    if (n.tagName === "SUB") out += "_{";
    if (n.tagName === "SUP") out += "^{";
    n.childNodes.forEach(walk);
    if (n.tagName === "SUB" || n.tagName === "SUP") out += "}";
    if (isBlock && !out.endsWith("\n")) out += "\n";
  };
  root.childNodes.forEach(walk);
  return out.replace(/[ \t]+\n/g, "\n").replace(/\n{3,}/g, "\n\n").replace(/ {2,}/g, " ").trim();
}

function ToolBtn({ label, on, onClick, children }: { label: string; on?: boolean; onClick: () => void; children: React.ReactNode }) {
  return (
    <button
      type="button"
      title={label}
      aria-label={label}
      aria-pressed={on}
      onMouseDown={(e) => e.preventDefault()}
      onClick={onClick}
      className={cn("grid h-8 w-8 place-items-center rounded-md text-text-body transition hover:bg-surface hover:text-text-primary", on && "bg-accent-light text-accent")}
    >
      {children}
    </button>
  );
}

/**
 * The answer box under every question: a rich text area with formatting tools, an equation editor (MathType-style)
 * and the Desmos calculator. Both open under the box and paste their result back into the answer where the cursor was.
 */
export const AnswerBox = forwardRef<AnswerBoxHandle, Props>(function AnswerBox(
  { storageKey, placeholder = "Type your answer here. Show your working.", minHeight = 150, onChange, disabled, className },
  ref
) {
  const elRef = useRef<HTMLDivElement>(null);
  const savedRange = useRef<Range | null>(null);
  const [showMath, setShowMath] = useState(false);
  const [showCalc, setShowCalc] = useState(false);
  const [fmt, setFmt] = useState<Record<string, boolean>>({});
  const saveT = useRef(0);

  const emit = useCallback(() => {
    const el = elRef.current;
    if (!el) return;
    onChange?.(toPlainText(el));
    if (storageKey) {
      clearTimeout(saveT.current);
      saveT.current = window.setTimeout(() => {
        try {
          if (el.textContent?.trim() || el.querySelector(".eq")) localStorage.setItem(`atlas-ans:${storageKey}`, el.innerHTML);
          else localStorage.removeItem(`atlas-ans:${storageKey}`);
        } catch { /* storage unavailable */ }
      }, 400);
    }
  }, [onChange, storageKey]);

  useImperativeHandle(ref, () => ({
    getText: () => (elRef.current ? toPlainText(elRef.current) : ""),
    clear: () => {
      if (elRef.current) elRef.current.innerHTML = "";
      if (storageKey) try { localStorage.removeItem(`atlas-ans:${storageKey}`); } catch { /* ignore */ }
      onChange?.("");
    },
    focus: () => elRef.current?.focus(),
  }));

  // restore a saved draft
  useEffect(() => {
    if (!storageKey || !elRef.current) return;
    try {
      const d = localStorage.getItem(`atlas-ans:${storageKey}`);
      if (d) { elRef.current.innerHTML = d; onChange?.(toPlainText(elRef.current)); }
    } catch { /* ignore */ }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [storageKey]);

  // remember the caret so panels can paste "where I was typing"; keep format buttons in sync
  useEffect(() => {
    const onSel = () => {
      const sel = window.getSelection();
      const el = elRef.current;
      if (!sel || !el || sel.rangeCount === 0) return;
      const r = sel.getRangeAt(0);
      if (el.contains(r.commonAncestorContainer)) {
        savedRange.current = r.cloneRange();
        const q = (c: string) => { try { return document.queryCommandState(c); } catch { return false; } };
        setFmt({ bold: q("bold"), italic: q("italic"), underline: q("underline"), strikeThrough: q("strikeThrough"), subscript: q("subscript"), superscript: q("superscript"), ul: q("insertUnorderedList"), ol: q("insertOrderedList") });
      }
    };
    document.addEventListener("selectionchange", onSel);
    return () => document.removeEventListener("selectionchange", onSel);
  }, []);

  const exec = (cmd: string) => {
    elRef.current?.focus();
    document.execCommand(cmd, false);
    emit();
  };

  /** Put nodes into the answer at the remembered caret (or the end). */
  const insertNodes = (nodes: Node[]) => {
    const el = elRef.current;
    if (!el) return;
    el.focus();
    const sel = window.getSelection();
    let range = savedRange.current;
    if (!range || !el.contains(range.commonAncestorContainer)) {
      range = document.createRange();
      range.selectNodeContents(el);
      range.collapse(false);
    }
    sel?.removeAllRanges();
    sel?.addRange(range);
    range.deleteContents();
    const frag = document.createDocumentFragment();
    nodes.forEach((n) => frag.appendChild(n));
    const last = frag.lastChild;
    range.insertNode(frag);
    if (last) {
      const r = document.createRange();
      r.setStartAfter(last);
      r.collapse(true);
      sel?.removeAllRanges();
      sel?.addRange(r);
      savedRange.current = r.cloneRange();
    }
    emit();
  };

  const eqNode = async (latex: string, big = false) => {
    const k = await loadKatex();
    const s = document.createElement("span");
    s.className = "eq" + (big ? " big" : "");
    s.contentEditable = "false";
    s.dataset.latex = latex;
    s.setAttribute("role", "img");
    s.setAttribute("aria-label", latex);
    s.innerHTML = renderLatex(k, latex);
    return s;
  };

  const pasteEquation = async (latex: string, opts: { keepSize: boolean }) => {
    insertNodes([await eqNode(latex, !opts.keepSize), document.createTextNode(" ")]);
  };

  const pasteCalc = async (lines: CalcLine[]) => {
    const nodes: Node[] = [];
    for (const l of lines) {
      const row = document.createElement("div");
      row.appendChild(await eqNode(l.latex));
      const res = l.result;
      if (res) row.appendChild(document.createTextNode(` = ${res}`));
      nodes.push(row);
    }
    insertNodes(nodes);
  };

  return (
    <div className={cn("space-y-2", className)}>
      <div className={cn("overflow-hidden rounded-lg border border-border bg-surface transition-colors focus-within:border-accent", disabled && "opacity-60")}>
        <div className="flex flex-wrap items-center gap-0.5 border-b border-border bg-surface-alt px-1.5 py-1" role="toolbar" aria-label="Answer formatting">
          <ToolBtn label="Bold" on={fmt.bold} onClick={() => exec("bold")}><Bold className="h-4 w-4" /></ToolBtn>
          <ToolBtn label="Italic" on={fmt.italic} onClick={() => exec("italic")}><Italic className="h-4 w-4" /></ToolBtn>
          <ToolBtn label="Underline" on={fmt.underline} onClick={() => exec("underline")}><Underline className="h-4 w-4" /></ToolBtn>
          <ToolBtn label="Strikethrough" on={fmt.strikeThrough} onClick={() => exec("strikeThrough")}><Strikethrough className="h-4 w-4" /></ToolBtn>
          <span className="mx-1 h-5 w-px bg-border" aria-hidden />
          <ToolBtn label="Subscript" on={fmt.subscript} onClick={() => exec("subscript")}><Subscript className="h-4 w-4" /></ToolBtn>
          <ToolBtn label="Superscript" on={fmt.superscript} onClick={() => exec("superscript")}><Superscript className="h-4 w-4" /></ToolBtn>
          <span className="mx-1 h-5 w-px bg-border" aria-hidden />
          <ToolBtn label="Bulleted list" on={fmt.ul} onClick={() => exec("insertUnorderedList")}><List className="h-4 w-4" /></ToolBtn>
          <ToolBtn label="Numbered list" on={fmt.ol} onClick={() => exec("insertOrderedList")}><ListOrdered className="h-4 w-4" /></ToolBtn>
          <ToolBtn label="Clear formatting" onClick={() => exec("removeFormat")}><RemoveFormatting className="h-4 w-4" /></ToolBtn>
          <span className="ml-auto flex items-center gap-1">
            <button
              type="button"
              onMouseDown={(e) => e.preventDefault()}
              onClick={() => setShowMath((v) => !v)}
              aria-pressed={showMath}
              title="Open the equation editor"
              className={cn("inline-flex h-8 items-center gap-1.5 rounded-md border px-2.5 text-sm font-medium transition", showMath ? "border-accent bg-accent text-white" : "border-border bg-surface text-text-body hover:border-accent/50 hover:text-text-primary")}
            >
              <span className="font-serif text-base italic leading-none">∑</span>
              <span className="hidden sm:inline">Equation</span>
            </button>
            <button
              type="button"
              onMouseDown={(e) => e.preventDefault()}
              onClick={() => setShowCalc((v) => !v)}
              aria-pressed={showCalc}
              title="Open the calculator"
              className={cn("inline-flex h-8 items-center gap-1.5 rounded-md border px-2.5 text-sm font-medium transition", showCalc ? "border-accent bg-accent text-white" : "border-border bg-surface text-text-body hover:border-accent/50 hover:text-text-primary")}
            >
              <Calculator className="h-4 w-4" aria-hidden />
              <span className="hidden sm:inline">Calculator</span>
            </button>
          </span>
        </div>
        <div
          ref={elRef}
          className="atlas-answer px-3.5 py-3 text-[15px] leading-relaxed text-text-primary"
          style={{ minHeight }}
          contentEditable={!disabled}
          suppressContentEditableWarning
          role="textbox"
          aria-multiline="true"
          aria-label="Your answer"
          data-placeholder={placeholder}
          spellCheck
          onInput={emit}
          onBlur={emit}
          onPaste={(e) => {
            e.preventDefault();
            const t = e.clipboardData.getData("text/plain");
            if (t) document.execCommand("insertText", false, t);
          }}
          onDrop={(e) => e.preventDefault()}
        />
      </div>

      {showMath && <EquationEditor onPaste={pasteEquation} onClose={() => setShowMath(false)} />}
      {showCalc && <CalculatorPanel onPaste={pasteCalc} onClose={() => setShowCalc(false)} />}
    </div>
  );
});
