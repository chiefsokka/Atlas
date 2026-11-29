import { pageMeta } from "@/lib/seo";

export const metadata = pageMeta({ title: "Create your free account", description: "Start free with Atlas: IB MYP questions with mark schemes, an AI tutor, flashcards and coursework feedback.", path: "/signup" });

export default function Layout({ children }: { children: React.ReactNode }) {
  return children;
}
