"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { ArrowLeft, ArrowRight, Check, Download, Plus, Sparkles, Trash2, Award } from "lucide-react";
import { Mascot } from "@/components/shared/mascot";
import { LoadingSpinner } from "@/components/shared/loading";
import { usePaywall } from "@/components/shared/paywall-modal";
import { Textarea } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import {
  ATL_CATEGORIES,
  EMPTY_PP,
  GLOBAL_CONTEXTS,
  PIP_QUESTIONS,
  completion,
  normalizePP,
  type PPData,
  type PPIdea,
} from "@/lib/personal-project";

type Step = "overview" | "idea" | "plan" | "skills" | "reflect";
const STEPS: { id: Step; label: string; sub: string }[] = [
  { id: "overview", label: "Overview", sub: "Where you are" },
  { id: "idea", label: "Idea", sub: "Idea, problem, product" },
  { id: "plan", label: "A · Planning", sub: "Goals, context, plan" },
  { id: "skills", label: "B · Applying skills", sub: "ATL, research, journal" },
  { id: "reflect", label: "C · Reflecting", sub: "What you learned" },
];

const uid = () => (typeof crypto !== "undefined" && "randomUUID" in crypto ? crypto.randomUUID() : Math.random().toString(36).slice(2));
const fieldCls = "w-full rounded-lg border border-border bg-surface px-3 py-2.5 text-sm text-text-primary outline-none transition placeholder:text-text-muted focus:border-accent";

/* ---------- small building blocks ---------- */

function Field({
  label, required, hint, value, onChange, rows = 3, placeholder, id,
}: { label: string; required?: boolean; hint?: string; value: string; onChange: (v: string) => void; rows?: number; placeholder?: string; id: string }) {
  return (
    <div className="space-y-1.5">
      <label htmlFor={id} className="flex items-center gap-2 text-sm font-medium text-text-primary">
        {label}
        {required && <span className="rounded bg-accent-light px-1.5 py-0.5 text-[11px] font-semibold text-accent">Required</span>}
      </label>
      {hint && <p className="text-xs leading-relaxed text-text-muted">{hint}</p>}
      <Textarea id={id} rows={rows} value={value} placeholder={placeholder} onChange={(e) => onChange(e.target.value)} className="min-h-0 text-[15px] leading-relaxed" />
    </div>
  );
}

function Sheet({ title, note, children }: { title: string; note?: string; children: React.ReactNode }) {
  return (
    <section className="no-glass space-y-5 rounded-2xl border border-border bg-surface p-4 sm:p-6">
      <div>
        <h2 className="font-sans text-base font-semibold text-text-primary">{title}</h2>
        {note && <p className="mt-1 text-sm text-text-muted">{note}</p>}
      </div>
      {children}
    </section>
  );
}

function Chip({ on, onClick, children }: { on: boolean; onClick: () => void; children: React.ReactNode }) {
  return (
    <button type="button" onClick={onClick} aria-pressed={on} className={cn("min-h-[40px] rounded-full border px-3.5 py-2 text-[13px] font-medium transition", on ? "border-accent bg-accent text-white" : "border-border bg-surface text-text-body hover:bg-surface-alt")}>
      {children}
    </button>
  );
}

/* ---------- Pip's idea finder ---------- */

function IdeaFinder({
  answers, setAnswers, ideas, onIdeas, onUse, hasIdea,
}: {
  answers: Record<string, string>; setAnswers: (a: Record<string, string>) => void; ideas: PPIdea[]; onIdeas: (i: PPIdea[]) => void; onUse: (i: PPIdea) => void; hasIdea: boolean;
}) {
  const [i, setI] = useState(0);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  const [open, setOpen] = useState(ideas.length === 0);
  const showPaywall = usePaywall((s) => s.show);
  const q = PIP_QUESTIONS[i];
  const filled = PIP_QUESTIONS.filter((x) => (answers[x.id] ?? "").trim()).length;
  const last = i === PIP_QUESTIONS.length - 1;

  const toggleOpt = (opt: string) => {
    const cur = (answers[q.id] ?? "").split(", ").filter(Boolean);
    const next = cur.includes(opt) ? cur.filter((x) => x !== opt) : [...cur, opt];
    setAnswers({ ...answers, [q.id]: next.join(", ") });
  };

  const generate = async () => {
    setErr(null);
    setBusy(true);
    try {
      const res = await fetch("/api/student/personal-project/ideas", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ answers }) });
      const b = (await res.json().catch(() => ({}))) as { ideas?: PPIdea[]; error?: string; paywalled?: boolean };
      if (!res.ok || !b.ideas) {
        if (b.paywalled) showPaywall();
        throw new Error(b.error ?? "Pip could not come up with ideas just now.");
      }
      onIdeas(b.ideas);
      setOpen(false);
    } catch (e) {
      setErr(e instanceof Error ? e.message : "Something went wrong.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="space-y-4">
      {open ? (
        <section className="no-glass rounded-2xl border border-border bg-surface p-4 sm:p-6">
          <div className="flex items-start gap-3 sm:gap-4">
            <Mascot pose={busy ? "think" : "wave"} className="h-14 w-14 shrink-0 sm:h-16 sm:w-16" float={busy} />
            <div className="min-w-0 flex-1">
              <p className="text-xs font-medium text-text-muted">Question {i + 1} of {PIP_QUESTIONS.length}</p>
              <h2 className="mt-1 font-sans text-lg font-semibold leading-snug text-text-primary">{q.q}</h2>
              <p className="mt-1 text-sm text-text-muted">{q.hint}</p>
            </div>
          </div>
          {q.options && (
            <div className="mt-4 flex flex-wrap gap-1.5">
              {q.options.map((o) => (<Chip key={o} on={(answers[q.id] ?? "").split(", ").includes(o)} onClick={() => toggleOpt(o)}>{o}</Chip>))}
            </div>
          )}
          <Textarea
            aria-label={q.q}
            rows={3}
            value={answers[q.id] ?? ""}
            onChange={(e) => setAnswers({ ...answers, [q.id]: e.target.value })}
            placeholder={q.options ? "Or say it in your own words" : "Type as much or as little as you like"}
            className="mt-4 min-h-0 text-[15px]"
          />
          <div className="mt-4 flex items-center gap-2">
            <button type="button" disabled={i === 0} onClick={() => setI(i - 1)} className="inline-flex h-11 items-center gap-1.5 rounded-lg border border-border bg-surface px-4 text-sm font-medium text-text-body transition hover:bg-surface-alt disabled:opacity-40 sm:h-10">
              <ArrowLeft className="h-4 w-4" aria-hidden /> Back
            </button>
            {!last ? (
              <button type="button" onClick={() => setI(i + 1)} className="ml-auto inline-flex h-11 items-center gap-1.5 rounded-lg bg-accent px-5 text-sm font-semibold text-white transition hover:bg-accent/90 sm:h-10">
                {(answers[q.id] ?? "").trim() ? "Next" : "Skip"} <ArrowRight className="h-4 w-4" aria-hidden />
              </button>
            ) : (
              <button type="button" disabled={busy || filled < 3} onClick={generate} className="ml-auto inline-flex h-11 items-center gap-2 rounded-lg bg-accent px-5 text-sm font-semibold text-white transition hover:bg-accent/90 disabled:opacity-50 sm:h-10">
                <Sparkles className="h-4 w-4" aria-hidden /> {busy ? "Pip is thinking…" : "Find my ideas"}
              </button>
            )}
          </div>
          {last && filled < 3 && <p className="mt-2 text-xs text-text-muted">Answer at least three questions so the ideas are about you.</p>}
          {err && <p className="mt-3 text-sm text-error">{err}</p>}
          {ideas.length > 0 && <button type="button" onClick={() => setOpen(false)} className="mt-3 text-sm font-medium text-accent hover:underline">Back to my ideas</button>}
        </section>
      ) : (
        <div className="flex flex-wrap items-center gap-3">
          <p className="text-sm text-text-body">Pip made {ideas.length} ideas from your answers.</p>
          <button type="button" onClick={() => { setOpen(true); setI(0); }} className="ml-auto inline-flex h-10 items-center gap-1.5 rounded-lg border border-border bg-surface px-3.5 text-sm font-medium text-text-body transition hover:bg-surface-alt">
            <Sparkles className="h-4 w-4 text-accent" aria-hidden /> Change my answers
          </button>
        </div>
      )}

      {!open && (
        <ul className="grid gap-3 lg:grid-cols-2">
          {ideas.map((idea, k) => (
            <li key={k} className="no-glass flex flex-col rounded-2xl border border-border bg-surface p-4 sm:p-5">
              <p className="text-xs font-medium text-accent">{idea.globalContext}</p>
              <h3 className="mt-1 font-sans text-base font-semibold text-text-primary">{idea.title}</h3>
              <p className="mt-1.5 text-sm leading-relaxed text-text-body">{idea.pitch}</p>
              <dl className="mt-3 space-y-2 text-sm">
                <div><dt className="text-xs font-medium text-text-muted">Problem it tackles</dt><dd className="text-text-body">{idea.problem}</dd></div>
                <div><dt className="text-xs font-medium text-text-muted">Product</dt><dd className="text-text-body">{idea.product}</dd></div>
                {idea.whyYou && <div><dt className="text-xs font-medium text-text-muted">Why it suits you</dt><dd className="text-text-body">{idea.whyYou}</dd></div>}
                {idea.firstSteps.length > 0 && (
                  <div>
                    <dt className="text-xs font-medium text-text-muted">First steps</dt>
                    <dd><ol className="list-inside list-decimal space-y-0.5 text-text-body">{idea.firstSteps.map((s, n) => (<li key={n}>{s}</li>))}</ol></dd>
                  </div>
                )}
              </dl>
              <button
                type="button"
                onClick={() => { if (!hasIdea || window.confirm("Replace the idea, problem, product, goals, global context and ATL skills in your planner with this one?")) onUse(idea); }}
                className="mt-4 inline-flex h-11 items-center justify-center gap-2 rounded-lg bg-accent px-4 text-sm font-semibold text-white transition hover:bg-accent/90 sm:h-10 lg:mt-auto"
              >
                <Check className="h-4 w-4" aria-hidden /> Use this idea
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

/* ---------- repeating rows ---------- */

function RowCard({ children, onRemove, label }: { children: React.ReactNode; onRemove: () => void; label: string }) {
  return (
    <li className="rounded-xl border border-border bg-surface-alt/40 p-3 sm:p-4">
      <div className="space-y-3">{children}</div>
      <button type="button" onClick={onRemove} className="mt-3 inline-flex h-9 items-center gap-1.5 rounded-lg px-2 text-xs font-medium text-text-muted transition hover:bg-surface-alt hover:text-error" aria-label={`Remove ${label}`}>
        <Trash2 className="h-3.5 w-3.5" aria-hidden /> Remove
      </button>
    </li>
  );
}
const AddBtn = ({ onClick, children }: { onClick: () => void; children: React.ReactNode }) => (
  <button type="button" onClick={onClick} className="inline-flex h-11 items-center gap-1.5 rounded-lg border border-dashed border-border px-4 text-sm font-medium text-accent transition hover:bg-accent-light sm:h-10">
    <Plus className="h-4 w-4" aria-hidden /> {children}
  </button>
);
const Mini = ({ id, label, value, onChange, rows = 2, type }: { id: string; label: string; value: string; onChange: (v: string) => void; rows?: number; type?: string }) => (
  <div className="space-y-1">
    <label htmlFor={id} className="text-xs font-medium text-text-muted">{label}</label>
    {type === "date" ? (
      <input id={id} type="date" value={value} onChange={(e) => onChange(e.target.value)} className={cn(fieldCls, "h-11 sm:h-10")} />
    ) : (
      <textarea id={id} rows={rows} value={value} onChange={(e) => onChange(e.target.value)} className={cn(fieldCls, "leading-relaxed")} />
    )}
  </div>
);

/* ---------- page ---------- */

export default function PersonalProjectPage() {
  const [data, setData] = useState<PPData | null>(null);
  const [ideas, setIdeas] = useState<PPIdea[]>([]);
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const [step, setStep] = useState<Step>("overview");
  const [save, setSave] = useState<"idle" | "saving" | "saved" | "error">("idle");
  // A failed load must never be followed by a save of the empty planner over the real one.
  const [loadErr, setLoadErr] = useState<null | "pro" | "error">(null);
  const dirty = useRef(false);
  const timer = useRef(0);
  const latest = useRef<PPData>(EMPTY_PP);
  const loadFailed = useRef(false);

  useEffect(() => {
    fetch("/api/student/personal-project", { cache: "no-store" })
      .then(async (r) => {
        if (r.ok) return r.json();
        const b = (await r.json().catch(() => ({}))) as { paywalled?: boolean };
        throw new Error(b.paywalled ? "pro" : "error");
      })
      .then((d: { project: { data: unknown; ideas: PPIdea[] | null; answers: { id: string; a: string }[] | null } }) => {
        const n = normalizePP(d.project.data);
        latest.current = n;
        setData(n);
        setIdeas(Array.isArray(d.project.ideas) ? d.project.ideas : []);
        if (Array.isArray(d.project.answers)) setAnswers(Object.fromEntries(d.project.answers.map((a) => [a.id, a.a])));
        if (new URLSearchParams(window.location.search).get("step") === "idea" || (!n.idea && !Array.isArray(d.project.ideas))) setStep(n.idea ? "overview" : "idea");
      })
      .catch((e: Error) => { loadFailed.current = true; setLoadErr(e.message === "pro" ? "pro" : "error"); if (e.message === "pro") usePaywall.getState().show("PRO"); });
  }, []);

  const flush = useCallback(async () => {
    clearTimeout(timer.current);
    if (!dirty.current || loadFailed.current) return;
    dirty.current = false;
    setSave("saving");
    try {
      const res = await fetch("/api/student/personal-project", { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ data: latest.current }), keepalive: true });
      if (!res.ok) throw new Error();
      setSave("saved");
    } catch {
      dirty.current = true;
      setSave("error");
    }
  }, []);

  const update = useCallback((patch: Partial<PPData> | ((d: PPData) => Partial<PPData>)) => {
    const cur = latest.current;
    const next = { ...cur, ...(typeof patch === "function" ? patch(cur) : patch) };
    latest.current = next;
    setData(next);
    dirty.current = true;
    setSave("idle");
    clearTimeout(timer.current);
    timer.current = window.setTimeout(flush, 900);
  }, [flush]);

  // save on leaving the tab or the page
  useEffect(() => {
    const onHide = () => { if (document.visibilityState === "hidden") flush(); };
    document.addEventListener("visibilitychange", onHide);
    window.addEventListener("pagehide", flush);
    return () => { document.removeEventListener("visibilitychange", onHide); window.removeEventListener("pagehide", flush); flush(); };
  }, [flush]);

  const prog = useMemo(() => (data ? completion(data) : null), [data]);

  const goStep = (s: Step) => { flush(); setStep(s); window.scrollTo({ top: 0 }); };

  const useIdea = (i: PPIdea) => {
    update({
      idea: i.title, problem: i.problem, product: i.product, learningGoal: i.learningGoal, productGoal: i.productGoal, audience: i.audience,
      globalContext: GLOBAL_CONTEXTS.find((g) => g.name === i.globalContext)?.id ?? "", gcExplain: i.whyContext, atlSkills: i.atlSkills,
      actionPlan: latest.current.actionPlan.length ? latest.current.actionPlan : i.firstSteps.map((s) => ({ id: uid(), start: "", end: "", objectives: s, resources: "" })),
    });
    flush();
    setStep("overview");
    window.scrollTo({ top: 0 });
  };

  const exportText = () => {
    if (!data) return;
    const gc = GLOBAL_CONTEXTS.find((g) => g.id === data.globalContext)?.name ?? "";
    const L: string[] = [];
    const sec = (t: string, v: string) => { if (v.trim()) L.push(`${t}\n${v.trim()}\n`); };
    L.push(`PERSONAL PROJECT: ${data.idea || "Untitled"}\n`);
    L.push("CRITERION A: PLANNING\n");
    sec("Idea", data.idea); sec("Problem tackled", data.problem); sec("Product", data.product); sec("Learning goal", data.learningGoal);
    sec("Link to my personal interest", data.interest); sec("Product goal", data.productGoal); sec("Target audience", data.audience);
    sec(`Global context: ${gc}`, data.gcExplain); sec("Ethics", data.strandNote);
    sec("Action plan", data.actionPlan.map((r) => `${r.start} to ${r.end}: ${r.objectives} (Resources: ${r.resources})`).join("\n"));
    sec("Success criteria", data.success.map((r) => `${r.spec}\n  Levels 1-2: ${r.low}\n  Levels 3-4: ${r.mid}\n  Levels 5-6: ${r.high}`).join("\n"));
    L.push("CRITERION B: APPLYING SKILLS\n");
    sec("ATL skills", data.atlSkills.join(", ")); sec("How the ATL skills helped my learning goal", data.atlLearning); sec("How the ATL skills helped my product goal", data.atlProduct);
    sec("Research plan", data.research.map((r) => `${r.question}\n  Guiding questions: ${r.guiding}`).join("\n"));
    sec("Process journal", data.journal.map((r) => `${r.date}: ${r.entry} [ATL: ${r.atl}] [Evidence: ${r.evidence}]`).join("\n"));
    sec("Sources", data.sources);
    L.push("CRITERION C: REFLECTING\n");
    sec("The impact of the project on myself", data.impact); sec("Reflection on my learning goal", data.reflectLearning); sec("Reflection on my product goal", data.reflectProduct);
    sec("Evidence of my product", data.evidence);
    const g = data.gibbs;
    sec("Reflective cycle", [`Description: ${g.description}`, `Feelings: ${g.feelings}`, `Evaluation: ${g.evaluation}`, `Analysis: ${g.analysis}`, `Conclusion: ${g.conclusion}`, `Action plan: ${g.action}`].join("\n"));
    const url = URL.createObjectURL(new Blob([L.join("\n")], { type: "text/plain" }));
    const a = document.createElement("a");
    a.href = url;
    a.download = "personal-project.txt";
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 2000);
  };

  if (loadErr) {
    return (
      <div className="mx-auto max-w-md py-16 text-center">
        <h2 className="font-display text-2xl text-text-primary">{loadErr === "pro" ? "The Personal Project planner is part of Pro" : "Your planner could not be loaded"}</h2>
        <p className="mt-2 text-sm text-text-muted">
          {loadErr === "pro" ? "Add Pro to any of your subjects to use the planner and Pip's idea generator." : "Nothing was changed. Check your connection and try again."}
        </p>
        <div className="mt-5 flex justify-center gap-3">
          {loadErr === "pro" ? <Button asChild><Link href="/student/subscription">See plans</Link></Button> : <Button onClick={() => window.location.reload()}>Try again</Button>}
        </div>
      </div>
    );
  }
  if (!data || !prog) return <LoadingSpinner />;
  const d = data;
  const set = <K extends keyof PPData>(k: K) => (v: PPData[K]) => update({ [k]: v } as Partial<PPData>);
  const stepDone = (s: Step) => { const its = prog.items.filter((i) => i.step === s); return its.length ? its.every((i) => i.done) : false; };

  const nav = (
    <ol className="space-y-0.5">
      {STEPS.map((s) => (
        <li key={s.id}>
          <button type="button" onClick={() => goStep(s.id)} aria-current={step === s.id ? "step" : undefined} className={cn("flex min-h-[48px] w-full items-center gap-3 rounded-lg px-2.5 py-2 text-left transition", step === s.id ? "bg-accent-light" : "hover:bg-surface-alt")}>
            <span className={cn("grid h-6 w-6 shrink-0 place-items-center rounded-full border text-[11px] font-semibold", stepDone(s.id) ? "border-emerald-500 bg-emerald-500 text-white" : "border-border text-text-muted")}>
              {stepDone(s.id) ? <Check className="h-3.5 w-3.5" aria-hidden /> : STEPS.indexOf(s) + 1}
            </span>
            <span className="min-w-0"><span className={cn("block text-sm", step === s.id ? "font-medium text-text-primary" : "text-text-body")}>{s.label}</span><span className="block truncate text-xs text-text-muted">{s.sub}</span></span>
          </button>
        </li>
      ))}
    </ol>
  );

  const toggleSkill = (label: string) => update((c) => ({ atlSkills: c.atlSkills.includes(label) ? c.atlSkills.filter((x) => x !== label) : [...c.atlSkills, label] }));
  const setRow = (key: "actionPlan" | "success" | "research" | "journal", id: string, patch: Record<string, string>) =>
    update((c) => ({ [key]: (c[key] as unknown as { id: string }[]).map((r) => (r.id === id ? { ...r, ...patch } : r)) }) as Partial<PPData>);
  const delRow = (key: "actionPlan" | "success" | "research" | "journal", id: string) =>
    update((c) => ({ [key]: (c[key] as unknown as { id: string }[]).filter((r) => r.id !== id) }) as Partial<PPData>);

  return (
    <div className="lg:grid lg:grid-cols-[16.5rem_minmax(0,1fr)] lg:gap-8 xl:grid-cols-[18rem_minmax(0,1fr)] xl:gap-10">
      {/* steps: left column on large screens */}
      <aside className="hidden lg:block lg:self-stretch" aria-label="Project steps">
        <div className="sticky top-[calc(var(--portal-top)+0.75rem)] max-h-[calc(100dvh-var(--portal-top)-1.5rem)] space-y-5 overflow-y-auto overscroll-contain pb-4 pr-1 [scrollbar-width:thin]">
          <div className="px-2.5">
            <h1 className="text-2xl text-text-primary">Personal project</h1>
            <p className="mt-1 truncate text-sm text-text-muted">{d.idea || "No idea yet"}</p>
          </div>
          {nav}
          <div className="px-2.5">
            <div className="flex items-baseline justify-between text-xs text-text-muted"><span>Required sections</span><span className="font-mono text-text-primary">{prog.done}/{prog.total}</span></div>
            <div className="mt-1.5 h-1.5 overflow-hidden rounded-full bg-surface-alt"><div className="h-full rounded-full bg-accent transition-all duration-500" style={{ width: `${prog.pct}%` }} /></div>
          </div>
          <div className="space-y-1 px-1">
            <button type="button" onClick={exportText} className="flex min-h-[40px] w-full items-center gap-2 rounded-lg px-2.5 text-sm text-text-body transition hover:bg-surface-alt"><Download className="h-4 w-4 text-text-muted" aria-hidden /> Download as text</button>
            <Link href="/student/exemplars?subject=Personal%20Project" className="flex min-h-[40px] items-center gap-2 rounded-lg px-2.5 text-sm text-text-body transition hover:bg-surface-alt"><Award className="h-4 w-4 text-text-muted" aria-hidden /> See graded examples</Link>
          </div>
        </div>
      </aside>

      <div className="min-w-0">
        {/* phone and tablet: a single scrolling row of steps */}
        <div className="sticky top-[var(--portal-top)] z-20 -mx-3 border-b border-border/60 bg-bg/85 px-3 backdrop-blur-md md:-mx-6 md:px-6 lg:hidden">
          <div role="tablist" aria-label="Project steps" className="flex gap-1.5 overflow-x-auto py-2 [scrollbar-width:none]">
            {STEPS.map((s) => (
              <button key={s.id} role="tab" aria-selected={step === s.id} onClick={() => goStep(s.id)} className={cn("flex min-h-[40px] shrink-0 items-center gap-1.5 rounded-full border px-3.5 text-[13px] font-medium transition", step === s.id ? "border-accent bg-accent text-white" : "border-border bg-surface text-text-body")}>
                {stepDone(s.id) && <Check className="h-3.5 w-3.5" aria-hidden />}{s.label}
              </button>
            ))}
          </div>
        </div>

        <header className="mb-4 mt-3 flex items-end gap-3 sm:mt-4 lg:mt-1">
          <div className="min-w-0 flex-1">
            <h1 className="sr-only">Personal project</h1>
            <p className="text-lg font-semibold text-text-primary sm:text-xl">{STEPS.find((s) => s.id === step)?.label}</p>
            <p className="text-sm text-text-muted">{STEPS.find((s) => s.id === step)?.sub}</p>
          </div>
          <p className="shrink-0 text-xs text-text-muted" aria-live="polite">{save === "saving" ? "Saving…" : save === "saved" ? "Saved" : save === "error" ? "Not saved. Retrying on your next change." : ""}</p>
        </header>

        <div className="space-y-4 sm:space-y-5">
          {step === "overview" && (
            <>
              <Sheet title="Your project at a glance" note="Fill every required section. Pip can help you find an idea if you do not have one yet.">
                <div className="flex items-center gap-3">
                  <div className="h-2 flex-1 overflow-hidden rounded-full bg-surface-alt" role="progressbar" aria-valuemin={0} aria-valuemax={100} aria-valuenow={prog.pct} aria-label="Required sections completed"><div className="h-full rounded-full bg-accent transition-all duration-500" style={{ width: `${prog.pct}%` }} /></div>
                  <span className="font-mono text-sm text-text-primary">{prog.pct}%</span>
                </div>
                <ul className="grid gap-1.5 sm:grid-cols-2">
                  {prog.items.map((it) => (
                    <li key={it.key}>
                      <button type="button" onClick={() => goStep(it.step)} className="flex min-h-[44px] w-full items-center gap-3 rounded-lg border border-border px-3 text-left text-sm transition hover:bg-surface-alt">
                        <span className={cn("grid h-5 w-5 shrink-0 place-items-center rounded-full border", it.done ? "border-emerald-500 bg-emerald-500 text-white" : "border-border")}>{it.done && <Check className="h-3 w-3" aria-hidden />}</span>
                        <span className={cn("min-w-0 flex-1 truncate", it.done ? "text-text-body" : "text-text-primary")}>{it.label}</span>
                        <ArrowRight className="h-3.5 w-3.5 shrink-0 text-text-muted" aria-hidden />
                      </button>
                    </li>
                  ))}
                </ul>
              </Sheet>
              <button type="button" onClick={() => goStep("idea")} className="no-glass flex w-full items-center gap-3 rounded-2xl border border-accent/30 bg-accent-light/50 p-4 text-left transition hover:border-accent/60">
                <Mascot pose="think" className="h-12 w-12 shrink-0" />
                <span className="min-w-0 flex-1"><span className="block text-sm font-semibold text-text-primary">{d.idea ? "Not sure about your idea?" : "Need an idea?"}</span><span className="block text-sm text-text-body">Pip asks a few questions about your life and interests, then suggests project ideas made for you.</span></span>
                <ArrowRight className="h-4 w-4 shrink-0 text-accent" aria-hidden />
              </button>
              <div className="flex flex-wrap gap-2 lg:hidden">
                <button type="button" onClick={exportText} className="inline-flex h-11 items-center gap-2 rounded-lg border border-border bg-surface px-4 text-sm font-medium text-text-body"><Download className="h-4 w-4" aria-hidden /> Download as text</button>
                <Link href="/student/exemplars?subject=Personal%20Project" className="inline-flex h-11 items-center gap-2 rounded-lg border border-border bg-surface px-4 text-sm font-medium text-text-body"><Award className="h-4 w-4" aria-hidden /> Graded examples</Link>
              </div>
            </>
          )}

          {step === "idea" && (
            <>
              <IdeaFinder
                answers={answers}
                setAnswers={setAnswers}
                ideas={ideas}
                onIdeas={setIdeas}
                onUse={useIdea}
                hasIdea={!!d.idea.trim()}
              />
              <Sheet title="Your idea" note="Write it here yourself, or use one of Pip's ideas above and edit it.">
                <Field id="pp-idea" label="Idea" required hint="A working title or one sentence: what is your project?" value={d.idea} onChange={set("idea")} rows={2} placeholder="e.g. A guide for new students who move to a new country" />
                <Field id="pp-problem" label="Problem tackled" required hint="What problem, need or gap does your project respond to? Who is affected?" value={d.problem} onChange={set("problem")} rows={4} />
                <Field id="pp-product" label="Product" required hint="What will you make or do? (a book, an app, an event, a film, a prototype, a performance...)" value={d.product} onChange={set("product")} rows={3} />
              </Sheet>
            </>
          )}

          {step === "plan" && (
            <>
              <Sheet title="Goals" note="Criterion A. Say what you want to learn and what you want to make.">
                <Field id="pp-lg" label="Learning goal" required hint="What do you want to learn, understand or get better at through this project?" value={d.learningGoal} onChange={set("learningGoal")} rows={4} />
                <Field id="pp-int" label="Link to my personal interest" required hint="Where does this come from in your life? A moment, a person, something you read or saw." value={d.interest} onChange={set("interest")} rows={5} />
                <Field id="pp-pg" label="Product goal" required hint="What should your product achieve? What will it do for people?" value={d.productGoal} onChange={set("productGoal")} rows={3} />
                <Field id="pp-aud" label="Target audience" required hint="Who is it for, and why that group?" value={d.audience} onChange={set("audience")} rows={2} />
              </Sheet>

              <Sheet title="Global context" note="Choose the one that fits best, then explain the link.">
                <div className="grid gap-2 sm:grid-cols-2" role="radiogroup" aria-label="Global context">
                  {GLOBAL_CONTEXTS.map((g) => (
                    <button key={g.id} type="button" role="radio" aria-checked={d.globalContext === g.id} onClick={() => set("globalContext")(g.id)} className={cn("rounded-xl border p-3 text-left transition", d.globalContext === g.id ? "border-accent bg-accent-light" : "border-border hover:bg-surface-alt")}>
                      <span className="block text-sm font-medium text-text-primary">{g.name}</span>
                      <span className="mt-0.5 block text-xs leading-snug text-text-muted">{g.blurb}</span>
                    </button>
                  ))}
                </div>
                <Field id="pp-gc" label="How does your project connect to it?" required hint="Explain the link between your project and this global context." value={d.gcExplain} onChange={set("gcExplain")} rows={5} />
                <Field id="pp-eth" label="Ethics and care (optional)" hint="If your topic or research affects people, how will you handle it with care, consent and respect?" value={d.strandNote} onChange={set("strandNote")} rows={3} />
              </Sheet>

              <Sheet title="Action plan" note="Break the project into dates, objectives and the resources you will use. At least three steps.">
                <ul className="space-y-3">
                  {d.actionPlan.map((r, n) => (
                    <RowCard key={r.id} label={`step ${n + 1}`} onRemove={() => delRow("actionPlan", r.id)}>
                      <div className="grid grid-cols-2 gap-3">
                        <Mini id={`ap-s-${r.id}`} label="Start" type="date" value={r.start} onChange={(v) => setRow("actionPlan", r.id, { start: v })} />
                        <Mini id={`ap-e-${r.id}`} label="Finish" type="date" value={r.end} onChange={(v) => setRow("actionPlan", r.id, { end: v })} />
                      </div>
                      <Mini id={`ap-o-${r.id}`} label="Objectives" value={r.objectives} onChange={(v) => setRow("actionPlan", r.id, { objectives: v })} rows={3} />
                      <Mini id={`ap-r-${r.id}`} label="Resources" value={r.resources} onChange={(v) => setRow("actionPlan", r.id, { resources: v })} />
                    </RowCard>
                  ))}
                </ul>
                <AddBtn onClick={() => update((c) => ({ actionPlan: [...c.actionPlan, { id: uid(), start: "", end: "", objectives: "", resources: "" }] }))}>Add a step</AddBtn>
              </Sheet>

              <Sheet title="Success criteria" note="How will you judge your product? Write each specification and what levels 1-2, 3-4 and 5-6 would look like. At least two.">
                <ul className="space-y-3">
                  {d.success.map((r, n) => (
                    <RowCard key={r.id} label={`criterion ${n + 1}`} onRemove={() => delRow("success", r.id)}>
                      <Mini id={`sc-s-${r.id}`} label="Specification" value={r.spec} onChange={(v) => setRow("success", r.id, { spec: v })} rows={2} />
                      <Mini id={`sc-l-${r.id}`} label="Levels 1-2" value={r.low} onChange={(v) => setRow("success", r.id, { low: v })} />
                      <Mini id={`sc-m-${r.id}`} label="Levels 3-4" value={r.mid} onChange={(v) => setRow("success", r.id, { mid: v })} />
                      <Mini id={`sc-h-${r.id}`} label="Levels 5-6" value={r.high} onChange={(v) => setRow("success", r.id, { high: v })} />
                    </RowCard>
                  ))}
                </ul>
                <AddBtn onClick={() => update((c) => ({ success: [...c.success, { id: uid(), spec: "", low: "", mid: "", high: "" }] }))}>Add a criterion</AddBtn>
              </Sheet>
            </>
          )}

          {step === "skills" && (
            <>
              <Sheet title="ATL skills" note="Criterion B. Pick the skills that matter most to your project, then explain how you used them.">
                <div className="space-y-4">
                  {ATL_CATEGORIES.map((c) => (
                    <div key={c.id}>
                      <p className="mb-1.5 text-xs font-medium text-text-muted">{c.name}</p>
                      <div className="flex flex-wrap gap-1.5">
                        {c.skills.map((s) => { const label = `${c.name}: ${s}`; return (<Chip key={label} on={d.atlSkills.includes(label)} onClick={() => toggleSkill(label)}>{s}</Chip>); })}
                      </div>
                    </div>
                  ))}
                </div>
                <Field id="pp-atl-l" label="How these skills helped you reach your learning goal" required hint="Give real examples of what you did." value={d.atlLearning} onChange={set("atlLearning")} rows={6} />
                <Field id="pp-atl-p" label="How these skills helped you reach your product goal" hint="Same again, for making the product." value={d.atlProduct} onChange={set("atlProduct")} rows={6} />
              </Sheet>

              <Sheet title="Research plan" note="Your research questions and the guiding questions under each.">
                <ul className="space-y-3">
                  {d.research.map((r, n) => (
                    <RowCard key={r.id} label={`research question ${n + 1}`} onRemove={() => delRow("research", r.id)}>
                      <Mini id={`rq-q-${r.id}`} label={`Research question ${n + 1}`} value={r.question} onChange={(v) => setRow("research", r.id, { question: v })} />
                      <Mini id={`rq-g-${r.id}`} label="Guiding questions (one per line)" value={r.guiding} onChange={(v) => setRow("research", r.id, { guiding: v })} rows={4} />
                    </RowCard>
                  ))}
                </ul>
                <AddBtn onClick={() => update((c) => ({ research: [...c.research, { id: uid(), question: "", guiding: "" }] }))}>Add a research question</AddBtn>
              </Sheet>

              <Sheet title="Process journal" note="A short entry each time you work on the project. This is your evidence for the report.">
                <ul className="space-y-3">
                  {d.journal.map((r) => (
                    <RowCard key={r.id} label="journal entry" onRemove={() => delRow("journal", r.id)}>
                      <Mini id={`jn-d-${r.id}`} label="Date" type="date" value={r.date} onChange={(v) => setRow("journal", r.id, { date: v })} />
                      <Mini id={`jn-e-${r.id}`} label="What I did, what happened, what I learned" value={r.entry} onChange={(v) => setRow("journal", r.id, { entry: v })} rows={4} />
                      <Mini id={`jn-a-${r.id}`} label="ATL skill used" value={r.atl} onChange={(v) => setRow("journal", r.id, { atl: v })} rows={1} />
                      <Mini id={`jn-v-${r.id}`} label="Evidence (link or description)" value={r.evidence} onChange={(v) => setRow("journal", r.id, { evidence: v })} rows={1} />
                    </RowCard>
                  ))}
                </ul>
                <AddBtn onClick={() => update((c) => ({ journal: [{ id: uid(), date: new Date().toISOString().slice(0, 10), entry: "", atl: "", evidence: "" }, ...c.journal] }))}>Add an entry</AddBtn>
              </Sheet>

              <Sheet title="Sources">
                <Field id="pp-src" label="Works cited" hint="List every source you used, in the citation style your school asks for." value={d.sources} onChange={set("sources")} rows={6} />
              </Sheet>
            </>
          )}

          {step === "reflect" && (
            <>
              <Sheet title="Reflecting" note="Criterion C. Look back honestly: what worked, what did not, and what you would change.">
                <Field id="pp-imp" label="The impact of the project on myself" hint="How did this project change how you think, act or see yourself as a learner?" value={d.impact} onChange={set("impact")} rows={6} />
                <Field id="pp-rl" label="Reflection on my learning goal" hint="Did you reach it? How do you know? What got in the way?" value={d.reflectLearning} onChange={set("reflectLearning")} rows={6} />
                <Field id="pp-rp" label="Reflection on my product goal" hint="Judge your product against your success criteria." value={d.reflectProduct} onChange={set("reflectProduct")} rows={6} />
                <Field id="pp-ev" label="Evidence of my product" hint="Describe it and paste links to photos, files, a video, a published page." value={d.evidence} onChange={set("evidence")} rows={4} />
              </Sheet>
              <Sheet title="Reflective cycle" note="A short walk through the experience (Gibbs' reflective cycle).">
                {(["description", "feelings", "evaluation", "analysis", "conclusion", "action"] as const).map((k) => (
                  <Field
                    key={k}
                    id={`gb-${k}`}
                    label={{ description: "Description: what happened?", feelings: "Feelings: what were you thinking and feeling?", evaluation: "Evaluation: what was good and bad?", analysis: "Analysis: why did it go that way?", conclusion: "Conclusion: what else could you have done?", action: "Action plan: what will you do next time?" }[k]}
                    value={d.gibbs[k]}
                    onChange={(v) => update((c) => ({ gibbs: { ...c.gibbs, [k]: v } }))}
                    rows={3}
                  />
                ))}
              </Sheet>
            </>
          )}
        </div>

        {/* move through the steps */}
        <div className="mt-6 flex items-center gap-2">
          {STEPS.indexOf(STEPS.find((s) => s.id === step)!) > 0 && (
            <button type="button" onClick={() => goStep(STEPS[STEPS.findIndex((s) => s.id === step) - 1].id)} className="inline-flex h-11 items-center gap-1.5 rounded-lg border border-border bg-surface px-4 text-sm font-medium text-text-body transition hover:bg-surface-alt">
              <ArrowLeft className="h-4 w-4" aria-hidden /> Back
            </button>
          )}
          {STEPS.findIndex((s) => s.id === step) < STEPS.length - 1 && (
            <button type="button" onClick={() => goStep(STEPS[STEPS.findIndex((s) => s.id === step) + 1].id)} className="ml-auto inline-flex h-11 items-center gap-1.5 rounded-lg bg-accent px-5 text-sm font-semibold text-white transition hover:bg-accent/90">
              Next <ArrowRight className="h-4 w-4" aria-hidden />
            </button>
          )}
        </div>
      </div>
    </div>
  );
}
