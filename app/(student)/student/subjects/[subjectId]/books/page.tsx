"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { PageHeader } from "@/components/shared/page-header";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { LockedRow } from "@/components/student/locked-row";

interface BookItem {
  id: string;
  title: string;
  author: string | null;
  isPremium: boolean;
  locked: boolean;
  pdfUrl: string | null;
}

export default function BooksPage() {
  const { subjectId } = useParams<{ subjectId: string }>();
  const [books, setBooks] = useState<BookItem[] | null>(null);

  useEffect(() => {
    fetch(`/api/content/books?subjectId=${subjectId}`)
      .then((r) => r.json())
      .then((d: { books: BookItem[] }) => setBooks(d.books ?? []))
      .catch(() => setBooks([]));
  }, [subjectId]);

  if (books === null) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader back={{ href: `/student/subjects/${subjectId}`, label: "Back to subject" }} title="Books" description="Digital textbooks for this subject." />
      {books.length === 0 ? (
        <EmptyState title="No books published yet" description="Digital textbooks will appear here once uploaded by administrators." />
      ) : (
        <div className="space-y-2">
          {books.map((b) => (
            <LockedRow
              key={b.id}
              locked={b.locked}
              isPremium={b.isPremium}
              onOpen={() => b.pdfUrl && window.open(b.pdfUrl, "_blank")}
            >
              <div>
                <p className="text-sm font-medium text-text-primary">{b.title}</p>
                {b.author && <p className="text-xs text-text-muted">{b.author}</p>}
              </div>
            </LockedRow>
          ))}
        </div>
      )}
    </div>
  );
}
