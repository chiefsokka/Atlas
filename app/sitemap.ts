import type { MetadataRoute } from "next";
import { SITE_URL } from "@/lib/site";

export default function sitemap(): MetadataRoute.Sitemap {
  const now = new Date();
  const pages: [string, number][] = [["", 1], ["/pricing", 0.9], ["/about", 0.7], ["/signup", 0.8], ["/login", 0.5], ["/terms", 0.3], ["/privacy", 0.3], ["/cookies", 0.3]];
  return pages.map(([p, priority]) => ({ url: `${SITE_URL}${p}`, lastModified: now, priority }));
}
