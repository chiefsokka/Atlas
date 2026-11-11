import { MASCOT_ART, type MascotPose } from "@/components/shared/mascot-art";
import { cn } from "@/lib/utils";

export type { MascotPose };

/**
 * Pip, the Atlas owl. Pure inline SVG in the site palette; the pose changes the eyes, wings and props.
 * Decorative by default (aria-hidden); pass `label` when the mascot carries meaning.
 */
export function Mascot({
  pose = "idle",
  className,
  float = false,
  label,
}: {
  pose?: MascotPose;
  className?: string;
  /** gentle bobbing */
  float?: boolean;
  label?: string;
}) {
  return (
    <span
      className={cn("mascot-wrap inline-block leading-none", float && "mascot-float", className)}
      aria-hidden={label ? undefined : true}
      role={label ? "img" : undefined}
      aria-label={label}
      dangerouslySetInnerHTML={{ __html: MASCOT_ART[pose] }}
    />
  );
}
