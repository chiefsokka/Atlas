import { readFile } from "fs/promises";
import path from "path";
import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { enforceRateLimit } from "@/lib/rate-limit";
import { exemplarAccess } from "@/lib/exemplar-access";
import { handler } from "@/lib/validation";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

/** Exemplar PDFs are private files in ./private/exemplars: signed-in students on the right plan only (not public static files). */
export const GET = handler(async (_req: Request, { params }: { params: { name: string } }) => {
  const session = await requireAuth();
  await enforceRateLimit(`content:${session.user.id}`, 120, 60_000);
  const name = params.name;
  if (!/^[a-z0-9-]+\.pdf$/i.test(name)) return Response.json({ error: "Not found" }, { status: 404 });

  const row = await prisma.exemplar.findFirst({ where: { fileUrl: `/exemplars/${name}` }, select: { id: true } });
  if (!row) return Response.json({ error: "Not found" }, { status: 404 });
  const can = await exemplarAccess(session.user);
  if (!can(row.id)) return Response.json({ error: "Your plan includes one exemplar. Pro unlocks them all.", paywalled: true, need: "PRO" }, { status: 403 });

  try {
    const data = await readFile(path.join(process.cwd(), "private", "exemplars", name));
    return new Response(new Uint8Array(data), {
      headers: {
        "Content-Type": "application/pdf",
        "Content-Disposition": `inline; filename="${name}"`,
        "Cache-Control": "private, max-age=600",
        "X-Content-Type-Options": "nosniff",
      },
    });
  } catch {
    return Response.json({ error: "File not found" }, { status: 404 });
  }
});
