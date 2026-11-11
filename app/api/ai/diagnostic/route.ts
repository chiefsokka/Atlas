import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { generateDiagnostic } from "@/lib/diagnostics";

export const runtime = "nodejs";
export const maxDuration = 60;

export const GET = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  const reports = await prisma.diagnosticReport.findMany({
    where: { studentId: session.user.id },
    orderBy: { generatedAt: "desc" },
    take: 10,
    include: { subject: { select: { name: true, color: true } } },
  });
  return Response.json({ reports });
});

/** Manually trigger a diagnostic run (also auto-triggered after mock exams). */
export const POST = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  await requirePro(session.user, null, "Diagnostic tests");
  await enforceRateLimit(`diagnostic:${session.user.id}`, 5, 86_400_000);

  const report = await generateDiagnostic(session.user.id);
  if (!report) {
    return Response.json(
      { error: "Not enough performance data yet. Attempt some questions or complete a mock exam first." },
      { status: 422 }
    );
  }
  return Response.json({ report }, { status: 201 });
});
