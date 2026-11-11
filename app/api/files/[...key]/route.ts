import { readFile } from "fs/promises";
import path from "path";
import { requireAuth } from "@/lib/auth";
import { prisma } from "@/lib/prisma";
import { MIME } from "@/lib/storage";
import { handler } from "@/lib/validation";

/**
 * Auth-gated file serving. Looks in the database first (StoredFile), then falls back to local disk
 * uploads. Path traversal is blocked by resolving inside ./uploads only.
 * Supports HTTP Range requests (needed for video seeking/playback on Safari and iOS).
 * ARCHITECTURE: with the S3 driver, replace with presigned-URL redirects.
 */
function serve(req: Request, data: Uint8Array<ArrayBuffer>, type: string): Response {
  const base = {
    "Content-Type": type,
    "Cache-Control": "private, max-age=3600",
    "Content-Disposition": "inline",
    "X-Content-Type-Options": "nosniff",
    "Accept-Ranges": "bytes",
  };
  const size = data.byteLength;
  const range = req.headers.get("range");
  const m = range ? /^bytes=(\d*)-(\d*)$/.exec(range.trim()) : null;
  if (m && (m[1] || m[2])) {
    let start: number;
    let end: number;
    if (m[1] === "") {
      // suffix range: the last N bytes
      start = Math.max(0, size - Number(m[2]));
      end = size - 1;
    } else {
      start = Number(m[1]);
      end = m[2] ? Math.min(Number(m[2]), size - 1) : size - 1;
    }
    if (start >= size || start > end) {
      return new Response(null, { status: 416, headers: { ...base, "Content-Range": `bytes */${size}` } });
    }
    return new Response(data.slice(start, end + 1), {
      status: 206,
      headers: { ...base, "Content-Range": `bytes ${start}-${end}/${size}`, "Content-Length": String(end - start + 1) },
    });
  }
  return new Response(data.slice(), { headers: { ...base, "Content-Length": String(size) } });
}

export const GET = handler(async (req: Request, { params }: { params: { key: string[] } }) => {
  await requireAuth();

  const key = params.key.join("/");

  const stored = await prisma.storedFile.findUnique({ where: { key } });
  if (stored) {
    return serve(req, new Uint8Array(stored.data), stored.mime);
  }

  const uploadsRoot = path.resolve(process.cwd(), "uploads");
  const target = path.resolve(uploadsRoot, ...params.key);
  if (!target.startsWith(uploadsRoot + path.sep)) {
    return Response.json({ error: "Invalid path" }, { status: 400 });
  }

  try {
    const data = await readFile(target);
    const ext = path.extname(target).toLowerCase();
    return serve(req, new Uint8Array(data), MIME[ext] ?? "application/octet-stream");
  } catch {
    return Response.json({ error: "File not found" }, { status: 404 });
  }
});
