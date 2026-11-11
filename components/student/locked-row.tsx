"use client";

import { Lock } from "lucide-react";
import { usePaywall } from "@/components/shared/paywall-modal";
import { Badge } from "@/components/ui/badge";
import { cn } from "@/lib/utils";

/**
 * Generic content row that respects the paywall: locked items show a lock
 * badge and clicking them opens the subscription modal instead of the content.
 */
export function LockedRow({
  locked,
  isPremium,
  onOpen,
  children,
  className,
}: {
  locked: boolean;
  isPremium: boolean;
  onOpen?: () => void;
  children: React.ReactNode;
  className?: string;
}) {
  const show = usePaywall((s) => s.show);

  return (
    <button
      onClick={() => (locked ? show() : onOpen?.())}
      className={cn(
        "flex w-full items-center justify-between gap-3 rounded-card border border-border bg-surface p-4 text-left shadow-card transition-colors hover:border-accent/40",
        className
      )}
    >
      <div className="min-w-0 flex-1">{children}</div>
      {isPremium && (
        <Badge variant="premium">
          <Lock className="h-3 w-3" aria-hidden /> Premium
        </Badge>
      )}
    </button>
  );
}
