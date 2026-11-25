import { renderOg } from "@/lib/og-art";

export const runtime = "edge";
export const alt = "Atlas — The MYP, charted.";
export const size = { width: 1200, height: 630 };
export const contentType = "image/png";

export default function OgImage() {
  return renderOg();
}
