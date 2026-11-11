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
5. Turn on Bot Fight Mode; add Turnstile (free CAPTCHA) to signup and login.
6. Exempt `/api/stripe/webhook` and `/api/cron/*` from bot rules.
7. In code, once proxied, read the real client address from `cf-connecting-ip` (update `clientIp` in `lib/rate-limit.ts`).
8. Keep the in-app limits: Cloudflare stops floods, the app limits stop per-user abuse.
