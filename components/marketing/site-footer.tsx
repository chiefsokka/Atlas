"use client";

import { useEffect, useRef } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";

/**
 * Footer for the public pages: link columns and the rolling ATLAS mark (each letter spins through the alphabet and
 * settles when it scrolls into view), the same mark the landing page uses. Styled by lx.css (.lx footer / .mega).
 */
export function SiteFooter() {
  const path = usePathname();
  const mega = useRef<HTMLDivElement>(null);
  const own = path === "/" || path === "/new" || path === "/old" || path.startsWith("/plaza");   // these pages render their own footer (or none)

  useEffect(() => {
    const m = mega.current; if (!m || m.childElementCount) return;
    const A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    "ATLAS".split("").forEach((L, i) => {
      const cnt = 9 + i * 3; let s = "";
      for (let k = 0; k < cnt; k++) s += "<i>" + A[(Math.random() * 26) | 0] + "</i>";
      s += "<i>" + L + "</i>";
      const ch = document.createElement("span"); ch.className = "ch"; ch.setAttribute("aria-hidden", "true");
      ch.innerHTML = '<span class="col" style="--dl:' + i * 130 + "ms;--d:" + (1500 + i * 220) + 'ms">' + s + "</span>";
      m.appendChild(ch);
    });
    const cols = Array.from(m.querySelectorAll<HTMLElement>(".col"));
    const go = () => cols.forEach((c) => { c.style.transform = "translateY(calc(-" + (c.children.length - 1) + " * 1em))"; });
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) { cols.forEach((c) => (c.style.transition = "none")); go(); return; }
    const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { io.disconnect(); requestAnimationFrame(() => requestAnimationFrame(go)); } }, { threshold: 0.35 });
    io.observe(m);
    return () => io.disconnect();
  }, [own]);

  if (own) return null;
  return (
    <div className="lx" style={{ minHeight: 0 }}>
      <footer><div className="wrap">
        <div className="fc4">
          <div><b>Platform</b><Link href="/pricing">Pricing</Link><Link href="/signup">Sign up</Link><Link href="/login">Log in</Link><Link href="/plaza">Atlas Plaza tour</Link></div>
          <div><b>Revise</b><Link href="/subjects">Subjects</Link><Link href="/personal-project">Personal Project</Link><Link href="/myp-5-eassessment">MYP 5 eAssessment</Link><Link href="/command-terms">Command terms</Link></div>
          <div><b>Company</b><Link href="/about">About</Link><Link href="/compare">Compare</Link><Link href="/faq">FAQ</Link></div>
          <div><b>Legal</b><Link href="/terms">Terms of service</Link><Link href="/privacy">Privacy policy</Link><Link href="/cookies">Cookie policy</Link><Link href="/refunds">Refund policy</Link><a href="#" data-cookie-settings>Cookie settings</a></div>
          <p>Atlas is independent and is not affiliated with the International Baccalaureate Organization.</p>
        </div>
        <div ref={mega} className="mega" role="img" aria-label="Atlas" />
        <p style={{ fontSize: ".8rem", textAlign: "center" }}>© Atlas</p>
      </div></footer>
    </div>
  );
}
