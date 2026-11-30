import type { MetadataRoute } from "next";
import { SITE_URL } from "@/lib/site";

// Private areas and unfinished previews stay out of search. Everything else (home, pricing, plaza, about, legal) is open.
const PRIVATE = ["/api/", "/admin", "/student", "/teacher", "/institution", "/account", "/onboarding", "/welcome", "/change-password", "/teacher-pending", "/dashboard-preview", "/new", "/old", "/plaza/town"];

// Answer engines and AI search/assistant crawlers. Allowed on purpose (public marketing pages only) so Atlas can be cited in AI answers.
const AI_BOTS = [
  "GPTBot", "OAI-SearchBot", "ChatGPT-User",
  "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai",
  "PerplexityBot", "Perplexity-User",
  "Google-Extended", "Applebot", "Applebot-Extended",
  "Bingbot", "DuckAssistBot", "MistralAI-User", "cohere-ai", "Meta-ExternalAgent", "Amazonbot",
];

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      { userAgent: "Googlebot", allow: "/", disallow: PRIVATE },
      ...AI_BOTS.map((userAgent) => ({ userAgent, allow: "/", disallow: PRIVATE })),
      { userAgent: "*", allow: "/", disallow: PRIVATE },
    ],
    sitemap: `${SITE_URL}/sitemap.xml`,
    host: SITE_URL,
  };
}
