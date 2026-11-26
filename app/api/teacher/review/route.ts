import { prisma } from "@/lib/prisma";
import { enforceRateLimit } from "@/lib/rate-limit";
import { getVerification, reviewLinkValid, approveTeacher, rejectTeacher, isFreeMailAddress } from "@/lib/teacher-verification";

export const dynamic = "force-dynamic";

/**
 * Opened from the link in the "teacher ID needs review" email. The link is signed (see lib/teacher-verification.ts), so no
 * sign-in is needed. GET only shows who is asking and two buttons; the decision is a POST, so a mail scanner that opens the
 * link in advance can never approve anybody.
 */
const esc = (s: string) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c] as string);

function page(title: string, body: string, status = 200) {
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>${esc(title)} · Atlas</title>
<style>
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;background:#F4F0E8;font-family:'Helvetica Neue',Arial,sans-serif;color:#3E4C44;padding:20px}
.card{width:100%;max-width:480px;background:#FAF8F3;border:1px solid #D6D0C2}
.top{background:#0F1F1A;padding:20px 28px;font-family:Georgia,serif;font-size:26px;letter-spacing:1.5px;color:#F4F0E8;border-bottom:3px solid #C4A672}
.in{padding:28px}h1{margin:0 0 10px;font-family:Georgia,serif;font-weight:500;font-size:26px;color:#14201B}
p{margin:0 0 12px;line-height:1.55}.k{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#647068;margin:14px 0 2px}
.v{margin:0;color:#14201B;word-break:break-word}.warn{background:#F6EFD9;border:1px solid #E3D3A0;padding:10px 12px;font-size:14px;margin:14px 0}
.row{display:flex;gap:10px;margin-top:22px}button{flex:1;padding:14px 16px;font-size:15px;font-weight:600;border:0;cursor:pointer}
.ok{background:#1C3A31;color:#fff}.no{background:transparent;color:#8A3A2E;border:1px solid #D6B3AC}
button:focus-visible{outline:2px solid #C4A672;outline-offset:2px}.muted{font-size:13px;color:#647068}
</style></head><body><div class="card"><div class="top">Atlas</div><div class="in">${body}</div></div></body></html>`;
  return new Response(html, { status, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex" } });
}

async function load(u: string, e: string, s: string) {
  const v = u ? await getVerification(u) : null;
  if (!v) return { err: page("Link not valid", `<h1>Link not valid</h1><p>This teacher request no longer exists.</p>`, 404) } as const;
  const check = reviewLinkValid(u, v.code, e, s);
  if (check === "expired") return { err: page("Link expired", `<h1>This link has expired</h1><p>Open Admin &rarr; Teacher verification to approve this teacher instead.</p>`, 410) } as const;
  if (check !== "ok") return { err: page("Link not valid", `<h1>Link not valid</h1><p>This link is not valid. Open Admin &rarr; Teacher verification to approve this teacher.</p>`, 400) } as const;
  const user = await prisma.user.findUnique({ where: { id: u }, select: { name: true, email: true, role: true, institution: { select: { name: true } } } });
  if (!user || user.role !== "TEACHER") return { err: page("Not a teacher", `<h1>Not a teacher account</h1><p>This account is gone or is not a teacher.</p>`, 404) } as const;
  return { v, user } as const;
}

export async function GET(req: Request) {
  const q = new URL(req.url).searchParams;
  const [u, e, s] = [q.get("u") ?? "", q.get("e") ?? "", q.get("s") ?? ""];
  const r = await load(u, e, s);
  if ("err" in r) return r.err;
  const { v, user } = r;

  if (v.status === "APPROVED") return page("Already approved", `<h1>Already approved</h1><p><b>${esc(user.name ?? user.email)}</b> is already verified as a teacher.</p>`);
  if (v.status === "REJECTED") return page("Already decided", `<h1>Already declined</h1><p><b>${esc(user.name ?? user.email)}</b> was not approved. You can still change this in Admin &rarr; Teacher verification.</p>`);

  const hidden = `<input type="hidden" name="u" value="${esc(u)}"><input type="hidden" name="e" value="${esc(e)}"><input type="hidden" name="s" value="${esc(s)}">`;
  return page(
    "Review teacher",
    `<h1>Approve this teacher?</h1>
<p class="muted">Their ID photo is attached to the email you came from. Check it matches before approving.</p>
<div class="k">Name on account</div><p class="v">${esc(user.name ?? "(no name)")}</p>
<div class="k">Email</div><p class="v">${esc(user.email)}</p>
${user.institution?.name ? `<div class="k">Institution</div><p class="v">${esc(user.institution.name)}</p>` : ""}
${v.idCheck?.reason ? `<div class="k">AI note</div><p class="v">${esc(v.idCheck.reason)}</p>` : ""}
${isFreeMailAddress(user.email) ? `<div class="warn">They signed up with a personal email provider, so check the ID photo carefully.</div>` : ""}
<form method="post" class="row">${hidden}
<button class="ok" name="action" value="approve" type="submit">Approve teacher</button>
<button class="no" name="action" value="reject" type="submit">Decline</button></form>
<p class="muted" style="margin-top:14px">Approving emails them straight away to say they're verified.</p>`
  );
}

export async function POST(req: Request) {
  const form = await req.formData().catch(() => null);
  const [u, e, s, action] = ["u", "e", "s", "action"].map((k) => String(form?.get(k) ?? ""));
  const r = await load(u, e, s);
  if ("err" in r) return r.err;
  const { user } = r;
  try {
    await enforceRateLimit(`tvlink:${u}`, 20, 3600_000);
  } catch {
    return page("Slow down", `<h1>Too many tries</h1><p>Please wait a few minutes and try again.</p>`, 429);
  }

  if (action === "approve") {
    const out = await approveTeacher(u, { decidedBy: "admin-email-link", method: "ADMIN" });
    if (!out.ok) return page("Could not approve", `<h1>Could not approve</h1><p>${esc(out.error)}</p>`, out.status);
    return page("Approved", `<h1>Approved</h1><p><b>${esc(user.name ?? user.email)}</b> is now a verified teacher${out.already ? " (they already were)" : ", and we've emailed them to say so"}.</p>`);
  }
  if (action === "reject") {
    await rejectTeacher(u, "admin-email-link", "We couldn't confirm your ID. Email us if you think this is a mistake.");
    return page("Declined", `<h1>Declined</h1><p><b>${esc(user.name ?? user.email)}</b> was not approved. They can see this on their screen.</p>`);
  }
  return page("Nothing done", `<h1>Nothing was changed</h1><p>Open the link from the email again.</p>`, 400);
}
