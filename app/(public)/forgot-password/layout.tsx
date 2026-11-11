import type { Metadata } from "next";

export const metadata: Metadata = { title: "Reset your password", description: "Reset your Atlas password with a code sent to your email." };

export default function Layout({ children }: { children: React.ReactNode }) {
  return children;
}
