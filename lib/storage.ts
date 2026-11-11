import { mkdir, writeFile } from "fs/promises";
import path from "path";
import crypto from "crypto";
import { prisma } from "@/lib/prisma";

/**
 * Storage abstraction. Drivers (STORAGE_DRIVER):
 *   "local" — files on disk under ./uploads (default for local development).
 *   "db"    — files stored in Postgres (StoredFile). Default on Vercel, which has no writable disk.
 *   "s3"    — reserved; not implemented yet.
 * Every call site goes through saveFile(); files are served by /api/files/[...key] (auth-checked).
 *
 * NOTE: Vercel serverless requests are limited to ~4.5 MB, so on Vercel uploads above that size
 * are rejected by the platform before reaching this code. Larger files need a presigned/blob upload.
 */

const ALLOWED_EXTENSIONS = new Set([".pdf", ".docx", ".doc", ".png", ".jpg", ".jpeg", ".webp", ".mp4", ".webm", ".mov"]);
const MAX_FILE_BYTES = 25 * 1024 * 1024; // 25 MB
const MAX_DB_VIDEO_BYTES = 4 * 1024 * 1024; // keep database rows small; use a video link for longer clips

export const MIME: Record<string, string> = {
  ".mp4": "video/mp4",
  ".webm": "video/webm",
  ".mov": "video/quicktime",
  ".pdf": "application/pdf",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".webp": "image/webp",
  ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
  ".doc": "application/msword",
};

export interface SavedFile {
  url: string;
  key: string;
  size: number;
}

export function storageDriver(): "local" | "db" | "s3" {
  const explicit = process.env.STORAGE_DRIVER;
  if (explicit === "s3" || explicit === "db" || explicit === "local") return explicit;
  return process.env.VERCEL ? "db" : "local";
}

export async function saveFile(file: File, folder: string): Promise<SavedFile> {
  const ext = path.extname(file.name).toLowerCase();
  if (!ALLOWED_EXTENSIONS.has(ext)) {
    throw Response.json({ error: `File type ${ext || "(none)"} not allowed` }, { status: 400 });
  }
  if (file.size > MAX_FILE_BYTES) {
    throw Response.json({ error: "File exceeds 25 MB limit" }, { status: 400 });
  }

  if ([".mp4", ".webm", ".mov"].includes(ext) && storageDriver() === "db" && file.size > MAX_DB_VIDEO_BYTES) {
    throw Response.json(
      { error: "Video is too large to upload here. Upload it to YouTube (unlisted) or Vimeo and paste the link instead." },
      { status: 413 }
    );
  }

  const safeFolder = folder.replace(/[^a-z0-9-_]/gi, "");
  const key = `${safeFolder}/${crypto.randomUUID()}${ext}`;
  const buffer = Buffer.from(await file.arrayBuffer());

  const driver = storageDriver();
  if (driver === "s3") {
    // TODO(S3): implement with @aws-sdk/client-s3 — PutObjectCommand to S3_BUCKET_NAME, return CDN/public URL.
    throw Response.json({ error: "S3 driver not configured yet" }, { status: 501 });
  }

  if (driver === "db") {
    await prisma.storedFile.create({
      data: { key, mime: MIME[ext] ?? "application/octet-stream", size: file.size, data: buffer },
    });
    return { url: `/api/files/${key}`, key, size: file.size };
  }

  const dir = path.join(process.cwd(), "uploads", safeFolder);
  await mkdir(dir, { recursive: true });
  await writeFile(path.join(process.cwd(), "uploads", key), buffer);
  // Served via /api/files/[...key] (auth-checked) rather than /public —
  // uploads may contain premium or private student content.
  return { url: `/api/files/${key}`, key, size: file.size };
}
