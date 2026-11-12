"use client";

import { useEffect, useState } from "react";
import { demoData } from "@/components/student/dash/demo-data";
import { TodayView, type TodayData } from "@/components/student/dash/today-view";
import { DashboardBlueprint } from "@/components/shared/dashboard-blueprint";

export function SketchDemo() {
  const [data, setData] = useState<TodayData | null>(null);
  const [run, setRun] = useState(true);
  useEffect(() => { setData({ ...(demoData() as unknown as TodayData), streakDays: 1, studyPlan: null, upcomingAssignments: [] }); }, []);
  return (
    <div className="cu-portal relative min-h-[100dvh] pl-[64px] lg:pl-[88px]" style={{ background: "rgb(var(--color-bg))" }}>
      <div className="h-[80px] lg:h-[92px]" />
      <main className="mx-auto w-full max-w-content px-3 pb-16 md:px-6 lg:px-8">{data && <TodayView data={data} firstName="Affan" demo />}</main>
      {run && <DashboardBlueprint name="Affan" onDone={() => setRun(false)} />}
    </div>
  );
}
