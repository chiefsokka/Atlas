import Link from "next/link";
import { Breadcrumbs } from "@/components/seo/breadcrumbs";

export const CONTACT_EMAIL = "atlasmyp@gmail.com";
export const LEGAL_UPDATED = "30 November 2026";

export interface LegalSection {
  title: string;
  body: string[];
}

/** Shared layout for the Terms and Privacy pages. */
export function LegalPage({
  title,
  path,
  intro,
  sections,
  other,
  extra,
}: {
  title: string;
  /** This page's address, for the breadcrumb trail. */
  path: string;
  intro: string;
  sections: LegalSection[];
  other: { href: string; label: string };
  /** Optional content shown under the intro (e.g. a "Cookie settings" button). */
  extra?: React.ReactNode;
}) {
  return (
    <div className="mx-auto max-w-3xl px-5 py-14 md:py-20">
      <Breadcrumbs trail={[{ name: title, href: path }]} className="mb-5" />
      <p className="text-sm text-text-muted">Last updated {LEGAL_UPDATED}</p>
      <h1 className="mt-2 font-display text-5xl text-text-primary md:text-6xl">{title}</h1>
      <p className="mt-5 text-lg leading-relaxed text-text-body">{intro}</p>
      {extra}

      <nav aria-label="On this page" className="no-glass mt-8 rounded-card border border-border bg-surface p-5" style={{ background: "rgb(var(--color-surface))" }}>
        <p className="text-sm font-medium text-text-primary">On this page</p>
        <ol className="mt-2 columns-1 gap-8 text-sm text-text-body sm:columns-2">
          {sections.map((s, i) => (
            <li key={s.title} className="py-0.5">
              <a href={`#s${i + 1}`} className="hover:text-accent hover:underline">
                {i + 1}. {s.title}
              </a>
            </li>
          ))}
        </ol>
      </nav>

      <div className="mt-10 space-y-9">
        {sections.map((s, i) => (
          <section key={s.title} id={`s${i + 1}`} className="scroll-mt-24">
            <h2 className="font-display text-3xl text-text-primary">
              {i + 1}. {s.title}
            </h2>
            <div className="mt-3 space-y-3 leading-relaxed text-text-body">
              {s.body.map((p, k) => (
                <p key={k}>{p}</p>
              ))}
            </div>
          </section>
        ))}
      </div>

      <p className="mt-12 border-t border-border pt-6 text-sm text-text-muted">
        Questions? Email{" "}
        <a href={`mailto:${CONTACT_EMAIL}`} className="text-accent hover:underline">
          {CONTACT_EMAIL}
        </a>
        . See also our{" "}
        <Link href={other.href} className="text-accent hover:underline">
          {other.label}
        </Link>
        .
      </p>
    </div>
  );
}
