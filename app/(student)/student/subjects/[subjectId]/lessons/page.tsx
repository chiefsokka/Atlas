"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { PageHeader } from "@/components/shared/page-header";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { LockedRow } from "@/components/student/locked-row";
import { apiFetch } from "@/components/shared/paywall-modal";
import { Dialog, DialogContent, DialogTitle } from "@/components/ui/dialog";
import { ConsentIframe } from "@/components/shared/consent-embed";
import { resolveVideo } from "@/lib/video-embed";

interface Unit {
  id: string;
  title: string;
  chapters: { id: string; title: string; lessons: { id: string; title: string; isPremium: boolean }[] }[];
}

interface LessonDetail {
  id: string;
  title: string;
  description: string | null;
  videoUrl: string | null;
}

export default function LessonsPage() {
  const { subjectId } = useParams<{ subjectId: string }>();
  const [units, setUnits] = useState<Unit[] | null>(null);
  const [open, setOpen] = useState<LessonDetail | null>(null);

  useEffect(() => {
    fetch(`/api/subjects/${subjectId}/units`)
      .then((r) => r.json())
      .then((d: { units: Unit[] }) => setUnits(d.units ?? []))
      .catch(() => setUnits([]));
  }, [subjectId]);

  const openLesson = async (id: string) => {
    try {
      const d = await apiFetch<{ lesson: LessonDetail }>(`/api/content/lessons/${id}`);
      setOpen(d.lesson);
    } catch {
      /* paywall modal handles 403; other errors are silent here */
    }
  };

  if (units === null) return <LoadingSpinner />;

  const hasLessons = units.some((u) => u.chapters.some((c) => c.lessons.length > 0));

  return (
    <div>
      <PageHeader back={{ href: `/student/subjects/${subjectId}`, label: "Back to subject" }} title="Chapter Lessons" description="Video lessons organised by unit and chapter." />
      {!hasLessons ? (
        <EmptyState title="No lessons published yet" description="Lessons will appear here once uploaded by administrators." />
      ) : (
        <div className="space-y-8">
          {units.map((u) =>
            u.chapters.some((c) => c.lessons.length) ? (
              <section key={u.id}>
                <h2 className="mb-3 text-lg font-semibold text-text-primary">{u.title}</h2>
                {u.chapters.map((c) =>
                  c.lessons.length ? (
                    <div key={c.id} className="mb-4">
                      <h3 className="mb-2 text-sm font-medium text-text-muted">{c.title}</h3>
                      <div className="space-y-2">
                        {c.lessons.map((l) => (
                          <LockedRow
                            key={l.id}
                            locked={false /* lock enforced server-side on open */}
                            isPremium={l.isPremium}
                            onOpen={() => openLesson(l.id)}
                          >
                            <span className="text-sm font-medium text-text-primary">{l.title}</span>
                          </LockedRow>
                        ))}
                      </div>
                    </div>
                  ) : null
                )}
              </section>
            ) : null
          )}
        </div>
      )}

      <Dialog open={!!open} onOpenChange={(o) => !o && setOpen(null)}>
        <DialogContent className="max-w-3xl">
          <DialogTitle>{open?.title}</DialogTitle>
          {open?.videoUrl ? (
            <div className="mt-4 aspect-video w-full overflow-hidden rounded-card">
              {/* External embed (YouTube unlisted / Vimeo) — no self-hosted video */}
              <ConsentIframe
                src={(() => { const v = resolveVideo(open.videoUrl); return v.kind === "iframe" ? v.src : open.videoUrl; })()}
                title={open.title}
                className="h-full w-full"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
              />
            </div>
          ) : (
            <p className="mt-4 text-sm text-text-muted">No video attached to this lesson.</p>
          )}
          {open?.description && <p className="mt-4 text-sm text-text-body">{open.description}</p>}
        </DialogContent>
      </Dialog>
    </div>
  );
}
