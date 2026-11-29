/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  compress: true,
  poweredByHeader: false,
  // Import only the icons / helpers that are used: smaller JS for Chromium to parse.
  experimental: { outputFileTracingIncludes: { "/api/exemplars/file/[name]": ["./private/exemplars/**/*"] }, optimizePackageImports: ["lucide-react", "date-fns", "@radix-ui/react-dialog"] },
  // Nothing uses next/image, so the image-optimizer endpoint is switched off (it has had denial-of-service advisories).
  // ARCHITECTURE: if next/image is adopted later, re-enable it with explicit remotePatterns for the S3/R2 bucket.
  images: { unoptimized: true },
  // Retired pages: redirect before rendering (a redirect() inside a streamed page logs React error #419).
  async redirects() {
    return [
      { source: "/student/subjects/:subjectId/past-papers", destination: "/student/videos?subject=:subjectId", permanent: false },
      { source: "/admin/content/past-papers", destination: "/admin/content/videos", permanent: false },
      { source: "/student/subjects/:subjectId/topical-questions", destination: "/student/question-bank?subject=:subjectId", permanent: false },
    ];
  },
  async headers() {
    return [
      {
        source: "/(.*)",
        headers: [
          { key: "X-Frame-Options", value: "SAMEORIGIN" },
          // Safe subset of a Content-Security-Policy: no clickjacking, no plugins, no <base> tag hijacking.
          // (A full script/style policy needs the inline scripts removed first, so it is not set here.)
          { key: "Content-Security-Policy", value: "frame-ancestors 'self'; base-uri 'self'; object-src 'none'" },
          { key: "Cross-Origin-Opener-Policy", value: "same-origin-allow-popups" },
          { key: "X-Content-Type-Options", value: "nosniff" },
          { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
          { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains" },
          { key: "Permissions-Policy", value: "camera=(), microphone=(self), geolocation=(), payment=(self)" },
        ],
      },
      // Full script/style policy, REPORT-ONLY for now: it blocks nothing, it only logs "Content-Security-Policy-Report-Only"
      // violations in the browser console. Browse the site once with the console open, fix anything flagged, then rename the
      // header to Content-Security-Policy to enforce it. (Enforcing it blind could break Pip, the 3D scenes or Stripe.)
      {
        source: "/(.*)",
        headers: [
          {
            key: "Content-Security-Policy-Report-Only",
            value: [
              "default-src 'self'",
              "script-src 'self' 'unsafe-inline' 'unsafe-eval' https://www.googletagmanager.com https://js.stripe.com",
              "style-src 'self' 'unsafe-inline'",
              "img-src 'self' data: blob: https:",
              "media-src 'self' blob: https:",
              "font-src 'self' data:",
              "worker-src 'self' blob:",
              "connect-src 'self' https://www.google-analytics.com https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com https://api.stripe.com",
              "frame-src 'self' https://www.youtube-nocookie.com https://player.vimeo.com https://www.loom.com https://drive.google.com https://js.stripe.com https://hooks.stripe.com",
              "form-action 'self' https://accounts.google.com",
              "object-src 'none'",
              "base-uri 'self'",
              "frame-ancestors 'self'",
            ].join("; "),
          },
        ],
      },
      // Signed-in pages and every API response: never stored by the browser or a shared school computer's cache.
      { source: "/api/:path*", headers: [{ key: "Cache-Control", value: "no-store" }] },
      { source: "/(student|teacher|admin|institution|account|onboarding|welcome)/:path*", headers: [{ key: "Cache-Control", value: "no-store" }] },
      // Fonts never change under the same file name: cache them for a year so repeat visits (and Cloudflare) never re-fetch them.
      { source: "/vendor/three.module.min.js", headers: [{ key: "Cache-Control", value: "public, max-age=31536000, immutable" }] },
      { source: "/fonts/:file(.+\\.woff2)", headers: [{ key: "Cache-Control", value: "public, max-age=31536000, immutable" }] },
      // Brand images: a day, then revalidate in the background.
      { source: "/brand/:file*", headers: [{ key: "Cache-Control", value: "public, max-age=86400, stale-while-revalidate=604800" }] },
    ];
  },
};

export default nextConfig;
