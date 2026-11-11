"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import { BookOpen, PlayCircle, Layers, Book, ChevronRight, ListChecks, Award } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent } from "@/components/ui/card";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { Badge } from "@/components/ui/badge";
import { isArtsSubject } from "@/lib/arts";

interface Unit {
  id: string;
  title: string;
  chapters: { id: string; title: string; lessons: { id: string; title: string; isPremium: boolean }[] }[];
  _count: { questions: number };
}

export default function SubjectOverview() {
  const { subjectId } = useParams<{ subjectId: string }>();
  const [units, setUnits] = useState<Unit[] | null>(null);
  const [name, setName] = useState<string | null>(null);

  useEffect(() => {
    fetch(`/api/subjects/${subjectId}/units`)
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then((d: { subject?: { name: string }; units: Unit[] }) => {
        setName(d.subject?.name ?? null);
        setUnits(d.units ?? []);
      })
      .catch(() => setUnits([]));
  }, [subjectId]);

  const arts = isArtsSubject(name);
  const sections = [
    { label: "Chapter Lessons", hint: "Video lessons by unit", href: `/student/subjects/${subjectId}/lessons`, icon: BookOpen },
    { label: "Video solutions", hint: "Solved step by step", href: `/student/videos?subject=${subjectId}`, icon: PlayCircle },
    arts
      ? { label: "Exemplars", hint: "Graded portfolio and performance examples", href: `/student/exemplars?subject=${encodeURIComponent(name ?? "")}`, icon: Award }
      : { label: "Topical questions", hint: "Question bank for this subject", href: `/student/question-bank?subject=${subjectId}`, icon: ListChecks },
    { label: "Flashcards", hint: "Spaced repetition", href: `/student/subjects/${subjectId}/flashcards`, icon: Layers },
    { label: "Books", hint: "Digital textbooks", href: `/student/subjects/${subjectId}/books`, icon: Book },
  ];

  return (
    <div>
      <PageHeader
        mascot="idle"
        back={{ href: "/student/subjects", label: "My subjects" }}
        title={name ?? "Subject"}
        description={arts ? "Lessons, video solutions, flashcards, books and graded exemplars for this subject." : "Lessons, practice, video solutions, flashcards and books for this subject."}
      />

      <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5">
        {sections.map((s) => (
          <Link key={s.href} href={s.href}>
            <Card className="h-full transition-colors hover:border-accent/50">
              <CardContent className="flex items-start gap-3 p-4">
                <s.icon className="mt-0.5 h-5 w-5 shrink-0 text-accent" aria-hidden />
                <span>
                  <span className="block text-sm font-medium text-text-primary">{s.label}</span>
                  <span className="block text-xs text-text-muted">{s.hint}</span>
                </span>
              </CardContent>
            </Card>
          </Link>
        ))}
      </div>

      <h2 className="mb-4 mt-10 font-display text-2xl text-text-primary">Units</h2>
      {units === null ? (
        <LoadingSpinner />
      ) : units.length === 0 ? (
        <EmptyState
          title="No units published yet"
          description="Your administrators haven't uploaded content for this subject yet. Check back soon."
        />
      ) : (
        <div className="space-y-3">
          {units.map((u) => (
            <Card key={u.id}>
              <CardContent className="p-4">
                {arts ? (
                  <h3 className="font-semibold text-text-primary">{u.title}</h3>
                ) : (
                  <Link
                    href={`/student/question-bank?subject=${subjectId}&unit=${u.id}`}
                    className="group flex items-center justify-between gap-3"
                    aria-label={`Practise ${u.title} questions`}
                  >
                    <h3 className="font-semibold text-text-primary group-hover:underline group-hover:underline-offset-4">{u.title}</h3>
                    <span className="flex items-center gap-2">
                      <Badge variant="muted">{u._count.questions} questions</Badge>
                      <ChevronRight className="h-4 w-4 text-text-muted transition-transform group-hover:translate-x-0.5" aria-hidden />
                    </span>
                  </Link>
                )}
                {u.chapters.length > 0 && (
                  <ul className="mt-3 space-y-1.5">
                    {u.chapters.map((c) => (
                      <li key={c.id} className="flex items-center gap-2 text-sm text-text-body">
                        <ChevronRight className="h-3 w-3 text-text-muted" aria-hidden />
                        {c.title}
                        <span className="text-xs text-text-muted">({c.lessons.length} lessons)</span>
                      </li>
                    ))}
                  </ul>
                )}
              </CardContent>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}
