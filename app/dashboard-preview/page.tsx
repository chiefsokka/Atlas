import type { Metadata } from "next";
import { ChartedBackdrop } from "@/components/shared/charted-backdrop";
import { DashboardV2 } from "@/components/student/dash/dashboard-v2";
import { demoData } from "@/components/student/dash/demo-data";

// A logged-out preview of the redesigned student dashboard with sample data. Not linked anywhere.
export const metadata: Metadata = { title: "Dashboard preview · Atlas", robots: { index: false, follow: false } };

export default function DashboardPreviewPage() {
  return (
    <div className="cu-portal relative isolate min-h-[100dvh]" style={{ background: "rgb(var(--color-bg))" }}>
      <div className="pointer-events-none absolute inset-0 -z-10"><ChartedBackdrop className="cu-portal-backdrop" /></div>
      <main className="mx-auto w-full max-w-content px-4 pb-16 pt-10 md:px-8"><DashboardV2 demo={demoData()} /></main>
    </div>
  );
}
