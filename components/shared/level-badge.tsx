import Link from "next/link";
import { cn } from "@/lib/utils";

/** Mountain glyph whose summit flags grow with the level (1 to 8). */
function Peak({ level }: { level: number }) {
  return (
    <svg viewBox="0 0 40 40" className="h-8 w-8" aria-hidden>
      <path d="M4 33 L16 12 L22 22 L27 15 L36 33 Z" fill="currentColor" opacity={0.92} />
      <path d="M16 12 L13.5 17 L16 16 L18.5 17 Z" fill="#fff" opacity={0.9} />
      {Array.from({ length: Math.min(level, 8) }).map((_, i) => (
        <circle key={i} cx={6 + i * 4.2} cy={37} r={1.35} fill="currentColor" opacity={i < level ? 1 : 0.25} />
      ))}
    </svg>
  );
}

/**
 * The student's Atlas climb level. Used on the dashboard and profile; always links to the diagnostics page.
 */
export function LevelBadge({
  index,
  name,
  score,
  progress,
  nextName,
  href = "/student/diagnostic",
  className,
}: {
  index: number;
  name: string;
  score: number;
  progress: number; // 0..1 through the current level
  nextName?: string | null;
  href?: string;
  className?: string;
}) {
  const size = 64;
  const r = 28;
  const c = 2 * Math.PI * r;
  return (
    <Link
      href={href}
      className={cn("group flex items-center gap-4 rounded-card border border-border bg-surface p-4 transition hover:border-accent/50", className)}
      aria-label={`Your level is ${name}. Open your diagnostics.`}
    >
      <span className="relative grid shrink-0 place-items-center text-accent" style={{ width: size, height: size }}>
        <svg width={size} height={size} className="absolute inset-0 -rotate-90" aria-hidden>
          <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="currentColor" strokeWidth={4} className="text-border" />
          <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="currentColor" strokeWidth={4} strokeLinecap="round" strokeDasharray={c} strokeDashoffset={c * (1 - Math.max(0.03, progress))} style={{ transition: "stroke-dashoffset 0.8s ease" }} />
        </svg>
        <Peak level={index + 1} />
      </span>
      <span className="min-w-0 flex-1">
        <span className="block text-xs font-medium uppercase tracking-wide text-text-muted">Your level</span>
        <span className="block font-display text-2xl leading-tight text-text-primary">{name}</span>
        <span className="block text-xs text-text-muted">
          Ascent score {score}/100{nextName ? ` · next: ${nextName}` : " · you are at the top"}
        </span>
      </span>
      <span className="hidden text-sm font-medium text-accent group-hover:underline sm:block">Diagnostics</span>
    </Link>
  );
}
