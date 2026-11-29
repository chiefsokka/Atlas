import type { Metadata } from "next";

/** Per-page metadata: unique title + description, a canonical address, and matching share-card text. */
export function pageMeta({ title, description, path }: { title: string; description: string; path: string }): Metadata {
  return {
    title,
    description,
    alternates: { canonical: path },
    openGraph: { title: `${title} · Atlas`, description, url: path, siteName: "Atlas", type: "website" },
    twitter: { card: "summary_large_image", title: `${title} · Atlas`, description },
  };
}
