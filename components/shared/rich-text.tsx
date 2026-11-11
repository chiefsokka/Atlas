import { Fragment } from "react";

/** Inline: **bold**, *italic*, `code`. Everything else is plain text, so nothing from the model can inject markup. */
function inline(s: string, k: string) {
  const out: React.ReactNode[] = [];
  const re = /(\*\*[^*]+\*\*|\*[^*\s][^*]*\*|`[^`]+`)/g;
  let last = 0;
  let m: RegExpExecArray | null;
  let i = 0;
  while ((m = re.exec(s))) {
    if (m.index > last) out.push(s.slice(last, m.index));
    const t = m[0];
    if (t.startsWith("**")) out.push(<strong key={`${k}b${i}`}>{t.slice(2, -2)}</strong>);
    else if (t.startsWith("`")) out.push(<code key={`${k}c${i}`} className="rounded bg-surface-alt px-1 py-0.5 text-[0.9em]">{t.slice(1, -1)}</code>);
    else out.push(<em key={`${k}i${i}`}>{t.slice(1, -1)}</em>);
    last = m.index + t.length;
    i++;
  }
  if (last < s.length) out.push(s.slice(last));
  return out.map((n, j) => <Fragment key={`${k}-${j}`}>{n}</Fragment>);
}

/**
 * Small, safe markdown for chat bubbles: paragraphs, "- " / "* " / "1." lists, #-headings, **bold**, *italic*, `code`.
 * Renders React elements only (no HTML injection).
 */
export function RichText({ text, className }: { text: string; className?: string }) {
  const lines = text.replace(/\r/g, "").split("\n");
  const blocks: React.ReactNode[] = [];
  let list: { ordered: boolean; items: string[] } | null = null;
  let para: string[] = [];
  let n = 0;
  const flushPara = () => {
    if (para.length) {
      blocks.push(<p key={`p${n++}`}>{inline(para.join(" "), `p${n}`)}</p>);
      para = [];
    }
  };
  const flushList = () => {
    if (list) {
      const L = list;
      const items = L.items.map((it, i) => <li key={i}>{inline(it, `l${n}-${i}`)}</li>);
      blocks.push(L.ordered ? <ol key={`o${n++}`} className="ml-5 list-decimal space-y-1">{items}</ol> : <ul key={`u${n++}`} className="ml-5 list-disc space-y-1">{items}</ul>);
      list = null;
    }
  };
  for (const raw of lines) {
    const line = raw.trimEnd();
    const bullet = /^\s*[-*•]\s+(.*)$/.exec(line);
    const num = /^\s*\d+[.)]\s+(.*)$/.exec(line);
    const head = /^\s*#{1,4}\s+(.*)$/.exec(line);
    if (!line.trim()) {
      flushPara();
      flushList();
    } else if (head) {
      flushPara();
      flushList();
      blocks.push(<p key={`h${n++}`} className="font-semibold text-text-primary">{inline(head[1], `h${n}`)}</p>);
    } else if (bullet || num) {
      flushPara();
      const ordered = !!num && !bullet;
      if (!list || list.ordered !== ordered) {
        flushList();
        list = { ordered, items: [] };
      }
      list.items.push((bullet ?? num)![1]);
    } else {
      flushList();
      para.push(line.trim());
    }
  }
  flushPara();
  flushList();
  return <div className={className ?? "space-y-2"}>{blocks}</div>;
}
