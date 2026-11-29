import { LegalPage, CONTACT_EMAIL } from "@/components/marketing/legal-page";
import { pageMeta } from "@/lib/seo";

export const metadata = pageMeta({
  title: "Refund Policy",
  description: "How cancellations and refunds work on Atlas: cancel any time, a 7-day refund window on a first payment, and what happens after a renewal.",
  path: "/refunds",
});

export default function RefundsPage() {
  return (
    <LegalPage
      path="/refunds"
      title="Refund Policy"
      intro="Paid plans on Atlas are monthly, per subject, and you can stop them whenever you like. This page explains how cancelling and refunds work."
      other={{ href: "/terms", label: "Terms of Service" }}
      sections={[
        {
          title: "Cancelling",
          body: [
            "You can cancel any subject's Plus or Pro plan at any time from the Subscription page in your account. Cancelling stops the next renewal. You keep access until the end of the period you have already paid for.",
          ],
        },
        {
          title: "7-day refund on your first payment",
          body: [
            `If you are not happy with a plan, email ${CONTACT_EMAIL} within 7 days of the first payment for that subject and we will refund that payment in full, no questions asked. This applies once per subject.`,
          ],
        },
        {
          title: "Renewals",
          body: [
            "Renewal payments are not refunded for a period that has already started, because the full service is available from the first day. Cancel before the renewal date to avoid being charged. If you were charged for a renewal after you cancelled, or were charged twice by mistake, tell us and we will refund it.",
          ],
        },
        {
          title: "School and institution plans",
          body: [
            "Seat-based plans for schools are governed by the quote or agreement the school accepted. Contact us about any change to seats or billing.",
          ],
        },
        {
          title: "Your legal rights",
          body: [
            "Nothing in this policy limits any right to cancel or to a refund that the law of your country gives you, for example under consumer protection rules for digital services.",
          ],
        },
        {
          title: "How refunds are paid",
          body: [
            "Refunds go back to the original card through Stripe. Your bank usually shows them within 5 to 10 working days. Questions about a charge can be sent to " + CONTACT_EMAIL + ".",
          ],
        },
      ]}
    />
  );
}
