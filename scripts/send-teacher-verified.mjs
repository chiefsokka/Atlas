// One-off: tell Raphael his teacher account is verified, from noreply@atlasmyp.com via Resend.
const key = process.env.RESEND_API_KEY;
if (!key) { console.log("No RESEND_API_KEY given - nothing sent"); process.exit(1); }
const res = await fetch("https://api.resend.com/emails", {
  method: "POST",
  headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
  body: JSON.stringify({
    from: "Atlas <noreply@atlasmyp.com>",
    to: ["raphaelchy@gmail.com"],
    reply_to: "affantariq@atlasmyp.com",
    subject: "Your Atlas teacher account is verified",
    text: "Hello Raphael,\n\nYour Atlas teacher account (raphaelchy@gmail.com) has been verified. You can now sign in at https://www.atlasmyp.com and use your teacher tools, including classrooms.\n\nIf anything does not work, just reply to this email.\n\nThe Atlas team",
  }),
});
console.log("status:", res.status, await res.text());
