import { LANDING_V2_HTML } from "@/components/marketing/lx/landing-html";
import { LandingV2Behavior } from "@/components/marketing/lx/landing-behavior";
import { StreakLayer } from "@/components/shared/streak-bg";

const HTML = LANDING_V2_HTML;

/**
 * Landing page (v2, soft redesign). Markup is generated from landing-redesign/index.html so the approved
 * mockup and the live page cannot drift apart. Fully server-rendered; <LandingV2Behavior /> only adds interaction.
 * The previous landing lives in components/marketing/lp (kept for the restore point).
 */
export const metadata = { robots: { index: false, follow: false } };

/** The previous landing page, kept as a restore point at /old. */
export default function OldLandingPage() {
  return (
    <>
      <StreakLayer intensity={1} />
      <div className="lx" dangerouslySetInnerHTML={{ __html: HTML }} />
      <LandingV2Behavior />
    </>
  );
}
