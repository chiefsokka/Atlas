import { ProGate } from "@/components/shared/pro-gate";

export default function Layout({ children }: { children: React.ReactNode }) {
  return <ProGate feature="Mock exams">{children}</ProGate>;
}
