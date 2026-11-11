import type { Metadata } from "next";
import { PlazaTour } from "@/components/marketing/plaza/plaza-tour";

export const metadata: Metadata = {
  title: "Atlas Plaza — the original night drive",
  description: "The first version of the Atlas Plaza tour: a drive through a small night town. Kept as a backup.",
  robots: { index: false },
};

/** Backup of the original Atlas Plaza (the night-town drive). The live tour at /plaza is the campus version. */
export default function PlazaTownPage() {
  return <PlazaTour variant="town" />;
}
