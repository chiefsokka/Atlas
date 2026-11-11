"use client";

import { PageHeader } from "@/components/shared/page-header";
import { ContentManager } from "@/components/admin/content-manager";
import { useContentTree } from "@/components/admin/use-content-tree";
import { LoadingSpinner } from "@/components/shared/loading";

export default function FlashcardsAdminPage() {
  const { subjects, decks, loaded } = useContentTree();
  if (!loaded) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader title="Flashcards" description="Create decks per subject, then add cards to each deck." />

      <h2 className="mb-3 text-lg font-semibold text-text-primary">Decks</h2>
      <ContentManager
        type="decks"
        parentLabel="Subject"
        parentField="subjectId"
        parentOptions={subjects.map((s) => ({ value: s.id, label: s.name, group: s.group }))}
        fields={[
          { key: "title", label: "Deck title", type: "text", required: true },
          { key: "isPremium", label: "Pro only", type: "checkbox" },
        ]}
        emptyHint="Create the first deck for this subject."
      />

      <h2 className="mb-3 mt-10 text-lg font-semibold text-text-primary">Cards</h2>
      <ContentManager
        type="cards"
        titleKey="front"
        parentLabel="Deck"
        parentField="deckId"
        parentOptions={decks.map((d) => ({ value: d.id, label: d.title }))}
        fields={[
          { key: "front", label: "Front", type: "textarea", required: true },
          { key: "back", label: "Back", type: "textarea", required: true },
          { key: "order", label: "Order", type: "number" },
        ]}
        emptyHint="Create a deck first, then add cards."
      />
    </div>
  );
}
