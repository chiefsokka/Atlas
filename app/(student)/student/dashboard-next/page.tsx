import type { Metadata } from "next";
import { DashboardV2 } from "@/components/student/dash/dashboard-v2";

// Test route for the redesigned dashboard. Not linked anywhere; the live dashboard is /student/dashboard.
export const metadata: Metadata = { title: "Dashboard (preview)", robots: { index: false, follow: false } };

export default function DashboardNextPage() {
  return <DashboardV2 />;
}
