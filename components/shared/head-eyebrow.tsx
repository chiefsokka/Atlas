"use client";

import { usePathname } from "next/navigation";

/** The small technical label above every portal page title, e.g. "STUDENT / QUESTION BANK". */
export function HeadEyebrow() {
  const parts = (usePathname() || "").split("/").filter(Boolean).slice(0, 2).map((s) => s.replace(/-/g, " "));
  if (!parts.length) return null;
  return (<p className="cu-eyebrow cu-head-eyebrow"><span>{parts[0]}</span>{parts[1] ? <> / {parts[1]}</> : null}</p>);
}
