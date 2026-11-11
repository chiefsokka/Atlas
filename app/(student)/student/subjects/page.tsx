"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { SubjectCard } from "@/components/shared/subject-card";
import { PageHeader } from "@/components/shared/page-header";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";

interface Profile {
  selectedSubjects: { subject: { id: string; name: string; color: string } }[];
}

export default function SubjectsHub() {
  const [profile, setProfile] = useState<Profile | null>(null);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    fetch("/api/student/profile")
      .then((r) => r.json())
      .then((d: { profile: Profile }) => setProfile(d.profile))
      .finally(() => setLoaded(true));
  }, []);

  if (!loaded) return <LoadingSpinner />;

  const subjects = profile?.selectedSubjects ?? [];

  return (
    <div>
      <PageHeader mascot="idle"
        title="My Subjects"
        description="The MYP subjects you take. Open one for lessons, questions, flashcards and books."
        actions={
          <Link href="/student/profile" className="text-sm font-medium text-accent hover:underline">
            Edit my subjects
          </Link>
        }
      />
      {subjects.length === 0 ? (
        <EmptyState
          title="No subjects yet"
          description="Choose the subjects you take and they will appear here."
          action={
            <Link href="/student/profile" className="text-sm font-medium text-accent hover:underline">
              Choose my subjects
            </Link>
          }
        />
      ) : (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {subjects.map(({ subject }) => (
            <SubjectCard
              key={subject.id}
              id={subject.id}
              name={subject.name}
              color={subject.color}
              href={`/student/subjects/${subject.id}`}
            />
          ))}
        </div>
      )}
    </div>
  );
}
