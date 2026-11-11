import type { Metadata } from "next";
import { ChartedBackdrop } from "@/components/shared/charted-backdrop";
import { TodayDemo } from "./demo";

// Logged-out preview of the live "Today" dashboard with sample data, for design checks. Not linked anywhere.
export const metadata: Metadata = { title: "Today preview · Atlas", robots: { index: false, follow: false } };

export default function TodayPreviewPage() {
  return (
    <div className="cu-portal relative isolate min-h-[100dvh]" style={{ background: "rgb(var(--color-bg))" }}>
      <div className="pointer-events-none absolute inset-0 -z-10"><ChartedBackdrop className="cu-portal-backdrop" /></div>
      <main className="mx-auto w-full max-w-content px-4 pb-16 pt-10 md:px-8"><TodayDemo /></main>
    </div>
  );
}
