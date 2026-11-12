import type { Metadata } from "next";
import { SketchDemo } from "./demo";

// Design check: the first-sign-in sketch drawn over a stand-in for the real Today page (same offsets as the portal shell).
export const metadata: Metadata = { title: "Sketch preview · Atlas", robots: { index: false, follow: false } };

export default function SketchPreviewPage() {
  return <SketchDemo />;
}
