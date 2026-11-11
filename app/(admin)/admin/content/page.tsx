import Link from "next/link";
import { Layers3, BookOpen, FileQuestion, PlayCircle, Layers, Book } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent } from "@/components/ui/card";

const SECTIONS = [
  { href: "/admin/content/subjects", icon: Layers3, title: "Subjects & Units", body: "Build the units and chapters for each MYP subject." },
  { href: "/admin/content/lessons", icon: BookOpen, title: "Lessons", body: "Upload chapter lessons with video links and descriptions." },
  { href: "/admin/content/questions", icon: FileQuestion, title: "Topical Questions", body: "Upload questions with mark schemes and video solutions." },
  { href: "/admin/content/videos", icon: PlayCircle, title: "Videos", body: "Past-paper solution videos and video lessons, per subject." },
  { href: "/admin/content/flashcards", icon: Layers, title: "Flashcards", body: "Create decks and cards for spaced repetition." },
  { href: "/admin/content/books", icon: Book, title: "Books", body: "Upload digital textbooks (PDF)." },
];

export default function ContentHub() {
  return (
    <div>
      <PageHeader mascot="read"
        title="Content Management"
        description="All academic content lives here. Start with Subjects and Units, then add lessons, questions, papers, flashcards and books."
      />
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {SECTIONS.map((s) => (
          <Link key={s.href} href={s.href}>
            <Card className="h-full transition-colors hover:border-accent/50">
              <CardContent className="pt-6">
                <div className="mb-3 flex h-10 w-10 items-center justify-center rounded-btn bg-accent-light">
                  <s.icon className="h-5 w-5 text-accent" aria-hidden />
                </div>
                <h3 className="font-semibold text-text-primary">{s.title}</h3>
                <p className="mt-1 text-sm text-text-muted">{s.body}</p>
              </CardContent>
            </Card>
          </Link>
        ))}
      </div>
    </div>
  );
}
