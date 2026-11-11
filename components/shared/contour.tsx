import { PLATES } from "./plates";
import { cn } from "@/lib/utils";

const VIEWBOX: Record<string, string> = {
  t1: "0 0 160 120",
  t2: "0 0 160 120",
  t3: "0 0 160 120",
  field: "0 0 600 400",
  hero: "0 0 1000 500",
};

/** A drawn contour "plate" (layered relief): the shared picture language of Atlas. Decorative. */
export function Contour({
  name = "t1",
  className,
  animate = true,
}: {
  name?: keyof typeof VIEWBOX | string;
  className?: string;
  animate?: boolean;
}) {
  return (
    <svg
      viewBox={VIEWBOX[name] ?? VIEWBOX.t1}
      preserveAspectRatio="xMidYMid slice"
      aria-hidden="true"
      className={cn(animate && "contour-drift", className)}
      dangerouslySetInnerHTML={{ __html: PLATES[name] ?? PLATES.t1 }}
    />
  );
}
