"use client";

import { useEffect, useState } from "react";

export interface InstitutionData {
  institution: {
    id: string;
    name: string;
    joinCode: string;
    seats: number;
    plan: { name: string; pricePerSeatCents: number } | null;
  } | null;
  teachers: { id: string; name: string | null; email: string; createdAt: string; _count: { teacherClassrooms: number } }[];
  students: { id: string; name: string | null; email: string; subscriptionStatus: string; createdAt: string }[];
  classrooms: {
    id: string;
    name: string;
    teacher: { name: string | null };
    subject: { name: string; color: string } | null;
    _count: { enrollments: number; assignments: number };
  }[];
  recentMocks: {
    id: string;
    score: number | null;
    maxScore: number | null;
    completedAt: string | null;
    student: { name: string | null };
    subject: { name: string } | null;
  }[];
  seatsUsed: number;
}

/** Single data hook for all institution pages (one aggregate endpoint). */
export function useInstitution() {
  const [data, setData] = useState<InstitutionData | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetch("/api/institution/overview")
      .then(async (r) => {
        if (!r.ok) throw new Error(((await r.json()) as { error?: string }).error ?? "Failed to load");
        return r.json() as Promise<InstitutionData>;
      })
      .then(setData)
      .catch((e: Error) => setError(e.message));
  }, []);

  return { data, error };
}
