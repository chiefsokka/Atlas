import { TERMS_VERSION } from "@/lib/terms";
import { LegalPage, CONTACT_EMAIL } from "@/components/marketing/legal-page";
import { pageMeta } from "@/lib/seo";

export const metadata = pageMeta({
  title: "Terms of Service",
  description: "The terms for using Atlas, the IB MYP revision platform: accounts, plans and payments, acceptable use, AI feedback, content and your rights.",
  path: "/terms",
});

export default function TermsPage() {
  return (
    <LegalPage
      path="/terms"
      title="Terms of Service"
      intro="These terms govern your use of Atlas, a revision platform for students in the International Baccalaureate Middle Years Programme. By creating an account or using Atlas you agree to them. If you do not agree, please do not use the service."
      other={{ href: "/privacy", label: "Privacy Policy" }}
      sections={[
        {
          title: "Who we are and what Atlas is",
          body: [
            "Atlas is an independent study platform. It is not affiliated with, endorsed by or sponsored by the International Baccalaureate Organization. IB, MYP and related names belong to their owners and are used only to describe the programme our content supports.",
            "Atlas provides past papers, topical questions, lessons, flashcards, study planning, an AI tutor, coursework feedback and classroom tools for teachers and schools.",
          ],
        },
        {
          title: "Accounts and eligibility",
          body: [
            "You must give accurate information and keep your password secure. You are responsible for activity on your account.",
            "Students under 13, or under the age of digital consent where they live, need a parent, guardian or school to create or approve the account. Schools that enrol students are responsible for obtaining any consents they need.",
            "Teachers and institution administrators may only add students and data they are authorised to manage.",
          ],
        },
        {
          title: "Plans, subscriptions and payments",
          body: [
            "Student accounts start on the free plan, which includes 25 questions per subject and flashcards. Plus ($5 per subject per month, or $30 for all 6 subjects) and Pro ($10 per subject per month, or $60 for all 6 subjects) are paid plans you can add for each subject.",
            "Paid plans renew automatically each billing period until cancelled. You can cancel at any time from the Subscription page; access continues until the end of the paid period. Payments are processed by Stripe, and we do not store card details.",
            "Prices are shown before you pay and may change for future billing periods with notice. Refunds are covered by our Refund Policy at /refunds. Nothing in these terms or that policy limits any refund or cancellation right that the law of your country gives you. Schools are billed per seat under the plan they choose.",
          ],
        },
        {
          title: "Acceptable use",
          body: [
            "Use Atlas for your own learning or for teaching. Do not share your login, resell or redistribute content, scrape or copy the library, attempt to bypass paywalls or rate limits, upload harmful or unlawful material, or interfere with the service or other users.",
            "Do not use the AI tutor or coursework checker to present AI-written work as your own where your school or the IB forbids it. Atlas is designed to help you learn, not to complete assessed work for you. You are responsible for following your school's academic integrity policy.",
          ],
        },
        {
          title: "Safety, conduct and reporting",
          body: [
            "Be kind and safe. Do not harass, bully, threaten, impersonate or share private information about anyone, and do not upload sexual, violent, hateful or otherwise harmful material. Classroom and community features may be monitored by teachers and administrators for safety.",
            "Never share personal details such as home address, phone number or passwords in the AI tutor, classrooms or uploads. If you see something unsafe or someone is at risk, tell a trusted adult and report it to us right away at the contact address below. We may remove content and suspend accounts to protect users.",
            "Do not attempt to hack, probe, overload or reverse-engineer Atlas, use bots or automation to access it, or create accounts with fake or disposable email addresses.",
          ],
        },
        {
          title: "Security, verification and devices",
          body: [
            "Each account must use one real email address that you control, and one email can only be registered once. We email a one-time code to verify it, and we may ask for a code again at login, including every login if you turn on 2-step login.",
            "An account may be signed in on up to three devices at the same time. Do not share your login or codes with anyone. Extra devices are refused until you sign out of another. We may sign out devices or lock an account that looks compromised.",
          ],
        },
        {
          title: "Age and parental consent",
          body: [
            "By signing up you confirm that you are at least 13 years old, or that a parent, guardian or school has given permission for you to use Atlas. Where the law sets a higher age of digital consent, you confirm you meet it or have the required consent. We may close accounts we believe were created without it.",
          ],
        },
        {
          title: "Deleting your account and unsubscribing",
          body: [
            "You can delete your account yourself from Account & security. Deletion needs an emailed code, cancels any paid plan, and permanently removes your profile, progress and uploads; it cannot be undone. You can also unsubscribe at any time, which turns off marketing email and cancels your paid plan at the end of the current billing period.",
          ],
        },
        {
          title: "Content and intellectual property",
          body: [
            "Atlas and its original lessons, questions, flashcards, design and software belong to us or our licensors and are licensed to you for personal, non-commercial study use only. Past papers and other third-party materials remain the property of their owners and are provided for educational use.",
            "You keep ownership of what you upload, such as coursework drafts. You give us permission to store and process it to provide the service, including sending it to our AI providers to generate feedback.",
          ],
        },
        {
          title: "AI tutor and feedback",
          body: [
            "The AI tutor and coursework checker use third-party AI models. They can make mistakes. Their explanations, estimated grades and feedback are study aids, not official IB assessments or predictions, and are not a substitute for your teacher. Check important facts against your course materials.",
            "We apply usage limits to keep the service fair. Do not enter information that identifies other people.",
          ],
        },
        {
          title: "Availability and changes",
          body: [
            "We work to keep Atlas available but cannot promise it will always be uninterrupted or error free. We may change, add or remove features and content, and will try to give notice of significant changes.",
          ],
        },
        {
          title: "Suspension and termination",
          body: [
            "You can stop using Atlas and delete your account at any time from Account & security. We may suspend or close accounts that breach these terms or put others at risk. Sections that by nature should survive termination, such as intellectual property and liability, will survive.",
          ],
        },
        {
          title: "Disclaimers and limits of liability",
          body: [
            "Atlas is provided on an as-is and as-available basis. We do not guarantee any particular grade or exam result.",
            "To the fullest extent the law allows, we are not liable for indirect or consequential loss, or loss of data or grades, arising from use of Atlas. Nothing in these terms limits liability that cannot be limited by law, such as for death or personal injury caused by negligence or for fraud.",
          ],
        },
        {
          title: "Changes to these terms and governing law",
          body: [
            "We may update these terms. If a change is material we will notify you by email or in the app, and continued use after the change means you accept it.",
            "The governing law and courts will be those of the country in which the Atlas operator is established, unless your local consumer law gives you the right to use your own courts.",
          ],
        },
        {
          title: "Contact",
          body: [`Questions about these terms can be sent to ${CONTACT_EMAIL}. Terms version ${TERMS_VERSION}.`],
        },
      ]}
    />
  );
}
