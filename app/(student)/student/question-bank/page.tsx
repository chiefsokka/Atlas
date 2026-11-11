"use client";

import { subjectColor } from "@/lib/subject-color";

import { RichText } from "@/components/shared/rich-text";
import { Fragment, useCallback, useEffect, useMemo, useRef, useState } from "react";
import { ArrowRight, Bookmark, Check, ChevronsLeft, Eye, Flag, Lock, Search, SlidersHorizontal, Send, X } from "lucide-react";
import { Mascot } from "@/components/shared/mascot";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { usePaywall } from "@/components/shared/paywall-modal";
import { cn } from "@/lib/utils";
import Link from "next/link";
import { AnswerBox, type AnswerBoxHandle } from "@/components/answer/answer-box";
import { criteriaNames } from "@/lib/criteria";
import { lockScroll } from "@/lib/scroll-lock";
import { isArtsSubject } from "@/lib/arts";
import { StreakToggle } from "@/components/shared/streak-bg";

type Diff = "EASY" | "MEDIUM" | "HARD";
interface QContent {
  text?: string;
  options?: string[];
  answer?: string;
  markScheme?: string;
  explanation?: string;
  criterion?: string;
  criteria?: Record<string, number>;
  calculator?: boolean;
  subtopic?: string;
}
interface Q {
  id: string;
  title: string;
  difficulty: Diff;
  qType: "MCQ" | "SHORT" | "STRUCTURED";
  maxMarks: number;
  isPremium: boolean;
  locked: boolean;
  content: QContent | null;
  markSchemeUrl: string | null;
  videoSolutionUrl: string | null;
  unit: { id: string; title: string; subject: { id: string; name: string } };
}
interface Subject { id: string; name: string; color?: string }
interface Msg { role: "user" | "assistant"; content: string }
type Status = "done" | "wrong";
type StatusFilter = "all" | "todo" | "bookmarked" | "flagged";

const ALT = {
  EASY: { label: "Easy", peaks: 1, tone: "text-emerald-500" },
  MEDIUM: { label: "Medium", peaks: 2, tone: "text-amber-500" },
  HARD: { label: "Hard", peaks: 3, tone: "text-rose-500" },
} as const;
const MATHS_CRIT: Record<string, string> = { A: "Knowing and understanding", B: "Investigating patterns", C: "Communicating", D: "Applying maths in real-life contexts" };
const SCI_CRIT: Record<string, string> = { A: "Knowing and understanding", B: "Inquiring and designing", C: "Processing and evaluating", D: "Reflecting on the impacts of science" };
const LL_CRIT: Record<string, string> = { A: "Analysing", B: "Organizing", C: "Producing text", D: "Using language" };
const IS_CRIT: Record<string, string> = { A: "Knowing and understanding", B: "Investigating", C: "Communicating", D: "Thinking critically" };
const CRIT_TONE: Record<string, string> = { A: "bg-sky-500/15 text-sky-600 dark:text-sky-300", B: "bg-violet-500/15 text-violet-600 dark:text-violet-300", C: "bg-amber-500/15 text-amber-600 dark:text-amber-300", D: "bg-emerald-500/15 text-emerald-600 dark:text-emerald-300" };
const TYPE_LABEL = { MCQ: "Multiple choice", SHORT: "Short answer", STRUCTURED: "Structured" } as const;
const PAGE = 20;
const STORE = "atlas-qb-v1";

/* ---------- tiny renderers ---------- */

function Altitude({ d }: { d: Diff }) {
  const a = ALT[d];
  return (
    <span className={cn("inline-flex items-center gap-1.5 text-xs font-semibold", a.tone)} title={`Difficulty: ${a.label}`}>
      <svg width="30" height="14" viewBox="0 0 30 14" aria-hidden>
        {[0, 1, 2].map((i) => (
          <path
            key={i}
            d={`M${i * 9 + 1} 13 L${i * 9 + 6} ${i === 1 ? 2 : 5} L${i * 9 + 11} 13 Z`}
            fill={i < a.peaks ? "currentColor" : "none"}
            stroke="currentColor"
            strokeOpacity={i < a.peaks ? 1 : 0.3}
            strokeWidth="1.2"
            strokeLinejoin="round"
          />
        ))}
      </svg>
      {a.label}
    </span>
  );
}

/** Criterion breakdown that adds up to the question's total marks. */
function CriteriaBar({ subject, criteria, total }: { subject: string; criteria?: Record<string, number>; total: number }) {
  const names = /math/i.test(subject) ? MATHS_CRIT : /language and literature/i.test(subject) ? LL_CRIT : /history|geograph|econom|business|politic|psycholog|sociolog|philosoph|humanit/i.test(subject) ? IS_CRIT : SCI_CRIT;
  const entries = Object.entries(criteria ?? {}).filter(([, v]) => v > 0);
  if (!entries.length) return null;
  return (
    <div className="flex flex-wrap items-center gap-1.5 text-xs" aria-label="Criteria and marks">
      {entries.map(([k, v]) => (
        <span key={k} className={cn("inline-flex items-center gap-1 rounded-md px-2 py-1 font-medium", CRIT_TONE[k])} title={`Criterion ${k}: ${names[k]}`}>
          <b>{k}</b> {names[k]} <span className="font-mono">· {v}</span>
        </span>
      ))}
    </div>
  );
}

function Bold({ text }: { text: string }) {
  return (
    <>
      {text.split(/(\*\*[^*]+\*\*)/g).map((p, i) =>
        p.startsWith("**") && p.endsWith("**") ? <strong key={i}>{p.slice(2, -2)}</strong> : <Fragment key={i}>{p}</Fragment>
      )}
    </>
  );
}

/** Question body: plain text with markdown-style tables turned into real tables. */
function Body({ text }: { text: string }) {
  const lines = text.split("\n");
  const blocks: ({ t: "p"; v: string } | { t: "table"; rows: string[][] })[] = [];
  let i = 0;
  while (i < lines.length) {
    if (lines[i].trim().startsWith("|")) {
      const rows: string[][] = [];
      while (i < lines.length && lines[i].trim().startsWith("|")) {
        if (!/^\|[\s|:-]+\|?$/.test(lines[i].trim())) rows.push(lines[i].trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim()));
        i++;
      }
      blocks.push({ t: "table", rows });
    } else {
      const buf: string[] = [];
      while (i < lines.length && !lines[i].trim().startsWith("|")) buf.push(lines[i++]);
      blocks.push({ t: "p", v: buf.join("\n").replace(/^\n+|\n+$/g, "") });
    }
  }
  return (
    <div className="space-y-3 text-[15px] leading-relaxed text-text-primary">
      {blocks.map((b, k) =>
        b.t === "p" ? (
          b.v ? <p key={k} className="whitespace-pre-wrap">{b.v}</p> : null
        ) : (
          <div key={k} className="overflow-x-auto">
            <table className="min-w-[16rem] border-collapse text-sm">
              <tbody>
                {b.rows.map((r, ri) => (
                  <tr key={ri} className={ri === 0 ? "bg-surface-alt font-semibold" : ""}>
                    {r.map((c, ci) => (
                      <td key={ci} className="border border-border px-3 py-1.5">{c}</td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )
      )}
    </div>
  );
}

function MarkScheme({ text }: { text: string }) {
  return (
    <ul className="space-y-1.5">
      {text.split("\n").filter(Boolean).map((line, i) => {
        const m = line.match(/^(\([a-z]\)\s*)?(BP\d+)\s*\((\d+)\):\s*(.*)$/i);
        if (!m) return <li key={i} className="text-sm text-text-body">{line}</li>;
        return (
          <li key={i} className="flex items-start gap-2 text-sm text-text-body">
            <span className="mt-0.5 shrink-0 rounded bg-accent-light px-1.5 py-0.5 font-mono text-[11px] font-semibold text-accent">
              {m[1]?.trim() ? `${m[1].trim()} ` : ""}{m[2].toUpperCase()}
              <span className="ml-1 opacity-70">+{m[3]}</span>
            </span>
            <span>{m[4]}</span>
          </li>
        );
      })}
    </ul>
  );
}

/* ---------- Pip panel ---------- */

function PipPanel({ q, onClose }: { q: Q; onClose: () => void }) {
  const [msgs, setMsgs] = useState<Msg[]>([]);
  const [busy, setBusy] = useState(false);
  const [input, setInput] = useState("");
  const endRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    endRef.current?.scrollIntoView({ block: "nearest", behavior: "smooth" });
  }, [msgs]);

  const ask = useCallback(
    async (mode: "hint" | "steps" | "full" | "ask", label: string, message?: string) => {
      if (busy) return;
      const history = msgs;
      setMsgs((m) => [...m, { role: "user", content: label }, { role: "assistant", content: "" }]);
      setBusy(true);
      try {
        const res = await fetch("/api/student/pip-explain", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ questionId: q.id, mode, message, history }),
        });
        if (!res.ok || !res.body) {
          const err = await res.json().catch(() => ({}));
          throw new Error(err.paywalled ? "This question is premium." : "Pip could not answer just now.");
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
      } catch (e) {
        setMsgs((m) => [...m.slice(0, -1), { role: "assistant", content: e instanceof Error ? e.message : "Something went wrong." }]);
      } finally {
        setBusy(false);
      }
    },
    [busy, msgs, q.id]
  );

  return (
    <div className="border-t border-border bg-gradient-to-b from-accent-light/60 to-transparent px-4 py-4 sm:px-5">
      <div className="flex items-start gap-3">
        <Mascot pose={busy ? "think" : "read"} className="h-14 w-14 shrink-0" float={busy} />
        <div className="min-w-0 flex-1">
          <div className="flex items-center justify-between gap-2">
            <p className="text-sm font-semibold text-text-primary">Pip is on this one with you</p>
            <button onClick={onClose} className="rounded p-1 text-text-muted hover:bg-surface-alt hover:text-text-primary" aria-label="Close Pip">
              <X className="h-4 w-4" />
            </button>
          </div>
          <p className="text-xs text-text-muted">Start small. Each step gives a bit more help, so you still do the thinking.</p>

          <div className="mt-3 flex flex-wrap gap-2">
            {[
              ["hint", "Just a nudge", "Give me a hint for this question."],
              ["steps", "Walk me through it", "Walk me through this question step by step."],
              ["full", "Show the full solution", "Show me the full worked solution."],
            ].map(([mode, text, label]) => (
              <button
                key={mode}
                disabled={busy}
                onClick={() => ask(mode as "hint" | "steps" | "full", label)}
                className="rounded-full border border-accent/30 bg-surface px-3 py-1.5 text-xs font-medium text-accent transition hover:bg-accent hover:text-white disabled:opacity-50"
              >
                {text}
              </button>
            ))}
          </div>

          {msgs.length > 0 && (
            <div className="mt-3 max-h-[26rem] space-y-2 overflow-y-auto pr-1">
              {msgs.map((m, i) =>
                m.role === "user" ? (
                  <div key={i} className="flex justify-end">
                    <p className="max-w-[85%] rounded-2xl rounded-br-sm bg-accent px-3 py-1.5 text-sm text-white">{m.content}</p>
                  </div>
                ) : (
                  <div key={i} className="max-w-[95%] rounded-2xl rounded-bl-sm border border-border bg-surface px-3.5 py-2.5 text-sm leading-relaxed text-text-body">
                    {m.content ? <RichText text={m.content} /> : <span className="text-text-muted">Pip is thinking…</span>}
                  </div>
                )
              )}
              <div ref={endRef} />
            </div>
          )}

          <form
            className="mt-3 flex gap-2"
            onSubmit={(e) => {
              e.preventDefault();
              const t = input.trim();
              if (!t) return;
              setInput("");
              ask("ask", t, t);
            }}
          >
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask Pip about this question"
              maxLength={500}
              className="min-w-0 flex-1 rounded-full border border-border bg-surface px-4 py-2 text-sm outline-none focus:border-accent"
              aria-label="Ask Pip a follow-up"
            />
            <button disabled={busy || !input.trim()} className="grid h-9 w-9 place-items-center rounded-full bg-accent text-white disabled:opacity-40" aria-label="Send">
              <Send className="h-4 w-4" />
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}


/* ---------- Pip's marking ---------- */

interface CheckOut {
  result: {
    criteriaMarks: Record<string, { awarded: number; max: number }>;
    total: number;
    summary: string;
    strengths: string[];
    improvements: string[];
    points: { ref: string; earned: boolean; comment: string }[];
  };
  level: { name: string; index: number; score: number; leveledUp: boolean } | null;
}

function CheckResult({ out, subject, max }: { out: CheckOut; subject: string; max: number }) {
  const r = out.result;
  const names = criteriaNames(subject);
  const full = r.total >= max;
  const ratio = max ? r.total / max : 0;
  return (
    <div className={cn("space-y-3 rounded-lg border p-4", full ? "border-emerald-500/50 bg-emerald-500/10" : ratio >= 0.5 ? "border-amber-400/50 bg-amber-400/10" : "border-rose-400/50 bg-rose-400/10")} aria-live="polite">
      <div className="flex flex-wrap items-center gap-3">
        <Mascot pose={full ? "cheer" : "read"} className="h-12 w-12 shrink-0" />
        <div className="min-w-0 flex-1">
          <p className="text-lg font-semibold text-text-primary">
            {r.total} <span className="font-normal text-text-muted">/ {max} marks</span>
          </p>
          {r.summary && <p className="text-sm text-text-body">{r.summary}</p>}
        </div>
      </div>

      <div className="flex flex-wrap gap-2">
        {Object.entries(r.criteriaMarks).map(([k, v]) => (
          <span key={k} className={cn("inline-flex items-center gap-1.5 rounded-md px-2.5 py-1 text-xs font-medium", CRIT_TONE[k])} title={names[k]}>
            <b>{k}</b> {names[k]} <span className="font-mono">{v.awarded}/{v.max}</span>
          </span>
        ))}
      </div>

      {r.points.length > 0 && (
        <ul className="space-y-1">
          {r.points.map((p, i) => (
            <li key={i} className="flex items-start gap-2 text-sm text-text-body">
              <span className={cn("mt-0.5 grid h-4 w-4 shrink-0 place-items-center rounded-full text-white", p.earned ? "bg-emerald-500" : "bg-rose-500")}>
                {p.earned ? <Check className="h-3 w-3" /> : <X className="h-3 w-3" />}
              </span>
              <span><b className="font-mono text-xs">{p.ref}</b> {p.comment}</span>
            </li>
          ))}
        </ul>
      )}

      {(r.strengths.length > 0 || r.improvements.length > 0) && (
        <div className="grid gap-3 sm:grid-cols-2">
          {r.strengths.length > 0 && (
            <div>
              <p className="mb-1 text-xs font-semibold uppercase tracking-wide text-emerald-700 dark:text-emerald-300">Went well</p>
              <ul className="list-inside list-disc space-y-0.5 text-sm text-text-body">{r.strengths.map((t, i) => <li key={i}>{t}</li>)}</ul>
            </div>
          )}
          {r.improvements.length > 0 && (
            <div>
              <p className="mb-1 text-xs font-semibold uppercase tracking-wide text-amber-700 dark:text-amber-300">To improve</p>
              <ul className="list-inside list-disc space-y-0.5 text-sm text-text-body">{r.improvements.map((t, i) => <li key={i}>{t}</li>)}</ul>
            </div>
          )}
        </div>
      )}

      {out.level && (
        <p className="text-sm text-text-body">
          {out.level.leveledUp ? <b className="text-text-primary">You climbed to {out.level.name}! </b> : <>Your level: <b className="text-text-primary">{out.level.name}</b>. </>}
          <Link href="/student/diagnostic" className="font-medium text-accent underline underline-offset-2">See your diagnostics</Link>
        </p>
      )}
    </div>
  );
}

/* ---------- the sheet: one question ---------- */

function Tool({
  label, on, onClick, children, tone, text,
}: { label: string; on?: boolean; onClick: () => void; children: React.ReactNode; tone?: string; text?: string }) {
  return (
    <button
      type="button"
      onClick={onClick}
      aria-label={label}
      aria-pressed={on}
      title={label}
      className={cn(
        "flex h-11 items-center justify-center gap-1.5 rounded-lg border px-2 text-sm font-medium transition sm:h-9 sm:px-3",
        on ? tone ?? "border-accent bg-accent-light text-accent" : "border-border bg-surface text-text-body hover:bg-surface-alt hover:text-text-primary"
      )}
    >
      {children}
      {text && <span className="hidden sm:inline">{text}</span>}
    </button>
  );
}

function QuestionCard({
  q, n, status, bookmarked, flagged, onStatus, onBookmark, onFlag, onLocked, onChecked,
}: {
  q: Q; n: number; status?: Status; bookmarked: boolean; flagged: boolean;
  onStatus: (s: Status) => void; onBookmark: () => void; onFlag: () => void; onLocked: () => void;
  onChecked: (q: Q, total: number) => void;
}) {
  const c = q.content ?? {};
  const options = Array.isArray(c.options) ? c.options : [];
  const [showAns, setShowAns] = useState(false);
  const [pip, setPip] = useState(false);
  const [picked, setPicked] = useState<number | null>(null);
  const answerLetter = String(c.answer ?? "").trim().toUpperCase();
  const boxRef = useRef<AnswerBoxHandle>(null);
  const [draft, setDraft] = useState("");
  const [checking, setChecking] = useState(false);
  const [checked, setChecked] = useState<CheckOut | null>(null);
  const [checkErr, setCheckErr] = useState<string | null>(null);
  const openedAt = useRef(Date.now());

  const check = async () => {
    setCheckErr(null);
    setChecking(true);
    try {
      const res = await fetch("/api/student/check-answer", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          questionId: q.id,
          ...(q.qType === "MCQ" ? { pickedIndex: picked ?? undefined } : { answer: draft }),
          timeSpentSec: Math.min(36000, Math.round((Date.now() - openedAt.current) / 1000)),
        }),
      });
      const body = (await res.json().catch(() => ({}))) as Partial<CheckOut> & { error?: string; paywalled?: boolean };
      if (!res.ok || !body.result) {
        if (body.paywalled) onLocked();
        throw new Error(body.error ?? "Pip could not check that just now.");
      }
      setChecked(body as CheckOut);
      onChecked(q, body.result.total);
    } catch (e) {
      setCheckErr(e instanceof Error ? e.message : "Something went wrong.");
    } finally {
      setChecking(false);
    }
  };
  const canCheck = q.qType === "MCQ" ? picked !== null : draft.trim().length > 0;
  const path = [q.unit.subject.name, q.unit.title, c.subtopic].filter(Boolean).join("  ›  ");

  return (
    <li data-qcard>
      <article className={cn("no-glass relative overflow-hidden rounded-2xl border bg-surface", flagged ? "border-amber-400/70" : "border-border")}>
        {/* status edge */}
        <span aria-hidden className={cn("absolute inset-y-0 left-0 w-1 transition-colors", status === "done" ? "bg-emerald-500" : status === "wrong" ? "bg-rose-500" : "bg-transparent")} />

        {/* head: number, where it sits in the syllabus, what it is worth */}
        <header className="flex items-start gap-3 px-3 pb-1 pt-3 sm:gap-5 sm:px-6 sm:pt-5">
          <div className="w-9 shrink-0 sm:w-14">
            <p className="font-display text-3xl leading-none tabular-nums text-text-primary sm:text-5xl">{n}</p>
            {status && <p className={cn("mt-1.5 text-xs font-medium", status === "done" ? "text-emerald-600 dark:text-emerald-400" : "text-rose-600 dark:text-rose-400")}>{status === "done" ? "Got it" : "Revisit"}</p>}
          </div>
          <div className="min-w-0 flex-1">
            <p className="truncate text-xs text-text-muted" title={path}>{path}</p>
            <div className="mt-2 flex flex-wrap items-center gap-x-4 gap-y-1.5">
              <Altitude d={q.difficulty} />
              <span className="text-xs font-medium text-text-body">{TYPE_LABEL[q.qType]}</span>
              {q.maxMarks > 0 && <span className="font-mono text-xs text-text-body">{q.maxMarks} {q.maxMarks === 1 ? "mark" : "marks"}</span>}
              {c.calculator && <span className="text-xs text-text-muted">Calculator allowed</span>}
            </div>
          </div>
        </header>

        {pip && !q.locked && <PipPanel q={q} onClose={() => setPip(false)} />}

        {/* body */}
        <div className="space-y-3 px-3 pb-4 pt-2 sm:space-y-4 sm:pl-[6.25rem] sm:pr-6 sm:pt-3">
          {q.locked ? (
            <button onClick={onLocked} className="flex w-full items-center gap-2 rounded-lg border border-dashed border-border p-4 text-left text-sm text-text-muted">
              <Lock className="h-4 w-4" /> Premium question. Unlock to practise and ask Pip.
            </button>
          ) : (
            <>
              <CriteriaBar subject={q.unit.subject.name} criteria={c.criteria} total={q.maxMarks} />
              {c.text ? <Body text={c.text} /> : <p className="text-sm text-text-muted">Question body unavailable.</p>}

              {q.qType === "MCQ" && options.length > 0 && (
                <ul className="space-y-2">
                  {options.map((o, i) => {
                    const letter = String.fromCharCode(65 + i);
                    const isAns = showAns && (answerLetter === letter || o.trim().toUpperCase().startsWith(answerLetter + "."));
                    const isWrongPick = showAns && picked === i && !isAns;
                    return (
                      <li key={i}>
                        <button
                          onClick={() => setPicked(i)}
                          aria-pressed={picked === i}
                          className={cn(
                            "flex w-full items-start gap-3 rounded-xl border px-3 py-2.5 text-left text-sm transition",
                            isAns ? "border-emerald-500 bg-emerald-500/10 text-text-primary" : isWrongPick ? "border-rose-500 bg-rose-500/10 text-text-primary" : picked === i ? "border-accent bg-accent-light text-text-primary" : "border-border hover:bg-surface-alt"
                          )}
                        >
                          <span className={cn("mt-px grid h-6 w-6 shrink-0 place-items-center rounded-full border text-xs font-semibold", picked === i || isAns ? "border-current" : "border-border text-text-muted")}>{letter}</span>
                          <span className="min-w-0 flex-1 pt-0.5">{o.replace(/^[A-Z][.)]\s+/, "")}</span>
                        </button>
                      </li>
                    );
                  })}
                </ul>
              )}

              {q.qType !== "MCQ" && <AnswerBox ref={boxRef} storageKey={q.id} onChange={setDraft} minHeight={q.maxMarks >= 20 ? 380 : q.qType === "STRUCTURED" ? 190 : 130} />}

              {checkErr && <p className="text-sm text-error">{checkErr}</p>}
              {checked && <CheckResult out={checked} subject={q.unit.subject.name} max={q.maxMarks} />}

              {showAns && (
                <div className="space-y-3 rounded-xl border border-border bg-surface-alt p-4">
                  {c.answer && (
                    <p className="text-sm text-text-primary">
                      <span className="mr-2 text-xs font-semibold uppercase tracking-wide text-text-muted">Answer</span>
                      {c.answer}
                    </p>
                  )}
                  {c.markScheme && (
                    <div>
                      <p className="mb-1.5 text-xs font-semibold uppercase tracking-wide text-text-muted">Mark scheme</p>
                      <MarkScheme text={c.markScheme} />
                    </div>
                  )}
                  {c.explanation && <p className="text-sm text-text-body">{c.explanation}</p>}
                  <div className="flex flex-wrap gap-3 text-sm">
                    {q.markSchemeUrl && <a className="text-accent underline" href={q.markSchemeUrl} target="_blank" rel="noreferrer">Mark scheme file</a>}
                    {q.videoSolutionUrl && <a className="text-accent underline" href={q.videoSolutionUrl} target="_blank" rel="noreferrer">Video solution</a>}
                    <button onClick={() => setPip(true)} className="font-medium text-accent underline">Still stuck? Ask Pip to explain</button>
                  </div>
                </div>
              )}
            </>
          )}
        </div>

        {/* working bar: mark it, get help, keep it */}
        <footer className="border-t border-border bg-surface-alt/50 px-2.5 py-2.5 sm:px-3 sm:py-3 sm:pl-[6.25rem] sm:pr-5">
          <div className="flex flex-col gap-2 sm:flex-row sm:items-center">
            {!q.locked && (
              <button
                type="button"
                onClick={check}
                disabled={!canCheck || checking}
                className="inline-flex h-11 w-full items-center justify-center gap-2 rounded-lg bg-accent px-4 text-sm font-semibold text-white shadow-sm transition hover:bg-accent/90 disabled:opacity-45 sm:h-10 sm:w-auto"
              >
                <Mascot pose={checking ? "think" : "wave"} className="h-6 w-6" float={checking} />
                {checking ? "Pip is marking…" : checked ? "Check again" : "Check answer"}
              </button>
            )}
            <div className="grid grid-cols-6 gap-1.5 sm:ml-auto sm:flex sm:items-center">
              <Tool label="Ask Pip" on={pip} text="Pip" onClick={() => (q.locked ? onLocked() : setPip((v) => !v))}>
                <Mascot pose="wave" className="h-6 w-6" />
              </Tool>
              <Tool label={showAns ? "Hide answer and mark scheme" : "Show answer and mark scheme"} on={showAns} text="Answer" onClick={() => (q.locked ? onLocked() : setShowAns((v) => !v))}>
                <Eye className="h-4 w-4" />
              </Tool>
              <Tool label="Bookmark" on={bookmarked} onClick={onBookmark}><Bookmark className="h-4 w-4" /></Tool>
              <Tool label="Flag for review" on={flagged} onClick={onFlag} tone="border-amber-400 bg-amber-400/15 text-amber-600 dark:text-amber-300"><Flag className="h-4 w-4" /></Tool>
              <Tool label="I got it right" on={status === "done"} onClick={() => onStatus("done")} tone="border-emerald-500 bg-emerald-500/15 text-emerald-600 dark:text-emerald-300"><Check className="h-4 w-4" /></Tool>
              <Tool label="I got it wrong" on={status === "wrong"} onClick={() => onStatus("wrong")} tone="border-rose-500 bg-rose-500/15 text-rose-600 dark:text-rose-300"><X className="h-4 w-4" /></Tool>
            </div>
          </div>
          {!q.locked && <p className="mt-2 text-xs text-text-muted">{q.qType === "MCQ" ? "Pick an option, then check." : "Pip marks your method and answer against the mark scheme."}</p>}
        </footer>
      </article>
    </li>
  );
}

/* ---------- page ---------- */

const FORMATS: [string, string][] = [["", "All tasks"], ["SAQ", "Short answers (SAQ)"], ["COMPARE", "Compare and contrast (20)"], ["LITERARY", "Literary text (20)"], ["NONLITERARY", "Non-literary text (30)"], ["SKILLS", "Skills practice"]];
const TYPES: [string, string][] = [["", "Any"], ["MCQ", "Multiple choice"], ["SHORT", "Short answer"], ["STRUCTURED", "Structured"]];
const SHOW: [StatusFilter, string][] = [["all", "Everything"], ["todo", "Not done"], ["bookmarked", "Bookmarked"], ["flagged", "Flagged"]];

export default function QuestionBankPage() {
  const [subjects, setSubjects] = useState<Subject[] | null>(null);
  const [subjectId, setSubjectId] = useState("");
  const [unitId, setUnitId] = useState("");
  const [difficulty, setDifficulty] = useState("");
  const [type, setType] = useState("");
  const [format, setFormat] = useState("");
  const [statusFilter, setStatusFilter] = useState<StatusFilter>("all");
  const [search, setSearch] = useState("");
  const [all, setAll] = useState<Q[] | null>(null);
  const [unitList, setUnitList] = useState<[string, string][]>([]);
  const [unitCounts, setUnitCounts] = useState<Record<string, number>>({});
  const [subjectCounts, setSubjectCounts] = useState<Record<string, number>>({});
  const [limit, setLimit] = useState(PAGE);
  const [statuses, setStatuses] = useState<Record<string, Status>>({});
  const [bm, setBm] = useState<string[]>([]);
  const [flags, setFlags] = useState<string[]>([]);
  const [sheet, setSheet] = useState(false);
  // the floating filter panel on large screens can be tucked away; the choice is remembered
  const [panelOpen, setPanelOpen] = useState(true);
  useEffect(() => { try { if (localStorage.getItem("atlas-qb-panel") === "0") setPanelOpen(false); } catch {} }, []);
  const togglePanel = () => setPanelOpen((o) => { const n = !o; try { localStorage.setItem("atlas-qb-panel", n ? "1" : "0"); } catch {} return n; });
  const showPaywall = usePaywall((s) => s.show);

  useEffect(() => {
    const qs = new URLSearchParams(window.location.search);
    setSearch(qs.get("q") ?? "");
    const sub = qs.get("subject");
    if (sub) setSubjectId(sub);
    const un = qs.get("unit");
    if (un) setUnitId(un);
    try {
      const s = JSON.parse(localStorage.getItem(STORE) || "{}");
      setStatuses(s.statuses ?? {});
      setBm(s.bm ?? []);
      setFlags(s.flags ?? []);
    } catch {}
  }, []);
  const saved = useRef(false);
  useEffect(() => {
    if (!saved.current) { saved.current = true; return; }
    try { localStorage.setItem(STORE, JSON.stringify({ statuses, bm, flags })); } catch {}
  }, [statuses, bm, flags]);

  /* Only the subjects on the student's profile exist in the question bank. */
  useEffect(() => {
    fetch("/api/student/profile", { cache: "no-store" })
      .then((r) => r.json())
      .then((d: { profile?: { selectedSubjects?: { subject: Subject }[] } }) => {
        const list = (d.profile?.selectedSubjects ?? []).map((s) => s.subject).filter((s) => !isArtsSubject(s.name)).sort((a, b) => a.name.localeCompare(b.name));
        setSubjects(list);
        setSubjectId((cur) => (cur && !list.some((s) => s.id === cur) ? "" : cur));
      })
      .catch(() => setSubjects([]));
  }, []);

  const [total, setTotal] = useState(0);
  const [more, setMore] = useState(false);
  const [dq, setDq] = useState("");
  useEffect(() => { const t = setTimeout(() => setDq(search.trim()), 350); return () => clearTimeout(t); }, [search]);

  const buildParams = (offset: number) => {
    const p = new URLSearchParams();
    if (subjectId) p.set("subjectId", subjectId);
    if (unitId) p.set("unitId", unitId);
    if (difficulty) p.set("difficulty", difficulty);
    if (type) p.set("type", type);
    if (format) p.set("format", format);
    if (dq) p.set("q", dq);
    p.set("offset", String(offset));
    p.set("limit", "100");
    return p;
  };

  useEffect(() => {
    setAll(null);
    setLimit(PAGE);
    let stale = false;
    fetch(`/api/content/question-bank?${buildParams(0)}`, { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then((d: { questions: Q[]; units?: [string, string][]; total?: number; unitCounts?: Record<string, number>; subjectCounts?: Record<string, number> }) => {
        if (stale) return;
        setAll(d.questions ?? []);
        setTotal(d.total ?? (d.questions ?? []).length);
        setUnitList(d.units ?? []);
        if (d.unitCounts) setUnitCounts(d.unitCounts);
        if (d.subjectCounts) setSubjectCounts(d.subjectCounts);
      })
      .catch(() => { if (!stale) setAll([]); });
    return () => { stale = true; };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [subjectId, unitId, difficulty, type, format, dq]);

  const loadMore = async () => {
    if (!all || more) return;
    setMore(true);
    try {
      const r = await fetch(`/api/content/question-bank?${buildParams(all.length)}`, { cache: "no-store" });
      const d: { questions: Q[] } = await r.json();
      setAll((cur) => [...(cur ?? []), ...(d.questions ?? [])]);
    } catch {}
    setMore(false);
  };

  const units = unitList;
  const isLang = /language and literature/i.test((subjects ?? []).find((x) => x.id === subjectId)?.name ?? "");
  useEffect(() => { if (!isLang && format) setFormat(""); }, [isLang, format]);

  /* Phone / tablet strip: the subject tabs tuck away while you scroll down and return the moment you scroll up. */
  const [tabsHidden, setTabsHidden] = useState(false);
  useEffect(() => {
    let last = window.scrollY;
    const on = () => {
      const y = window.scrollY;
      if (y < 90) setTabsHidden(false);
      else if (y > last + 10) setTabsHidden(true);
      else if (y < last - 10) setTabsHidden(false);
      last = y;
    };
    window.addEventListener("scroll", on, { passive: true });
    return () => window.removeEventListener("scroll", on);
  }, []);

  /* The filter sheet (phones and tablets) locks page scroll while open and closes on Escape. */
  useEffect(() => {
    if (!sheet) return;
    const release = lockScroll();
    document.documentElement.setAttribute("data-sheet-open", "");
    const onKey = (e: KeyboardEvent) => { if (e.key === "Escape") setSheet(false); };
    window.addEventListener("keydown", onKey);
    return () => { release(); document.documentElement.removeAttribute("data-sheet-open"); window.removeEventListener("keydown", onKey); };
  }, [sheet]);
  useEffect(() => {
    // leaving the phone/tablet layout (rotation, resize) must never leave the sheet open
    const mq = window.matchMedia("(min-width: 1024px)");
    const on = () => { if (mq.matches) setSheet(false); };
    mq.addEventListener("change", on);
    return () => mq.removeEventListener("change", on);
  }, []);

  /* Bookmarked / flagged questions load by id, so they show immediately whether or not their page of results has been loaded. */
  const [idMap, setIdMap] = useState<Record<string, Q>>({});
  const [idLoading, setIdLoading] = useState(false);
  const idFilter = statusFilter === "bookmarked" ? bm : statusFilter === "flagged" ? flags : null;
  const idKey = idFilter ? [...idFilter].sort().join(",") : "";
  useEffect(() => {
    if (!idFilter || !idFilter.length) return;
    const known = new Set([...Object.keys(idMap), ...(all ?? []).map((q) => q.id)]);
    const missing = idFilter.filter((id) => !known.has(id));
    if (!missing.length) return;
    let stale = false;
    setIdLoading(true);
    fetch(`/api/content/question-bank?ids=${encodeURIComponent(missing.join(","))}&limit=300`, { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then((d: { questions: Q[] }) => {
        if (stale) return;
        setIdMap((m) => ({ ...m, ...Object.fromEntries((d.questions ?? []).map((q) => [q.id, q])) }));
      })
      .catch(() => {})
      .finally(() => !stale && setIdLoading(false));
    return () => { stale = true; };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [statusFilter, idKey, all]);

  const shown = useMemo(() => {
    const s = search.trim().toLowerCase();
    const allMap = new Map((all ?? []).map((q) => [q.id, q]));
    const source: Q[] = idFilter
      ? idFilter
          .map((id) => idMap[id] ?? allMap.get(id))
          .filter((q): q is Q => !!q && (!subjectId || q.unit.subject.id === subjectId) && (!difficulty || q.difficulty === difficulty) && (!type || q.qType === type))
      : all ?? [];
    return source.filter(
      (q) =>
        (!unitId || q.unit.id === unitId) &&
        (!s || q.title.toLowerCase().includes(s) || (q.content?.text ?? "").toLowerCase().includes(s)) &&
        (statusFilter === "all" ||
          (statusFilter === "todo" && !statuses[q.id]) ||
          (statusFilter === "bookmarked" && bm.includes(q.id)) ||
          (statusFilter === "flagged" && flags.includes(q.id)))
    );
  }, [all, idMap, idFilter, subjectId, difficulty, type, unitId, search, statusFilter, statuses, bm, flags]);

  const doneCount = (all ?? []).filter((q) => statuses[q.id] === "done").length;
  const pct = total ? Math.min(100, (doneCount / total) * 100) : 0;
  /* the true number of matches while nothing is filtered client-side; otherwise what is loaded and matching */
  const countShown = statusFilter === "all" && all !== null ? Math.max(total, shown.length) : shown.length;
  const revisit = Object.values(statuses).filter((s) => s === "wrong").length;

  const setStatus = (q: Q, s: Status) => {
    setStatuses((m) => {
      const next = { ...m };
      if (next[q.id] === s) delete next[q.id];
      else next[q.id] = s;
      return next;
    });
    if (statuses[q.id] !== s) {
      fetch("/api/student/attempts", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ questionId: q.id, isCorrect: s === "done" }),
      }).catch(() => {});
    }
  };
  const toggle = (set: React.Dispatch<React.SetStateAction<string[]>>, id: string) =>
    set((l) => (l.includes(id) ? l.filter((x) => x !== id) : [...l, id]));

  const pickSubject = (id: string) => { setSubjectId(id); setUnitId(""); };
  const activeFilters = [unitId, difficulty, type, format, statusFilter !== "all" ? statusFilter : ""].filter(Boolean).length;
  const resetFilters = () => { setUnitId(""); setDifficulty(""); setType(""); setFormat(""); setStatusFilter("all"); };
  const subj = subjects?.find((s) => s.id === subjectId);
  const unitName = units.find(([id]) => id === unitId)?.[1];
  const everything = Object.values(subjectCounts).reduce((a, b) => a + b, 0);

  const chip = (active: boolean) =>
    cn("min-h-[36px] rounded-full border px-3 py-1.5 text-[13px] font-medium transition", active ? "border-accent bg-accent text-white" : "border-border bg-surface text-text-body hover:bg-surface-alt");

  const searchBox = (
    <div className="relative min-w-0 flex-1">
      <Search className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-text-muted" aria-hidden />
      <input
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        placeholder="Search questions"
        aria-label="Search questions"
        className="h-11 w-full rounded-xl border border-border bg-surface pl-9 pr-3 text-sm outline-none transition focus:border-accent sm:h-10"
      />
    </div>
  );

  const subjectDot = (s: Subject) => <span className="h-2.5 w-2.5 shrink-0 rounded-full ring-1 ring-text-muted/30" style={{ background: subjectColor(s.color) }} aria-hidden />;

  /* Left column on desktop and tablet landscape; the same pieces fill the sheet on phones and tablet portrait. */
  const controls = (inSheet: boolean) => (
    <div className="space-y-6">
      {!inSheet && (
        <section aria-labelledby="qb-subj">
          <h2 id="qb-subj" className="mb-2 px-2.5 font-sans text-xs font-medium text-text-muted">Your subjects</h2>
          <ul className="space-y-0.5">
            <li>
              <button type="button" onClick={() => pickSubject("")} aria-pressed={!subjectId} className={cn("flex min-h-[40px] w-full items-center gap-2.5 rounded-lg px-2.5 py-2 text-left text-sm transition", !subjectId ? "bg-accent-light font-medium text-text-primary" : "text-text-body hover:bg-surface-alt")}>
                <span className="min-w-0 flex-1 truncate">All my subjects</span>
                <span className="font-mono text-xs text-text-muted">{everything}</span>
              </button>
            </li>
            {(subjects ?? []).map((s) => (
              <li key={s.id}>
                <button type="button" onClick={() => pickSubject(s.id)} aria-pressed={subjectId === s.id} className={cn("flex min-h-[40px] w-full items-center gap-2.5 rounded-lg px-2.5 py-2 text-left text-sm transition", subjectId === s.id ? "bg-accent-light font-medium text-text-primary" : "text-text-body hover:bg-surface-alt")}>
                  {subjectDot(s)}
                  <span className="min-w-0 flex-1 truncate">{s.name}</span>
                  <span className="font-mono text-xs text-text-muted">{subjectCounts[s.id] ?? 0}</span>
                </button>
              </li>
            ))}
          </ul>
          <Link href="/student/profile" className="mt-1 block px-2.5 py-1.5 text-xs text-text-muted hover:text-accent">Add or remove subjects</Link>
        </section>
      )}

      {inSheet && (
        <section aria-labelledby="qb-subj-s">
          <h2 id="qb-subj-s" className="mb-2 font-sans text-xs font-medium text-text-muted">Subject</h2>
          <div className="flex flex-wrap gap-1.5">
            <button type="button" className={chip(!subjectId)} onClick={() => pickSubject("")}>All my subjects</button>
            {(subjects ?? []).map((s) => (
              <button key={s.id} type="button" className={chip(subjectId === s.id)} onClick={() => pickSubject(s.id)}>{s.name}</button>
            ))}
          </div>
        </section>
      )}

      {subjectId && units.length > 0 && (
        <section aria-labelledby={inSheet ? "qb-topic-s" : "qb-topic"}>
          <h2 id={inSheet ? "qb-topic-s" : "qb-topic"} className={cn("mb-2 font-sans text-xs font-medium text-text-muted", !inSheet && "px-2.5")}>Topic</h2>
          <ul className={cn("space-y-0.5 overflow-y-auto pr-1 [scrollbar-width:thin]", inSheet ? "max-h-56" : "max-h-72")}>
            <li>
              <button type="button" onClick={() => setUnitId("")} aria-pressed={!unitId} className={cn("flex min-h-[40px] w-full items-center gap-2 rounded-lg px-2.5 py-2 text-left text-sm transition", !unitId ? "bg-accent-light font-medium text-text-primary" : "text-text-body hover:bg-surface-alt")}>
                <span className="min-w-0 flex-1 truncate">All topics</span>
                <span className="font-mono text-xs text-text-muted">{subjectCounts[subjectId] ?? 0}</span>
              </button>
            </li>
            {units.map(([id, t]) => (
              <li key={id}>
                <button type="button" onClick={() => setUnitId(id)} aria-pressed={unitId === id} className={cn("flex min-h-[40px] w-full items-center gap-2 rounded-lg px-2.5 py-2 text-left text-sm transition", unitId === id ? "bg-accent-light font-medium text-text-primary" : "text-text-body hover:bg-surface-alt")}>
                  <span className="min-w-0 flex-1 truncate">{t}</span>
                  <span className="font-mono text-xs text-text-muted">{unitCounts[id] ?? 0}</span>
                </button>
              </li>
            ))}
          </ul>
        </section>
      )}

      <section aria-labelledby={inSheet ? "qb-diff-s" : "qb-diff"}>
        <h2 id={inSheet ? "qb-diff-s" : "qb-diff"} className={cn("mb-2 font-sans text-xs font-medium text-text-muted", !inSheet && "px-2.5")}>Difficulty</h2>
        <div className="grid grid-cols-4 gap-1 rounded-xl border border-border bg-surface-alt/60 p-1" role="group" aria-label="Difficulty">
          {[["", "Any"], ["EASY", "Easy"], ["MEDIUM", "Medium"], ["HARD", "Hard"]].map(([k, l]) => (
            <button key={k} type="button" aria-pressed={difficulty === k} onClick={() => setDifficulty(k)} className={cn("min-h-[40px] rounded-lg px-1 text-[13px] font-medium transition", difficulty === k ? "bg-surface text-text-primary shadow-sm ring-1 ring-border" : "text-text-muted hover:text-text-primary")}>
              {l}
            </button>
          ))}
        </div>
      </section>

      {isLang && (
        <section aria-labelledby={inSheet ? "qb-fmt-s" : "qb-fmt"}>
          <h2 id={inSheet ? "qb-fmt-s" : "qb-fmt"} className={cn("mb-2 font-sans text-xs font-medium text-text-muted", !inSheet && "px-2.5")}>Exam task</h2>
          <div className={cn("flex flex-wrap gap-1.5", !inSheet && "px-1")}>
            {FORMATS.map(([k, l]) => (<button key={k} type="button" className={chip(format === k)} aria-pressed={format === k} onClick={() => setFormat(k)}>{l}</button>))}
          </div>
        </section>
      )}

      <section aria-labelledby={inSheet ? "qb-type-s" : "qb-type"}>
        <h2 id={inSheet ? "qb-type-s" : "qb-type"} className={cn("mb-2 font-sans text-xs font-medium text-text-muted", !inSheet && "px-2.5")}>Question type</h2>
        <div className={cn("flex flex-wrap gap-1.5", !inSheet && "px-1")}>
          {TYPES.map(([k, l]) => (<button key={k} type="button" className={chip(type === k)} aria-pressed={type === k} onClick={() => setType(k)}>{l}</button>))}
        </div>
      </section>

      <section aria-labelledby={inSheet ? "qb-show-s" : "qb-show"}>
        <h2 id={inSheet ? "qb-show-s" : "qb-show"} className={cn("mb-2 font-sans text-xs font-medium text-text-muted", !inSheet && "px-2.5")}>Show</h2>
        <div className={cn("flex flex-wrap gap-1.5", !inSheet && "px-1")}>
          {SHOW.map(([k, l]) => (<button key={k} type="button" className={chip(statusFilter === k)} aria-pressed={statusFilter === k} onClick={() => setStatusFilter(k)}>{l}</button>))}
        </div>
      </section>

      {activeFilters > 0 && (
        <button type="button" onClick={resetFilters} className={cn("text-sm font-medium text-accent hover:underline", !inSheet && "px-2.5")}>Clear filters</button>
      )}
    </div>
  );

  const practiceCompact = (
    <Link href="/student/practice-test" className="no-glass group flex h-11 items-center gap-2.5 rounded-xl border border-accent/30 bg-accent-light/50 px-3 transition hover:border-accent/60">
      <Mascot pose="think" className="h-7 w-7 shrink-0" />
      <span className="min-w-0 flex-1 truncate text-sm"><b className="font-semibold text-text-primary">Practice test</b> <span className="text-text-muted">· timed, 100 marks</span></span>
      <ArrowRight className="h-4 w-4 shrink-0 text-accent" aria-hidden />
    </Link>
  );
  const practice = (
    <Link href="/student/practice-test" className="no-glass group flex items-center gap-3 rounded-xl border border-accent/30 bg-accent-light/50 p-3 transition hover:border-accent/60">
      <Mascot pose="think" className="h-10 w-10 shrink-0" />
      <span className="min-w-0 flex-1">
        <span className="block text-sm font-semibold text-text-primary">Practice test</span>
        <span className="block text-xs leading-snug text-text-body">Timed, 100 marks, built from your weak points.</span>
      </span>
      <ArrowRight className="h-4 w-4 shrink-0 text-accent transition group-hover:translate-x-0.5" aria-hidden />
    </Link>
  );

  /* A student with no subjects on their profile has nothing here yet. */
  if (subjects !== null && subjects.length === 0) {
    return (
      <div>
        <h1 className="mb-6 text-2xl text-text-primary">Question bank</h1>
        <EmptyState
          title="Choose your subjects first"
          description="The question bank shows questions from the subjects on your profile. Add the ones you take and they appear here."
          action={<Link href="/student/profile" className="inline-flex h-10 items-center rounded-lg bg-accent px-4 text-sm font-semibold text-white">Choose my subjects</Link>}
        />
      </div>
    );
  }

  return (
    <div
      className={cn(
        "lg:grid lg:transition-[grid-template-columns,column-gap] lg:duration-300",
        panelOpen ? "lg:grid-cols-[17.5rem_minmax(0,1fr)] lg:gap-6 xl:grid-cols-[19rem_minmax(0,1fr)]" : "lg:grid-cols-[0rem_minmax(0,1fr)] lg:gap-0"
      )}
    >
      {/* floating liquid-glass filter panel (tablet landscape and desktop); collapses out of the way */}
      <aside className="hidden lg:block lg:self-stretch" aria-label="Question bank filters" aria-hidden={!panelOpen} {...(!panelOpen ? { inert: "" as unknown as undefined } : {})}>
        {/* the glass shell never scrolls (so its rim and rounded edge stay put); the inner column does */}
        <div
          className={cn(
            "lg sticky top-[calc(var(--portal-top)+0.75rem)] mx-auto flex max-h-[calc(100dvh-var(--portal-top)-1.5rem)] w-[calc(100%-0.5rem)] flex-col overflow-hidden rounded-3xl",
            "transition-[opacity,transform] duration-300",
            panelOpen ? "translate-x-0 opacity-100" : "pointer-events-none -translate-x-6 opacity-0"
          )}
        >
         <div className="min-h-0 flex-1 overflow-y-auto overscroll-contain px-4 pb-4 pt-3 [scrollbar-gutter:stable] [scrollbar-width:thin]">
          <div className="mb-4 flex items-start gap-2 pt-1">
            <div className="min-w-0 flex-1">
              <h1 className="text-xl text-text-primary">Question bank</h1>
              <p className="mt-0.5 truncate text-sm text-text-muted">{subj ? subj.name : "All your subjects"}</p>
            </div>
            <StreakToggle className="shrink-0" />
            <button type="button" onClick={togglePanel} aria-label="Hide filters" className="grid h-9 w-9 shrink-0 place-items-center rounded-full text-text-muted transition hover:bg-surface-alt hover:text-text-primary">
              <ChevronsLeft className="h-4 w-4" aria-hidden />
            </button>
          </div>
          <div className="space-y-5">
            {controls(false)}
            {practice}
          </div>
         </div>
        </div>
      </aside>

      <div className="min-w-0">
        {/* phone and tablet portrait: one compact strip */}
        <div className="sticky top-[var(--portal-top)] z-20 -mx-3 border-b border-border/60 bg-bg/85 px-3 backdrop-blur-md md:-mx-6 md:px-6 lg:hidden">
          <div className="grid transition-[grid-template-rows,opacity] duration-300" style={{ gridTemplateRows: tabsHidden ? "0fr" : "1fr", opacity: tabsHidden ? 0 : 1, transitionTimingFunction: "var(--lg-ease)" }}>
            <div className="min-h-0 overflow-hidden" {...(tabsHidden ? { inert: "" as unknown as undefined } : {})}>
              <div role="tablist" aria-label="Subject" className="flex gap-1.5 overflow-x-auto py-2 [scrollbar-width:none]">
                <button role="tab" aria-selected={!subjectId} onClick={() => pickSubject("")} className={cn(chip(!subjectId), "shrink-0")}>All</button>
                {(subjects ?? []).map((s) => (
                  <button key={s.id} role="tab" aria-selected={subjectId === s.id} onClick={() => pickSubject(s.id)} className={cn(chip(subjectId === s.id), "shrink-0")}>{s.name}</button>
                ))}
              </div>
            </div>
          </div>
          <div className="flex items-center gap-2 pb-2 pt-1">
            {searchBox}
            <StreakToggle className="shrink-0" />
            <button
              type="button"
              onClick={() => setSheet(true)}
              aria-haspopup="dialog"
              className="relative inline-flex h-11 shrink-0 items-center gap-2 rounded-xl border border-border bg-surface px-3.5 text-sm font-medium text-text-primary transition hover:bg-surface-alt sm:h-10"
            >
              <SlidersHorizontal className="h-4 w-4 text-accent" aria-hidden />
              Filters
              {activeFilters > 0 && <span className="grid h-5 min-w-5 place-items-center rounded-full bg-accent px-1 text-[11px] font-semibold text-white">{activeFilters}</span>}
            </button>
          </div>
        </div>

        {/* what you are looking at, and how far through it you are */}
        <header className="mb-4 mt-3 sm:mb-5 sm:mt-4 lg:mt-1">
          <div className="flex items-end gap-4">
            <div className="min-w-0 flex-1">
              <h1 className="sr-only">Question bank</h1>
              <p className="truncate text-sm text-text-body" aria-live="polite">
                <span className="font-semibold text-text-primary">{countShown}</span> {countShown === 1 ? "question" : "questions"}
                {subj ? <> in {subj.name}</> : null}
                {unitName ? <> › {unitName}</> : null}
                {activeFilters > (unitId ? 1 : 0) ? <span className="text-text-muted"> · filtered</span> : null}
              </p>
            </div>
            <button
              type="button"
              onClick={togglePanel}
              aria-expanded={panelOpen}
              className="relative hidden h-10 shrink-0 items-center gap-2 rounded-xl border border-border bg-surface px-3.5 text-sm font-medium text-text-primary transition hover:bg-surface-alt lg:inline-flex"
            >
              <SlidersHorizontal className="h-4 w-4 text-accent" aria-hidden />
              {panelOpen ? "Hide filters" : "Filters"}
              {!panelOpen && activeFilters > 0 && <span className="grid h-5 min-w-5 place-items-center rounded-full bg-accent px-1 text-[11px] font-semibold text-white">{activeFilters}</span>}
            </button>
            <div className="hidden w-72 max-w-[45%] lg:block">{searchBox}</div>
          </div>
          <div className="mt-3 flex items-center gap-3">
            <div className="h-1.5 flex-1 overflow-hidden rounded-full bg-surface-alt" role="progressbar" aria-valuemin={0} aria-valuemax={100} aria-valuenow={Math.round(pct)} aria-label="Questions completed">
              <div className="h-full rounded-full bg-accent transition-all duration-500" style={{ width: `${pct}%` }} />
            </div>
            <p className="shrink-0 text-xs text-text-muted"><span className="font-mono text-text-primary">{doneCount}</span> of {total} done{revisit > 0 ? <> · {revisit} to revisit</> : null}</p>
          </div>
          <div className="mt-3 lg:hidden">{practiceCompact}</div>
        </header>

        {all === null || (idFilter && idFilter.length > 0 && idLoading && shown.length === 0) ? (
          <LoadingSpinner />
        ) : shown.length === 0 ? (
          <EmptyState
            title="No questions match"
            description="Loosen a filter, or check back as new questions are added."
            action={activeFilters > 0 || search ? <button onClick={() => { resetFilters(); setSearch(""); }} className="text-sm font-medium text-accent hover:underline">Clear filters and search</button> : undefined}
          />
        ) : (
          <>
            <ol className="space-y-3 sm:space-y-5">
              {shown.slice(0, limit).map((q, i) => (
                <QuestionCard
                  key={q.id}
                  q={q}
                  n={i + 1}
                  status={statuses[q.id]}
                  bookmarked={bm.includes(q.id)}
                  flagged={flags.includes(q.id)}
                  onStatus={(s) => setStatus(q, s)}
                  onBookmark={() => toggle(setBm, q.id)}
                  onFlag={() => toggle(setFlags, q.id)}
                  onLocked={showPaywall}
                  onChecked={(qq, tot) =>
                    setStatuses((m) => {
                      const next = { ...m };
                      if (tot >= qq.maxMarks) next[qq.id] = "done";
                      else if (tot <= qq.maxMarks / 2) next[qq.id] = "wrong";
                      else delete next[qq.id];
                      return next;
                    })
                  }
                />
              ))}
            </ol>
            {(limit < shown.length || (!idFilter && (all?.length ?? 0) < total)) && (
              <div className="mt-8 text-center">
                <button
                  onClick={() => { if (limit + PAGE > shown.length && (all?.length ?? 0) < total) loadMore(); setLimit((l) => l + PAGE); }}
                  disabled={more}
                  className="no-glass h-11 rounded-full border border-border bg-surface px-6 text-sm font-medium hover:bg-surface-alt disabled:opacity-60"
                >
                  {more ? "Loading…" : `Show more · ${Math.max(total - limit, 0)} left`}
                </button>
              </div>
            )}
          </>
        )}
      </div>

      {/* filter sheet (phones and tablet portrait) */}
      {sheet && (
        <div className="fixed inset-0 z-[200] lg:hidden" role="dialog" aria-modal="true" aria-label="Filters">
          <button type="button" className="absolute inset-0 bg-black/45" onClick={() => setSheet(false)} aria-label="Close filters" />
          <div className="no-glass absolute inset-x-0 bottom-0 mx-auto flex max-h-[88dvh] w-full max-w-xl flex-col rounded-t-3xl border border-b-0 border-border bg-surface shadow-2xl">
            <div className="flex items-center gap-3 px-5 pb-2 pt-4">
              <span aria-hidden className="absolute left-1/2 top-2 h-1 w-10 -translate-x-1/2 rounded-full bg-border" />
              <h2 className="font-sans text-base font-semibold text-text-primary">Filters</h2>
              {activeFilters > 0 && <button type="button" onClick={resetFilters} className="text-sm font-medium text-accent">Clear</button>}
              <button type="button" onClick={() => setSheet(false)} className="ml-auto inline-flex h-10 items-center rounded-lg bg-accent px-4 text-sm font-semibold text-white">Show {countShown}</button>
            </div>
            <div className="overflow-y-auto overscroll-contain px-5 pb-[max(1.25rem,env(safe-area-inset-bottom))] pt-2">{controls(true)}</div>
          </div>
        </div>
      )}
    </div>
  );
}
