"use client";

import Link from "next/link";
import { motion } from "framer-motion";
import { ProgressRing } from "./progress-ring";
import { Badge } from "@/components/ui/badge";
import { Contour } from "./contour";
import { subjectColor } from "@/lib/subject-color";

export interface SubjectCardProps {
  id: string;
  name: string;
  color: string;
  href?: string;
  progress?: number | null;
  targetGrade?: number | null;
  meta?: string;
}

/** Color-coded subject card — the platform's signature element. */
export function SubjectCard({ id, name, color, href, progress, targetGrade, meta }: SubjectCardProps) {
  const body = (
    <motion.div
      whileHover={{ y: -4 }}
      transition={{ type: "spring", stiffness: 300, damping: 25 }}
      className="group relative overflow-hidden rounded-card border border-border bg-surface p-5 shadow-card"
    >
      <div
        className="absolute inset-x-0 top-0 h-14 overflow-hidden"
        style={{ backgroundColor: subjectColor(color) }}
        aria-hidden
      >
        <Contour name="field" className="h-full w-full opacity-30 mix-blend-overlay" />
      </div>
      <div className="flex items-start justify-between gap-3 pt-12">
        <div className="min-w-0">
          <h3 className="truncate text-base font-semibold text-text-primary">{name}</h3>
          {meta ? <p className="mt-1 text-sm text-text-muted">{meta}</p> : null}
          {targetGrade ? (
            <Badge variant="muted" className="mt-3">
              Target: <span className="font-mono">{targetGrade}/7</span>
            </Badge>
          ) : null}
        </div>
        {progress != null ? <ProgressRing value={progress} color={subjectColor(color)} /> : null}
      </div>
    </motion.div>
  );

  return href ? (
    <Link href={href} data-tilt className="block rounded-card" aria-label={`Open ${name}`} key={id}>
      {body}
    </Link>
  ) : (
    body
  );
}
