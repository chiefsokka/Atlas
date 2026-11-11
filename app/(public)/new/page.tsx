import type { Metadata } from "next";
import { CompassLanding } from "@/components/marketing/compass/compass-landing";

export const metadata: Metadata = {
  title: "Atlas — the anatomy of the compass (preview)",
  robots: { index: false, follow: false },
};

/** Preview of the redesigned landing page. The live landing at / is untouched until this is approved. */
export default function NewLandingPreview() {
  return <CompassLanding />;
}
