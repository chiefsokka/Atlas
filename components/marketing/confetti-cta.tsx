"use client";

import Link from "next/link";
import { useRef } from "react";
import { Button, type ButtonProps } from "@/components/ui/button";
import { useConfettiBurst } from "@/components/marketing/confetti-burst";

/**
 * The primary "Start free trial" CTA. One deliberate moment of delight: a
 * confetti burst fired from the button's own position on click, then
 * navigates as normal. Reduced-motion users get the click with no burst.
 */
export function ConfettiCta({
  href,
  children,
  size = "lg",
  className,
}: {
  href: string;
  children: React.ReactNode;
  size?: ButtonProps["size"];
  className?: string;
}) {
  const btnRef = useRef<HTMLAnchorElement>(null);
  const fire = useConfettiBurst();

  const handleClick = () => {
    const el = btnRef.current;
    if (!el) return;
    const rect = el.getBoundingClientRect();
    fire(rect.left + rect.width / 2, rect.top + rect.height / 2);
  };

  return (
    <Button size={size} className={className} asChild>
      <Link href={href} ref={btnRef} onClick={handleClick}>
        {children}
      </Link>
    </Button>
  );
}
