import type { Metadata } from "next";
import { PlazaTour } from "@/components/marketing/plaza/plaza-tour";

export const metadata: Metadata = {
  title: "Atlas Plaza — the campus tour",
  description: "Fly across the Atlas campus with Pip and try each Atlas tool: question bank, flashcards, Pip, coursework check and study plan.",
};

/** The Atlas Plaza tour. Offered once on a first visit to the landing page and always reachable at /plaza. */
export default function PlazaPage() {
  return <PlazaTour />;
}
