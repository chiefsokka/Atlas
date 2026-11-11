import { cn } from "@/lib/utils";

/** Slowly turning compass rose. Decorative. */
export function Compass({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 200 200" aria-hidden="true" className={cn("compass-turn", className)}>
      <g fill="none" stroke="currentColor" strokeWidth="1">
        <circle cx="100" cy="100" r="92" />
        <circle cx="100" cy="100" r="70" strokeDasharray="2 6" />
        <circle cx="100" cy="100" r="46" />
      </g>
      <g className="compass-needle">
        <path d="M100 8 112 100 100 192 88 100Z" fill="currentColor" opacity=".55" />
        <path d="M8 100 100 88 192 100 100 112Z" fill="currentColor" opacity=".3" />
        <path d="M100 8 100 100 112 100Z" style={{ fill: "rgb(var(--color-accent))" }} />
      </g>
    </svg>
  );
}
