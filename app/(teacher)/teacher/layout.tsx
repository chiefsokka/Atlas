"use client";

import { LayoutDashboard, Users, Library, BarChart3, ClipboardCheck, FileSearch, Home, PenLine, BookMarked } from "lucide-react";
import { PortalShell, type NavGroup } from "@/components/layout/portal-shell";

const GROUPS: NavGroup[] = [
  {
    label: "Overview",
    icon: Home,
    items: [
      { label: "Dashboard", href: "/teacher/dashboard", icon: LayoutDashboard },
      { label: "Analytics", href: "/teacher/analytics", icon: BarChart3 },
    ],
  },
  {
    label: "Classes",
    icon: Users,
    items: [{ label: "Classrooms", href: "/teacher/classrooms", icon: Users }],
  },
  {
    label: "Marking",
    icon: PenLine,
    items: [
      { label: "Coursework", href: "/teacher/coursework", icon: FileSearch },
      { label: "Mock results", href: "/teacher/mock-results", icon: ClipboardCheck },
    ],
  },
  {
    label: "Library",
    icon: BookMarked,
    items: [{ label: "Content library", href: "/teacher/content-library", icon: Library }],
  },
];

export default function TeacherLayout({ children }: { children: React.ReactNode }) {
  return (
    <PortalShell groups={GROUPS} title="Teacher">
      {children}
    </PortalShell>
  );
}
