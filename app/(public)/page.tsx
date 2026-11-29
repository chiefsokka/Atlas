import { CompassLanding } from "@/components/marketing/compass/compass-landing";
import { pageMeta } from "@/lib/seo";

export const metadata = {
  ...pageMeta({
    title: "Atlas — IB MYP Revision: Question Bank, AI Tutor & Flashcards",
    description: "Revise the IB MYP with exam-style questions and mark schemes, an AI tutor that teaches, flashcards, coursework feedback and a study plan. Free to start.",
    path: "/",
  }),
  title: { absolute: "Atlas — IB MYP Revision: Question Bank, AI Tutor & Flashcards" },
};

/**
 * Landing page: the anatomy of the compass (immersive 3D scene, see components/marketing/compass).
 * The previous landing (v2, soft redesign) is kept at /old as a restore point.
 */
export default function HomePage() {
  return <CompassLanding />;
}
