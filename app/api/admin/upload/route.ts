import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { saveFile } from "@/lib/storage";

/** Admin file upload (PDFs, mark schemes, book files, covers). Returns the URL. */
export const POST = handler(async (req: Request) => {
  await requireRole(["ADMIN"]);
  const form = await req.formData();
  const file = form.get("file");
  const folder = String(form.get("folder") ?? "content");
  if (!(file instanceof File)) return Response.json({ error: "File required" }, { status: 400 });
  const saved = await saveFile(file, folder);
  return Response.json({ url: saved.url, key: saved.key }, { status: 201 });
});
