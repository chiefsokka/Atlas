"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import Link from "next/link";
import { ThemeButton } from "@/components/shared/theme-picker";
import { usePathname } from "next/navigation";
import { Menu, X } from "lucide-react";
import { cn } from "@/lib/utils";

const LINKS = [
  { href: "/about", label: "About" },
  { href: "/pricing", label: "Pricing" },
];

/**
 * Public site header: a floating Liquid Glass toolbar. A lens of light slides to whichever link you hover or focus,
 * the pill tightens once you scroll, and the bar reads as glass over both the dark landing hero and the paper pages.
 * The glass layer is separate from the content so the mobile menu's positioning is never trapped by the blur.
 */
export function SiteHeader() {
  const pathname = usePathname();
  const onLanding = pathname === "/" || pathname === "/new" || pathname === "/old";
  const [open, setOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);
  const slider = useRef<HTMLDivElement>(null);
  const glow = useRef<HTMLSpanElement>(null);

  useEffect(() => setOpen(false), [pathname]);
  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 24);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  const move = useCallback((el: HTMLElement | null) => {
    const s = slider.current;
    const g = glow.current;
    if (!s || !g) return;
    if (!el) {
      s.dataset.on = "false";
      return;
    }
    g.style.width = `${el.offsetWidth}px`;
    g.style.transform = `translateX(${el.offsetLeft}px)`;
    s.dataset.on = "true";
  }, []);

  const tone = onLanding ? "lx-head" : "text-text-primary";

  return (
    <>
    {!onLanding && <div className="h-[86px]" aria-hidden />}
    <header className={cn("lg-toolbar transition-[top,width] duration-500", onLanding && "lx-head", scrolled && "!top-2 !w-[min(820px,calc(100%-20px))]")} style={{ transitionTimingFunction: "var(--lg-ease)" }}>
      <div className={cn("absolute inset-0 rounded-full", onLanding ? "lx-bar" : "lg")} aria-hidden />
      <div className={cn("relative flex h-14 items-center justify-between gap-2 px-3 pl-5 md:grid md:grid-cols-[1fr_auto_1fr] md:px-4 md:pl-7", tone)}>
        <div className="hidden items-center md:flex">
          <nav className="hidden md:block" aria-label="Main">
            <div ref={slider} className="lg-slider" data-on="false" onPointerLeave={() => move(null)}>
              <span ref={glow} className="lg-slider-glow" aria-hidden />
              {LINKS.map((l) => (
                <Link
                  key={l.href}
                  href={l.href}
                  aria-current={pathname === l.href ? "page" : undefined}
                  onPointerEnter={(e) => move(e.currentTarget)}
                  onFocus={(e) => move(e.currentTarget)}
                  onBlur={() => move(null)}
                  className={cn(
                    "relative rounded-full px-4 py-2 text-[15px] transition-opacity",
                    pathname === l.href ? "font-medium opacity-100" : "opacity-80 hover:opacity-100"
                  )}
                >
                  {l.label}
                </Link>
              ))}
            </div>
          </nav>
        </div>

        <Link
          href="/"
          aria-label="Atlas home"
          className="font-display md:col-start-2 text-[28px] leading-none tracking-[0.04em] focus-visible:ring-offset-0"
        >
          Atlas
        </Link>

        <div className="flex items-center justify-end gap-1 sm:gap-2 md:col-start-3">
          <ThemeButton className="grid h-11 w-11 place-items-center rounded-full" />
          <Link href="/login" className="rounded-full px-3 py-2 text-[15px] opacity-90 transition-opacity hover:opacity-100">
            Log in
          </Link>
          <Link
            href="/signup"
            className="btn-glass pal-cta lx-cta hidden rounded-full px-4 py-2 text-[14px] font-medium shadow-[inset_0_1px_0_rgba(255,255,255,0.55),0_8px_20px_-10px_rgba(0,0,0,0.5)] sm:inline-flex"
          >
            Get started
          </Link>
          <button
            type="button"
            className="grid h-10 w-10 place-items-center rounded-full transition-colors hover:bg-white/10 md:hidden"
            aria-label={open ? "Close menu" : "Open menu"}
            aria-expanded={open}
            aria-controls="site-menu"
            onClick={() => setOpen((v) => !v)}
          >
            {open ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
          </button>
        </div>
      </div>

      {open && (
        <nav
          id="site-menu"
          className={cn("lg-pop absolute left-0 right-0 top-[calc(100%+8px)] rounded-[28px] p-3 md:hidden", onLanding ? "lx-bar" : "lg")}
          aria-label="Mobile"
        >
          <ul className="space-y-1">
            {LINKS.map((l) => (
              <li key={l.href}>
                <Link href={l.href} className="block rounded-2xl px-4 py-3 text-lg transition-colors hover:bg-white/15">
                  {l.label}
                </Link>
              </li>
            ))}
            <li>
              <Link href="/signup" className="pal-cta lx-cta block rounded-2xl px-4 py-3 text-center text-lg font-medium">
                Get started
              </Link>
            </li>
          </ul>
        </nav>
      )}
    </header>
    </>
  );
}
