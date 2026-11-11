"use client";

import { CompassAside } from "@/components/marketing/compass-aside";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { motion, AnimatePresence } from "framer-motion";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import { subjectColor } from "@/lib/subject-color";
import { SubjectPicker, MAX_SUBJECTS } from "@/components/shared/subject-picker";

interface Subject {
  id: string;
  name: string;
  group: string;
  color: string;
}

/**
 * Student onboarding wizard:
 * 1) MYP year → 2) subjects (≤6) → 3) target grades → 4) generate plan → plans page
 */
export default function OnboardingPage() {
  const router = useRouter();
  const [step, setStep] = useState(0);
  const [subjects, setSubjects] = useState<Subject[]>([]);
  const [mypYear, setMypYear] = useState<number | null>(null);
  const [selected, setSelected] = useState<string[]>([]);
  const [targets, setTargets] = useState<Record<string, number>>({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetch("/api/subjects")
      .then((r) => r.json())
      .then((d: { subjects: Subject[] }) => setSubjects(d.subjects))
      .catch(() => setError("Could not load subjects."));
  }, []);

  // Tell Pip's tour which step the wizard is on (delayed so the tour's listener is attached on a hard load).
  useEffect(() => {
    const t = window.setTimeout(() => window.dispatchEvent(new CustomEvent("pip:onboarding", { detail: { step } })), 150);
    return () => clearTimeout(t);
  }, [step]);

  const toggleSubject = (id: string) => {
    setSelected((prev) =>
      prev.includes(id) ? prev.filter((s) => s !== id) : prev.length < MAX_SUBJECTS ? [...prev, id] : prev
    );
  };

  const finish = async () => {
    setLoading(true);
    setError(null);
    const res = await fetch("/api/student/onboarding", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ mypYear, subjectIds: selected, targetGrades: targets }),
    });
    if (!res.ok) {
      const body = (await res.json().catch(() => ({}))) as { error?: string };
      setError(body.error ?? "Something went wrong.");
      setLoading(false);
      return;
    }
    router.push("/student/dashboard");
  };

  const steps = ["Your year", "Your subjects", "Target grades"];

  return (
    <div className="cu-auth cu-onb force-light grid min-h-[100dvh] bg-bg md:grid-cols-[4fr_7fr]">
      <CompassAside eyebrow={`STEP ${step + 1} OF 3`} title="Set your course." text="Three short questions, then Atlas builds your first study plan." step={step} steps={3} pose={step === 0 ? "wave" : step === 1 ? "read" : "cheer"} />
    <div className="mx-auto w-full max-w-2xl px-6 py-14 md:px-10 md:py-20">
      {/* Progress */}
      <ol className="cu-steps" aria-label={`Step ${step + 1} of ${steps.length}`}>
        {steps.map((s, i) => (
          <li key={s} data-on={i <= step} data-now={i === step}><i /><span>{String(i + 1).padStart(2, "0")}</span>{s}</li>
        ))}
      </ol>

      <AnimatePresence mode="wait">
        {step === 0 && (
          <motion.div key="year" initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -8 }}>
            <h1 className="cu-onb-title font-display text-3xl text-text-primary">Which MYP year are you in?</h1>
            <div className="mt-8 grid grid-cols-5 gap-3">
              {[1, 2, 3, 4, 5].map((y) => (
                <button
                  key={y}
                  onClick={() => setMypYear(y)}
                  className={cn(
                    "cu-year",
                    mypYear === y ? "is-on" : ""
                  )}
                  aria-pressed={mypYear === y}
                >
                  <small>MYP</small>{y}
                </button>
              ))}
            </div>
            <Button className="mt-10" size="lg" disabled={!mypYear} onClick={() => setStep(1)}>
              Continue
            </Button>
          </motion.div>
        )}

        {step === 1 && (
          <motion.div key="subjects" initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -8 }}>
            <h1 className="cu-onb-title font-display text-3xl text-text-primary">Choose your subjects</h1>
            <p className="mt-2 text-sm text-text-muted">
              Pick the subjects you take at school. You can change them any time in your profile.
            </p>
            {subjects.length === 0 && !error && (
              <p className="mt-8 text-sm text-text-muted">Loading subjects…</p>
            )}
            {error && <p className="mt-8 text-sm text-error">{error}</p>}
            <div className="mt-6">
              <SubjectPicker subjects={subjects} selected={selected} onToggle={toggleSubject} />
            </div>
            <div className="mt-10 flex gap-3">
              <Button variant="ghost" onClick={() => setStep(0)}>Back</Button>
              <Button size="lg" disabled={selected.length === 0} onClick={() => setStep(2)}>
                Continue
              </Button>
            </div>
          </motion.div>
        )}

        {step === 2 && (
          <motion.div key="targets" initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -8 }}>
            <h1 className="cu-onb-title font-display text-3xl text-text-primary">Set your target grades</h1>
            <p className="mt-2 text-sm text-text-muted">MYP grades run 1–7. Aim high — your study plan adapts to the gap.</p>
            <div className="mt-8 space-y-4">
              {subjects
                .filter((s) => selected.includes(s.id))
                .map((s) => (
                  <div key={s.id} className="cu-card flex flex-wrap items-center justify-between gap-3 rounded-card border border-border bg-surface p-4">
                    <div className="flex items-center gap-3">
                      <span className="clip-tab h-3 w-5 " style={{ backgroundColor: subjectColor(s.color) }} aria-hidden />
                      <span className="text-sm font-medium text-text-primary">{s.name}</span>
                    </div>
                    <div className="flex gap-1" role="radiogroup" aria-label={`Target grade for ${s.name}`}>
                      {[1, 2, 3, 4, 5, 6, 7].map((g) => (
                        <button
                          key={g}
                          role="radio"
                          aria-checked={targets[s.id] === g}
                          onClick={() => setTargets((p) => ({ ...p, [s.id]: g }))}
                          className={cn(
                            "cu-grade",
                            targets[s.id] === g ? "is-on" : ""
                          )}
                        >
                          {g}
                        </button>
                      ))}
                    </div>
                  </div>
                ))}
            </div>
            {error && <p className="mt-4 text-sm text-error">{error}</p>}
            <div className="mt-10 flex gap-3">
              <Button variant="ghost" onClick={() => setStep(1)}>Back</Button>
              <Button
                size="lg"
                loading={loading}
                disabled={selected.some((id) => !targets[id])}
                onClick={finish}
              >
                Generate my study plan
              </Button>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
    </div>
  );
}
