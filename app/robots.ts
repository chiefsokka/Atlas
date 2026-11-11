import type { MetadataRoute } from "next";
import { SITE_URL } from "@/lib/site";

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [{ userAgent: "*", allow: "/", disallow: ["/api/", "/admin", "/student", "/teacher", "/institution", "/account", "/onboarding", "/change-password", "/teacher-pending"] }],
    sitemap: `${SITE_URL}/sitemap.xml`,
  };
}
