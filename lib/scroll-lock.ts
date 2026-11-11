/**
 * Reference-counted page scroll lock.
 *
 * Several things can ask for the page to stop scrolling at once (Pip's intro, a dialog...). The old approach
 * saved and restored `document.body.style.overflow`, which breaks as soon as two lockers overlap: the second one
 * "restores" the first one's `hidden`, and the page never scrolls again until a refresh. Here the lock is one CSS
 * class on <html>, owned by a counter, so the last locker to leave always clears it.
 */
let count = 0;

function apply() {
  if (typeof document === "undefined") return;
  document.documentElement.classList.toggle("pip-lock", count > 0);
}

/** Lock scrolling. Returns an idempotent release function. */
export function lockScroll(): () => void {
  let released = false;
  count += 1;
  apply();
  return () => {
    if (released) return;
    released = true;
    count = Math.max(0, count - 1);
    apply();
  };
}

/** Force-clear every lock (route changes, page restore from the back/forward cache, safety nets). */
export function resetScrollLock(keepIntroCover = false) {
  count = 0;
  if (typeof document === "undefined") return;
  const root = document.documentElement;
  root.classList.remove("pip-lock");
  if (!keepIntroCover) root.classList.remove("pip-cine");
  // Clear anything a previous version of the app (or a library) may have left inline.
  if (document.body.style.overflow === "hidden") document.body.style.overflow = "";
  if (root.style.overflow === "hidden") root.style.overflow = "";
}

if (typeof window !== "undefined") {
  // Coming back from the back/forward cache must never leave the page frozen.
  window.addEventListener("pageshow", (e) => {
    if ((e as PageTransitionEvent).persisted) resetScrollLock();
  });
}
