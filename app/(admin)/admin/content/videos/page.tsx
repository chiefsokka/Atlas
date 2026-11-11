"use client";

import { useState } from "react";
import { PageHeader } from "@/components/shared/page-header";
import { ContentManager } from "@/components/admin/content-manager";
import { useContentTree } from "@/components/admin/use-content-tree";
import { LoadingSpinner } from "@/components/shared/loading";
import { cn } from "@/lib/utils";

const TABS = [
  { kind: "SOLUTION", label: "Past-paper solutions", hint: "A teacher solving an exam-style question or paper, step by step." },
  { kind: "LESSON", label: "Video lessons", hint: "Concept lessons for a subject or unit." },
] as const;

export default function VideosAdminPage() {
  const { subjects, units, loaded } = useContentTree();
  const [kind, setKind] = useState<"SOLUTION" | "LESSON">("SOLUTION");
  if (!loaded) return <LoadingSpinner />;
  const tab = TABS.find((t) => t.kind === kind)!;

  return (
    <div>
      <PageHeader
        title="Videos"
        description="Add a video per subject. Paste a YouTube, Vimeo, Loom or Drive link, or upload a small clip."
      />
      <div role="tablist" className="mb-2 inline-flex rounded-btn border border-border p-1">
        {TABS.map((t) => (
          <button
            key={t.kind}
            role="tab"
            aria-selected={kind === t.kind}
            onClick={() => setKind(t.kind)}
            className={cn(
              "rounded-[6px] px-3 py-1.5 text-sm font-medium",
              kind === t.kind ? "bg-accent text-white" : "text-text-muted hover:text-text-primary"
            )}
          >
            {t.label}
          </button>
        ))}
      </div>
      <p className="mb-5 text-sm text-text-muted">{tab.hint}</p>
      <ContentManager
        key={kind}
        type="videos"
        fixed={{ kind }}
        parentLabel="Subject"
        parentField="subjectId"
        parentOptions={subjects.map((s) => ({ value: s.id, label: s.name, group: s.group }))}
        fields={[
          { key: "title", label: "Title", type: "text", required: true },
          { key: "description", label: "Description", type: "textarea" },
          {
            key: "unitId",
            label: "Unit (optional)",
            type: "select",
            optional: true,
            options: units.map((u) => ({ value: u.id, label: u.title })),
          },
          { key: "url", label: "Video", type: "video", required: true, help: "Paste a link, or upload a clip under 4 MB." },
          { key: "order", label: "Order", type: "number" },
          { key: "isPremium", label: "Pro only", type: "checkbox" },
        ]}
        emptyHint="Add the first video for this subject."
      />
    </div>
  );
}
