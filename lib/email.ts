import nodemailer from "nodemailer";

/**
 * Transactional email — Resend when RESEND_API_KEY is set, SMTP fallback (Gmail, MailHog, ...),
 * console log when neither is configured so local dev never breaks.
 * Returns true when a message was handed to a provider.
 */
export function emailConfigured() {
  if (process.env.RESEND_API_KEY) return true;
  // SMTP counts only when complete, so a half-filled config never burns the one-time welcome send.
  return Boolean(process.env.SMTP_HOST && (!process.env.SMTP_USER || process.env.SMTP_PASS));
}

/** Short reason for the most recent failed send (for diagnostics; contains no secrets). */
export let lastEmailError = "";
/** How long the last hand-off to the mail provider took, in ms (diagnostics). */
export let lastEmailMs = 0;

// One pooled SMTP connection is reused across sends on a warm instance: no new TLS handshake for every code.
let pooled: { key: string; t: nodemailer.Transporter } | null = null;
function smtpTransport(host: string, port: number, user: string, pass: string) {
  const key = `${host}|${port}|${user}`;
  if (pooled?.key === key) return pooled.t;
  const t = nodemailer.createTransport({
    host, port, secure: port === 465, requireTLS: port !== 465,
    pool: true, maxConnections: 2, maxMessages: 50,
    connectionTimeout: 8_000, greetingTimeout: 8_000, socketTimeout: 12_000,
    auth: user ? { user, pass } : undefined,
  });
  pooled = { key, t };
  return t;
}

export async function sendEmail(opts: {
  to: string; subject: string; html: string; text?: string;
  /** content is base64 */
  attachments?: { filename: string; content: string; contentType?: string }[];
}): Promise<boolean> {
  const from = process.env.EMAIL_FROM ?? (process.env.SMTP_USER ? `Atlas <${process.env.SMTP_USER}>` : "Atlas <noreply@localhost>");

  try {
    if (process.env.RESEND_API_KEY) {
      const t0 = Date.now();
      const res = await fetch("https://api.resend.com/emails", {
        method: "POST",
        headers: {
          Authorization: `Bearer ${process.env.RESEND_API_KEY}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          from, to: opts.to, subject: opts.subject, html: opts.html, text: opts.text,
          ...(opts.attachments ? { attachments: opts.attachments.map((a) => ({ filename: a.filename, content: a.content })) } : {}),
        }),
      });
      if (!res.ok) {
        console.error("[email] Resend error:", await res.text());
        return false;
      }
      lastEmailMs = Date.now() - t0;
      return true;
    }

    if (process.env.SMTP_HOST) {
      // env values pasted through scripts can carry stray spaces / line breaks
      const clean = (v?: string) => (v ?? "").replace(/[\s\r\n]+/g, "").trim();
      const port = Number(clean(process.env.SMTP_PORT) || 587);
      const user = clean(process.env.SMTP_USER);
      const transport = smtpTransport(clean(process.env.SMTP_HOST), port, user, clean(process.env.SMTP_PASS));
      const t0 = Date.now();
      const { attachments, ...rest } = opts;
      await transport.sendMail({
        from, ...rest,
        ...(attachments ? { attachments: attachments.map((a) => ({ filename: a.filename, content: Buffer.from(a.content, "base64"), contentType: a.contentType })) } : {}),
        headers: { "X-Priority": "1", Importance: "high" },
      });
      lastEmailMs = Date.now() - t0;
      lastEmailError = "";
      return true;
    }
  } catch (err) {
    const e = err as { code?: string; responseCode?: number; response?: string; message?: string };
    lastEmailError = [e.code, e.responseCode, (e.response ?? e.message ?? "").slice(0, 120)].filter(Boolean).join(" ");
    console.error("[email] send failed:", err);
    return false;
  }

  // No SMTP configured. Only ever print bodies (codes, reset links) in local development.
  if (process.env.NODE_ENV !== "production") console.log(`[email:dev] To: ${opts.to} | ${opts.subject}\n${opts.text ?? opts.html}`);
  return false;
}

/* ── Shared look: ivory page, forest header, one champagne rule. Email-safe (tables, inline styles). ── */

function layout(inner: string, preheader: string) {
  return `<!doctype html>
<html><body style="margin:0;padding:0;background:#F4F0E8;">
<span style="display:none;max-height:0;overflow:hidden;opacity:0;">${preheader}</span>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F4F0E8;"><tr><td align="center" style="padding:32px 16px;">
  <table role="presentation" width="560" cellpadding="0" cellspacing="0" style="max-width:560px;width:100%;background:#FAF8F3;border:1px solid #D6D0C2;">
    <tr><td style="background:#0F1F1A;padding:28px 36px;">
      <span style="font-family:Georgia,'Times New Roman',serif;font-size:30px;letter-spacing:1.5px;color:#F4F0E8;">Atlas</span>
    </td></tr>
    <tr><td style="height:3px;background:#C4A672;line-height:3px;font-size:3px;">&nbsp;</td></tr>
    <tr><td style="padding:36px;font-family:'Helvetica Neue',Arial,sans-serif;font-size:16px;line-height:1.6;color:#3E4C44;">
      ${inner}
    </td></tr>
    <tr><td style="padding:20px 36px 28px;border-top:1px solid #E9E4D8;font-family:'Helvetica Neue',Arial,sans-serif;font-size:12px;line-height:1.5;color:#647068;">
      Atlas is an independent platform and is not affiliated with the International Baccalaureate Organization.
    </td></tr>
  </table>
</td></tr></table>
</body></html>`;
}

function button(href: string, label: string) {
  return `<table role="presentation" cellpadding="0" cellspacing="0" style="margin:28px 0 8px;"><tr><td style="background:#1C3A31;">
    <a href="${href}" style="display:inline-block;padding:14px 28px;font-family:'Helvetica Neue',Arial,sans-serif;font-size:15px;font-weight:600;letter-spacing:.3px;color:#FFFFFF;text-decoration:none;">${label}</a>
  </td></tr></table>`;
}

const heading = (t: string) =>
  `<h1 style="margin:0 0 16px;font-family:Georgia,'Times New Roman',serif;font-weight:500;font-size:30px;line-height:1.15;color:#14201B;">${t}</h1>`;

export function verificationEmailHtml(verifyUrl: string) {
  return layout(
    `${heading("Verify your email")}
     <p style="margin:0 0 8px;">Welcome to Atlas. Confirm your email address to finish setting up your account.</p>
     ${button(verifyUrl, "Verify email")}
     <p style="margin:24px 0 0;font-size:13px;color:#647068;">If you did not create an account, you can ignore this message.</p>`,
    "Confirm your email address to finish setting up Atlas."
  );
}

type WelcomeRole = "STUDENT" | "TEACHER" | "ADMIN" | "INSTITUTION_ADMIN";

const WELCOME: Record<WelcomeRole, { home: string; intro: string; steps: string[]; cta: string }> = {
  STUDENT: {
    home: "/student/dashboard",
    intro: "Your account is ready. You are on the free plan: 25 questions per subject and flashcards. Add Plus or Pro for any subject whenever you want more.",
    steps: [
      "Choose your subject groups and set a target grade for each.",
      "Let Atlas build your first study plan from those targets.",
      "Work through topical questions and past papers, and check your coursework drafts against the criteria.",
    ],
    cta: "Open your dashboard",
  },
  TEACHER: {
    home: "/teacher/dashboard",
    intro: "Your teacher account is ready.",
    steps: [
      "Create a classroom and share its join code with your students.",
      "Set assignments and track attendance and grades in one place.",
      "Review classroom analytics to see where your students need support.",
    ],
    cta: "Open your dashboard",
  },
  INSTITUTION_ADMIN: {
    home: "/institution/dashboard",
    intro: "Your institution account is ready.",
    steps: [
      "Share your institution join code so teachers can link their accounts.",
      "Review classrooms, students and reports from the institution dashboard.",
      "Manage seats and billing whenever you are ready.",
    ],
    cta: "Open your dashboard",
  },
  ADMIN: {
    home: "/admin/dashboard",
    intro: "Your administrator account is ready.",
    steps: [
      "Add subjects, units, lessons, past papers, topical questions and flashcards from the Content area.",
      "Set what is free and what is premium in Paywall.",
      "Review users, subscriptions and platform analytics.",
    ],
    cta: "Open the admin panel",
  },
};

export function welcomeEmail(name: string | null | undefined, role: WelcomeRole, baseUrl: string) {
  const w = WELCOME[role] ?? WELCOME.STUDENT;
  const first = (name ?? "").trim().split(/\s+/)[0] || "there";
  const url = `${baseUrl}${w.home}`;
  const items = w.steps
    .map((s) => `<li style="margin:0 0 8px;">${s}</li>`)
    .join("");
  const html = layout(
    `${heading(`Welcome to Atlas, ${first}`)}
     <p style="margin:0 0 20px;">${w.intro}</p>
     <p style="margin:0 0 8px;color:#14201B;font-weight:600;">Where to begin</p>
     <ol style="margin:0 0 8px;padding-left:20px;">${items}</ol>
     ${button(url, w.cta)}
     <p style="margin:24px 0 0;">If you have any questions, reply to this email and we will help.</p>`,
    `Welcome to Atlas, ${first}.`
  );
  const text = `Welcome to Atlas, ${first}.\n\n${w.intro}\n\nWhere to begin:\n${w.steps
    .map((s, i) => `${i + 1}. ${s}`)
    .join("\n")}\n\n${w.cta}: ${url}\n\nAtlas is an independent platform and is not affiliated with the International Baccalaureate Organization.`;
  return { subject: `Welcome to Atlas, ${first}`, html, text };
}

export function teacherApprovedEmail(name: string | null | undefined, baseUrl: string) {
  const first = (name ?? "").trim().split(/\s+/)[0] || "there";
  const url = `${baseUrl}/teacher/dashboard`;
  return {
    subject: "Your Atlas teacher account is verified",
    html: layout(
      `${heading(`You're verified, ${first}`)}
       <p style="margin:0 0 8px;">Your teacher account has been approved. You can now create classrooms, set assignments and use all the teacher tools.</p>
       ${button(url, "Open your dashboard")}
       <p style="margin:24px 0 0;">If you have any questions, reply to this email and we will help.</p>`,
      "Your teacher account is verified. You can now sign in and start."
    ),
    text: `You're verified, ${first}.\n\nYour Atlas teacher account has been approved. You can now create classrooms, set assignments and use all the teacher tools.\n\nOpen your dashboard: ${url}`,
  };
}

export function otpEmail(code: string, whatFor: string) {
  const boxes = code.split("").map((d) => `<td style="padding:0 5px;"><div style="width:52px;height:64px;line-height:64px;text-align:center;font-family:Georgia,'Times New Roman',serif;font-size:34px;color:#14201B;background:#FFFFFF;border:1px solid #D6D0C2;">${d}</div></td>`).join("");
  return {
    subject: `${code} is your Atlas code`,
    html: layout(
      `${heading("Your verification code")}
       <p style="margin:0 0 18px;">Use this code to ${whatFor}. It works for 10 minutes.</p>
       <table role="presentation" cellpadding="0" cellspacing="0" style="margin:8px 0 22px;"><tr>${boxes}</tr></table>
       <p style="margin:0;font-size:13px;color:#647068;">Never share this code with anyone. Atlas will never ask for it by phone or chat. If you didn't ask for it, you can ignore this email.</p>`,
      `${code} is your Atlas code`
    ),
    text: `Your Atlas code is ${code}. Use it to ${whatFor}. It works for 10 minutes. Never share it with anyone.`,
  };
}
