"use client";

import { useEffect, useState } from "react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input, Label, Select } from "@/components/ui/input";
import { LoadingSpinner } from "@/components/shared/loading";
import { cn } from "@/lib/utils";
import { subjectColor } from "@/lib/subject-color";
import { SubjectPicker, MAX_SUBJECTS } from "@/components/shared/subject-picker";
import { LevelBadge } from "@/components/shared/level-badge";

interface Subject { id: string; name: string; group: string; color: string }
interface ProfileData {
  mypYear: number | null;
  targetGrades: Record<string, number>;
  selectedSubjects: { subject: Subject }[];
  user: { name: string | null; email: string };
}

export default function ProfilePage() {
  const [allSubjects, setAllSubjects] = useState<Subject[]>([]);
  const [profile, setProfile] = useState<ProfileData | null>(null);
  const [name, setName] = useState("");
  const [mypYear, setMypYear] = useState<number | null>(null);
  const [selected, setSelected] = useState<string[]>([]);
  const [targets, setTargets] = useState<Record<string, number>>({});
  const [busy, setBusy] = useState(false);
  const [saved, setSaved] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [lvl, setLvl] = useState<{ level: { index: number; name: string }; ascentScore: number; progress: number; next: { name: string } | null } | null>(null);

  useEffect(() => {
    fetch("/api/student/performance", { cache: "no-store" }).then((r) => (r.ok ? r.json() : null)).then(setLvl).catch(() => {});
    Promise.all([
      fetch("/api/subjects").then((r) => r.json()),
      fetch("/api/student/profile").then((r) => r.json()),
    ]).then(([subs, prof]: [{ subjects: Subject[] }, { profile: ProfileData }]) => {
      setAllSubjects(subs.subjects);
      setProfile(prof.profile);
      setName(prof.profile?.user?.name ?? "");
      setMypYear(prof.profile?.mypYear ?? null);
      setSelected((prof.profile?.selectedSubjects ?? []).map((s) => s.subject.id));
      setTargets((prof.profile?.targetGrades ?? {}) as Record<string, number>);
    });
  }, []);

  const save = async () => {
    setBusy(true);
    setError(null);
    setSaved(false);
    const res = await fetch("/api/student/profile", {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, mypYear, subjectIds: selected, targetGrades: targets }),
    });
    if (!res.ok) {
      const body = (await res.json().catch(() => ({}))) as { error?: string };
      setError(body.error ?? "Could not save.");
    } else {
      setSaved(true);
    }
    setBusy(false);
  };

  if (!profile) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader mascot="idle" title="Profile" description="Your details, subjects, and target grades." />

      {lvl && (
        <LevelBadge className="mb-6" index={lvl.level.index} name={lvl.level.name} score={lvl.ascentScore} progress={lvl.progress} nextName={lvl.next?.name ?? null} />
      )}

      <div className="grid gap-6 lg:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle>Details</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-1.5">
              <Label htmlFor="p-name">Full name</Label>
              <Input id="p-name" value={name} onChange={(e) => setName(e.target.value)} />
            </div>
            <div className="space-y-1.5">
              <Label>Email</Label>
              <Input value={profile.user.email} disabled />
            </div>
            <div className="space-y-1.5">
              <Label>MYP Year</Label>
              <div className="flex gap-2">
                {[1, 2, 3, 4, 5].map((y) => (
                  <button
                    key={y}
                    onClick={() => setMypYear(y)}
                    aria-pressed={mypYear === y}
                    className={cn(
                      "h-10 w-10 rounded-btn font-mono text-sm",
                      mypYear === y ? "bg-accent text-white" : "bg-surface-alt text-text-body hover:bg-border"
                    )}
                  >
                    {y}
                  </button>
                ))}
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Target grades</CardTitle>
            <p className="text-sm text-text-muted">Set a 1 to 7 goal for each of your subjects.</p>
          </CardHeader>
          <CardContent className="space-y-3">
            {selected.length === 0 && (
              <p className="text-sm text-text-muted">Choose your subjects below, then set a target for each.</p>
            )}
            {allSubjects
              .filter((s) => selected.includes(s.id))
              .map((s) => (
                <div key={s.id} className="flex items-center justify-between gap-3 rounded-card border border-border p-3">
                  <span className="flex items-center gap-2 text-sm font-medium text-text-primary">
                    <span className="clip-tab h-3 w-5" style={{ backgroundColor: subjectColor(s.color) }} aria-hidden />
                    {s.name}
                  </span>
                  <Select
                    value={targets[s.id] ?? ""}
                    onChange={(e) => setTargets((p) => ({ ...p, [s.id]: Number(e.target.value) }))}
                    className="h-9 w-32 font-mono"
                    aria-label={`Target grade for ${s.name}`}
                  >
                    <option value="" disabled>Target</option>
                    {[1, 2, 3, 4, 5, 6, 7].map((g) => (
                      <option key={g} value={g}>{g}/7</option>
                    ))}
                  </Select>
                </div>
              ))}
          </CardContent>
        </Card>

        <Card className="lg:col-span-2">
          <CardHeader>
            <CardTitle>My subjects</CardTitle>
            <p className="text-sm text-text-muted">Pick the subjects you take. They appear on your dashboard and in your study plan.</p>
          </CardHeader>
          <CardContent>
            <SubjectPicker
              subjects={allSubjects}
              selected={selected}
              onToggle={(id) =>
                setSelected((prev) =>
                  prev.includes(id) ? prev.filter((x) => x !== id) : prev.length < MAX_SUBJECTS ? [...prev, id] : prev
                )
              }
            />
          </CardContent>
        </Card>
      </div>

      <div className="mt-6 flex items-center gap-3">
        <Button onClick={save} loading={busy} size="lg">
          Save changes
        </Button>
        {saved && <span className="text-sm text-success">Saved</span>}
        {error && <span className="text-sm text-error">{error}</span>}
      </div>
    </div>
  );
}
