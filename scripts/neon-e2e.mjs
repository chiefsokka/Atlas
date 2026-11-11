// End-to-end check of the Neon-backed app: signup -> row in Neon -> credentials login -> session -> cleanup.
// Usage: node scripts/neon-e2e.mjs   (server must be running on BASE_URL, default http://localhost:3000)
import { PrismaClient } from "@prisma/client";
import { readFileSync } from "node:fs";

// Load .env (the same file `neon deploy` writes) without printing any values.
for (const line of readFileSync(new URL("../.env", import.meta.url), "utf8").split(/\r?\n/)) {
  const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
  if (m && !(m[1] in process.env)) process.env[m[1]] = m[2].replace(/^"|"$/g, "");
}

const BASE = process.env.BASE_URL ?? "http://localhost:3000";
const prisma = new PrismaClient();
const email = `neon-e2e-${Date.now()}@example.com`;
const password = "NeonTest12345";
const results = [];
const check = (name, ok, detail = "") => {
  results.push(ok);
  console.log(`${ok ? "PASS" : "FAIL"}  ${name}${detail ? "  -> " + detail : ""}`);
};

const cookieJar = new Map();
const absorb = (res) => {
  for (const c of res.headers.getSetCookie?.() ?? []) {
    const [pair] = c.split(";");
    const i = pair.indexOf("=");
    cookieJar.set(pair.slice(0, i), pair.slice(i + 1));
  }
};
const cookieHeader = () => [...cookieJar].map(([k, v]) => `${k}=${v}`).join("; ");

async function waitForServer() {
  for (let i = 0; i < 60; i++) {
    try {
      const r = await fetch(BASE + "/api/auth/csrf");
      if (r.ok) return true;
    } catch {}
    await new Promise((r) => setTimeout(r, 2000));
  }
  return false;
}

try {
  const host = new URL(process.env.DATABASE_URL).hostname;
  check("DATABASE_URL points at Neon", /neon\.tech$/.test(host), host.replace(/^[^.]+/, "***"));

  const tables = await prisma.$queryRaw`SELECT count(*)::int AS n FROM information_schema.tables WHERE table_schema = 'public'`;
  check("Schema exists in Neon (public tables)", tables[0].n >= 20, `${tables[0].n} tables`);

  check("Server is up", await waitForServer(), BASE);

  // Page render
  const home = await fetch(BASE + "/");
  check("GET / returns 200", home.status === 200, String(home.status));

  // Signup -> writes to Neon through the app
  const su = await fetch(BASE + "/api/auth/signup", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name: "Neon E2E", email, password, role: "STUDENT" }),
  });
  const suBody = await su.json().catch(() => ({}));
  check("POST /api/auth/signup returns 201", su.status === 201, `${su.status} ${JSON.stringify(suBody).slice(0, 80)}`);

  const row = await prisma.user.findUnique({ where: { email }, include: { studentProfile: true } });
  check("User row is present in Neon", !!row && !!row.passwordHash, row ? `id ${row.id}` : "missing");
  check("StudentProfile row created (relation write)", !!row?.studentProfile);

  // Login through NextAuth credentials provider (reads the user back from Neon)
  const csrfRes = await fetch(BASE + "/api/auth/csrf");
  absorb(csrfRes);
  const { csrfToken } = await csrfRes.json();
  const login = await fetch(BASE + "/api/auth/callback/credentials", {
    method: "POST",
    redirect: "manual",
    headers: { "Content-Type": "application/x-www-form-urlencoded", Cookie: cookieHeader() },
    body: new URLSearchParams({ csrfToken, email, password, json: "true" }),
  });
  absorb(login);
  const sess = await fetch(BASE + "/api/auth/session", { headers: { Cookie: cookieHeader() } });
  const session = await sess.json();
  check("Credentials login yields a session for the new user", session?.user?.email === email, session?.user ? `role ${session.user.role}` : "no session");

  // Wrong password must be rejected
  const bad = await fetch(BASE + "/api/auth/callback/credentials", {
    method: "POST",
    redirect: "manual",
    headers: { "Content-Type": "application/x-www-form-urlencoded", Cookie: `next-auth.csrf-token=${cookieJar.get("next-auth.csrf-token") ?? ""}` },
    body: new URLSearchParams({ csrfToken, email, password: "wrong-password-1", json: "true" }),
  });
  const badLoc = bad.headers.get("location") ?? (await bad.text().catch(() => ""));
  check("Wrong password is rejected", /error/i.test(String(badLoc)), "");
} catch (e) {
  check("Unexpected error", false, String(e?.message ?? e).slice(0, 200));
} finally {
  // Cleanup test data
  try {
    await prisma.verificationToken.deleteMany({ where: { identifier: email } });
    await prisma.user.deleteMany({ where: { email } });
    const left = await prisma.user.count({ where: { email } });
    check("Test user cleaned up", left === 0);
  } catch (e) {
    check("Cleanup", false, String(e?.message ?? e).slice(0, 120));
  }
  await prisma.$disconnect();
  const failed = results.filter((r) => !r).length;
  console.log(failed === 0 ? "\nE2E_RESULT: ALL PASSED" : `\nE2E_RESULT: ${failed} FAILED`);
  process.exit(failed === 0 ? 0 : 1);
}
