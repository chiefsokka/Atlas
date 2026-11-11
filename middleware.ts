import { withAuth } from "next-auth/middleware";
import { getToken } from "next-auth/jwt";
import { NextResponse, type NextRequest } from "next/server";
import type { NextFetchEvent } from "next/server";

/**
 * Global route protection.
 *   /student/*      → STUDENT
 *   /teacher/*      → TEACHER
 *   /admin/*        → ADMIN
 *   /institution/*  → INSTITUTION_ADMIN
 * Admins may view any portal (support/debugging).
 * Users with mustChangePassword are forced to /change-password.
 * Signed-in users who open the homepage, /login or /signup land in their dashboard instead.
 */
const portalForRole: Record<string, string> = {
  STUDENT: "/student",
  TEACHER: "/teacher",
  ADMIN: "/admin",
  INSTITUTION_ADMIN: "/institution",
};

/** Where a signed-in user's home is. A session with no (or an unknown) role goes to the sign-in page, never to a made-up /x/dashboard URL. */
function dashboardFor(role: string | undefined): string {
  const portal = role ? portalForRole[role] : undefined;
  return portal ? `${portal}/dashboard` : "/login";
}

const guarded = withAuth(
  function middleware(req) {
    const token = req.nextauth.token;
    const path = req.nextUrl.pathname;
    const role = token?.role as string | undefined;

    if (token?.mustChangePassword && path !== "/change-password") {
      return NextResponse.redirect(new URL("/change-password", req.url));
    }

    // Unverified teachers only see the "waiting for verification" page; verified ones never need it.
    const pendingTeacher = role === "TEACHER" && Boolean(token?.teacherPending);
    if (path === "/teacher-pending") {
      if (!pendingTeacher) return NextResponse.redirect(new URL(dashboardFor(role), req.url));
      return NextResponse.next();
    }
    if (pendingTeacher && path.startsWith("/teacher")) {
      return NextResponse.redirect(new URL("/teacher-pending", req.url));
    }

    const required: [string, string][] = [
      ["/student", "STUDENT"],
      ["/teacher", "TEACHER"],
      ["/admin", "ADMIN"],
      ["/institution", "INSTITUTION_ADMIN"],
    ];

    for (const [prefix, requiredRole] of required) {
      if (path.startsWith(prefix)) {
        if (role !== requiredRole && role !== "ADMIN") {
          return NextResponse.redirect(new URL(dashboardFor(role), req.url));
        }
      }
    }

    return NextResponse.next();
  },
  {
    callbacks: {
      authorized: ({ token }) => Boolean(token) && !token?.revoked,
    },
    pages: { signIn: "/login" },
  }
);

const SIGNED_OUT_ONLY = ["/", "/login", "/signup"];

export default async function middleware(req: NextRequest, event: NextFetchEvent) {
  const path = req.nextUrl.pathname;
  if (SIGNED_OUT_ONLY.includes(path)) {
    const token = await getToken({ req, secret: process.env.NEXTAUTH_SECRET });
    if (token) {
      const role = token.role as string | undefined;
      const dest = token.mustChangePassword
        ? "/change-password"
        : dashboardFor(role);
      return NextResponse.redirect(new URL(dest, req.url));
    }
    return NextResponse.next();
  }
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  return (guarded as any)(req, event);
}

export const config = {
  matcher: [
    "/",
    "/login",
    "/signup",
    "/student/:path*",
    "/teacher/:path*",
    "/teacher-pending",
    "/admin/:path*",
    "/institution/:path*",
    "/onboarding/:path*",
    "/change-password",
    "/account",
  ],
};
