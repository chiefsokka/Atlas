"use client";

import { ChartedBackdrop } from "@/components/shared/charted-backdrop";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { signOut, useSession } from "next-auth/react";
import { useTheme } from "next-themes";
import { ChevronsLeft, CornerDownLeft, LogOut, Moon, Search, Settings, Sun, type LucideIcon } from "lucide-react";
import { openThemePicker } from "@/components/shared/theme-picker";
import { cn, initials } from "@/lib/utils";
import { Dialog, DialogContent, DialogTitle } from "@/components/ui/dialog";
import { BrandMark } from "@/components/shared/brand-mark";
import { PaywallModal } from "@/components/shared/paywall-modal";
import { IdleScreensaver } from "@/components/shared/idle-screensaver";
import { NotificationsBell } from "@/components/shared/notifications-bell";
import { PageTransition } from "@/components/shared/page-transition";
import { StreakCanvas, StreakToggle } from "@/components/shared/streak-bg";

export interface NavItem {
  label: string;
  href: string;
  icon: LucideIcon;
  /** extra words the search matches (what the page is for) */
  hint?: string;
}
export interface NavGroup {
  label: string;
  icon: LucideIcon;
  items: NavItem[];
}

interface Hit {
  kind: string;
  title: string;
  sub?: string;
  href: string;
}
type Row = { key: string; icon?: LucideIcon; label: string; tag: string; sub?: string; href: string };

/**
 * Atlas portal shell, shared by the student, teacher, institution and admin portals.
 *
 * Navigation is a compact Liquid Glass rail: icons only, floating over the content. Hover it (mouse), focus into it
 * (keyboard) or tap it (touch) and it opens into a labelled sidebar; it closes when the pointer leaves, when you pick
 * a page, or when you tap outside. It overlays the page, so opening it never shifts the layout.
 * Search (Ctrl/Cmd+K or "/") finds pages and, through /api/search, subjects, lessons, videos, questions, flashcards and books.
 */
export function PortalShell({
  groups,
  title,
  children,
}: {
  groups: NavGroup[];
  title: string;
  children: React.ReactNode;
}) {
  const pathname = usePathname();
  const router = useRouter();
  const { data: session } = useSession();
  const { resolvedTheme, setTheme } = useTheme();
  const [menu, setMenu] = useState(false);
  const [jump, setJump] = useState(false);
  const [q, setQ] = useState("");
  const [sel, setSel] = useState(0);
  const [hits, setHits] = useState<Hit[]>([]);
  const inputRef = useRef<HTMLInputElement>(null);
  const railRef = useRef<HTMLElement>(null);
  const rootRef = useRef<HTMLDivElement>(null);
  const pointer = useRef<"mouse" | "touch">("mouse");
  const closeTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  /* The rail's open state lives in a ref + a data attribute, not in React state: opening it must never trigger a re-render
     (that is what made it hitch on phones). CSS does all of the animating. */
  const openRef = useRef(false);
  const setRail = useCallback((v: boolean) => {
    openRef.current = v;
    railRef.current?.setAttribute("data-open", String(v));
  }, []);

  const flat = useMemo(() => groups.flatMap((g) => g.items.map((i) => ({ group: g, item: i }))), [groups]);
  const current = useMemo(
    () =>
      flat
        .filter(({ item }) => pathname === item.href || pathname.startsWith(item.href + "/"))
        .sort((a, b) => b.item.href.length - a.item.href.length)[0],
    [flat, pathname]
  );
  const isActive = (href: string) => current?.item.href === href;

  /* Search rows: matching pages first, then content from the server. */
  const rows: Row[] = useMemo(() => {
    const t = q.trim().toLowerCase();
    const pages: Row[] = flat
      .filter(({ group, item }) => !t || `${item.label} ${group.label} ${item.hint ?? ""}`.toLowerCase().includes(t))
      .map(({ group, item }) => ({ key: item.href, icon: item.icon, label: item.label, tag: group.label, href: item.href }));
    const content: Row[] = hits.map((h, i) => ({ key: `${h.href}#${i}`, label: h.title, tag: h.kind, sub: h.sub, href: h.href }));
    return [...pages, ...content];
  }, [flat, q, hits]);

  useEffect(() => {
    const t = q.trim();
    if (t.length < 2) {
      setHits([]);
      return;
    }
    const ctl = new AbortController();
    const id = setTimeout(() => {
      fetch(`/api/search?q=${encodeURIComponent(t)}`, { signal: ctl.signal, cache: "no-store" })
        .then((r) => (r.ok ? r.json() : { hits: [] }))
        .then((d: { hits: Hit[] }) => setHits(d.hits ?? []))
        .catch(() => {});
    }, 180);
    return () => {
      clearTimeout(id);
      ctl.abort();
    };
  }, [q]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const el = e.target as HTMLElement | null;
      const typing = el?.tagName === "INPUT" || el?.tagName === "TEXTAREA" || el?.tagName === "SELECT" || el?.isContentEditable || Boolean(el?.closest?.("math-field, [contenteditable], [role=textbox], .ProseMirror"));
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        setJump((v) => !v);
      } else if (e.key === "/" && !typing) {
        e.preventDefault();
        setJump(true);
      } else if (e.key === "Escape") {
        setRail(false);
        setMenu(false);
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);
  useEffect(() => {
    if (jump) {
      setQ("");
      setSel(0);
      setHits([]);
    }
  }, [jump]);
  useEffect(() => setSel(0), [q, hits]);
  useEffect(() => {
    setMenu(false); // the rail stays as the user left it: it closes on pointer leave, outside click, Escape or its collapse button
  }, [pathname]);
  useEffect(() => () => { if (closeTimer.current) clearTimeout(closeTimer.current); }, []);
  /* The entrance (rail unfurl, bar drop) runs once; drop the marker afterwards so nothing re-triggers. */
  useEffect(() => {
    const id = setTimeout(() => rootRef.current?.removeAttribute("data-intro"), 2600);
    return () => clearTimeout(id);
  }, []);

  const go = (href: string) => {
    setJump(false);
    router.push(href);
  };

  /* Rail open/close. Mouse: hover opens, leaving closes (with a short grace period so a slip doesn't snap it shut).
     Touch: the first tap on the collapsed rail opens it (without following a link); picking a page or tapping outside closes it. */
  const cancelClose = useCallback(() => {
    if (closeTimer.current) {
      clearTimeout(closeTimer.current);
      closeTimer.current = null;
    }
  }, []);
  const openRail = useCallback(() => {
    cancelClose();
    if (!openRef.current) setRail(true);
  }, [cancelClose, setRail]);
  const closeRailSoon = useCallback(() => {
    cancelClose();
    closeTimer.current = setTimeout(() => setRail(false), 140);
  }, [cancelClose, setRail]);

  useEffect(() => {
    const onDown = (e: PointerEvent) => {
      if (openRef.current && railRef.current && !railRef.current.contains(e.target as Node)) setRail(false);
    };
    document.addEventListener("pointerdown", onDown, { passive: true });
    return () => document.removeEventListener("pointerdown", onDown);
  }, [setRail]);

  const railLink = (item: NavItem) => {
    const on = isActive(item.href);
    return (
      <li key={item.href}>
        <Link
          href={item.href}
          aria-current={on ? "page" : undefined}
          aria-label={item.label}
          className="lg-rail-item"
        >
          <span className="lg-rail-ico">
            <item.icon className={cn("h-[18px] w-[18px]", on ? "text-text-primary" : "text-text-muted")} aria-hidden />
          </span>
          <span className="lg-rail-label">{item.label}</span>
        </Link>
      </li>
    );
  };

  const home = groups[0].items[0].href;

  return (
    <div ref={rootRef} data-intro="" className="cu-portal relative isolate min-h-[100dvh]">
      <div className="lg-ambient" aria-hidden>
        <i />
        <i />
        <i />
        <StreakCanvas intensity={0.85} />
        <ChartedBackdrop className="cu-portal-backdrop" />
      </div>
      <a href="#main" className="sr-only focus:not-sr-only focus:absolute focus:left-3 focus:top-3 focus:z-[70] focus:rounded-btn focus:bg-surface focus:px-3 focus:py-2">
        Skip to content
      </a>

      {/* The rail: frame (fixed width, never reflows) + glass layer + clipped body */}
      <aside
        ref={railRef}
        className="lg-rail"
        data-open="false"
        aria-label={`${title} navigation`}
        onPointerDown={(e) => {
          pointer.current = e.pointerType === "mouse" || e.pointerType === "pen" ? "mouse" : "touch";
        }}
        onPointerEnter={(e) => {
          if (e.pointerType === "mouse") openRail();
        }}
        onPointerLeave={(e) => {
          if (e.pointerType === "mouse") closeRailSoon();
        }}
        onFocusCapture={() => {
          if (pointer.current === "mouse") openRail();
        }}
        onBlurCapture={(e) => {
          if (!railRef.current?.contains(e.relatedTarget as Node | null)) closeRailSoon();
        }}
        onClickCapture={(e) => {
          // touch: a tap on the collapsed rail opens it instead of navigating
          if (!openRef.current && pointer.current === "touch") {
            e.preventDefault();
            e.stopPropagation();
            openRail();
          }
        }}
      >
        <div className="lg lg-rail-glass" aria-hidden />
        <div className="lg-rail-body">
          <div className="flex h-[56px] shrink-0 items-center px-2 max-lg:px-1">
            <Link href={home} aria-label="Atlas home" className="flex h-10 items-center rounded-2xl">
              <span className="grid h-10 w-10 shrink-0 place-items-center">
                <BrandMark className="h-7 w-7" />
              </span>
              <span className="lg-rail-label font-display text-2xl leading-none tracking-[0.04em] text-text-primary">Atlas</span>
              <span className="lg-rail-label ml-3 rounded-full border border-border px-2 py-0.5 text-[11px] text-text-muted">{title}</span>
            </Link>
            <button
              type="button"
              onClick={() => setRail(false)}
              aria-label="Collapse menu"
              title="Collapse menu"
              className="lg-rail-label rail-collapse ml-auto mr-1 grid h-9 w-9 shrink-0 place-items-center rounded-full text-text-muted hover:text-text-primary"
            >
              <ChevronsLeft className="h-4 w-4" aria-hidden />
            </button>
          </div>

          <div className="px-2 pb-1 max-lg:px-1">
            <button type="button" onClick={() => { setRail(false); setJump(true); }} className="lg-rail-item" aria-label="Search the site">
              <span className="lg-rail-ico">
                <Search className="h-[18px] w-[18px] text-text-muted" aria-hidden />
              </span>
              <span className="lg-rail-label">Search</span>
              <kbd className="lg-rail-label ml-auto mr-3 hidden rounded bg-surface-alt px-1.5 py-0.5 font-sans text-[11px] text-text-muted sm:inline">Ctrl K</kbd>
            </button>
          </div>

          <nav className="lg-rail-scroll" aria-label={`${title} pages`}>
            {groups.map((g) => (
              <div key={g.label}>
                <p className="lg-rail-group">{g.label}</p>
                <ul className="space-y-0.5">{g.items.map(railLink)}</ul>
              </div>
            ))}
          </nav>
        </div>
      </aside>
      {/* Tap outside closes the rail (phones and tablets); shown through CSS when the rail is open */}
      <div className="lg-rail-dim" aria-hidden />

      <div className="pl-[64px] lg:pl-[88px]">
        {/* Floating glass top bar */}
        <header className="sticky top-2 z-30 mx-2 mt-2 lg:mx-4 lg:top-3 lg:mt-3">
          {/* the glass is its own layer: a backdrop-filter on the bar itself would trap the menus' fixed click-catchers */}
          <div className="lg absolute inset-0 rounded-full" aria-hidden />
          <div className="relative flex h-12 items-center gap-2 px-3 pl-5 lg:px-4 lg:pl-6">
            <p className="cu-crumb flex min-w-0 items-center gap-2 text-sm text-text-muted">
              <span className="hidden truncate sm:inline">{current?.group.label ?? title}</span>
              <span aria-hidden className="hidden sm:inline">/</span>
              <span className="truncate font-medium text-text-primary">{current?.item.label ?? title}</span>
            </p>
            <div className="ml-auto flex items-center gap-1">
              <button
                type="button"
                onClick={() => setJump(true)}
                className="hidden h-9 items-center gap-2 rounded-full border border-border/70 bg-bg/30 px-3 text-sm text-text-muted transition-colors hover:text-text-primary md:flex"
                aria-label="Search the site"
              >
                <Search className="h-4 w-4" aria-hidden />
                <span>Search</span>
                <kbd className="rounded bg-surface-alt px-1.5 py-0.5 font-sans text-[11px]">Ctrl K</kbd>
              </button>
              <button
                type="button"
                onClick={() => setJump(true)}
                className="btn-glass grid h-9 w-9 place-items-center rounded-full text-text-body transition-colors hover:bg-surface-alt/70 md:hidden"
                aria-label="Search the site"
              >
                <Search className="h-[18px] w-[18px]" />
              </button>
              <StreakToggle className="hidden sm:inline-flex" />
              <NotificationsBell />
              <div className="relative">
                <button
                  type="button"
                  onClick={() => setMenu((v) => !v)}
                  aria-label="Account menu"
                  aria-expanded={menu}
                  className="btn-glass grid h-9 w-9 place-items-center rounded-full bg-surface-alt text-xs font-semibold text-text-primary transition-colors hover:bg-border"
                >
                  {initials(session?.user?.name)}
                </button>
                {menu && (
                  <>
                    <div className="fixed inset-0 z-40" onClick={() => setMenu(false)} aria-hidden />
                    <div className="lg lg-pop absolute right-0 z-50 mt-3 w-64 rounded-[22px] p-2">
                      <div className="px-3 py-2">
                        <p className="truncate text-sm font-medium text-text-primary">{session?.user?.name}</p>
                        <p className="truncate text-xs text-text-muted">{session?.user?.email}</p>
                      </div>
                      <StreakToggle label className="!h-auto w-full !justify-start !rounded-2xl !border-0 !bg-transparent px-3 py-2 !text-sm text-text-body sm:!hidden" />
                      <button
                        type="button"
                        data-theme-trigger
                        onClick={() => { setMenu(false); openThemePicker(); }}
                        className="flex w-full items-center gap-2 rounded-2xl px-3 py-2 text-sm text-text-body transition-colors hover:bg-surface-alt/70"
                      >
                        <span className="tp-orb !h-5 !w-5" aria-hidden><i className="!h-2 !w-2" /><i className="!h-2 !w-2" /></span> Colour palette
                      </button>
                      <button
                        type="button"
                        data-mode-toggle
                        onClick={() => setTheme(resolvedTheme === "dark" ? "light" : "dark")}
                        className="flex w-full items-center gap-2 rounded-2xl px-3 py-2 text-sm text-text-body transition-colors hover:bg-surface-alt/70"
                      >
                        <Sun className="h-4 w-4 dark:hidden" aria-hidden />
                        <Moon className="hidden h-4 w-4 dark:block" aria-hidden />
                        <span className="dark:hidden">Dark mode</span>
                        <span className="hidden dark:inline">Light mode</span>
                      </button>
                      <a
                        href="/account"
                        className="flex w-full items-center gap-2 rounded-2xl px-3 py-2 text-sm text-text-body transition-colors hover:bg-surface-alt/70"
                      >
                        <Settings className="h-4 w-4" aria-hidden /> Account &amp; security
                      </a>
                      <button
                        type="button"
                        onClick={() => signOut({ callbackUrl: "/" })}
                        className="flex w-full items-center gap-2 rounded-2xl px-3 py-2 text-sm text-text-body transition-colors hover:bg-surface-alt/70"
                      >
                        <LogOut className="h-4 w-4" aria-hidden /> Sign out
                      </button>
                    </div>
                  </>
                )}
              </div>
            </div>
          </div>
        </header>

        <main id="main" className="mx-auto w-full max-w-content px-3 pb-16 pt-6 md:px-6 lg:px-8 lg:pt-8">
          <PageTransition>{children}</PageTransition>
        </main>
      </div>

      {/* Search */}
      <Dialog open={jump} onOpenChange={setJump}>
        <DialogContent className="top-[16%] max-w-xl translate-y-0 p-0" onOpenAutoFocus={(e) => { e.preventDefault(); inputRef.current?.focus(); }}>
          <DialogTitle className="sr-only">Search the site</DialogTitle>
          <div className="flex items-center gap-2 border-b border-border/60 px-4">
            <Search className="h-4 w-4 text-text-muted" aria-hidden />
            <input
              ref={inputRef}
              value={q}
              onChange={(e) => setQ(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "ArrowDown") {
                  e.preventDefault();
                  setSel((s) => Math.min(s + 1, rows.length - 1));
                } else if (e.key === "ArrowUp") {
                  e.preventDefault();
                  setSel((s) => Math.max(s - 1, 0));
                } else if (e.key === "Enter" && rows[sel]) {
                  e.preventDefault();
                  go(rows[sel].href);
                }
              }}
              placeholder="Search pages, subjects, lessons, questionsâ€¦"
              aria-label="Search the site"
              className="h-12 flex-1 bg-transparent text-[15px] text-text-primary outline-none placeholder:text-text-muted"
            />
          </div>
          <ul className="max-h-[55dvh] overflow-y-auto p-2" role="listbox">
            {rows.length === 0 && <li className="px-3 py-6 text-center text-sm text-text-muted">Nothing found for â€œ{q}â€.</li>}
            {rows.map((r, i) => (
              <li key={r.key} role="option" aria-selected={i === sel}>
                <button
                  type="button"
                  onClick={() => go(r.href)}
                  onMouseEnter={() => setSel(i)}
                  className={cn(
                    "flex w-full items-center gap-3 rounded-2xl px-3 py-2.5 text-left text-sm transition-colors",
                    i === sel ? "bg-accent-light/80 text-text-primary" : "text-text-body"
                  )}
                >
                  {r.icon ? <r.icon className="h-4 w-4 shrink-0 text-accent" aria-hidden /> : <span className="h-4 w-4 shrink-0" />}
                  <span className="min-w-0 flex-1">
                    <span className="block truncate font-medium">{r.label}</span>
                    {r.sub && <span className="block truncate text-xs text-text-muted">{r.sub}</span>}
                  </span>
                  <span className="shrink-0 text-xs text-text-muted">{r.tag}</span>
                  {i === sel && <CornerDownLeft className="h-3.5 w-3.5 shrink-0 text-text-muted" aria-hidden />}
                </button>
              </li>
            ))}
          </ul>
        </DialogContent>
      </Dialog>

      <PaywallModal />
      <IdleScreensaver />
    </div>
  );
}
