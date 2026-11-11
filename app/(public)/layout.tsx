import { SiteHeader } from "@/components/marketing/site-header";
import { SiteFooter } from "@/components/marketing/site-footer";
import { PageTransition } from "@/components/shared/page-transition";
import "@/components/marketing/lp/lp.css";
import "@/components/marketing/lx/lx.css";

export default function PublicLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="force-light relative flex min-h-[100dvh] flex-col">
      <SiteHeader />
      <main className="flex-1">
        <PageTransition>{children}</PageTransition>
      </main>
      <SiteFooter />
    </div>
  );
}
