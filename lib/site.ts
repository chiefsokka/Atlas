/** Public address of the site (used for sitemap, share cards and absolute links). Set NEXT_PUBLIC_SITE_URL when the custom domain is live. */
export const SITE_URL = (process.env.NEXT_PUBLIC_SITE_URL || process.env.NEXTAUTH_URL || "https://atlas-myp.vercel.app").replace(/\/$/, "");
