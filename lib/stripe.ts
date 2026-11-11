import Stripe from "stripe";

/**
 * Stripe client + helpers.
 * Lazy initialisation so local dev works without keys (payments disabled).
 */
let _stripe: Stripe | null = null;

export function getStripe(): Stripe {
  const key = process.env.STRIPE_SECRET_KEY;
  if (!key) {
    throw Response.json(
      { error: "Payments are not configured. Set STRIPE_SECRET_KEY." },
      { status: 503 }
    );
  }
  if (!_stripe) _stripe = new Stripe(key, { apiVersion: "2024-12-18.acacia" as Stripe.LatestApiVersion });
  return _stripe;
}

export function stripeConfigured(): boolean {
  return Boolean(process.env.STRIPE_SECRET_KEY);
}

/** Map Stripe subscription status → our enum. */
export function mapStripeStatus(status: Stripe.Subscription.Status) {
  switch (status) {
    case "active":
      return "ACTIVE" as const;
    case "trialing":
      return "TRIALING" as const;
    case "past_due":
    case "unpaid":
      return "PAST_DUE" as const;
    default:
      return "CANCELED" as const;
  }
}
