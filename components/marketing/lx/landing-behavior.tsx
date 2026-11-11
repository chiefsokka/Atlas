"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";
import { startLandingV2 } from "./start";

/** Interaction for the server-rendered landing v2 markup (.lx). Cleans up fully on unmount. */
export function LandingV2Behavior() {
  const router = useRouter();
  useEffect(() => {
    const root = document.querySelector<HTMLElement>(".lx");
    if (!root) return;
    // client-side navigation for internal links (hash links and modified clicks keep native behaviour)
    const onClick = (e: MouseEvent) => {
      const a = (e.target as Element).closest<HTMLAnchorElement>("a[href^='/']");
      if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      if (a.target && a.target !== "_self") return;
      e.preventDefault();
      router.push(a.getAttribute("href")!);
    };
    root.addEventListener("click", onClick);
    const stop = startLandingV2(root);
    return () => {
      root.removeEventListener("click", onClick);
      stop();
    };
  }, [router]);
  return null;
}
