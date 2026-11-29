import { pageMeta } from "@/lib/seo";

export const metadata = pageMeta({ title: "Log in", description: "Log in to your Atlas account to continue your MYP revision.", path: "/login" });

export default function Layout({ children }: { children: React.ReactNode }) {
  return children;
}
