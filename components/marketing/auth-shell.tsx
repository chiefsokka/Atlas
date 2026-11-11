import { CompassAside } from "@/components/marketing/compass-aside";

/**
 * Shared frame for login and signup: a deep-sea panel with flowing contours on the left
 * (hidden on small screens), the form on ivory on the right.
 */
export function AuthShell({
  title,
  description,
  aside,
  standalone = false,
  children,
}: {
  title: string;
  description: string;
  aside: string;
  standalone?: boolean;
  children: React.ReactNode;
}) {
  return (
    <div className={`cu-auth grid md:grid-cols-[5fr_6fr] ${standalone ? "force-light min-h-screen" : "min-h-[calc(100svh-86px)]"}`}>
      <CompassAside eyebrow="ATLAS / 00" title={aside} text="Exam-style questions, flashcards, an AI tutor and coursework feedback, in one place." />

      {/* extra bottom space on phones so the floating Pip button never sits on top of the form's last lines */}
      <section className="flex items-center justify-center px-5 pb-36 pt-12 md:px-10 md:py-16">
        <div className="cu-auth-form w-full max-w-md">
          <p className="cu-eyebrow cu-head-eyebrow"><span>Atlas</span> / Account</p>
          <h1 className="font-display text-4xl text-text-primary md:text-5xl">{title}</h1>
          <p className="mt-3 text-text-muted">{description}</p>
          <div className="mt-8">{children}</div>
        </div>
      </section>
    </div>
  );
}
