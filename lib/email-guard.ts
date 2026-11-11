import { promises as dns } from "dns";

/** Same inbox, many spellings: a.b+tag@gmail.com is the same person as ab@gmail.com. One account per inbox. */
export function canonicalEmail(emailRaw: string): string {
  const email = emailRaw.toLowerCase().trim();
  const [local0, domain0] = email.split("@");
  if (!local0 || !domain0) return email;
  let domain = domain0;
  let local = local0.split("+")[0];
  if (domain === "googlemail.com") domain = "gmail.com";
  if (domain === "gmail.com") local = local.replace(/\./g, "");
  return `${local}@${domain}`;
}

const DISPOSABLE = new Set([
  "mailinator.com", "guerrillamail.com", "guerrillamail.net", "10minutemail.com", "10minutemail.net", "tempmail.com", "temp-mail.org",
  "throwawaymail.com", "yopmail.com", "yopmail.fr", "trashmail.com", "getnada.com", "sharklasers.com", "maildrop.cc", "dispostable.com",
  "fakeinbox.com", "mailnesia.com", "mintemail.com", "moakt.com", "emailondeck.com", "tempinbox.com", "mytemp.email", "burnermail.io",
  "spamgourmet.com", "mohmal.com", "tmpmail.org", "tmail.ws", "discard.email", "mailcatch.com", "inboxkitten.com", "tempr.email",
  "minuteinbox.com", "emailfake.com", "fake-mail.net", "linshiyouxiang.net", "nada.email", "tempail.com", "spambox.us", "anonaddy.me",
]);

/** Rejects disposable providers and domains that cannot receive mail (no MX/A record). */
export async function checkRealEmailDomain(emailRaw: string): Promise<{ ok: boolean; error?: string }> {
  const domain = emailRaw.toLowerCase().trim().split("@")[1];
  if (!domain) return { ok: false, error: "Enter a valid email address." };
  if (DISPOSABLE.has(domain)) return { ok: false, error: "Please use a real email address, not a temporary one." };
  try {
    const mx = await Promise.race([
      dns.resolveMx(domain),
      new Promise<never>((_, rej) => setTimeout(() => rej(Object.assign(new Error("timeout"), { code: "ETIMEOUT" })), 3000)),
    ]);
    if (mx.length === 0) return { ok: false, error: "That email domain can't receive mail." };
  } catch (e) {
    const code = (e as { code?: string }).code;
    if (code === "ENOTFOUND" || code === "ENODATA") {
      try { const a = await dns.resolve4(domain); if (a.length) return { ok: true }; } catch {}
      return { ok: false, error: "That email domain doesn't exist." };
    }
    // DNS hiccup: let the one-time code be the real test
  }
  return { ok: true };
}
