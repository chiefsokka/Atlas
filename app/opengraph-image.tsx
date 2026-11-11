import { ImageResponse } from "next/og";

export const runtime = "edge";
export const alt = "Atlas — The MYP, charted.";
export const size = { width: 1200, height: 630 };
export const contentType = "image/png";

export default function OgImage() {
  return new ImageResponse(
    (
      <div style={{ width: "100%", height: "100%", display: "flex", flexDirection: "column", justifyContent: "center", padding: 80, background: "linear-gradient(135deg,#0E1713 0%,#16302A 100%)", color: "#EFE9DB" }}>
        <div style={{ fontSize: 28, letterSpacing: 8, color: "#C9A96A" }}>A T L A S</div>
        <div style={{ fontSize: 108, fontWeight: 700, marginTop: 24, lineHeight: 1.05 }}>The MYP, charted.</div>
        <div style={{ fontSize: 34, marginTop: 28, opacity: 0.8, maxWidth: 900 }}>Exam-style questions, an AI tutor that teaches, and a plan that adapts to you.</div>
        <div style={{ fontSize: 26, marginTop: 48, color: "#C9A96A" }}>Start free</div>
      </div>
    ),
    size
  );
}
