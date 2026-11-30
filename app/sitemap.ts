import type { MetadataRoute } from "next";
import { SITE_URL } from "@/lib/site";

/** Public, indexable pages only. Signed-in areas, previews and API routes are excluded (and disallowed in robots.txt). */
const PAGES: { path: string; priority: number; changeFrequency: "weekly" | "monthly" | "yearly"; updated: string }[] = [
  { path: "", priority: 1, changeFrequency: "weekly", updated: "2026-11-30" },
  { path: "/pricing", priority: 0.9, changeFrequency: "monthly", updated: "2026-11-30" },
  { path: "/subjects", priority: 0.8, changeFrequency: "monthly", updated: "2026-11-30" },
  ...["mathematics", "sciences", "individuals-and-societies", "language-and-literature", "language-acquisition", "design"].map((s) => ({ path: `/subjects/${s}`, priority: 0.7, changeFrequency: "monthly" as const, updated: "2026-11-30" })),
  { path: "/personal-project", priority: 0.7, changeFrequency: "monthly", updated: "2026-11-30" },
  { path: "/myp-5-eassessment", priority: 0.7, changeFrequency: "monthly", updated: "2026-11-30" },
  { path: "/command-terms", priority: 0.6, changeFrequency: "monthly", updated: "2026-11-30" },
  { path: "/faq", priority: 0.7, changeFrequency: "monthly", updated: "2026-11-30" },
  { path: "/compare", priority: 0.6, changeFrequency: "monthly", updated: "2026-11-30" },
  { path: "/signup", priority: 0.8, changeFrequency: "monthly", updated: "2026-11-30" },
  { path: "/plaza", priority: 0.7, changeFrequency: "monthly", updated: "2026-11-30" },
  { path: "/about", priority: 0.7, changeFrequency: "monthly", updated: "2026-11-30" },
  { path: "/login", priority: 0.5, changeFrequency: "yearly", updated: "2026-11-30" },
  { path: "/terms", priority: 0.3, changeFrequency: "yearly", updated: "2026-11-30" },
  { path: "/privacy", priority: 0.3, changeFrequency: "yearly", updated: "2026-11-30" },
  { path: "/cookies", priority: 0.3, changeFrequency: "yearly", updated: "2026-11-30" },
  { path: "/refunds", priority: 0.3, changeFrequency: "yearly", updated: "2026-11-30" },
];

export default function sitemap(): MetadataRoute.Sitemap {
  return PAGES.map((p) => ({ url: `${SITE_URL}${p.path}`, lastModified: new Date(p.updated), changeFrequency: p.changeFrequency, priority: p.priority }));
}
