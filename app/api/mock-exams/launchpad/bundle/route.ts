import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { launchpadGet, type BundleExam } from "@/lib/launchpad";

/** The Atlas mock-exam bundle, read live from Launchpad so the two lists can never drift apart. */
export const GET = handler(async () => {
  await requireRole(["STUDENT"]);
  const { exams } = await launchpadGet<{ exams: BundleExam[] }>("/api/atlas/bundle");
  return Response.json({ exams });
});
