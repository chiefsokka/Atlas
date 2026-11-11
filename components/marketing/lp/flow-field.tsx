"use client";

import { useEffect, useRef } from "react";
import { startFlow } from "./flow";

/** A canvas of flowing contour lines. Decorative, ignores pointer events. */
export function FlowField({ tone = "dark", className = "" }: { tone?: "dark" | "light"; className?: string }) {
  const ref = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    return startFlow([el], reduce);
  }, []);

  return (
    <canvas
      ref={ref}
      data-tone={tone}
      aria-hidden="true"
      className={`pointer-events-none absolute inset-0 h-full w-full ${className}`}
    />
  );
}
