import { LegalPage, CONTACT_EMAIL } from "@/components/marketing/legal-page";
import { pageMeta } from "@/lib/seo";

export const metadata = pageMeta({
  title: "Privacy Policy",
  description: "What personal information Atlas collects, why, who it is shared with, how long it is kept and how to access, export or delete your data.",
  path: "/privacy",
});

export default function PrivacyPage() {
  return (
    <LegalPage
      path="/privacy"
      title="Privacy Policy"
      intro="This policy explains what personal information Atlas collects, why we collect it, who we share it with, how long we keep it and the choices you have. Many Atlas users are students, so we keep data collection to what the service needs."
      other={{ href: "/terms", label: "Terms of Service" }}
      sections={[
        {
          title: "Who we are",
          body: [
            `Atlas is an independent study platform run by an individual. It is not yet operated through a registered company, so the person who runs Atlas is responsible for your data (the “controller”). You can reach us at ${CONTACT_EMAIL} for anything in this policy. If Atlas is later run by a company, we will update this page and tell you.`,
          ],
        },
        {
          title: "Information we collect",
          body: [
            "Account details: your name, email address, role (student, teacher, institution administrator), a securely hashed password, and a record of when you accepted our Terms and confirmed your age. If you choose “Continue with Google”, Google tells us your name, email address (and that Google has verified it) and profile picture; we do not receive your Google password or access your Google data.",
            "Learning profile: your MYP year, chosen subjects, target grades, study plan, flashcard progress, question attempts, practice tests, mock exam results, streaks and activity events (such as “viewed a lesson”).",
            "Content you provide: AI tutor messages, coursework drafts and files you upload, consultancy requests, and classroom activity such as submissions and attendance recorded by teachers.",
            "Billing: subscription status and plan. Card details are handled by Stripe and never stored by us.",
            "Security and device data: a random code that identifies your browser, a device label (browser and operating system), the IP address you signed in from and when the device was last used. We use these to limit an account to 3 devices, let you sign out a lost device and spot misuse.",
            "Technical data: basic server logs such as IP address, browser type and error reports, used for security and reliability.",
          ],
        },
        {
          title: "Why we use it, and our legal basis",
          body: [
            "To provide Atlas to you (contract): sign you in, show your subjects and progress, generate study plans and diagnostics, deliver AI feedback, provide classroom tools to your teachers, process payments and send service emails such as verification codes and welcome messages.",
            "To keep the service safe and working (legitimate interests): prevent fraud and account sharing, fix bugs, and understand which features help students. We do not sell personal information, do not show advertising and do not use your data to profile you for marketing.",
            "Where you have chosen it (consent): optional cookies and external videos (see the Cookie Policy) and marketing emails. You can withdraw consent at any time.",
            "To meet legal duties: for example keeping payment records that tax law requires.",
          ],
        },
        {
          title: "AI processing",
          body: [
            "When you use the AI tutor, practice-test marking or the coursework checker, your messages, relevant profile details (such as year, subjects and targets) and any submitted text or PDF are sent to our AI provider, currently Google (Gemini) or Anthropic (Claude), to generate a reply. We ask providers not to use this data to train their models where their terms allow. AI replies can be wrong and are not a substitute for your teacher. Please do not enter sensitive personal information about yourself or others.",
          ],
        },
        {
          title: "Who we share it with",
          body: [
            "Service providers that help us operate Atlas, such as hosting and database (Vercel, Neon), content delivery and security (Cloudflare), payments (Stripe), email delivery (Resend), sign-in with Google, and the AI providers above, under terms that limit their use of the data.",
            "Google Analytics, only if you tick “Analytics” in the cookie settings: it receives your page visits, approximate location and device type, with IP anonymisation on and advertising features off. It is never loaded in the signed-in areas of Atlas.",
            "Video hosts (YouTube, Vimeo, Loom, Google Drive) only if you allow external videos in the cookie settings. Until then nothing is sent to them.",
            "Your teacher or school, if you join their classroom or your account belongs to an institution. They can see your classroom activity, grades and relevant progress.",
            "Authorities when the law requires it, or to protect the safety of our users.",
            "We do not sell your data and we do not share it with advertisers.",
          ],
        },
        {
          title: "Children and students",
          body: [
            "Atlas is designed for students aged roughly 11 to 16. Where a student is under the age of digital consent in their country, a parent, guardian or school must approve the account. Schools that enrol students confirm they have the right to do so. We collect only what the service needs, show no advertising and do not profile children. If you believe a child has joined without permission, or you are a parent who wants to see or delete a child's data, contact us and we will act on it.",
          ],
        },
        {
          title: "Cookies and local storage",
          body: [
            "We use essential cookies to keep you signed in and your account secure, and, only if you agree, preference cookies, external video embeds and anonymous Google Analytics statistics. We do not use advertising or cross-site tracking cookies. Our fonts and maths tools are hosted on Atlas itself. The full list, with durations, is in the Cookie Policy at /cookies, and you can change your choices at any time with “Cookie settings” in the footer.",
          ],
        },
        {
          title: "How long we keep data",
          body: [
            "Your account data is kept while your account is active, and erased when you delete the account (see Your rights). Some items are deleted automatically on a schedule:",
            "Email verification and login codes: 1 day. Accounts that never confirm their email: 7 days. Notifications: 90 days. Device records (including the IP address): 90 days after the device was last used. Activity events and AI tutor chat history: 12 months.",
            "When you delete your account we erase your profile, learning history, messages, uploaded files and email codes, and delete your Stripe customer record. Stripe may keep invoices and payment records that it must hold by law. Server logs and database backups are overwritten on a regular cycle.",
            "If a teacher deletes their account, the classrooms they own and the work handed in to them are deleted too.",
          ],
        },
        {
          title: "Security",
          body: [
            "Passwords are hashed, data is encrypted in transit, files are only served to signed-in users, and access to production data is restricted. No system is perfectly secure, so please use a strong, unique password. If we learn of a breach that puts your rights at risk, we will tell you and the relevant authority as the law requires.",
          ],
        },
        {
          title: "Your rights",
          body: [
            "Depending on where you live, you may have the right to access, correct, delete or export your personal data, to object to or restrict some processing, to withdraw consent and to complain to your data protection authority.",
            "Self-service: on your Account page you can download a copy of your data (“Download my data”), delete your account (“Delete account”), change cookie choices and switch off marketing emails. You can edit most details in your profile.",
            `For anything else, email ${CONTACT_EMAIL}. We will respond within one month.`,
          ],
        },
        {
          title: "International transfers",
          body: [
            "Our providers may process data in countries other than your own, including the United States. Where required, we rely on appropriate safeguards for those transfers, such as standard contractual clauses.",
          ],
        },
        {
          title: "Changes and contact",
          body: [
            `We may update this policy and will notify you of material changes. Privacy questions and requests can be sent to ${CONTACT_EMAIL}.`,
          ],
        },
      ]}
    />
  );
}
