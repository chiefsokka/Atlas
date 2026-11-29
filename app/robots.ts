import type { MetadataRoute } from "next";
import { SITE_URL } from "@/lib/site";

// Private areas and unfinished previews stay out of search. Everything else (home, pricing, plaza, about, legal) is open.
const PRIVATE = ["/api/", "/admin", "/student", "/teacher", "/institution", "/account", "/onboarding", "/welcome", "/change-password", "/teacher-pending", "/dashboard-preview", "/new", "/old", "/plaza/town"];

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      // Named explicitly so Google and Bing are never caught by a broader block.
      { userAgent: "Googlebot", allow: "/", disallow: PRIVATE },
      { userAgent: "Bingbot", allow: "/", disallow: PRIVATE },
      { userAgent: "*", allow: "/", disallow: PRIVATE },
    ],
    sitemap: `${SITE_URL}/sitemap.xml`,
    host: SITE_URL,
  };
}
