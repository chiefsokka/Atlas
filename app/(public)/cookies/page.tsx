import { LegalPage, CONTACT_EMAIL } from "@/components/marketing/legal-page";
import { CookieSettingsButton } from "@/components/shared/cookie-settings-button";
import { pageMeta } from "@/lib/seo";

export const metadata = pageMeta({
  title: "Cookie Policy",
  description: "Every cookie and piece of browser storage Atlas uses, what it is for and how long it lasts, and how to change your choices.",
  path: "/cookies",
});

export default function CookiesPage() {
  return (
    <LegalPage
      path="/cookies"
      title="Cookie Policy"
      intro="This page lists every cookie and piece of browser storage Atlas uses, what it is for and how long it lasts. We don't use advertising cookies. Anonymous visit statistics (Google Analytics) load only if you allow them, and we don't load fonts or code from other third-party networks."
      other={{ href: "/privacy", label: "Privacy Policy" }}
      extra={<CookieSettingsButton />}
      sections={[
        {
          title: "What cookies and browser storage are",
          body: [
            "Cookies are small text files a website saves in your browser. Browser storage (localStorage and sessionStorage) does the same job and is covered by the same rules, so when this page says “cookies” it includes both.",
          ],
        },
        {
          title: "Essential (always on)",
          body: [
            "These are needed to provide the service you asked for, so they don't need your consent and can't be switched off here.",
            "next-auth.session-token (shown as __Secure-next-auth.session-token on the live site): keeps you signed in. Up to 30 days, or until you sign out.",
            "next-auth.csrf-token and next-auth.callback-url (with __Host- / __Secure- prefixes on the live site): protect the sign-in form against forgery and return you to the right page afterwards. Browser session.",
            "atlas-did: a random code that identifies this browser, so an account can be used on at most 3 devices and a lost device can be signed out. It holds no personal information and is only set when you sign in or are signed in, never for visitors who are just browsing. About 13 months.",
            "atlas_consent: remembers the choices you make in the cookie banner. 6 months.",
            "Saved work, kept in your browser so you don't lose it: answer drafts (atlas-ans:…), practice-test progress (atlas-pt:…), question-bank bookmarks and flags (atlas-qb-v1) and ticked study-plan tasks (atlas-plan-checked). They stay until you clear them or the work is submitted. Short-lived session items such as atlas-greet, atlas-fact and pip-greeted are removed when you close the tab.",
          ],
        },
        {
          title: "Preferences (only with your consent)",
          body: [
            "These remember how you like Atlas to look and behave. Until you allow them, Atlas does not write them, and everything still works (your settings simply reset each visit).",
            "theme, atlas-palette, atlas-classic, atlas-prev-theme, atlas-perf, atlas-streak and atlas-ask-mode: your colour theme, effects and performance mode.",
            "atlas-intro-v2, atlas-tour-v2 and the atlas_intro cookie: remember that you have already seen Pip's welcome and tour. The cookie lasts 1 year.",
            "pip-hidden and pip-pos: whether you hid Pip, and where you dragged the helper to.",
            "These are stored in your browser only. They are not sent to us and are not used to identify or track you. If you don't allow them, the welcome and tour are only remembered until you close the tab.",
          ],
        },
        {
          title: "External videos (only with your consent)",
          body: [
            "Some lessons play videos hosted by YouTube (using youtube-nocookie.com), Vimeo, Loom or Google Drive. Those companies can set their own cookies and see your IP address when a video loads. Atlas does not load them until you click “Allow external videos” or accept them in the cookie banner, and until then you see a placeholder instead.",
            "Their cookies are governed by their own policies, and we don't control them. You can withdraw your consent at any time with the button above; videos then stop loading, and you can delete the cookies they already set from your browser settings.",
          ],
        },
        {
          title: "Analytics (only with your consent)",
          body: [
            "If you tick “Analytics”, Atlas loads Google Analytics 4 on the public pages only (never in the signed-in student, teacher, admin or institution areas). It sets the cookies _ga and _ga_<ID> for up to 2 years to tell visits apart, and sends Google your page views, approximate location and device type. IP anonymisation is on and advertising personalisation is off.",
            "Until you tick it, nothing is loaded and nothing is sent. Withdrawing consent with “Cookie settings” deletes those cookies.",
          ],
        },
        {
          title: "What we don't use",
          body: [
            "No advertising cookies, no social-media pixels, and no profiling across other websites. Our fonts and maths tools are hosted on Atlas itself, so loading them sends nothing to Google or any CDN.",
          ],
        },
        {
          title: "Managing your choices",
          body: [
            "Use the “Cookie settings” button above, or the “Cookie settings” link in the footer, to change or withdraw your choices at any time. Withdrawing consent deletes the preference items listed above.",
            "You can also block or delete cookies in your browser settings. Blocking essential cookies will stop sign-in from working.",
          ],
        },
        {
          title: "Changes and contact",
          body: [
            `If we start using a new kind of cookie we will update this page and ask for your choice again before it is used. Questions can be sent to ${CONTACT_EMAIL}.`,
          ],
        },
      ]}
    />
  );
}
