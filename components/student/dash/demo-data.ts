import { format } from "date-fns";
import type { DashboardData } from "./dashboard-v2";

/** Sample data for the preview page: nothing real, nothing from the database. */
export function demoData(): DashboardData {
  const today = format(new Date(), "EEEE");
  const d = (n: number) => new Date(Date.now() + n * 86400000).toISOString();
  return {
    performance: { levelIndex: 3, levelName: "Ridge Walker", ascentScore: 62, progress: 0.55, nextName: "Summit Seeker", attempts: 148, adviceLine: "Your Criterion B (investigating) answers lose marks on controlling variables. Practise two inquiry questions before your next test.", adviceFromPip: true },
    streakDays: 9,
    subjectProgress: [
      { subject: { id: "1", name: "Mathematics: Extended", color: "#C7D2FE" }, accuracy: 74, attempted: 62, targetGrade: 7 },
      { subject: { id: "2", name: "Physics", color: "#FDE68A" }, accuracy: 58, attempted: 31, targetGrade: 6 },
      { subject: { id: "3", name: "Chemistry", color: "#BBF7D0" }, accuracy: 81, attempted: 40, targetGrade: 7 },
      { subject: { id: "4", name: "Language and Literature: English", color: "#2B5145" }, accuracy: 66, attempted: 15, targetGrade: 6 },
      { subject: { id: "5", name: "Integrated Humanities", color: "#FDE68A" }, accuracy: null, attempted: 0, targetGrade: null },
      { subject: { id: "6", name: "Biology", color: "#A7F3D0" }, accuracy: 47, attempted: 12, targetGrade: 5 },
    ],
    upcomingAssignments: [
      { id: "a", title: "Rates of reaction write-up", type: "HOMEWORK", dueDate: d(1), classroom: "MYP 5 Chemistry", submitted: false },
      { id: "b", title: "Statistics mini-IA draft", type: "PROJECT", dueDate: d(4), classroom: "MYP 5 Maths", submitted: false },
    ],
    recentActivity: [],
    diagnostic: { weakAreas: [{ topic: "Forces and motion", severity: "high" }] },
    recentMocks: [
      { id: "m1", score: 71, maxScore: 100, subject: { name: "Mathematics: Extended" }, completedAt: d(-6) },
      { id: "m2", score: 58, maxScore: 100, subject: { name: "Physics" }, completedAt: d(-13) },
    ],
    studyPlan: { weeks: [{ weekNumber: 1, days: [{ day: today, tasks: [
      { subject: "Physics", task: "Forces and motion: 6 questions, then check the mark scheme", minutes: 25 },
      { subject: "Chemistry", task: "Rates of reaction flashcards, one deck", minutes: 15 },
      { subject: "Mathematics: Extended", task: "Investigating patterns: one B-criterion task", minutes: 40 },
      { subject: "English", task: "Plan the comparative essay with Pip", minutes: 20 },
    ] }] }] },
  };
}
