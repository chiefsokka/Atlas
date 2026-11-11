"use client";

import { useEffect } from "react";

/**
 * iPad / iPhone Safari can keep the landscape zoom after the device is turned to portrait, so the page keeps its
 * landscape proportions. Briefly pinning the viewport scale on rotation makes Safari re-fit the layout.
 */
export function OrientationFix() {
  useEffect(() => {
    const meta = document.querySelector<HTMLMetaElement>('meta[name="viewport"]');
    if (!meta) return;
    const base = meta.getAttribute("content") || "width=device-width, initial-scale=1, viewport-fit=cover";
    let t = 0;
    const refit = () => {
      clearTimeout(t);
      meta.setAttribute("content", base.replace(/,?\s*(maximum|minimum)-scale=[^,]+/g, "") + ", maximum-scale=1");
      window.dispatchEvent(new Event("resize"));
      t = window.setTimeout(() => {
        meta.setAttribute("content", base);
        window.dispatchEvent(new Event("resize"));
      }, 350);
    };
    const mq = window.matchMedia("(orientation: portrait)");
    mq.addEventListener("change", refit);
    window.addEventListener("orientationchange", refit);
    return () => {
      clearTimeout(t);
      mq.removeEventListener("change", refit);
      window.removeEventListener("orientationchange", refit);
      meta.setAttribute("content", base);
    };
  }, []);
  return null;
}
