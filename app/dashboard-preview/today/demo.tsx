"use client";

import { useEffect, useState } from "react";
import { demoData } from "@/components/student/dash/demo-data";
import { TodaySkeleton, TodayView, type TodayData } from "@/components/student/dash/today-view";

export function TodayDemo() {
  const [data, setData] = useState<TodayData | null>(null);
  useEffect(() => { setData(demoData() as unknown as TodayData); }, []);
  return data ? <TodayView data={data} firstName="Affan" demo /> : <TodaySkeleton />;
}
