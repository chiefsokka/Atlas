"use client";

import { LayoutDashboard, GraduationCap, Users, School, CreditCard, FileBarChart, Home, Building2 } from "lucide-react";
import { PortalShell, type NavGroup } from "@/components/layout/portal-shell";

const GROUPS: NavGroup[] = [
  {
    label: "Overview",
    icon: Home,
    items: [
      { label: "Dashboard", href: "/institution/dashboard", icon: LayoutDashboard },
      { label: "Reports", href: "/institution/reports", icon: FileBarChart },
    ],
  },
  {
    label: "People",
    icon: Users,
    items: [
      { label: "Teachers", href: "/institution/teachers", icon: GraduationCap },
      { label: "Students", href: "/institution/students", icon: Users },
    ],
  },
  {
    label: "School",
    icon: Building2,
    items: [
      { label: "Classrooms", href: "/institution/classrooms", icon: School },
      { label: "Billing", href: "/institution/billing", icon: CreditCard },
    ],
  },
];

export default function InstitutionLayout({ children }: { children: React.ReactNode }) {
  return (
    <PortalShell groups={GROUPS} title="School admin">
      {children}
    </PortalShell>
  );
}
