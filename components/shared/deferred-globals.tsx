"use client";

import dynamic from "next/dynamic";
import { useEffect, useState } from "react";

/**
 * Decorative and non-urgent helpers that used to ship in every page's first JavaScript bundle. They are now loaded in their own
 * chunks, after the page has painted and the browser is idle, so the first screen appears sooner and scrolling is not competing
 * with startup work. Nothing here is needed to read or use the page.
 */
const PipHelper = dynamic(() => import("@/components/shared/pip-helper").then((m) => m.PipHelper), { ssr: false });
const GlassFx = dynamic(() => import("@/components/shared/glass-fx").then((m) => m.GlassFx), { ssr: false });
const ThemeFx = dynamic(() => import("@/components/shared/theme-fx").then((m) => m.ThemeFx), { ssr: false });
const TiltFx = dynamic(() => import("@/components/shared/tilt-fx").then((m) => m.TiltFx), { ssr: false });
const GlideFx = dynamic(() => import("@/components/shared/glide-fx").then((m) => m.GlideFx), { ssr: false });
const ModePrompt = dynamic(() => import("@/components/shared/mode-prompt").then((m) => m.ModePrompt), { ssr: false });
const SchoolPrompt = dynamic(() => import("@/components/shared/school-prompt").then((m) => m.SchoolPrompt), { ssr: false });

export function DeferredGlobals() {
  const [ready, setReady] = useState(false);
  useEffect(() => {
    const go = () => setReady(true);
    const w = window as Window & { requestIdleCallback?: (cb: () => void, o?: { timeout: number }) => number };
    if (w.requestIdleCallback) {
      const id = w.requestIdleCallback(go, { timeout: 1500 });
      return () => (window as Window & { cancelIdleCallback?: (n: number) => void }).cancelIdleCallback?.(id);
    }
    const t = window.setTimeout(go, 600);
    return () => window.clearTimeout(t);
  }, []);
  if (!ready) return null;
  return (
    <>
      <PipHelper />
      <GlassFx />
      <ThemeFx />
      <TiltFx />
      <GlideFx />
      <ModePrompt />
      <SchoolPrompt />
    </>
  );
}
