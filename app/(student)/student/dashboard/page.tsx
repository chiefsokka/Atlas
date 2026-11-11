"use client";

import { useEffect, useState } from "react";
import { useSession } from "next-auth/react";
import { EmptyState } from "@/components/shared/empty-state";
import { TodaySkeleton, TodayView, type TodayData } from "@/components/student/dash/today-view";

export default function StudentDashboard() {
  const { data: session } = useSession();
  const [data, setData] = useState<TodayData | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    fetch("/api/student/dashboard", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then(setData)
      .catch(() => setError(true));
  }, []);

  if (error) return <EmptyState title="Couldn't load your dashboard" description="Please refresh the page. If it keeps happening, log out and back in." />;
  if (!data) return <TodaySkeleton />;
  return <TodayView data={data} firstName={session?.user?.name?.split(" ")[0] ?? "there"} />;
}
