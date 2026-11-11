import { setStreak } from "@/components/shared/streak-bg";

/**
 * Performance mode: static graphics, no background beam, no tilt, no blur, no animations.
 * Stored in localStorage and mirrored on <html data-perf>. The beam follows it (off while on, restored when off).
 */
const KEY = "atlas-perf";
export const ASK_KEY = "atlas-ask-mode"; // set at login / sign-up; the mode pop-up shows once and clears it

export function perfOn(): boolean {
  try { return localStorage.getItem(KEY) === "on"; } catch { return false; }
}
export function setPerf(on: boolean) {
  try { localStorage.setItem(KEY, on ? "on" : "off"); } catch {}
  document.documentElement.setAttribute("data-perf", on ? "on" : "off");
  setStreak(!on);
  window.dispatchEvent(new CustomEvent("atlas:perf", { detail: on }));
}
export function askModeNextTime() {
  try { localStorage.setItem(ASK_KEY, "1"); } catch {}
}
