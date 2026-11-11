import { requireAuth } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { syncSubjectPlans } from "@/lib/billing";

export const dynamic = "force-dynamic";

/** Called when the student returns from Checkout, so plans unlock immediately instead of waiting for the webhook. */
export const POST = handler(async () => {
  const session = await requireAuth();
  await syncSubjectPlans(session.user.id).catch((e) => console.error("[stripe] sync failed", e));
  return Response.json({ ok: true });
});
