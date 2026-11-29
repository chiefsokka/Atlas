import { redirect } from "next/navigation";
import type { Metadata } from "next";
import { auth } from "@/lib/auth";
import { prisma } from "@/lib/prisma";
import { WelcomeRedirect } from "@/components/shared/welcome-redirect";

export const metadata: Metadata = { title: "Welcome", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";

const HOME: Record<string, string> = {
  STUDENT: "/student/dashboard",
  TEACHER: "/teacher/dashboard",
  ADMIN: "/admin/dashboard",
  INSTITUTION_ADMIN: "/institution/dashboard",
};

/**
 * Landing point after "Continue with Google". A student who has not finished setup (no MYP year yet) goes through the
 * same first-run + profile steps as an email sign-up; everyone else goes straight to their own dashboard.
 */
export default async function WelcomePage() {
  const session = await auth();
  if (!session?.user?.id) redirect("/login");
  const role = session.user.role as string;

  if (role === "STUDENT") {
    const profile = await prisma.studentProfile.findUnique({ where: { userId: session.user.id }, select: { mypYear: true } });
    if (!profile?.mypYear) return <WelcomeRedirect to="/onboarding" firstRun />;
  }
  redirect(HOME[role] ?? "/login");
}
