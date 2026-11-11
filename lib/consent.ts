/**
 * Cookie / browser-storage consent.
 *
 * Three groups:
 *   essential   always on: sign-in session, security (device limit), the consent record itself, and storage the user
 *               asked for by using a feature (saved answer drafts, practice-test progress, bookmarks, study-plan ticks).
 *   preferences opt-in: remembered look-and-feel (theme, palette, effects), Pip's position/tour/intro state.
 *   media       opt-in: embedded videos from YouTube, Vimeo, Loom and Google Drive, which set their own cookies.
 *
 * The decision is kept in one first-party cookie: "atlas_consent" = "<version>:<prefs 0|1>:<media 0|1>".
 * Nothing in the preferences group is written until the person has said yes (see GUARD_SCRIPT).
 */
export const CONSENT_COOKIE = "atlas_consent";
export const CONSENT_VERSION = 1;
export const CONSENT_EVENT = "atlas:consent";
export const CONSENT_OPEN_EVENT = "atlas:consent-open";

export interface Consent {
  decided: boolean;
  preferences: boolean;
  media: boolean;
}

/** localStorage keys / cookies that only exist to remember preferences. Blocked until "preferences" is allowed. */
export const PREFERENCE_KEYS = [
  "theme",
  "atlas-palette",
  "atlas-classic",
  "atlas-prev-theme",
  "atlas-perf",
  "atlas-ask-mode",
  "atlas-streak",
  "atlas-intro-v2",
  "atlas-tour-v2",
  "pip-hidden",
  "pip-pos",
];
export const PREFERENCE_COOKIES = ["atlas_intro"];

const NONE: Consent = { decided: false, preferences: false, media: false };

export function parseConsent(raw: string | undefined | null): Consent {
  if (!raw) return NONE;
  const [v, p, m] = raw.split(":");
  if (Number(v) !== CONSENT_VERSION) return NONE; // a newer policy version asks again
  return { decided: true, preferences: p === "1", media: m === "1" };
}

export function readConsent(): Consent {
  if (typeof document === "undefined") return NONE;
  try {
    const hit = document.cookie.split("; ").find((c) => c.startsWith(`${CONSENT_COOKIE}=`));
    return parseConsent(hit ? decodeURIComponent(hit.slice(CONSENT_COOKIE.length + 1)) : null);
  } catch {
    return NONE;
  }
}

/** Remove everything the "preferences" group may have stored (used when consent is declined or withdrawn). */
export function clearPreferenceStorage() {
  try {
    for (const k of PREFERENCE_KEYS) localStorage.removeItem(k);
  } catch {}
  try {
    for (const c of PREFERENCE_COOKIES) document.cookie = `${c}=; max-age=0; path=/; SameSite=Lax`;
  } catch {}
}

export function saveConsent(c: { preferences: boolean; media: boolean }) {
  const secure = typeof location !== "undefined" && location.protocol === "https:" ? "; secure" : "";
  const value = `${CONSENT_VERSION}:${c.preferences ? 1 : 0}:${c.media ? 1 : 0}`;
  try {
    document.cookie = `${CONSENT_COOKIE}=${encodeURIComponent(value)}; max-age=${60 * 60 * 24 * 180}; path=/; SameSite=Lax${secure}`;
  } catch {}
  if (!c.preferences) clearPreferenceStorage();
  window.dispatchEvent(new CustomEvent(CONSENT_EVENT));
}

/** Ask the banner to open its settings panel (footer / cookie-policy "Cookie settings" links). */
export function openConsentSettings() {
  window.dispatchEvent(new CustomEvent(CONSENT_OPEN_EVENT));
}

/**
 * Inline script, placed first in <head>: while the person has not allowed "preferences", writes to the preference keys
 * are ignored, so nothing non-essential is stored before consent. Reads still work.
 */
export const GUARD_SCRIPT = `(function(){try{
var K=${JSON.stringify(PREFERENCE_KEYS)};
function ok(){var m=document.cookie.match(/(?:^|; )${CONSENT_COOKIE}=([^;]*)/);if(!m)return false;var p=decodeURIComponent(m[1]).split(':');return p[0]==='${CONSENT_VERSION}'&&p[1]==='1'}
var s=Storage.prototype,o=s.setItem;
s.setItem=function(k,v){if(this===window.localStorage&&K.indexOf(k)>-1&&!ok())return;return o.call(this,k,v)};
}catch(e){}})();`;
