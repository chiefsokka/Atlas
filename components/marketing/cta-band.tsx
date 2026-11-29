import Link from "next/link";
import { Button } from "@/components/ui/button";

/** Closing call to action used on the public content pages. */
export function CtaBand({ title = "Try Atlas free", text = "Every account starts free with 25 questions per subject, flashcards and mark schemes. Plus is $30 a month for 6 subjects and Pro is $60." }: { title?: string; text?: string }) {
  return (
    <section className="mt-16 border-t border-border pt-10">
      <h2 className="font-display text-3xl text-text-primary">{title}</h2>
      <p className="mt-2 max-w-xl text-text-body">{text}</p>
      <div className="mt-5 flex flex-wrap gap-3">
        <Button asChild size="lg"><Link href="/signup">Get started free</Link></Button>
        <Button asChild size="lg" variant="outline"><Link href="/pricing">See pricing</Link></Button>
      </div>
    </section>
  );
}
