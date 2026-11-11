"use client";

import { useCallback, useEffect, useState } from "react";

export interface SubjectOpt { id: string; name: string; group: string }
export interface UnitOpt { id: string; title: string; subjectId: string }
export interface ChapterOpt { id: string; title: string; unitId: string }
export interface DeckOpt { id: string; title: string; subjectId: string }

/** Loads the subject → unit → chapter tree for admin content pages. */
export function useContentTree() {
  const [subjects, setSubjects] = useState<SubjectOpt[]>([]);
  const [units, setUnits] = useState<UnitOpt[]>([]);
  const [chapters, setChapters] = useState<ChapterOpt[]>([]);
  const [decks, setDecks] = useState<DeckOpt[]>([]);
  const [loaded, setLoaded] = useState(false);

  const reload = useCallback(() => {
    (async () => {
      try {
        const subs = (await fetch("/api/subjects", { cache: "no-store" }).then((r) => r.json())) as { subjects: SubjectOpt[] };
        const subjectList = subs.subjects ?? [];
        setSubjects(subjectList);
        const subjectName = new Map(subjectList.map((s) => [s.id, s.name]));
        const [u, c, d] = await Promise.all([
          fetch("/api/admin/content/units", { cache: "no-store" }).then((r) => r.json()) as Promise<{ items: UnitOpt[] }>,
          fetch("/api/admin/content/chapters", { cache: "no-store" }).then((r) => r.json()) as Promise<{ items: ChapterOpt[] }>,
          fetch("/api/admin/content/decks", { cache: "no-store" }).then((r) => r.json()) as Promise<{ items: DeckOpt[] }>,
        ]);
        // Titles are prefixed with their parents so "Unit 1" in History and in Physics can be told apart.
        const unitList = (u.items ?? []).map((x) => ({ ...x, title: `${subjectName.get(x.subjectId) ?? "?"}: ${x.title}` }));
        const unitTitle = new Map(unitList.map((x) => [x.id, x.title]));
        setUnits(unitList);
        setChapters((c.items ?? []).map((x) => ({ ...x, title: `${unitTitle.get(x.unitId) ?? "?"} > ${x.title}` })));
        setDecks((d.items ?? []).map((x) => ({ ...x, title: `${subjectName.get(x.subjectId) ?? "?"}: ${x.title}` })));
      } finally {
        setLoaded(true);
      }
    })();
  }, []);

  useEffect(() => {
    reload();
  }, [reload]);

  return { subjects, units, chapters, decks, loaded, reload };
}
