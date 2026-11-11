"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { motion, AnimatePresence } from "framer-motion";
import { PageHeader } from "@/components/shared/page-header";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { Button } from "@/components/ui/button";
import { ProgressRing } from "@/components/shared/progress-ring";
import { apiFetch } from "@/components/shared/paywall-modal";

interface CardItem { id: string; front: string; back: string }
interface SessionData {
  deck: { id: string; title: string };
  cards: CardItem[];
  stats: { total: number; due: number; masteryPercent: number };
}

/** Flashcard study session — flip animation, Know it / Still learning, optimistic updates. */
export default function FlashcardSession() {
  const { deckId } = useParams<{ deckId: string }>();
  const [data, setData] = useState<SessionData | null>(null);
  const [queue, setQueue] = useState<CardItem[]>([]);
  const [flipped, setFlipped] = useState(false);
  const [saveErr, setSaveErr] = useState(false);
  const [done, setDone] = useState(0);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    apiFetch<SessionData>(`/api/content/flashcards/${deckId}/session`)
      .then((d) => {
        setData(d);
        setQueue(d.cards);
      })
      .catch((e: Error) => setError(e.message));
  }, [deckId]);

  const review = (known: boolean) => {
    const [card, ...rest] = queue;
    if (!card) return;
    // Optimistic: advance immediately; unknown cards return to the back of the queue.
    setFlipped(false);
    setQueue(known ? rest : [...rest, card]);
    if (known) setDone((d) => d + 1);
    fetch(`/api/content/flashcards/${deckId}/session`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ flashcardId: card.id, known }),
    })
      .then((r) => { if (!r.ok) throw new Error(); setSaveErr(false); })
      .catch(() => setSaveErr(true));
  };

  // keyboard: space flips, 1 = still learning, 2 = know it
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      if (t && /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)) return;
      if (e.key === " ") {
        e.preventDefault();
        setFlipped((f) => !f);
      } else if (flipped && e.key === "1") review(false);
      else if (flipped && e.key === "2") review(true);
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [flipped, queue]);

  if (error) return <EmptyState title="Deck unavailable" description={error} pose="oops" />;
  if (!data) return <LoadingSpinner />;

  const card = queue[0];
  const sessionTotal = data.cards.length;

  return (
    <div>
      <PageHeader
        back={{ href: "/student/flashcards", label: "All decks" }}
        title={data.deck.title}
        description={`${data.stats.due} cards due · ${data.stats.total} total`}
        actions={<ProgressRing value={data.stats.masteryPercent} label="Deck mastery" />}
      />

      {!card ? (
        <EmptyState
          pose={sessionTotal === 0 ? "sleep" : "cheer"}
          title={sessionTotal === 0 ? "Nothing due right now" : "Session complete"}
          description={
            sessionTotal === 0
              ? "All cards are scheduled for later — spaced repetition at work."
              : `You reviewed ${done} card${done === 1 ? "" : "s"}. Come back tomorrow for the next batch.`
          }
        />
      ) : (
        <div className="mx-auto max-w-xl">
          {saveErr && <p role="alert" className="mb-3 rounded-btn bg-error/10 px-3 py-2 text-center text-sm text-error">Your last answers could not be saved. Check your connection; they will not count towards your progress until it saves.</p>}
          <p className="mb-3 text-center font-mono text-xs text-text-muted">
            {done + 1} / {sessionTotal}
          </p>
          <div className="[perspective:1200px]">
            <AnimatePresence mode="wait">
              <motion.button
                key={card.id + (flipped ? "-b" : "-f")}
                initial={{ rotateY: flipped ? -90 : 90, opacity: 0 }}
                animate={{ rotateY: 0, opacity: 1 }}
                exit={{ rotateY: flipped ? 90 : -90, opacity: 0 }}
                transition={{ duration: 0.18 }}
                onClick={() => setFlipped(!flipped)}
                className="flex min-h-[260px] w-full items-center justify-center rounded-card border border-border bg-surface p-8 text-center shadow-card"
                aria-label={flipped ? "Card back — click to flip" : "Card front — click to flip"}
              >
                <span className="text-lg text-text-primary">{flipped ? card.back : card.front}</span>
              </motion.button>
            </AnimatePresence>
          </div>
          <p className="mt-2 text-center text-xs text-text-muted">Click the card or press Space to flip. Then press 1 (still learning) or 2 (know it).</p>

          {flipped && (
            <div className="mt-6 flex justify-center gap-3">
              <Button variant="outline" size="lg" onClick={() => review(false)}>
                Still learning
              </Button>
              <Button size="lg" onClick={() => review(true)}>
                Know it
              </Button>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
