import { cn } from "@/lib/utils";

/** The Atlas mark: a fine compass rose in gold on a deep green disc, north point lengthened. */
export function BrandMark({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 40 40" className={cn("h-8 w-8 shrink-0", className)} aria-hidden>
      <circle cx="20" cy="20" r="19" fill="#12281F" />
      <circle cx="20" cy="20" r="17.25" fill="none" stroke="#C9A96A" strokeWidth="1" />
      <circle cx="20" cy="20" r="13" fill="none" stroke="#C9A96A" strokeWidth="0.5" opacity=".5" />
      {/* diagonal points */}
      <path d="M20 20 12.2 12.2 16 20ZM20 20 27.8 12.2 24 20ZM20 20 12.2 27.8 16 20ZM20 20 27.8 27.8 24 20Z" fill="#5E8572" opacity=".75" />
      {/* cardinal points, north longest */}
      <path d="M20 3.5 23.2 20 20 20ZM20 3.5 16.8 20 20 20Z" fill="#EFE9DB" />
      <path d="M20 36.5 23 20H20ZM20 36.5 17 20H20Z" fill="#C9A96A" />
      <path d="M8 20 20 17 20 20ZM8 20 20 23 20 20Z" fill="#C9A96A" />
      <path d="M32 20 20 17 20 20ZM32 20 20 23 20 20Z" fill="#C9A96A" />
      <path d="M20 3.5 23.2 20 20 20Z" fill="#C9A96A" opacity=".55" />
      <circle cx="20" cy="20" r="1.8" fill="#12281F" stroke="#EFE9DB" strokeWidth="0.8" />
    </svg>
  );
}
