"use client";

import { useEffect } from "react";
import { attachTilt } from "@/lib/tilt";

/** Glass tilt for anything marked data-tilt (portal cards). One delegated listener for the whole app. */
export function TiltFx() {
  useEffect(() => (document.documentElement.getAttribute("data-perf") === "on" || document.documentElement.getAttribute("data-lite") === "on" ? undefined : attachTilt(document, "[data-tilt]", { max: 4.5, lift: 2 })), []);
  return null;
}
