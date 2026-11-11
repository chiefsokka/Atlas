"use client";

import { PageHeader } from "@/components/shared/page-header";
import { ContentManager } from "@/components/admin/content-manager";
import { useContentTree } from "@/components/admin/use-content-tree";
import { LoadingSpinner } from "@/components/shared/loading";

export default function LessonsAdminPage() {
  const { chapters, loaded } = useContentTree();
  if (!loaded) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader title="Lessons" description="Video lessons attached to chapters. Use YouTube unlisted or Vimeo embed URLs." />
      <ContentManager
        type="lessons"
        parentLabel="Chapter"
        parentField="chapterId"
        parentOptions={chapters.map((c) => ({ value: c.id, label: c.title }))}
        fields={[
          { key: "title", label: "Lesson title", type: "text", required: true },
          { key: "description", label: "Description", type: "textarea" },
          { key: "videoUrl", label: "Video embed URL", type: "url" },
          { key: "order", label: "Order", type: "number" },
          { key: "isPremium", label: "Pro only", type: "checkbox" },
        ]}
        emptyHint="Create units and chapters first (Subjects & Units), then add lessons."
      />
    </div>
  );
}
