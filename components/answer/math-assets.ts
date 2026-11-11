/**
 * Loads KaTeX (rendering) and MathLive (the equation editing engine) only when a student first opens the equation editor,
 * so they add nothing to normal page loads. Both are self-hosted under /vendor (no third-party CDN, so no visitor data leaves
 * our domain). Versions: KaTeX 0.16.11, MathLive 0.111.1 (MIT licensed, licences are in the folders).
 */
export interface KatexLike {
  renderToString(latex: string, opts?: Record<string, unknown>): string;
}

let katexPromise: Promise<KatexLike> | null = null;
let mathlivePromise: Promise<unknown> | null = null;

export function loadKatex(): Promise<KatexLike> {
  if (typeof window === "undefined") return Promise.reject(new Error("no window"));
  const w = window as unknown as { katex?: KatexLike };
  if (w.katex) return Promise.resolve(w.katex);
  if (katexPromise) return katexPromise;
  katexPromise = new Promise<KatexLike>((resolve, reject) => {
    if (!document.querySelector("link[data-katex]")) {
      const css = document.createElement("link");
      css.rel = "stylesheet";
      css.href = `/vendor/katex/katex.min.css`;
      css.setAttribute("data-katex", "1");
      document.head.appendChild(css);
    }
    const s = document.createElement("script");
    s.src = `/vendor/katex/katex.min.js`;
    s.async = true;
    s.onload = () => (w.katex ? resolve(w.katex) : reject(new Error("katex missing")));
    s.onerror = () => {
      katexPromise = null;
      reject(new Error("Could not load the maths renderer"));
    };
    document.head.appendChild(s);
  });
  return katexPromise;
}

/** Registers the <math-field> custom element. */
export function loadMathLive(): Promise<unknown> {
  if (mathlivePromise) return mathlivePromise;
  const url = `/vendor/mathlive/mathlive.min.mjs`;
  mathlivePromise = (import(/* webpackIgnore: true */ url) as Promise<{ MathfieldElement?: Record<string, unknown> }>)
    .then((m) => {
      const M = m.MathfieldElement as Record<string, unknown> | undefined;
      if (M) {
        try {
          M.fontsDirectory = `/vendor/mathlive/fonts`;
          M.soundsDirectory = null;
          M.plonkSound = null;
          M.keypressSound = null;
        } catch {
          /* optional settings */
        }
      }
      return m;
    })
    .catch((e) => {
      mathlivePromise = null;
      throw e;
    });
  return mathlivePromise;
}

const cache = new Map<string, string>();
/** KaTeX HTML for a LaTeX string (cached). */
export function renderLatex(katex: KatexLike, latex: string, display = false): string {
  const key = (display ? "d:" : "i:") + latex;
  let html = cache.get(key);
  if (!html) {
    html = katex.renderToString(latex, { throwOnError: false, strict: false, displayMode: display, output: "html", trust: false });
    cache.set(key, html);
  }
  return html;
}

