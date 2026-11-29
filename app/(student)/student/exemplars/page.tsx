"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Award, ExternalLink, FileText, Compass, Lock } from "lucide-react";
import { isExemplarSubject } from "@/lib/arts";
import { PageHeader } from "@/components/shared/page-header";
import { Select } from "@/components/ui/input";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { cn } from "@/lib/utils";
import { usePaywall } from "@/components/shared/paywall-modal";

interface Item { id: string; title: string; kind: "ARTS" | "PERSONAL_PROJECT" | "OTHER"; subjectName: string; grade: number; description: string | null; fileUrl: string; fileName: string | null; locked?: boolean }
const KIND: Record<string, string> = { ARTS: "Arts e-portfolio", PERSONAL_PROJECT: "Personal project", OTHER: "Coursework" };
const gradeTone = (g: number) => (g >= 7 ? "bg-emerald-500/15 text-emerald-700 dark:text-emerald-300" : g >= 5 ? "bg-sky-500/15 text-sky-700 dark:text-sky-300" : "bg-amber-400/20 text-amber-700 dark:text-amber-300");
const ARTS_LIST = ["Visual Arts", "Design", "Drama", "Music", "Dance", "Media Arts"];
const isImage =(u: string) => /\.(png|jpe?g|webp)(\?|$)/i.test(u);

export default function ExemplarsPage() {
  const [items, setItems] = useState<Item[] | null>(null);
  const [subjects, setSubjects] = useState<string[]>([]);
  const [subject, setSubject] = useState("");
  const [mine, setMine] = useState<string[]>([]);
  const [grade, setGrade] = useState("");
  const [kind, setKind] = useState("");

  useEffect(() => {
    const qs = new URLSearchParams(window.location.search);
    const sub = qs.get("subject");
    if (sub) setSubject(sub);
    fetch("/api/student/profile", { cache: "no-store" })
      .then((r) => r.json())
      .then((d: { profile?: { selectedSubjects?: { subject: { name: string } }[] } }) =>
        setMine((d.profile?.selectedSubjects ?? []).map((x) => x.subject.name).filter(isExemplarSubject)))
      .catch(() => {});
  }, []);

  /* Only arts subjects (portfolio and performance based) and the Personal Project have exemplars to filter by. */
  const subjectOptions = (() => {
    const seen = new Set<string>();
    const out: string[] = [];
    // every arts subject is listed on its own, then whatever else the school has, then the Personal Project last
    for (const n of [...ARTS_LIST, ...mine, ...subjects]) {
      const k = n.trim().toLowerCase();
      if (!isExemplarSubject(n) || /personal\s*project/i.test(n) || seen.has(k)) continue;
      seen.add(k);
      out.push(n.trim());
    }
    return [...out, "Personal Project"];
  })();

  useEffect(() => {
    const p = new URLSearchParams();
    if (subject) p.set("subject", subject);
    if (grade) p.set("grade", grade);
    if (kind) p.set("kind", kind);
    setItems(null);
    let stale = false;
    fetch(`/api/exemplars?${p}`, { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then((d: { items: Item[]; subjects: string[] }) => { if (stale) return; setItems(d.items); setSubjects((s) => (s.length ? s : d.subjects)); })
      .catch(() => !stale && setItems([]));
    return () => { stale = true; };
  }, [subject, grade, kind]);

  return (
    <div>
      <PageHeader
        title="Coursework exemplars"
        description="Graded examples of arts portfolios and performances and of personal projects, with the grade each one earned. Arts subjects have no question bank; this is where you see what a strong piece looks like. Free and Plus include one exemplar; Pro unlocks them all."
      />
      <Link href="/student/personal-project" className="no-glass mb-5 flex items-center gap-3 rounded-xl border border-accent/30 bg-accent-light/50 p-3 transition hover:border-accent/60">
        <Compass className="h-5 w-5 shrink-0 text-accent" aria-hidden />
        <span className="min-w-0 flex-1 text-sm"><b className="font-semibold text-text-primary">Planning your personal project?</b> <span className="text-text-body">Use the planner and let Pip help you find an idea.</span></span>
      </Link>
      <div className="mb-6 grid grid-cols-1 gap-2 sm:grid-cols-3 lg:max-w-3xl">
        <Select value={subject} onChange={(e) => setSubject(e.target.value)} aria-label="Subject">
          <option value="">All arts and personal project</option>
          {subjectOptions.map((s) => (<option key={s} value={s}>{s}</option>))}
        </Select>
        <Select value={grade} onChange={(e) => setGrade(e.target.value)} aria-label="Grade achieved">
          <option value="">Any grade</option>
          {[7, 6, 5, 4, 3, 2, 1].map((g) => (<option key={g} value={g}>Grade {g}</option>))}
        </Select>
        <Select value={kind} onChange={(e) => setKind(e.target.value)} aria-label="Type">
          <option value="">All types</option>
          <option value="ARTS">Arts e-portfolio</option>
          <option value="PERSONAL_PROJECT">Personal project</option>
          <option value="OTHER">Other coursework</option>
        </Select>
      </div>

      {items === null ? (
        <LoadingSpinner />
      ) : items.length === 0 ? (
        <EmptyState icon={Award} title="No exemplars match" description="Try another subject or grade. New exemplars are added by the Atlas team." />
      ) : (
        <ul className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
          {items.map((it) => (
            <li key={it.id} className="flex flex-col overflow-hidden rounded-card border border-border bg-surface">
              {it.locked ? (
                <div className="grid h-24 place-items-center bg-surface-alt text-text-muted"><Lock className="h-8 w-8" aria-hidden /></div>
              ) : isImage(it.fileUrl) ? (
                // eslint-disable-next-line @next/next/no-img-element
                <img src={it.fileUrl} alt={it.title} loading="lazy" className="h-44 w-full object-cover" />
              ) : (
                <div className="grid h-24 place-items-center bg-surface-alt text-text-muted"><FileText className="h-8 w-8" aria-hidden /></div>
              )}
              <div className="flex flex-1 flex-col gap-2 p-4">
                <div className="flex flex-wrap items-center gap-2">
                  <span className={cn("rounded-md px-2 py-0.5 text-xs font-semibold", gradeTone(it.grade))}>Grade {it.grade}</span>
                  <span className="text-xs text-text-muted">{KIND[it.kind]}</span>
                </div>
                <h2 className="font-semibold text-text-primary">{it.title}</h2>
                <p className="text-xs text-text-muted">{it.subjectName}</p>
                {it.description && <p className="text-sm text-text-body">{it.description}</p>}
                {it.locked ? (
                  <button type="button" onClick={() => usePaywall.getState().show("PRO")} className="mt-auto inline-flex items-center gap-1.5 pt-2 text-left text-sm font-medium text-accent hover:underline">
                    <Lock className="h-3.5 w-3.5" aria-hidden /> Unlock with Pro
                  </button>
                ) : (
                <a href={it.fileUrl} target="_blank" rel="noreferrer" className="mt-auto inline-flex items-center gap-1.5 pt-2 text-sm font-medium text-accent hover:underline">
                  Open exemplar <ExternalLink className="h-3.5 w-3.5" aria-hidden />
                </a>
                )}
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
