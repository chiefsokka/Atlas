import { ProGate } from "@/components/shared/pro-gate";

export default function Layout({ children }: { children: React.ReactNode }) {
  return <ProGate feature="Human consultancy">{children}</ProGate>;
}
