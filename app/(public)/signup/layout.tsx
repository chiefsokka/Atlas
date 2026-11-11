import type { Metadata } from "next";

export const metadata: Metadata = { title: "Create your account", description: "Start free with Atlas: MYP questions, an AI tutor, flashcards and coursework feedback." };

export default function Layout({ children }: { children: React.ReactNode }) {
  return children;
}
