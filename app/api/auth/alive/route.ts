import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";

/**
 * Is this device's session still valid? 204 when it is, 401 when it was signed out from another device (or the
 * password changed). The SessionGuard on the client polls this and returns the user to the landing page.
 */
export const GET = handler(async () => {
  await requireRole(["STUDENT", "TEACHER", "ADMIN", "INSTITUTION_ADMIN"]).catch((e) => {
    // an unverified teacher is still signed in; only a real 401 means the session is gone
    if (e instanceof Response && e.status === 403) return null;
    throw e;
  });
  return new Response(null, { status: 204, headers: { "Cache-Control": "no-store" } });
});
