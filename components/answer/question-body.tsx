import { Fragment } from "react";
import { cn } from "@/lib/utils";
import { criteriaNames } from "@/lib/criteria";

export const CRIT_TONE: Record<string, string> = {
  A: "bg-sky-500/15 text-sky-600 dark:text-sky-300",
  B: "bg-violet-500/15 text-violet-600 dark:text-violet-300",
  C: "bg-amber-500/15 text-amber-600 dark:text-amber-300",
  D: "bg-emerald-500/15 text-emerald-600 dark:text-emerald-300",
};

/** Question body: plain text with markdown-style tables turned into real tables. */
export function QuestionBody({ text }: { text: string }) {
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
          b.v ? <p key={k} className="whitespace-pre-wrap">{b.v}</p> : <Fragment key={k} />
        ) : (
          <div key={k} className="overflow-x-auto">
            <table className="min-w-[16rem] border-collapse text-sm">
              <tbody>
                {b.rows.map((r, ri) => (
                  <tr key={ri} className={ri === 0 ? "bg-surface-alt font-semibold" : ""}>
                    {r.map((c, ci) => (<td key={ci} className="border border-border px-3 py-1.5">{c}</td>))}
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

/** Criterion chips that add up to the question's total marks. */
export function CriteriaChips({ subject, criteria, total }: { subject: string; criteria?: Record<string, number> | null; total: number }) {
  const names = criteriaNames(subject);
  const entries = Object.entries(criteria ?? {}).filter(([, v]) => v > 0);
  if (!entries.length) return null;
  return (
    <div className="flex flex-wrap items-center gap-1.5 text-xs" aria-label="Criteria and marks">
      {entries.map(([k, v]) => (
        <span key={k} className={cn("inline-flex items-center gap-1 rounded-md px-2 py-1 font-medium", CRIT_TONE[k])} title={`Criterion ${k}: ${names[k]}`}>
          <b>{k}</b> {names[k]} <span className="font-mono">· {v}</span>
        </span>
      ))}
      <span className="ml-1 font-mono text-text-muted">= {total} marks</span>
    </div>
  );
}
