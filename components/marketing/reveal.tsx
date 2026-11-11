"use client";

import { motion, useReducedMotion, type Variants } from "framer-motion";
import type { ReactNode } from "react";

/**
 * Scroll-triggered reveal wrapper. Wrap any section/card with this instead of
 * hand-rolling whileInView props each time. Staggers children automatically
 * when `stagger` is set. Honors prefers-reduced-motion (renders inert).
 */
export function Reveal({
  children,
  delay = 0,
  y = 16,
  stagger,
  className,
}: {
  children: ReactNode;
  delay?: number;
  y?: number;
  stagger?: number;
  className?: string;
}) {
  const reduce = useReducedMotion();

  if (reduce) {
    return <div className={className}>{children}</div>;
  }

  const variants: Variants = stagger
    ? {
        hidden: {},
        show: { transition: { staggerChildren: stagger, delayChildren: delay } },
      }
    : {
        hidden: { opacity: 0, y },
        show: { opacity: 1, y: 0, transition: { duration: 0.5, delay, ease: "easeOut" } },
      };

  return (
    <motion.div
      initial="hidden"
      whileInView="show"
      viewport={{ once: true, margin: "-80px" }}
      variants={variants}
      className={className}
    >
      {children}
    </motion.div>
  );
}

/** Child item for use inside a staggered <Reveal stagger=...>. */
export function RevealItem({
  children,
  y = 16,
  className,
}: {
  children: ReactNode;
  y?: number;
  className?: string;
}) {
  const reduce = useReducedMotion();
  if (reduce) return <div className={className}>{children}</div>;

  return (
    <motion.div
      variants={{
        hidden: { opacity: 0, y },
        show: { opacity: 1, y: 0, transition: { duration: 0.45, ease: "easeOut" } },
      }}
      className={className}
    >
      {children}
    </motion.div>
  );
}
