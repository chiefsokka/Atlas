"use client";

import { Suspense, useEffect, useMemo, useState } from "react";
import { useSearchParams } from "next/navigation";
import { Lock, PlayCircle, ExternalLink } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { Badge } from "@/components/ui/badge";
import { Select } from "@/components/ui/input";
import { Dialog, DialogContent, DialogTitle, DialogDescription } from "@/components/ui/dialog";
import { usePaywall } from "@/components/shared/paywall-modal";
import { ConsentIframe } from "@/components/shared/consent-embed";
import { resolveVideo } from "@/lib/video-embed";
import { cn } from "@/lib/utils";

interface Video {
  id: string;
  title: string;
  description: string | null;
  kind: "LESSON" | "SOLUTION";
  url: string | null;
  isPremium: boolean;
  locked: boolean;
  subject: { id: string; name: string };
  unit: { id: string; title: string } | null;
}

function VideosInner() {
  const params = useSearchParams();
  const [videos, setVideos] = useState<Video[] | null>(null);
  const [subject, setSubject] = useState(params.get("subject") ?? "");
  const [kind, setKind] = useState<"SOLUTION" | "LESSON">("SOLUTION");
  const [playing, setPlaying] = useState<Video | null>(null);
  const showPaywall = usePaywall((s) => s.show);

  useEffect(() => {
    fetch("/api/content/videos", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then((d: { videos: Video[] }) => setVideos(d.videos ?? []))
      .catch(() => setVideos([]));
  }, []);

  const subjects = useMemo(() => {
    const m = new Map<string, string>();
    (videos ?? []).forEach((v) => m.set(v.subject.id, v.subject.name));
    return [...m].sort((a, b) => a[1].localeCompare(b[1]));
  }, [videos]);

  const shown = (videos ?? []).filter((v) => v.kind === kind && (!subject || v.subject.id === subject));
  const src = playing?.url ? resolveVideo(playing.url) : null;

  const open = (v: Video) => (v.locked ? showPaywall("PRO") : setPlaying(v));

  return (
    <div>
      <PageHeader
        title="Video solutions"
        description="Exam-style questions solved step by step, plus concept lessons."
        actions={
          subjects.length > 0 ? (
            <Select value={subject} onChange={(e) => setSubject(e.target.value)} aria-label="Filter by subject" className="w-56">
              <option value="">All subjects</option>
              {subjects.map(([id, name]) => (
                <option key={id} value={id}>{name}</option>
              ))}
            </Select>
          ) : undefined
        }
      />

      <div role="tablist" className="mb-5 inline-flex rounded-btn border border-border p-1">
        {([["SOLUTION", "Solutions"], ["LESSON", "Lessons"]] as const).map(([k, label]) => (
          <button
            key={k}
            role="tab"
            aria-selected={kind === k}
            onClick={() => setKind(k)}
            className={cn(
              "rounded-[6px] px-3 py-1.5 text-sm font-medium",
              kind === k ? "bg-accent text-white" : "text-text-muted hover:text-text-primary"
            )}
          >
            {label}
          </button>
        ))}
      </div>

      {videos === null ? (
        <LoadingSpinner />
      ) : shown.length === 0 ? (
        <EmptyState title="No videos here yet" description="New videos are added regularly. Try another subject or tab." />
      ) : (
        <ul className="divide-y divide-border rounded-card border border-border bg-surface">
          {shown.map((v) => (
            <li key={v.id}>
              <button
                onClick={() => open(v)}
                className="flex w-full items-center gap-3 px-4 py-3 text-left hover:bg-surface-alt"
              >
                {v.locked ? (
                  <Lock className="h-5 w-5 shrink-0 text-text-muted" aria-hidden />
                ) : (
                  <PlayCircle className="h-5 w-5 shrink-0 text-accent" aria-hidden />
                )}
                <span className="min-w-0 flex-1">
                  <span className="block truncate text-sm font-medium text-text-primary">{v.title}</span>
                  <span className="block truncate text-xs text-text-muted">
                    {v.subject.name}
                    {v.unit ? ` · ${v.unit.title}` : ""}
                  </span>
                </span>
                {v.isPremium && <Badge variant="premium">Premium</Badge>}
              </button>
            </li>
          ))}
        </ul>
      )}

      <Dialog open={!!playing} onOpenChange={(o) => !o && setPlaying(null)}>
        <DialogContent className="max-w-3xl">
          <DialogTitle className="pr-8">{playing?.title}</DialogTitle>
          <DialogDescription>{playing?.description ?? playing?.subject.name}</DialogDescription>
          <div className="mt-4 aspect-video w-full overflow-hidden rounded-card bg-black">
            {src?.kind === "iframe" && (
              <ConsentIframe
                src={src.src}
                title={playing?.title}
                className="h-full w-full"
                allow="accelerometer; autoplay; encrypted-media; picture-in-picture; fullscreen"
              />
            )}
            {src?.kind === "file" && <video src={src.src} controls playsInline className="h-full w-full" />}
            {src?.kind === "link" && (
              <div className="flex h-full items-center justify-center">
                <a href={src.src} target="_blank" rel="noreferrer" className="inline-flex items-center gap-2 text-sm text-white underline">
                  Open video <ExternalLink className="h-4 w-4" aria-hidden />
                </a>
              </div>
            )}
          </div>
        </DialogContent>
      </Dialog>
    </div>
  );
}

export default function StudentVideosPage() {
  return (
    <Suspense fallback={<LoadingSpinner />}>
      <VideosInner />
    </Suspense>
  );
}
