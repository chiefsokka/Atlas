"use client";

import {
  LayoutDashboard,
  BookOpen,
  CalendarRange,
  Users,
  ClipboardCheck,
  Layers,
  Sparkles,
  FileSearch,
  Activity,
  MessageCircleQuestion,
  CreditCard,
  UserCircle,
  PlayCircle,
  FileQuestion,
  Sun,
  GraduationCap,
  Bot,
  Users2,
  User,
  Award,
  ListChecks,
  Compass,
} from "lucide-react";
import { PortalShell, type NavGroup } from "@/components/layout/portal-shell";

const GROUPS: NavGroup[] = [
  {
    label: "Today",
    icon: Sun,
    items: [
      { label: "Today", href: "/student/dashboard", icon: LayoutDashboard, hint: "dashboard home streak assignments due overview" },
      { label: "Study plan", href: "/student/study-plan", icon: CalendarRange, hint: "schedule weekly plan revision timetable tasks" },
      { label: "Diagnostics", href: "/student/diagnostic", icon: Activity, hint: "level weak areas strengths insights report criteria pip diagnostics" },
    ],
  },
  {
    label: "Study",
    icon: GraduationCap,
    items: [
      { label: "My subjects", href: "/student/subjects", icon: BookOpen, hint: "units chapters lessons books topics choose subjects" },
      { label: "Video solutions", href: "/student/videos", icon: PlayCircle, hint: "videos worked solutions past paper lessons watch" },
      { label: "Question bank", href: "/student/question-bank", icon: FileQuestion, hint: "topical questions practice mark scheme mcq" },
      { label: "Flashcards", href: "/student/flashcards", icon: Layers, hint: "decks cards spaced repetition memorise" },
      { label: "Practice test", href: "/student/practice-test", icon: ListChecks, hint: "timed 100 marks test weak points targeted paper" },
      { label: "Mock exams", href: "/student/mock-exams", icon: ClipboardCheck, hint: "exam test timed results score" },
      { label: "Personal project", href: "/student/personal-project", icon: Compass, hint: "personal project planner idea generator criteria a b c global context atl product goal learning goal reflection" },
      { label: "Exemplars", href: "/student/exemplars", icon: Award, hint: "arts visual arts music drama design eportfolio personal project examples grade coursework samples" },
    ],
  },
  {
    label: "Tutor",
    icon: Bot,
    items: [
      { label: "AI tutor", href: "/student/ai-assistant", icon: Sparkles, hint: "ask chat help explain gemini assistant" },
      { label: "Coursework check", href: "/student/coursework-checker", icon: FileSearch, hint: "criteria feedback essay report assessment upload" },
      { label: "Ask a human", href: "/student/consultancy", icon: MessageCircleQuestion, hint: "consultancy teacher tutor question book session" },
    ],
  },
  {
    label: "Class",
    icon: Users2,
    items: [{ label: "My classrooms", href: "/student/classroom", icon: Users, hint: "join code teacher assignments homework" }],
  },
  {
    label: "Me",
    icon: User,
    items: [
      { label: "Profile", href: "/student/profile", icon: UserCircle, hint: "account name year subjects target grades settings" },
      { label: "Subscription", href: "/student/subscription", icon: CreditCard, hint: "premium plan billing trial upgrade cancel" },
    ],
  },
];

export default function StudentLayout({ children }: { children: React.ReactNode }) {
  return (
    <PortalShell groups={GROUPS} title="Student">
      {children}
    </PortalShell>
  );
}
