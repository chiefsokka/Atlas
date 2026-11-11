import type { Metadata } from "next";
import { PricingPreview } from "@/components/marketing/pricing-preview";

export const metadata: Metadata = { title: "Pricing" };

export default function PricingPage() {
  return (
    <div className="mx-auto max-w-content px-5 py-16 md:px-6 md:py-24">
      <h1 className="text-center font-display text-5xl text-text-primary md:text-7xl">Pricing</h1>
      <p className="mx-auto mt-5 max-w-lg text-center text-lg text-text-body">
        Start free, then add Plus or Pro for each subject. Cancel at any time. Schools pay per seat, and the price scales with enrolment.
      </p>
      <div className="mt-14">
        <PricingPreview />
      </div>
    </div>
  );
}
