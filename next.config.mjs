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
      // Fonts never change under the same file name: cache them for a year so repeat visits (and Cloudflare) never re-fetch them.
      { source: "/fonts/:file(.+\\.woff2)", headers: [{ key: "Cache-Control", value: "public, max-age=31536000, immutable" }] },
      // Brand images: a day, then revalidate in the background.
      { source: "/brand/:file*", headers: [{ key: "Cache-Control", value: "public, max-age=86400, stale-while-revalidate=604800" }] },
    ];
  },
};

export default nextConfig;
