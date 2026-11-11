"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { PageHeader } from "@/components/shared/page-header";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { LockedRow } from "@/components/student/locked-row";
import { subjectColor } from "@/lib/subject-color";

interface Subject { id: string; name: string; color: string }
interface Deck {
  id: string;
  title: string;
  isPremium: boolean;
  locked: boolean;
  _count: { cards: number };
}

/** All flashcard decks across the student's subjects. */
export default function FlashcardsHub() {
  const router = useRouter();
  const [groups, setGroups] = useState<{ subject: Subject; decks: Deck[] }[] | null>(null);

  useEffect(() => {
    (async () => {
      try {
        const prof = await fetch("/api/student/profile").then((r) => r.json());
        const subjects: Subject[] = (prof.profile?.selectedSubjects ?? []).map(
          (s: { subject: Subject }) => s.subject
        );
        const result = await Promise.all(
          subjects.map(async (subject) => {
            const d = await fetch(`/api/content/flashcards?subjectId=${subject.id}`).then((r) => r.json());
            return { subject, decks: (d.decks ?? []) as Deck[] };
          })
        );
        setGroups(result.filter((g) => g.decks.length > 0));
      } catch {
        setGroups([]);
      }
    })();
  }, []);

  if (groups === null) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader mascot="think" title="Flashcards" description="All your decks, organised by subject." />
      {groups.length === 0 ? (
        <EmptyState title="No decks available yet" description="Decks appear here once administrators publish them for your subjects." />
      ) : (
        <div className="space-y-8">
          {groups.map(({ subject, decks }) => (
            <section key={subject.id}>
              <h2 className="mb-3 flex items-center gap-2 text-lg font-semibold text-text-primary">
                <span className="clip-tab h-3 w-5 " style={{ backgroundColor: subjectColor(subject.color) }} aria-hidden />
                {subject.name}
              </h2>
              <div className="space-y-2">
                {decks.map((d) => (
                  <LockedRow
                    key={d.id}
                    locked={d.locked}
                    isPremium={d.isPremium}
                    onOpen={() => router.push(`/student/flashcards/${d.id}`)}
                  >
                    <p className="text-sm font-medium text-text-primary">{d.title}</p>
                    <p className="text-xs text-text-muted">{d._count.cards} cards</p>
                  </LockedRow>
                ))}
              </div>
            </section>
          ))}
        </div>
      )}
    </div>
  );
}
