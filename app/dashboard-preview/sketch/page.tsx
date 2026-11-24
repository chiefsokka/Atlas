import { notFound } from "next/navigation";

// Temporary design-check route, switched off. (It broke the build: browser-only code ran during prerender.)
export default function SketchPreviewPage() {
  notFound();
}
