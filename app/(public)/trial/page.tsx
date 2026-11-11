import type { Metadata } from "next";
import Link from "next/link";
import { Button } from "@/components/ui/button";
import { Mascot } from "@/components/shared/mascot";

export const metadata: Metadata = { title: "Free Trial" };

export default function TrialPage() {
  return (
    <div className="mx-auto max-w-2xl px-5 py-20 text-center md:py-28">
      <Mascot pose="cheer" float className="mx-auto mb-6 w-32" />
      <h1 className="font-display text-5xl text-text-primary md:text-6xl">A week of Premium, free.</h1>
      <p className="mx-auto mt-6 max-w-lg text-lg text-text-body">
        Full access to every question, past paper, lesson and AI tool for seven days. No card is needed to start. If you do
        nothing, you simply keep a free account with limited resources.
      </p>
      <Button size="lg" className="mt-10" asChild>
        <Link href="/signup">Create your account</Link>
      </Button>
    </div>
  );
}
