"use client";

import { useEffect, useRef } from "react";

/**
 * The only way to repeat a request on a timer. It runs `fn` once now, then every `everyMs` while the tab is visible and
 * online; it is silent while the tab is hidden and runs again the moment the tab comes back. `fn` returns true when
 * something changed: when nothing changes the wait grows (x1.5, up to `maxMs`) and resets on change.
 * A little jitter keeps thousands of tabs from hitting the server in the same second.
 */
export function usePoll(fn: () => Promise<boolean | void> | boolean | void, everyMs: number, opts: { maxMs?: number; enabled?: boolean } = {}) {
  const saved = useRef(fn);
  saved.current = fn;
  const { maxMs = everyMs * 4, enabled = true } = opts;
  useEffect(() => {
    if (!enabled) return;
    let timer: number | undefined;
    let wait = everyMs;
    let stopped = false;
    const schedule = () => {
      if (stopped) return;
      window.clearTimeout(timer);
      timer = window.setTimeout(run, wait * (0.9 + Math.random() * 0.2));
    };
    const run = async () => {
      if (stopped || document.hidden || navigator.onLine === false) return; // resumes via the listeners below
      let changed = true;
      try { changed = (await saved.current()) !== false; } catch { changed = false; }
      wait = changed ? everyMs : Math.min(maxMs, Math.round(wait * 1.5));
      schedule();
    };
    const wake = () => { if (!document.hidden) { wait = everyMs; void run(); } };
    document.addEventListener("visibilitychange", wake);
    window.addEventListener("online", wake);
    void run();
    return () => {
      stopped = true;
      window.clearTimeout(timer);
      document.removeEventListener("visibilitychange", wake);
      window.removeEventListener("online", wake);
    };
  }, [everyMs, maxMs, enabled]);
}
