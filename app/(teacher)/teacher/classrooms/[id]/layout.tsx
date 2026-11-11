"use client";

import Link from "next/link";
import { useParams, usePathname } from "next/navigation";
import { cn } from "@/lib/utils";

const TABS = [
  { slug: "", label: "Overview" },
  { slug: "assignments", label: "Assignments" },
  { slug: "attendance", label: "Attendance" },
  { slug: "gradebook", label: "Gradebook" },
  { slug: "schedule", label: "Schedule" },
  { slug: "students", label: "Students" },
];

export default function ClassroomDetailLayout({ children }: { children: React.ReactNode }) {
  const { id } = useParams<{ id: string }>();
  const pathname = usePathname();
  const base = `/teacher/classrooms/${id}`;

  return (
    <div>
      <nav className="mb-6 flex flex-wrap gap-1 border-b border-border" aria-label="Classroom sections">
        {TABS.map((t) => {
          const href = t.slug ? `${base}/${t.slug}` : base;
          const active = pathname === href;
          return (
            <Link
              key={t.slug}
              href={href}
              aria-current={active ? "page" : undefined}
              className={cn(
                "px-4 py-2 text-sm transition-colors",
                active
                  ? "border-b-2 border-accent font-medium text-accent"
                  : "text-text-muted hover:text-text-primary"
              )}
            >
              {t.label}
            </Link>
          );
        })}
      </nav>
      {children}
    </div>
  );
}
