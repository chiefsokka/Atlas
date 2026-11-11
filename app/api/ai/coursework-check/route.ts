import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { completeJson, courseworkPrompt, getAiSettings } from "@/lib/anthropic";
import { enforceRateLimit } from "@/lib/rate-limit";
import { saveFile } from "@/lib/storage";
import { trackEvent } from "@/lib/activity";

export const runtime = "nodejs";
export const maxDuration = 120;

const VALID_TYPES = new Set([
  "PERSONAL_PROJECT",
  "EPORTFOLIO_DRAMA",
  "EPORTFOLIO_DESIGN",
  "EPORTFOLIO_ART",
  "COURSEWORK_OTHER",
]);

/**
 * AI Coursework Checker: multipart upload (file + type) → store file →
 * extract text → Claude criterion-based review → persist feedback.
 *
 * Text sources: pasted text (`textContent`) or a PDF, which is sent to the model as a native
 * document so no extraction library is needed. Word files need their text pasted.
 */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  await requirePro(session.user, null, "The coursework checker");
  const settings = await getAiSettings();
  await enforceRateLimit(`coursework:${session.user.id}`, settings.courseworkCheckLimit, 86_400_000);

  const form = await req.formData();
  const file = form.get("file");
  const type = String(form.get("type") ?? "");
  const title = form.get("title") ? String(form.get("title")).slice(0, 200) : null;
  const textContent = form.get("textContent") ? String(form.get("textContent")) : "";
  // Everything pasted is sent to the AI provider, so cap it (about 12,000 words): protects cost and response time.
  if (textContent.length > 80_000) {
    return Response.json({ error: "That text is too long. Please paste up to about 12,000 words, or upload it as a PDF." }, { status: 413 });
  }

  const hasFile = file instanceof File && file.size > 0;
  if (!VALID_TYPES.has(type)) return Response.json({ error: "Invalid submission type" }, { status: 400 });
  if (!hasFile && textContent.trim().length < 50) {
    return Response.json({ error: "Upload a PDF or paste at least a few sentences of your work." }, { status: 400 });
  }

  const upload = hasFile ? (file as File) : null;
  const isPdf = !!upload && (upload.type === "application/pdf" || upload.name.toLowerCase().endsWith(".pdf"));
  if (hasFile && !isPdf && textContent.trim().length < 50) {
    return Response.json(
      { error: "Word files cannot be read yet. Upload a PDF, or paste your text into the box." },
      { status: 400 }
    );
  }

  const saved = upload ? await saveFile(upload, "coursework") : null;

  let aiFeedback: unknown = null;
  try {
    const prompt = courseworkPrompt(type, textContent.trim() || "(The student's work is in the attached PDF.)");
    const pdfs =
      upload && isPdf && !textContent.trim() ? [Buffer.from(await upload.arrayBuffer()).toString("base64")] : undefined;
    aiFeedback = await completeJson({ ...prompt, pdfs });
  } catch (err) {
    console.error("[coursework-check] AI failed:", err);
    return Response.json(
      { error: "We could not generate feedback just now. Please try again in a minute." },
      { status: 502 }
    );
  }

  const submission = await prisma.courseWorkSubmission.create({
    data: {
      studentId: session.user.id,
      type: type as never,
      title,
      fileUrl: saved?.url ?? "",
      aiFeedback: (aiFeedback as object) ?? undefined,
    },
  });

  void trackEvent(session.user.id, "coursework_submitted", { type, submissionId: submission.id });
  return Response.json({ submission }, { status: 201 });
});

export const GET = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  const submissions = await prisma.courseWorkSubmission.findMany({
    where: { studentId: session.user.id },
    orderBy: { submittedAt: "desc" },
  });
  return Response.json({ submissions });
});
