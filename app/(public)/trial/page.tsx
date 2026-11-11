import { redirect } from "next/navigation";

// The free trial was retired: students start on the free plan. Send old links to pricing.
export default function TrialPage() {
  redirect("/pricing");
}
