import Link from "next/link";
import { ChevronLeft } from "lucide-react";
import type { MascotPose } from "@/components/shared/mascot";
import { HeadEyebrow } from "@/components/shared/head-eyebrow";

/**
 * Title row shared by every portal page: the title in the display serif, one plain sentence under it, and the
 * page's main actions on the right. No banner: the page starts with the work.
 */
export function PageHeader({
  title,
  description,
  actions,
  className = "mb-6 md:mb-8",
  back,
}: {
  title: string;
  description?: string;
  actions?: React.ReactNode;
  className?: string;
  /** kept so older pages still compile; Pip now lives in the help button and the tour */
  mascot?: MascotPose;
  /** small "back" link above the title, for pages nested inside another page */
  back?: { href: string; label: string };
}) {
  return (
    <header className={`cu-head flex flex-wrap items-end justify-between gap-x-6 gap-y-3 ${className}`}>
      <div className="min-w-0">
        {back && (
          <Link
            href={back.href}
            className="mb-2 inline-flex items-center gap-1 text-sm text-text-muted transition-colors hover:text-text-primary"
          >
            <ChevronLeft className="h-4 w-4" aria-hidden /> {back.label}
          </Link>
        )}
        <HeadEyebrow />
        <h1 className="font-display text-3xl leading-[1.05] text-text-primary md:text-[2.6rem]">{title}</h1>
        {description && <p className="mt-2 max-w-2xl text-[15px] leading-relaxed text-text-muted">{description}</p>}
      </div>
      {actions && <div className="flex flex-wrap items-center gap-2">{actions}</div>}
    </header>
  );
}
