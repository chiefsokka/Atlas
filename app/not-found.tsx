import Link from "next/link";

/** 404: off the map. Uses the compass design language (see app/compass-ui.css). */
export default function NotFound() {
  return (
    <div className="cu-lost">
      <div>
        <div className="cu-dial" aria-hidden><i /></div>
        <p className="cu-eyebrow">404 <span>No bearing found</span></p>
        <h1>This page is <em>off the map.</em></h1>
        <p className="cu-body">The link may be old, or the page has moved. Head back and pick up the trail.</p>
        <nav aria-label="Ways back">
          <Link className="cu-primary" href="/">Back home →</Link>
          <Link href="/login">Log in</Link>
          <Link href="/plaza">Take the tour</Link>
        </nav>
      </div>
    </div>
  );
}
