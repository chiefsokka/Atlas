# Cloudflare setup (when you have a domain)

Cloudflare can only protect a domain served through it; atlas-myp.vercel.app cannot be proxied. Steps when you buy a domain:
1. Add the domain to Cloudflare, change the registrar's nameservers to Cloudflare's.
2. Vercel: add the domain to the project. In Cloudflare DNS point the domain at Vercel (CNAME `cname.vercel-dns.com`) with the orange cloud ON; SSL mode "Full (strict)".
3. Update `NEXTAUTH_URL` / `NEXT_PUBLIC_APP_URL` and Stripe/Google redirect URLs to the new domain (you apply env changes).
4. WAF > Rate limiting rules (match on path, count per IP unless noted):
   - `/api/auth/callback/credentials` and `/login`: 10 per minute, block 10 min
   - `/api/auth/signup`: 5 per minute
   - `/api/auth/otp/*`: 8 per 10 minutes
   - `/api/auth/password/*`: 5 per 10 minutes
   - `/api/ai/*`, `/api/help/chat`: 30 per minute
   - `/api/content/*`, `/api/exemplars`: 200 per minute
   Do NOT add a blanket per-IP rule for the whole site: a school shares one IP, so a class of 30 would be blocked.
5. Add Turnstile (free CAPTCHA) to signup and login.
6. Bot Fight Mode is OFF on purpose: on the free plan it cannot be skipped per path, so it could challenge Stripe webhooks and cron calls. Only turn it on if the Stripe webhook endpoint is pointed at the atlas-myp.vercel.app origin.

## Status (Nov 2026)
Domain atlasmyp.com (+ www) is live: Cloudflare proxy on, SSL Full (strict), Vercel project domains added (apex redirects to www). Free plan allows ONE rate-limit rule, so "Auth flood guard" covers /api/auth/callback/credentials, /api/auth/signup, /api/auth/otp/*, /api/auth/password/* at 40 req / 10 s per IP (block 10 s); the per-user limits stay in the app. NEXTAUTH_URL = https://www.atlasmyp.com (takes effect on next deploy). TRUST_CF_IP not set yet.
7. Code is ready: `clientIp` (lib/rate-limit.ts) and the login limiter (lib/auth.ts) read `cf-connecting-ip` once you set `TRUST_CF_IP=1` in Vercel env. Set it ONLY after the domain is proxied (orange cloud) and visitors reach the site through it; before that the header can be forged. Also lock the origin so people cannot bypass Cloudflare via the .vercel.app URL if desired.
8. Keep the in-app limits: Cloudflare stops floods, the app limits stop per-user abuse.
