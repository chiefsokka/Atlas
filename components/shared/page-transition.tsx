"use client";

import { usePathname } from "next/navigation";

/**
 * Fades and lifts page content in whenever the route changes (keyed on the pathname).
 * Pure CSS (see .page-enter in globals.css), so it also runs before hydration and respects
 * prefers-reduced-motion. Used inside the persistent shells so headers/sidebars stay put.
 */
export function PageTransition({ children, className = "" }: { children: React.ReactNode; className?: string }) {
  const pathname = usePathname();
  return (
    <div key={pathname} className={`page-enter ${className}`}>
      {children}
    </div>
  );
}
