"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { PageHeader } from "@/components/shared/page-header";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { LockedRow } from "@/components/student/locked-row";
import { useRouter } from "next/navigation";

interface Deck {
  id: string;
  title: string;
  isPremium: boolean;
  locked: boolean;
  _count: { cards: number };
  unit: { title: string } | null;
}

export default function SubjectFlashcardsPage() {
  const { subjectId } = useParams<{ subjectId: string }>();
  const router = useRouter();
  const [decks, setDecks] = useState<Deck[] | null>(null);

  useEffect(() => {
    fetch(`/api/content/flashcards?subjectId=${subjectId}`)
      .then((r) => r.json())
      .then((d: { decks: Deck[] }) => setDecks(d.decks ?? []))
      .catch(() => setDecks([]));
  }, [subjectId]);

  if (decks === null) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader back={{ href: `/student/subjects/${subjectId}`, label: "Back to subject" }}
        title="Flashcards"
        description="Spaced-repetition decks for this subject."
        actions={
          <Link href="/student/flashcards" className="text-sm text-accent hover:underline">
            All decks
          </Link>
        }
      />
      {decks.length === 0 ? (
        <EmptyState title="No decks published yet" description="Flashcard decks will appear here once created by administrators." />
      ) : (
        <div className="space-y-2">
          {decks.map((d) => (
            <LockedRow
              key={d.id}
              locked={d.locked}
              isPremium={d.isPremium}
              onOpen={() => router.push(`/student/flashcards/${d.id}`)}
            >
              <div>
                <p className="text-sm font-medium text-text-primary">{d.title}</p>
                <p className="text-xs text-text-muted">
                  {d._count.cards} cards{d.unit ? ` · ${d.unit.title}` : ""}
                </p>
              </div>
            </LockedRow>
          ))}
        </div>
      )}
    </div>
  );
}
