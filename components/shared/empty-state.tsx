import type { LucideIcon } from "lucide-react";
import { Mascot, type MascotPose } from "@/components/shared/mascot";

/** Calm empty state: Pip with a short message and one clear next step. */
export function EmptyState({
  title,
  description,
  action,
  pose = "think",
}: {
  /** kept so existing call sites compile; Pip replaces the icon */
  icon?: LucideIcon;
  title: string;
  description?: string;
  action?: React.ReactNode;
  pose?: MascotPose;
}) {
  return (
    <div className="flex flex-col items-center justify-center rounded-card border border-dashed border-border bg-surface-alt/50 px-6 py-12 text-center">
      <Mascot pose={pose} float className="mb-3 w-24" />
      <h3 className="font-display text-2xl text-text-primary">{title}</h3>
      {description && <p className="mt-2 max-w-sm text-sm text-text-muted">{description}</p>}
      {action && <div className="mt-5">{action}</div>}
    </div>
  );
}
