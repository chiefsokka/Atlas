"use client";

/** Last-resort boundary: replaces the whole page when the root layout itself fails, so it carries its own html and styles. */
export default function GlobalError({ reset }: { error: Error; reset: () => void }) {
  return (
    <html lang="en">
      <body style={{ margin: 0, minHeight: "100vh", display: "grid", placeItems: "center", background: "#0E1713", color: "#EFE9DB", fontFamily: "system-ui, sans-serif", textAlign: "center", padding: 24 }}>
        <div>
          <h1 style={{ fontSize: 28, margin: "0 0 8px" }}>Atlas hit a problem</h1>
          <p style={{ maxWidth: 420, margin: "0 auto 20px", opacity: 0.75, lineHeight: 1.5 }}>Your data is safe. Try again, and if it keeps happening reload the page or come back in a few minutes.</p>
          <button onClick={reset} style={{ background: "#C9A96A", color: "#0E1713", border: 0, borderRadius: 12, padding: "12px 22px", fontSize: 16, fontWeight: 600, cursor: "pointer" }}>Try again</button>
        </div>
      </body>
    </html>
  );
}
