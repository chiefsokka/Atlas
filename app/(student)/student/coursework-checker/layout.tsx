import { ProGate } from "@/components/shared/pro-gate";

export default function Layout({ children }: { children: React.ReactNode }) {
  return <ProGate feature="The coursework checker" allowPlus>{children}</ProGate>;
}
