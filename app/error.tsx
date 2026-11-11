"use client";

import Link from "next/link";

/** Global error boundary, in the compass design language (see app/compass-ui.css). */
export default function GlobalError({ error, reset }: { error: Error; reset: () => void }) {
  void error;
  return (
    <div className="cu-lost">
      <div>
        <div className="cu-dial" aria-hidden><i /></div>
        <p className="cu-eyebrow">ERROR <span>The needle slipped</span></p>
        <h1>Something went <em>wrong.</em></h1>
        <p className="cu-body">An unexpected error occurred. Your data is safe, so try again. If it keeps happening, go back home and retry.</p>
        <nav aria-label="Recover">
          <button type="button" className="cu-primary" onClick={reset}>Try again</button>
          <Link href="/">Back home</Link>
        </nav>
      </div>
    </div>
  );
}
