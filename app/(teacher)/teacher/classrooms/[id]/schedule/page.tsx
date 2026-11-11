"use client";

import { useCallback, useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { Plus, Trash2 } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Select, Input } from "@/components/ui/input";
import { LoadingSpinner } from "@/components/shared/loading";

interface Slot { dayOfWeek: number; startTime: string; endTime: string; label?: string | null }

const DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];

/** Weekly timetable builder. */
export default function SchedulePage() {
  const { id } = useParams<{ id: string }>();
  const [slots, setSlots] = useState<Slot[] | null>(null);
  const [busy, setBusy] = useState(false);
  const [saved, setSaved] = useState(false);

  const load = useCallback(
    () =>
      fetch(`/api/classrooms/${id}`)
        .then((r) => r.json())
        .then((d: { classroom: { scheduleSlots: Slot[] } }) => setSlots(d.classroom.scheduleSlots))
        .catch(() => setSlots([])),
    [id]
  );

  useEffect(() => {
    void load();
  }, [load]);

  const save = async () => {
    if (!slots) return;
    setBusy(true);
    setSaved(false);
    await fetch(`/api/classrooms/${id}/schedule`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        slots: slots.map(({ dayOfWeek, startTime, endTime, label }) => ({
          dayOfWeek,
          startTime,
          endTime,
          label: label ?? undefined,
        })),
      }),
    });
    setSaved(true);
    setBusy(false);
  };

  if (slots === null) return <LoadingSpinner />;

  const update = (i: number, patch: Partial<Slot>) =>
    setSlots((prev) => prev!.map((s, j) => (i === j ? { ...s, ...patch } : s)));

  return (
    <div>
      <div className="mb-4 flex items-center justify-between">
        <Button
          variant="outline"
          onClick={() => setSlots([...slots, { dayOfWeek: 0, startTime: "09:00", endTime: "10:00" }])}
        >
          <Plus className="h-4 w-4" aria-hidden /> Add lesson slot
        </Button>
        <div className="flex items-center gap-3">
          {saved && <span className="text-sm text-success">Saved</span>}
          <Button onClick={save} loading={busy}>
            Save schedule
          </Button>
        </div>
      </div>

      {slots.length === 0 ? (
        <p className="rounded-card border border-dashed border-border p-8 text-center text-sm text-text-muted">
          No lesson slots yet — add the weekly times this class meets.
        </p>
      ) : (
        <div className="space-y-2">
          {slots.map((s, i) => (
            <div key={i} className="flex flex-wrap items-center gap-2 rounded-card border border-border bg-surface p-3">
              <Select
                value={s.dayOfWeek}
                onChange={(e) => update(i, { dayOfWeek: Number(e.target.value) })}
                className="w-36"
                aria-label="Day of week"
              >
                {DAYS.map((d, di) => (
                  <option key={d} value={di}>{d}</option>
                ))}
              </Select>
              <Input
                type="time"
                value={s.startTime}
                onChange={(e) => update(i, { startTime: e.target.value })}
                className="w-32"
                aria-label="Start time"
              />
              <span className="text-text-muted">–</span>
              <Input
                type="time"
                value={s.endTime}
                onChange={(e) => update(i, { endTime: e.target.value })}
                className="w-32"
                aria-label="End time"
              />
              <Input
                placeholder="Label (optional)"
                value={s.label ?? ""}
                onChange={(e) => update(i, { label: e.target.value })}
                className="w-44"
                aria-label="Slot label"
              />
              <Button
                variant="ghost"
                size="icon"
                className="ml-auto text-error"
                onClick={() => setSlots(slots.filter((_, j) => j !== i))}
                aria-label="Remove slot"
              >
                <Trash2 className="h-4 w-4" />
              </Button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
