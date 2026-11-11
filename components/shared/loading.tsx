import { cn } from "@/lib/utils";
import { Mascot } from "@/components/shared/mascot";

/** Page-level loader: Pip reads while the page loads. */
export function LoadingSpinner({ className }: { className?: string }) {
  return (
    <div
      className={cn("flex flex-col items-center justify-center gap-2 py-16", className)}
      role="status"
      aria-label="Loading"
    >
      <Mascot pose="read" float className="w-16" />
      <span className="text-xs text-text-muted">Loading…</span>
    </div>
  );
}

export function Skeleton({ className }: { className?: string }) {
  return <div className={cn("animate-pulse rounded-btn bg-surface-alt", className)} aria-hidden />;
}
