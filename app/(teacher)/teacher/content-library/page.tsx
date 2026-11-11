"use client";

import { useEffect, useState } from "react";
import { PageHeader } from "@/components/shared/page-header";
import { Select } from "@/components/ui/input";
import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";

interface Subject { id: string; name: string; color: string }
interface Unit {
  id: string;
  title: string;
  chapters: { id: string; title: string; lessons: { id: string; title: string; isPremium: boolean }[] }[];
  _count: { questions: number };
}

/** Browse admin-uploaded content to reference in assignments. */
export default function ContentLibraryPage() {
  const [subjects, setSubjects] = useState<Subject[]>([]);
  const [subjectId, setSubjectId] = useState("");
  const [units, setUnits] = useState<Unit[] | null>(null);

  useEffect(() => {
    fetch("/api/subjects")
      .then((r) => r.json())
      .then((d: { subjects: Subject[] }) => {
        setSubjects(d.subjects);
        if (d.subjects[0]) setSubjectId(d.subjects[0].id);
      });
  }, []);

  useEffect(() => {
    if (!subjectId) return;
    setUnits(null);
    fetch(`/api/subjects/${subjectId}/units`)
      .then((r) => r.json())
      .then((d: { units: Unit[] }) => setUnits(d.units))
      .catch(() => setUnits([]));
  }, [subjectId]);

  return (
    <div>
      <PageHeader
        title="Content Library"
        description="Browse platform content to assign — reference items in your assignments."
        actions={
          <Select value={subjectId} onChange={(e) => setSubjectId(e.target.value)} className="w-56" aria-label="Subject">
            {subjects.map((s) => (
              <option key={s.id} value={s.id}>{s.name}</option>
            ))}
          </Select>
        }
      />

      {units === null ? (
        <LoadingSpinner />
      ) : units.length === 0 ? (
        <EmptyState
          title="No content for this subject yet"
          description="Administrators upload lessons, questions, and papers from the admin panel."
        />
      ) : (
        <div className="space-y-3">
          {units.map((u) => (
            <Card key={u.id}>
              <CardContent className="p-4">
                <div className="flex items-center justify-between">
                  <h3 className="font-semibold text-text-primary">{u.title}</h3>
                  <Badge variant="muted">{u._count.questions} questions</Badge>
                </div>
                {u.chapters.map((c) => (
                  <div key={c.id} className="mt-3">
                    <p className="text-sm font-medium text-text-muted">{c.title}</p>
                    <ul className="mt-1 space-y-1">
                      {c.lessons.map((l) => (
                        <li key={l.id} className="flex items-center justify-between rounded-btn bg-surface-alt px-3 py-1.5 text-sm">
                          <span className="text-text-body">{l.title}</span>
                          {l.isPremium && <Badge variant="premium">Premium</Badge>}
                        </li>
                      ))}
                    </ul>
                  </div>
                ))}
              </CardContent>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}
