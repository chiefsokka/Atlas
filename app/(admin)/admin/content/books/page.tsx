"use client";

import { PageHeader } from "@/components/shared/page-header";
import { ContentManager } from "@/components/admin/content-manager";
import { useContentTree } from "@/components/admin/use-content-tree";
import { LoadingSpinner } from "@/components/shared/loading";

export default function BooksAdminPage() {
  const { subjects, loaded } = useContentTree();
  if (!loaded) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader title="Books" description="Digital textbooks (PDF) per subject." />
      <ContentManager
        type="books"
        parentLabel="Subject"
        parentField="subjectId"
        parentOptions={subjects.map((s) => ({ value: s.id, label: s.name, group: s.group }))}
        fields={[
          { key: "title", label: "Book title", type: "text", required: true },
          { key: "author", label: "Author", type: "text" },
          { key: "pdfUrl", label: "Book PDF", type: "file", uploadFolder: "books" },
          { key: "coverUrl", label: "Cover image", type: "file", uploadFolder: "covers" },
          { key: "isPremium", label: "Pro only", type: "checkbox" },
        ]}
        emptyHint="Upload the first book for this subject."
      />
    </div>
  );
}
