"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { usePathname } from "next/navigation";
import { THEME_EVENT, readPalette, mixRGB, hex, type PaletteColors } from "@/lib/palette-colors";

/**
 * Keeps the small things that should follow the palette in step with it:
 *  - the browser-tab icon (favicon) is redrawn in the palette's colours,
 *  - Pip's colours (--pip-* variables) are recomputed, and Pip wears them when the user says yes,
 *  - after a palette change the user is asked whether Pip should match.
 * Mounted once in the root layout. Reads only; changes no data.
 */
const ON = "atlas-pip-on";
const AUTO = "atlas-pip-auto";

function ls(k: string): string | null { try { return localStorage.getItem(k); } catch { return null; } }
function lsSet(k: string, v: string | null) { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch {} }

function pipVars(p: PaletteColors) {
  const base: [number, number, number] = p.dark ? p.bg : [16, 20, 24];
  return {
    body: hex(mixRGB(p.b1, base, 0.45)),
    wing: hex(mixRGB(p.b1, p.a2, 0.22)),
    line: hex(mixRGB(p.b1, p.a2, 0.55)),
    gold: hex(p.a),
    goldDk: hex(mixRGB(p.a, base, 0.5)),
    belly: hex(mixRGB(p.b1, [8, 10, 12], 0.75)),
    tile: hex(mixRGB(p.b1, [6, 8, 10], 0.7)),
  };
}

function faviconSvg(v: ReturnType<typeof pipVars>) {
  return (
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 14 180 190"><rect x="10" y="14" width="180" height="190" rx="44" fill="${v.tile}"/>` +
    `<g fill="none" stroke="${v.gold}" stroke-width="4" stroke-linecap="round"><path d="M82 212v6M74 220l8-2 8 2"/><path d="M118 212v6M110 220l8-2 8 2"/></g>` +
    `<path d="M32 112C12 134 18 180 46 192C54 170 52 138 44 110Z" fill="${v.wing}" stroke="${v.line}" stroke-width="2" stroke-linejoin="round"/>` +
    `<path d="M168 112C188 134 182 180 154 192C146 170 148 138 156 110Z" fill="${v.wing}" stroke="${v.line}" stroke-width="2" stroke-linejoin="round"/>` +
    `<path d="M100 38C150 38 172 80 172 130C172 185 142 212 100 212C58 212 28 185 28 130C28 80 50 38 100 38Z" fill="${v.body}" stroke="${v.line}" stroke-width="2.5"/>` +
    `<path d="M50 62L56 30H82L86 50Z" fill="${v.body}" stroke="${v.line}" stroke-width="2.5" stroke-linejoin="round"/><path d="M150 62L144 30H118L114 50Z" fill="${v.body}" stroke="${v.line}" stroke-width="2.5" stroke-linejoin="round"/>` +
    `<path d="M60 34H78L81 46L64 52Z" fill="${v.gold}" opacity=".9"/><path d="M140 34H122L119 46L136 52Z" fill="${v.gold}" opacity=".9"/>` +
    `<circle cx="76" cy="92" r="28" fill="#EFE9DB"/><circle cx="124" cy="92" r="28" fill="#EFE9DB"/><ellipse cx="100" cy="152" rx="46" ry="50" fill="#EFE9DB"/>` +
    `<path d="M92 104H108L100 122Z" fill="${v.gold}"/><circle cx="76" cy="94" r="12.5" fill="#14201B"/><circle cx="124" cy="94" r="12.5" fill="#14201B"/>` +
    `<circle cx="81" cy="89" r="4.2" fill="#fff"/><circle cx="129" cy="89" r="4.2" fill="#fff"/></svg>`
  );
}

export function ThemeFx() {
  const path = usePathname();
  const [ask, setAsk] = useState<{ name: string } | null>(null);
  const timer = useRef<number>(0);

  const paint = useCallback(() => {
    const el = document.documentElement;
    const v = pipVars(readPalette());
    const s = el.style;
    s.setProperty("--pip-body", v.body); s.setProperty("--pip-wing", v.wing); s.setProperty("--pip-line", v.line);
    s.setProperty("--pip-gold", v.gold); s.setProperty("--pip-gold-dk", v.goldDk); s.setProperty("--pip-belly", v.belly);
    // favicon: reuse the existing <link rel="icon"> so there is only ever one
    const href = "data:image/svg+xml," + encodeURIComponent(faviconSvg(v));
    let links = Array.from(document.head.querySelectorAll<HTMLLinkElement>('link[rel~="icon"]'));
    if (!links.length) { const l = document.createElement("link"); l.rel = "icon"; document.head.appendChild(l); links = [l]; }
    links.forEach((l) => { l.type = "image/svg+xml"; l.removeAttribute("sizes"); l.href = href; });
    const meta = document.querySelector<HTMLMetaElement>('meta[name="theme-color"]');
    if (meta) meta.content = hex(readPalette().bg);
    el.toggleAttribute("data-pip-theme", ls(ON) === "1");
  }, []);

  useEffect(() => {
    paint();
    const on = (e: Event) => {
      const d = (e as CustomEvent).detail as { name?: string; user?: boolean } | undefined;
      const auto = ls(AUTO);
      if (d?.user && auto === "always") lsSet(ON, "1");
      paint();
      if (d?.user && auto !== "always" && auto !== "never") {
        setAsk({ name: d.name || "this palette" });
        window.clearTimeout(timer.current);
        timer.current = window.setTimeout(() => setAsk(null), 14000);
      }
    };
    window.addEventListener(THEME_EVENT, on);
    return () => { window.removeEventListener(THEME_EVENT, on); window.clearTimeout(timer.current); };
  }, [paint]);

  // Next.js can rewrite the head on navigation; put the themed icon back.
  useEffect(() => { paint(); }, [path, paint]);

  const answer = (match: boolean, remember?: boolean) => {
    lsSet(ON, match ? "1" : "0");
    if (remember) lsSet(AUTO, match ? "always" : "never");
    paint();
    setAsk(null);
  };

  return (
    <div className="fx-ask" data-open={!!ask} role="dialog" aria-label="Match Pip to the new palette" aria-hidden={!ask}>
      <div className="fx-ask-card">
        <p><b>{ask?.name ?? "Palette"}</b> is on. Dress Pip in these colours too?</p>
        <div className="fx-ask-row">
          <button type="button" className="fx-btn fx-btn-main" tabIndex={ask ? 0 : -1} onClick={() => answer(true)}>Match Pip</button>
          <button type="button" className="fx-btn" tabIndex={ask ? 0 : -1} onClick={() => answer(false)}>Keep Pip as is</button>
        </div>
        <div className="fx-ask-more">
          <button type="button" tabIndex={ask ? 0 : -1} onClick={() => answer(true, true)}>Always match</button>
          <span aria-hidden>·</span>
          <button type="button" tabIndex={ask ? 0 : -1} onClick={() => answer(false, true)}>Never ask</button>
        </div>
      </div>
    </div>
  );
}
