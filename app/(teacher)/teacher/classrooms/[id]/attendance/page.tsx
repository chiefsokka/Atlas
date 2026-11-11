"use client";

import { useCallback, useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { format } from "date-fns";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { LoadingSpinner } from "@/components/shared/loading";
import { EmptyState } from "@/components/shared/empty-state";
import { cn } from "@/lib/utils";

interface Student { id: string; name: string | null }
type Status = "PRESENT" | "ABSENT" | "LATE" | "EXCUSED";

const STATUSES: { value: Status; label: string; cls: string }[] = [
  { value: "PRESENT", label: "Present", cls: "bg-success/15 text-success" },
  { value: "ABSENT", label: "Absent", cls: "bg-error/15 text-error" },
  { value: "LATE", label: "Late", cls: "bg-warning/15 text-warning" },
  { value: "EXCUSED", label: "Excused", cls: "bg-surface-alt text-text-muted" },
];

export default function AttendancePage() {
  const { id } = useParams<{ id: string }>();
  const [date, setDate] = useState(format(new Date(), "yyyy-MM-dd"));
  const [students, setStudents] = useState<Student[] | null>(null);
  const [marks, setMarks] = useState<Record<string, Status>>({});
  const [busy, setBusy] = useState(false);
  const [savedAt, setSavedAt] = useState<string | null>(null);

  const load = useCallback(async () => {
    const d = (await fetch(`/api/classrooms/${id}/attendance?date=${date}`).then((r) => r.json())) as {
      students: Student[];
      records: { studentId: string; status: Status }[];
    };
    setStudents(d.students);
    const existing: Record<string, Status> = {};
    for (const r of d.records) existing[r.studentId] = r.status;
    // Default unmarked students to PRESENT for one-tap marking.
    for (const s of d.students) if (!existing[s.id]) existing[s.id] = "PRESENT";
    setMarks(existing);
  }, [id, date]);

  useEffect(() => {
    void load().catch(() => setStudents([]));
  }, [load]);

  const save = async () => {
    setBusy(true);
    // Optimistic — UI already reflects the marks.
    await fetch(`/api/classrooms/${id}/attendance`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        date,
        records: Object.entries(marks).map(([studentId, status]) => ({ studentId, status })),
      }),
    });
    setSavedAt(format(new Date(), "HH:mm"));
    setBusy(false);
  };

  if (students === null) return <LoadingSpinner />;

  return (
    <div>
      <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
        <Input
          type="date"
          value={date}
          onChange={(e) => setDate(e.target.value)}
          className="w-44"
          aria-label="Attendance date"
        />
        <div className="flex items-center gap-3">
          {savedAt && <span className="text-sm text-success">Saved at {savedAt}</span>}
          <Button onClick={save} loading={busy} disabled={students.length === 0}>
            Save attendance
          </Button>
        </div>
      </div>

      {students.length === 0 ? (
        <EmptyState title="No students enrolled" description="Share the class join code so students can enrol." />
      ) : (
        <div className="overflow-hidden rounded-card border border-border bg-surface">
          <table className="w-full text-sm">
            <thead className="bg-surface-alt text-left text-xs uppercase tracking-wide text-text-muted">
              <tr>
                <th className="px-4 py-3">Student</th>
                <th className="px-4 py-3">Status</th>
              </tr>
            </thead>
            <tbody>
              {students.map((s) => (
                <tr key={s.id} className="border-t border-border">
                  <td className="px-4 py-3 font-medium text-text-primary">{s.name ?? "Unnamed"}</td>
                  <td className="px-4 py-2">
                    <div className="flex flex-wrap gap-1" role="radiogroup" aria-label={`Status for ${s.name}`}>
                      {STATUSES.map((st) => (
                        <button
                          key={st.value}
                          role="radio"
                          aria-checked={marks[s.id] === st.value}
                          onClick={() => setMarks((m) => ({ ...m, [s.id]: st.value }))}
                          className={cn(
                            "rounded-full px-3 py-1 text-xs font-medium transition-colors",
                            marks[s.id] === st.value ? st.cls : "bg-transparent text-text-muted hover:bg-surface-alt"
                          )}
                        >
                          {st.label}
                        </button>
                      ))}
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
