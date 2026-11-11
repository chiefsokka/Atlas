"use client";

import { motion } from "framer-motion";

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

export function SubjectGrid() {
  return (
    <div className="grid grid-cols-2 gap-4 md:grid-cols-4">
      {SUBJECTS.map((s, i) => (
        <motion.div
          key={s.name}
          initial={{ opacity: 0, y: 12 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ delay: i * 0.05, duration: 0.4 }}
          className="rounded-card border border-border bg-surface p-5 shadow-card"
        >
          <div className="h-2 w-10 rounded-full" style={{ backgroundColor: s.color }} aria-hidden />
          <p className="mt-4 text-sm font-semibold text-text-primary">{s.name}</p>
          <p className="mt-1 text-xs text-text-muted">MYP 1–5</p>
        </motion.div>
      ))}
    </div>
  );
}
