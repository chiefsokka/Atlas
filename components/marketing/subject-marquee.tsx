"use client";

import { useReducedMotion } from "framer-motion";
import { cn } from "@/lib/utils";

const SUBJECTS = [
  { name: "Mathematics", color: "#A8D8EA" },
  { name: "Sciences", color: "#A8E6CF" },
  { name: "Language & Literature", color: "#F7D6E0" },
  { name: "Individuals & Societies", color: "#FDE8C8" },
  { name: "Arts", color: "#D4C5F9" },
  { name: "Design", color: "#FFE0B2" },
  { name: "Physical & Health Education", color: "#C8F0C8" },
  { name: "Language Acquisition", color: "#FFF0B3" },
];

function Badge({ name, color }: { name: string; color: string }) {
  return (
    <div className="flex shrink-0 items-center gap-2.5 rounded-full border border-border bg-surface px-5 py-2.5 shadow-card">
      <span className="h-2.5 w-2.5 rounded-full" style={{ backgroundColor: color }} aria-hidden />
      <span className="whitespace-nowrap text-sm font-medium text-text-primary">{name}</span>
    </div>
  );
}

/**
 * Infinite horizontal marquee of MYP subject-group badges. On-brand motion
 * element that doubles as a logo-strip replacement. Pauses (renders static)
 * under prefers-reduced-motion.
 */
export function SubjectMarquee() {
  const reduce = useReducedMotion();
  const track = [...SUBJECTS, ...SUBJECTS];

  return (
    <div className="relative overflow-hidden py-2">
      <div className="pointer-events-none absolute inset-y-0 left-0 z-10 w-16 bg-gradient-to-r from-bg to-transparent" />
      <div className="pointer-events-none absolute inset-y-0 right-0 z-10 w-16 bg-gradient-to-l from-bg to-transparent" />
      <div
        className={cn("flex w-max gap-3", !reduce && "animate-marquee")}
        style={reduce ? { flexWrap: "wrap", width: "100%" } : undefined}
      >
        {(reduce ? SUBJECTS : track).map((s, i) => (
          <Badge key={`${s.name}-${i}`} name={s.name} color={s.color} />
        ))}
      </div>
    </div>
  );
}
