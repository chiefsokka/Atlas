/** Web app manifest for the installable Atlas Admin app (installs the /admin portal with its own icon, full screen). */
export const dynamic = "force-static";

export function GET() {
  const manifest = {
    name: "Atlas Admin",
    short_name: "Atlas Admin",
    description: "Run Atlas: new users, subscriptions and teacher approvals.",
    id: "/admin/dashboard",
    start_url: "/admin/dashboard",
    scope: "/admin/",
    display: "standalone",
    orientation: "any",
    background_color: "#0E1713",
    theme_color: "#0E1713",
    icons: [
      { src: "/brand/admin-192.png", sizes: "192x192", type: "image/png", purpose: "any" },
      { src: "/brand/admin-512.png", sizes: "512x512", type: "image/png", purpose: "any" },
      { src: "/brand/admin-maskable-512.png", sizes: "512x512", type: "image/png", purpose: "maskable" },
    ],
    shortcuts: [
      { name: "Teacher verification", url: "/admin/teacher-verification" },
      { name: "Users", url: "/admin/users" },
      { name: "Analytics", url: "/admin/analytics" },
    ],
  };
  return new Response(JSON.stringify(manifest), {
    headers: { "Content-Type": "application/manifest+json", "Cache-Control": "public, max-age=3600" },
  });
}
