"use client";

import { PageHeader } from "@/components/shared/page-header";
import { ContentManager } from "@/components/admin/content-manager";
import { useContentTree } from "@/components/admin/use-content-tree";
import { LoadingSpinner } from "@/components/shared/loading";
import { MYP_GROUPS } from "@/lib/myp-subjects";

/** Subjects, then the units and chapters under each one. */
export default function SubjectsAdminPage() {
  const { subjects, units, loaded, reload } = useContentTree();
  if (!loaded) return <LoadingSpinner />;

  return (
    <div className="space-y-12">
      <PageHeader
        className="mb-0"
        title="Subjects & units"
        description="Subjects follow the eight MYP subject groups. Add a subject, then build its units and chapters."
      />

      <section>
        <h2 className="mb-3 text-lg font-semibold text-text-primary">Subjects</h2>
        <ContentManager
          type="subjects"
          titleKey="name"
          subtitleKey="group"
          onChanged={reload}
          fields={[
            { key: "name", label: "Subject name", type: "text", required: true },
            {
              key: "group",
              label: "Subject group",
              type: "select",
              options: MYP_GROUPS.map((g) => ({ value: g.key, label: g.name })),
              help: "Students find the subject under this group. It also sets the subject's colour.",
            },
          ]}
          emptyHint="Add the first subject."
        />
      </section>

      <section>
        <h2 className="mb-3 text-lg font-semibold text-text-primary">Units</h2>
        <ContentManager
          type="units"
          parentLabel="Subject"
          parentField="subjectId"
          onChanged={reload}
          parentOptions={subjects.map((s) => ({ value: s.id, label: s.name, group: s.group }))}
          fields={[
            { key: "title", label: "Unit title", type: "text", required: true },
            { key: "order", label: "Order", type: "number" },
          ]}
          emptyHint="Add a subject first, then its units."
        />
      </section>

      <section>
        <h2 className="mb-3 text-lg font-semibold text-text-primary">Chapters</h2>
        <ContentManager
          type="chapters"
          parentLabel="Unit"
          parentField="unitId"
          onChanged={reload}
          parentOptions={units.map((u) => ({ value: u.id, label: u.title }))}
          fields={[
            { key: "title", label: "Chapter title", type: "text", required: true },
            { key: "order", label: "Order", type: "number" },
          ]}
          emptyHint="Create a unit first, then add chapters to it."
        />
      </section>
    </div>
  );
}
