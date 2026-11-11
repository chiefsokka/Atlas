"use client";

import { useReducedMotion } from "framer-motion";
import { cn } from "@/lib/utils";

/**
 * Ambient animated gradient-orb background. Pure CSS/SVG — no external media.
 * Drop behind a glass-panel hero or card section. Disables drift animation
 * when the user prefers reduced motion (orbs stay static instead).
 */
export function AmbientGlow({ className, dense = false }: { className?: string; dense?: boolean }) {
  const reduce = useReducedMotion();

  return (
    <div className={cn("pointer-events-none absolute inset-0 overflow-hidden", className)} aria-hidden>
      <div
        className={cn(
          "absolute -left-24 -top-24 h-[28rem] w-[28rem] rounded-full bg-accent/30 blur-3xl",
          !reduce && "animate-glow-drift"
        )}
      />
      <div
        className={cn(
          "absolute -right-32 top-1/3 h-[32rem] w-[32rem] rounded-full bg-premium/25 blur-3xl",
          !reduce && "animate-glow-drift-slow"
        )}
      />
      <div
        className={cn(
          "absolute bottom-[-6rem] left-1/3 h-[24rem] w-[24rem] rounded-full bg-accent-light/50 blur-3xl",
          !reduce && "animate-glow-drift"
        )}
      />
      {dense && (
        <div
          className={cn(
            "absolute right-1/4 bottom-0 h-64 w-64 rounded-full bg-success/20 blur-3xl",
            !reduce && "animate-glow-drift-slow"
          )}
        />
      )}
      {/* subtle grain/gradient wash to keep it feeling premium, not neon */}
      <div className="absolute inset-0 bg-gradient-to-b from-transparent via-transparent to-bg/40" />
    </div>
  );
}
