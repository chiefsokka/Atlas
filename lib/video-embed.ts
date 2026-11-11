/** Turn a pasted video link into something we can play. */
export type VideoSource = { kind: "iframe"; src: string } | { kind: "file"; src: string } | { kind: "link"; src: string };

export function resolveVideo(url: string): VideoSource {
  const u = url.trim();
  try {
    if (u.startsWith("/api/files/")) return { kind: "file", src: u };
    const p = new URL(u);
    const host = p.hostname.replace(/^www\./, "");

    if (host === "youtu.be") return { kind: "iframe", src: `https://www.youtube-nocookie.com/embed/${p.pathname.slice(1)}` };
    if (host.endsWith("youtube.com")) {
      if (p.pathname.startsWith("/embed/")) return { kind: "iframe", src: `https://www.youtube-nocookie.com${p.pathname}` };
      const v = p.searchParams.get("v");
      if (v) return { kind: "iframe", src: `https://www.youtube-nocookie.com/embed/${v}` };
    }
    if (host === "vimeo.com") {
      const id = p.pathname.split("/").filter(Boolean)[0];
      if (id && /^\d+$/.test(id)) return { kind: "iframe", src: `https://player.vimeo.com/video/${id}` };
    }
    if (host === "player.vimeo.com") return { kind: "iframe", src: u };
    if (host === "loom.com") {
      const m = p.pathname.match(/\/(?:share|embed)\/([a-f0-9]+)/i);
      if (m) return { kind: "iframe", src: `https://www.loom.com/embed/${m[1]}` };
    }
    if (host === "drive.google.com") {
      const m = p.pathname.match(/\/file\/d\/([^/]+)/);
      if (m) return { kind: "iframe", src: `https://drive.google.com/file/d/${m[1]}/preview` };
    }
    if (/\.(mp4|webm|mov)$/i.test(p.pathname)) return { kind: "file", src: u };
    return { kind: "link", src: u };
  } catch {
    return { kind: "link", src: u };
  }
}
