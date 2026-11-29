"use client";

import {
  LayoutDashboard,
  FolderKanban,
  Lock,
  Users,
  Building2,
  MessageCircleQuestion,
  BarChart3,
  CreditCard,
  Settings,
  Home,
  Layers3,
  BookOpen,
  PlayCircle,
  FileQuestion,
  Layers,
  Book,
  Wallet,
  Cog,
  Award,
  BadgeCheck,
} from "lucide-react";
import { PortalShell, type NavGroup } from "@/components/layout/portal-shell";
import { AdminApp } from "@/components/shared/admin-app";

const GROUPS: NavGroup[] = [
  {
    label: "Overview",
    icon: Home,
    items: [
      { label: "Dashboard", href: "/admin/dashboard", icon: LayoutDashboard },
      { label: "Analytics", href: "/admin/analytics", icon: BarChart3 },
    ],
  },
  {
    label: "Content",
    icon: FolderKanban,
    items: [
      { label: "All content", href: "/admin/content", icon: FolderKanban },
      { label: "Subjects & units", href: "/admin/content/subjects", icon: Layers3 },
      { label: "Lessons", href: "/admin/content/lessons", icon: BookOpen },
      { label: "Videos", href: "/admin/content/videos", icon: PlayCircle },
      { label: "Question bank", href: "/admin/content/questions", icon: FileQuestion },
      { label: "Flashcards", href: "/admin/content/flashcards", icon: Layers },
      { label: "Books", href: "/admin/content/books", icon: Book },
      { label: "Exemplars", href: "/admin/content/exemplars", icon: Award },
    ],
  },
  {
    label: "People",
    icon: Users,
    items: [
      { label: "Users", href: "/admin/users", icon: Users },
      { label: "Teacher verification", href: "/admin/teacher-verification", icon: BadgeCheck },
      { label: "Institutions", href: "/admin/institutions", icon: Building2 },
      { label: "Consultancy", href: "/admin/consultancy", icon: MessageCircleQuestion },
    ],
  },
  {
    label: "Money",
    icon: Wallet,
    items: [
      { label: "Paywall", href: "/admin/paywall", icon: Lock },
      { label: "Subscriptions", href: "/admin/subscriptions", icon: CreditCard },
    ],
  },
  {
    label: "System",
    icon: Cog,
    items: [{ label: "Settings", href: "/admin/settings", icon: Settings }],
  },
];

export default function AdminLayout({ children }: { children: React.ReactNode }) {
  return (
    <PortalShell groups={GROUPS} title="Admin">
      {children}
      <AdminApp />
    </PortalShell>
  );
}
