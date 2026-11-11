# 03 - OTP system and 3-device limit stress test

Method: code reasoning only (no credentials, no live requests). Files read: lib/otp.ts, lib/auth.ts, lib/rate-limit.ts, lib/email.ts (otpEmail), lib/device-label.ts, middleware.ts, components/shared/otp-verify.tsx, components/shared/device-id.tsx, app/account/page.tsx, app/api/account/route.ts, app/api/account/delete/route.ts, app/api/auth/devices/route.ts, app/api/auth/otp/{send,verify}, password/{forgot,reset}, and next-auth/core/routes/session.js.

Already reported in 01/02/04, NOT repeated here: 4-digit brute force and the read-then-increment attempts race (01 M1, 02 M7, 04 H1); LOGIN purpose shared by reset and 2FA (04 M2); revoke only enforced by the page middleware (02 H2/H3); no sign-out seat release, Safari 7-day cookie, missing/forged did cookie, concurrent-login seat race (02 M6, L1, L2); stale JWT claims (02 L6); 2FA user locked out at device limit (02 H4); network-failure freeze of OtpVerify (01 M4, 02 M1); lastEmailError leak (04 M4). Where I add detail to one of those it is marked "extends".

Counts: HIGH 1, MEDIUM 6, LOW 7.

---

## HIGH

### H1. A transient database error in the jwt callback silently signs the user out (lib/auth.ts:98-104, node_modules/next-auth/core/routes/session.js:86-89)
The 5-minute device check does `await prisma.userDevice.findUnique(...)` (line 100) with no try/catch (only the later `update` has `.catch`). In next-auth v4 any exception inside the jwt callback is caught by the session route, which logs JWT_SESSION_ERROR and pushes `sessionStore.clean()`, i.e. it expires the session cookie. I verified that code path in session.js lines 86-89.
Repro by reasoning: user is logged in, 5+ minutes pass since `token.chk`, the browser calls `/api/auth/session` (window focus refetch), Neon is cold/pausing or hits a connection limit (common on serverless Postgres), the query throws, the response clears the cookie. The user is logged out mid-study with no message, on every device whose check lands in the blip. Before the device feature this callback only queried on sign-in/update, so this is a new failure mode on the hottest path (every session poll after 5 minutes).
Fix: wrap the whole device-check block in try/catch and on error keep the old token (do not touch `chk`, or set it only 30 seconds forward so it retries). Never let a tracking lookup throw out of the jwt callback.

---

## MEDIUM

### M1. Destructive account endpoints have no rate limit at all, and the OTP race makes the 4-digit code realistic to beat (app/api/account/route.ts:27-51, app/api/account/delete/route.ts:12-25) (extends 01 M1 / 04 H1)
`PATCH /api/account` (turn off 2FA) and `POST /api/account/delete` call `verifyOtp` with no `enforceRateLimit` (unlike every /api/auth/otp route). The only brake is `attempts >= 5` in verifyOtp (otp.ts:57), which is read-then-write, so a burst of N parallel requests all read `attempts` below 5 and each tests a different code. A new code can be requested every 30 s (5 per hour), and each new row resets attempts. Session-only attacker (stolen cookie on a shared school PC, or an XSS elsewhere) therefore needs no password, no 2FA and no inbox: fire a few hundred parallel guesses per code window against DELETE (permanent erase, cascades everything) or the 2FA-off path. The delete route also does not re-ask for the password.
Fix: atomic claim before comparing (`updateMany({where:{id, attempts:{lt:5}}, data:{attempts:{increment:1}}})`, abort if count is 0); add per-user rate limit (DB-backed, see M2) to both routes; require password re-entry for delete and for 2FA-off.

### M2. Rate limiting for everything in this scope is an in-memory Map per serverless instance (lib/rate-limit.ts:7-26) (extends 01 M2)
Every limiter here (otp-send 12/min, otp-verify 20/min, devices 15/min, reset 15/min, forgot 8/min) is per warm lambda. On Vercel, parallel requests fan out to different instances and cold starts reset the Map, so the effective limit is far above the number written. The limiter also never evicts keys (`buckets` grows with every distinct IP/email key for the life of the instance). Only the DB-backed OTP counters (cooldown, 5/h, 5 tries) are real, and those have the race in M1/M3.
Fix: one `RateLimit` table or Upstash/Vercel KV with atomic increment; key by IP and by target email/user id.

### M3. issueOtp is not atomic: concurrent requests bypass cooldown and the hourly cap, and can leave the user holding a code that does not work (lib/otp.ts:29-41)
Steps: findMany (cooldown + count), then updateMany(invalidate old), then create. Two parallel calls (double-click on Resend, the login form auto-submitting twice, or an attacker) both read "no recent code", both invalidate, both create a row and both send an email. Consequences: (a) the 30 s cooldown and PER_HOUR=5 are bypassable by parallelism, so inbox flooding of a victim is limited only by SMTP/Resend; (b) the victim receives code A and code B, but `verifyOtp` accepts only the row with the latest `createdAt` (otp.ts:53-56). Whichever email arrives second may not be the newest row, so the user types the code from the newest email they see and is told "isn't right". With a 4-digit code and 5 tries they can lock themselves out of that code; (c) the invalidated sibling sets `consumedAt = new Date(0)` which is harmless but pollutes `recentlyVerified`.
Fix: do the check-and-insert in one `$transaction` with `SERIALIZABLE`, or take `pg_advisory_xact_lock(hashtext(email||purpose))` first; or enforce uniqueness via a partial unique index on (email, purpose) where consumedAt is null.

### M4. verifyOtp can be replayed in parallel: one code can authorize several actions (lib/otp.ts:53-62)
The success path does `update({where:{id}})` with no `consumedAt: null` condition. Two parallel requests with the correct code both pass the `findFirst`, both return true. For 2FA login this means one emailed code can sign in two devices at once (and since the device limit check runs after the OTP is consumed, see L3). For password reset it means two reset calls with different passwords both succeed (last one wins, silent). For DELETE it is harmless.
Fix: `const r = await prisma.otpCode.updateMany({where:{id: row.id, consumedAt: null}, data:{consumedAt: new Date()}}); return r.count === 1;`

### M5. /api/auth/devices is a second, unthrottled password oracle and lets a password-only attacker sign the victim out everywhere, bypassing 2FA (app/api/auth/devices/route.ts:14-20)
It checks only email+password (bcrypt, line 17), not 2FA, not `emailVerified`, and has only the in-memory IP limit from M2. Differences from the normal login: (1) no OTP email is triggered, so password guessing here is silent to the victim and not blocked by the OTP quota; response is a clean 401 vs 200, an oracle; (2) with the right password and no inbox access, an attacker can list the victim's device labels and revoke them (`revokeId` is a cuid listed in the response), forcing every real session out at its next check. 2FA is meant to make "knows the password" insufficient; here it still lets them disrupt the account.
Fix: require the same second factor when `twoFactorEnabled` (reuse the LOGIN OTP), apply a per-email limit, and return the same 401 for unverified accounts.

### M6. Stripe cancellation failure is swallowed and the account is deleted anyway (app/api/account/delete/route.ts:26-29)
`try { subscriptions.cancel } catch { console.error }` then `prisma.user.delete`. If Stripe is down or the key is wrong, the user is erased (cascade deletes UserSubscription and the stripe id with it) while the card keeps being charged and nobody has the subscription id any more. Money-affecting and irreversible.
Fix: if cancellation throws (other than "already cancelled"/resource_missing), return 502 and do not delete; or mark the user for deletion and delete after Stripe confirms.

### M7. Account page: resend never reports errors, and the 2FA-off and delete flows mis-handle failures (app/account/page.tsx:96-107, otp-verify.tsx:79-84)
`onResend` is `async () => { if (...) await startDelete(); else await patch(...) }`, which returns void, so `OtpVerify.resend` always shows "A new code is on its way." and restarts the 30 s timer, even when the server answered 429 ("Too many codes requested", "wait a moment") or the request failed. A user stuck behind the hourly cap sees success messages forever and never gets mail. If `fetch` itself rejects, `await onResend()` throws inside the click handler (unhandled rejection, timer not reset, no message).
Fix: make the callbacks return the error string (`return b.error`), wrap `onResend` in try/catch inside `resend`, and only reset `wait` when the server accepted.

---

## LOW

### L1. Pasting into the first OTP box breaks when the text contains anything but exactly the digits (components/shared/otp-verify.tsx:98-105, 56-66)
Box 0 has `maxLength={4}`, and the browser truncates pasted text to 4 characters BEFORE `set()` strips non-digits. Pasting "1234 " or " 1234" gives " 123" (3 digits, no submit; user must type the last one). Pasting "Code: 1234" or "Your Atlas code is 1234" (copied from the email text) gives "Code" and the handler returns early because `!d && v !== ""`; the box stays as it was, nothing happens, no message. Pasting into boxes 1-3 (maxLength 1) keeps one character only. Conversely `d.length > 4` (pasting "123456" or "2026 ... 1234") takes the first four digits and auto-submits a wrong guess that burns one of the 5 tries.
Fix: drop `maxLength` on box 0 (or set it to e.g. 12), add `onPaste` on every box that reads `clipboardData`, extracts `/\d{4}/` and fills all four, and only auto-submits when exactly 4 digits were found.

### L2. Inputs stay editable during the 700 ms "bad" state and the success timer is never cleared (otp-verify.tsx:43-54, 108)
`disabled` is only set while `state === "checking"`. After a wrong code the user (who is already typing the next attempt, especially after a paste) types into the boxes; 700 ms later the reset timeout wipes `digits` and refocuses box 0, losing their input; if they fill all four inside that window a second `submit` fires while state is "bad". The 1300 ms `onSuccess` timer and the 700 ms timer are not cleared on unmount, so a parent that unmounts (user taps Cancel/Back at the green check) still runs `onSuccess` (e.g. navigation or sign-out) later.
Fix: also disable while `state === "bad"` (or ignore input), keep timer ids in refs and clear them in an effect cleanup; guard `submit` with `if (state === "checking") return`.

### L3. The OTP is consumed before the device limit is checked, so a user over the limit burns a code per attempt (lib/auth.ts:44-48 then 70-93)
Order is password, `verifyOtp` (consumes), then the NextAuth `signIn` callback throws DEVICE_LIMIT. Every retry for a 2FA user at the limit needs a new email code, and after 5 per hour they cannot even request one (the `OTP_LIMIT` branch, line 46). Related to 02 H4 but a distinct cause: swap the order or check the device seat before verifying the code, and report DEVICE_LIMIT without consuming it.

### L4. Password-only attacker can lock a 2FA user out of their own code (lib/auth.ts:42-47, lib/otp.ts:37-41)
With the correct password, each login attempt without a code calls `issueOtp`, which invalidates the user's real, still-valid code and burns one of 5 hourly requests. Sending 5 attempts (30 s apart, or parallel via M3) leaves the owner with `OTP_LIMIT` for up to an hour; wrong guesses (5 per row) also kill the legitimate code. Needs the password, but this is the exact case 2FA is supposed to harden. Fix: do not invalidate an unexpired code on re-issue, resend the same code within the window, and count per-IP as well as per-email.

### L5. DeviceId cookie is script-writable and unvalidated, so a copied value makes unlimited browsers share one seat (components/shared/device-id.tsx:9-11, lib/auth.ts:73-76) (extends 02 L2)
Not HttpOnly, not signed, server never validates format (any string up to cookie size is stored in `UserDevice.deviceId`). Two people sharing an account can paste the same `atlas-did` value in each browser and only ever use one seat. Side effects of the shared id: revoking one revokes both, and a re-login on one clears `revokedAt` (auth.ts:91), so the other's `token.revoked` flips back to false at its next check (jwt recomputes it each time, line 101), un-revoking a session that was supposed to be dead. `GET /api/account` also returns every other device's raw `deviceId` (route.ts:13), handing out the value needed to impersonate a seat. Fix: server-set HttpOnly signed cookie (HMAC of random id), validate on read, never return `deviceId` to the client (the row `id` is enough), and once revoked make `revoked` sticky in the token.

### L6. Device check queries run on every server request until the client persists the refreshed token (lib/auth.ts:98-104)
`token.chk` is only saved if next-auth can write the cookie; `getServerSession` in server components/route handlers cannot, so after 5 minutes every `auth()` call in a page/API request repeats `findUnique` + `update(lastSeenAt)` (2 queries, 1 write) until the browser hits `/api/auth/session` and receives a new cookie. For a heavy page with several `auth()` calls (layout + page + API) this adds writes per request. Not measured; I could not verify that the portal always polls the session. Fix: the `update` should be throttled with a DB condition (`where lastSeenAt < now - 5min`) or the claim moved to the client refresh path.

### L7. Housekeeping and hardening of OtpCode (lib/otp.ts:24, prisma/schema.prisma OtpCode)
- Rows are never deleted (grep of app/lib shows no cleanup); expired/consumed rows stay forever with the email address, and `recent` scans the last hour per address every call. Add a cron or delete rows older than 24 h when issuing.
- `hash()` falls back to the literal key `"atlas"` if NEXTAUTH_SECRET is unset (line 24). With only 10,000 possible codes the keyed hash gives no protection from a DB leak when the key is guessable; fail closed if the secret is missing.
- `recentlyVerified()` (otp.ts:68-72) is exported but unused anywhere; its comment says LOGIN only. Remove, or it will get used someday without purpose binding.
- Code in email subject ("1234 is your Atlas code", email.ts:179) is visible on lock screens/notification previews; acceptable for OTPs but note it.

---

## Checked and OK (no finding)
- timingSafeEqual lengths: both sides are 64-char hex digests, so no length-mismatch throw.
- Purpose confusion SIGNUP/DELETE vs LOGIN: SIGNUP and DELETE hashes include the purpose and DB query filters by purpose, so a SIGNUP or DELETE code cannot authorize reset/2FA/login. Only LOGIN is overloaded (already 04 M2).
- Code generation uses `crypto.randomInt`, uniform, zero-padded. Expiry is DB-time based.
- `revokeId` / `revokeDeviceId` are scoped by `userId`, so one user cannot revoke another's device.
- UA label parsing is regex-only, rendered through React (escaped), no injection.
- Admin disable (admin/users/route.ts:60) revokes all devices, good.

## Not verified
- Behaviour of `/api/auth/session` refetch interval/focus in the portal (affects how soon a revoked flag reaches the cookie and L6).
- Actual Vercel/Neon error rates behind H1; the clear-cookie path itself is confirmed in next-auth source.
- iOS autofill and Android SMS behaviour for the one-time-code box (only reasoned from `autoComplete="one-time-code"` on box 0).

## Suggested order
1. H1 try/catch in jwt device check. 2. M1+M4+M3 make OTP verify/issue atomic and add limits to account endpoints. 3. M6 Stripe before delete. 4. M5 devices endpoint second factor. 5. L1/M7 UI fixes. 6. L5/L3/L4 as hardening.
