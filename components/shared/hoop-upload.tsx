"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { Check, FileText, Upload, X } from "lucide-react";

/**
 * File picker dressed as a basketball hoop, and a small game. Choose or drop a PDF and it becomes the ball: pull back
 * from it, aim along the dotted arc and let go. Sink it and the file is attached; miss and it comes back. A button
 * ("Attach without shooting") and an auto-aim are always there for keyboards and for anyone who just wants to upload.
 * It only reports the File through onFile(); the form that owns it still decides what to do with it.
 */
export function HoopUpload({
  id,
  file,
  onFile,
  busy = false,
  accept = ".pdf,application/pdf",
}: {
  id: string;
  file: File | null;
  onFile: (f: File | null) => void;
  busy?: boolean;
  accept?: string;
}) {
  const zone = useRef<HTMLDivElement>(null);
  const hoop = useRef<HTMLDivElement>(null);
  const chip = useRef<HTMLSpanElement>(null);
  const input = useRef<HTMLInputElement>(null);
  const [over, setOver] = useState(false);
  const [swish, setSwish] = useState(0);
  const [note, setNote] = useState("");
  const [burst, setBurst] = useState(0);
  const [pending, setPending] = useState<File | null>(null);
  const [misses, setMisses] = useState(0);
  const cv = useRef<HTMLCanvasElement>(null);
  const api = useRef<{ auto: () => void } | null>(null);
  const shot = useRef(false);
  const pendingRef = useRef<File | null>(null);
  const first = useRef(true);
  const last = useRef<{ x: number; y: number } | null>(null);
  const lock = useRef(0); // clicks before this time never open the file picker (a shot's release / the attach moment)

  const acceptFile = useCallback((f: File | null | undefined, at?: { x: number; y: number }) => {
    if (!f) return;
    const okType = f.type === "application/pdf" || /\.pdf$/i.test(f.name);
    if (!okType) { setNote("That is not a PDF. Paste the text instead, or export your work as a PDF."); return; }
    setNote("");
    last.current = at ?? null;
    pendingRef.current = f; setPending(f); setMisses(0);
  }, []);

  const attachNow = useCallback((viaShot: boolean) => {
    const p = pendingRef.current;
    if (p) { lock.current = Date.now() + 1500; shot.current = viaShot; pendingRef.current = null; setPending(null); onFile(p); }
  }, [onFile]);

  // Fly the chip into the net whenever a new file arrives.
  useEffect(() => {
    if (first.current) { first.current = false; return; }
    if (!file) return;
    if (shot.current) { shot.current = false; return; }
    const z = zone.current, h = hoop.current, c = chip.current;
    if (!z || !h || !c) return;
    const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const zr = z.getBoundingClientRect(), hr = h.getBoundingClientRect();
    const sx = last.current ? last.current.x - zr.left : zr.width * 0.14;
    const sy = last.current ? last.current.y - zr.top : zr.height - 24;
    const ex = hr.left - zr.left + hr.width / 2, ey = hr.top - zr.top + hr.height * 0.46;
    const peak = Math.min(sy, ey) - zr.height * 0.32;
    c.style.opacity = "1";
    if (reduce) { c.style.opacity = "0"; setSwish((n) => n + 1); return; }
    const a = c.animate(
      [
        { transform: `translate(${sx - 14}px,${sy - 14}px) rotate(-12deg) scale(1)`, opacity: 1, offset: 0 },
        { transform: `translate(${(sx + ex) / 2 - 14}px,${peak - 14}px) rotate(160deg) scale(1)`, opacity: 1, offset: 0.55 },
        { transform: `translate(${ex - 14}px,${ey - 14}px) rotate(320deg) scale(0.55)`, opacity: 1, offset: 0.9 },
        { transform: `translate(${ex - 14}px,${ey + 22}px) rotate(340deg) scale(0.4)`, opacity: 0, offset: 1 },
      ],
      { duration: 880, easing: "cubic-bezier(.3,.1,.3,1)", fill: "forwards" }
    );
    const t = window.setTimeout(() => { setSwish((n) => n + 1); setBurst((n) => n + 1); }, 740);
    a.onfinish = () => { c.style.opacity = "0"; };
    return () => { window.clearTimeout(t); a.cancel(); };
  }, [file]);


  // The game: a small physics loop on a canvas that only runs while a file is waiting to be shot.
  useEffect(() => {
    const c = cv.current, z = zone.current, h = hoop.current;
    if (!pending || !c || !z || !h) return;
    const ctx = c.getContext("2d");
    if (!ctx) return;
    let W = 1, H = 1, dpr = 1;
    const fit = () => { const r = z.getBoundingClientRect(); dpr = Math.min(devicePixelRatio || 1, 2); W = r.width; H = r.height; c.width = Math.round(W * dpr); c.height = Math.round(H * dpr); };
    fit();
    const ro = new ResizeObserver(fit); ro.observe(z);
    const R = 15, G = 1500, V = 10.5; // radius, gravity (px/s²), pull→speed
    const MAXPULL = 96;
    const cs = getComputedStyle(z);
    const acc = cs.getPropertyValue("--hu-acc").trim() || "#e8913a";
    const ink = cs.getPropertyValue("--hu-ink").trim() || "#fff";
    const home = () => ({ x: Math.max(40, Math.min(W * 0.16, 90)), y: H - 36 });
    let b = { ...home(), vx: 0, vy: 0 }, state: "rest" | "aim" | "fly" | "done" = "rest";
    let perfect = false, aimAt = { x: 0, y: 0 };
    let pull = { x: 0, y: 0 }, pid = -1, born = 0, bounces = 0, raf = 0, last = 0, done = 0, scored = false, rot = 0;
    const geo = () => {
      const zr = z.getBoundingClientRect(), hr = h.getBoundingClientRect();
      const k = hr.width / 120, ky = hr.height / 150, ox = hr.left - zr.left, oy = hr.top - zr.top;
      return { bx0: ox + 28 * k, bx1: ox + 92 * k, by0: oy + 4 * ky, by1: oy + 52 * ky, rl: ox + 35 * k, rr: ox + 93 * k, ry: oy + 64 * ky, nb: oy + 140 * ky };
    };
    const rimFor = () => { const g = geo(); return { x: (g.rl + g.rr) / 2, y: g.ry }; };
    const launch = (vx: number, vy: number) => { b.vx = vx; b.vy = vy; state = "fly"; born = performance.now(); bounces = 0; scored = false; };
    const autoShot = () => {
      if (state === "fly" || state === "done") return;
      b = { ...home(), vx: 0, vy: 0 };
      const t = rimFor(), dx = t.x - b.x, up = b.y - t.y; // up: how far the rim is above the ball
      let th = (58 * Math.PI) / 180, den = 2 * Math.cos(th) ** 2 * (dx * Math.tan(th) - up);
      if (den <= 1) { th = (74 * Math.PI) / 180; den = Math.max(1, 2 * Math.cos(th) ** 2 * (dx * Math.tan(th) - up)); }
      const v = Math.sqrt((G * dx * dx) / den);
      launch(Math.cos(th) * v, -Math.sin(th) * v);
    };
    api.current = { auto: () => { perfect = true; autoShot(); } };
    const step = (dt: number) => {
      // returns true when the ball has scored on this step
      const g = geo();
      const py = b.y;
      b.vy += G * dt; b.x += b.vx * dt; b.y += b.vy * dt; rot += b.vx * dt * 0.05;
      // rim ends (a perfect shot is already lined up on the centre)
      for (const ex of (perfect ? [] : [g.rl, g.rr])) {
        const dx = b.x - ex, dy = b.y - g.ry, d = Math.hypot(dx, dy), m = R + 3;
        if (d < m && d > 0) { const nx = dx / d, ny = dy / d, dot = b.vx * nx + b.vy * ny; b.x = ex + nx * m; b.y = g.ry + ny * m; if (dot < 0) { b.vx -= 1.55 * dot * nx; b.vy -= 1.55 * dot * ny; } }
      }
      if (!scored && py < g.ry && b.y >= g.ry && b.vy > 0 && b.x > g.rl + 4 && b.x < g.rr - 4) return true;
      // floor and walls
      if (b.y > H - R) { b.y = H - R; b.vy = -b.vy * 0.5; b.vx *= 0.8; bounces++; }
      if (b.x < R) { b.x = R; b.vx = Math.abs(b.vx) * 0.5; }
      if (b.x > W - R) { b.x = W - R; b.vx = -Math.abs(b.vx) * 0.5; }
      return false;
    };
    const ball = (x: number, y: number, a = 1) => {
      ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.globalAlpha = a;
      const g = ctx.createRadialGradient(-5, -6, 2, 0, 0, R + 2); g.addColorStop(0, "rgba(255,255,255,.55)"); g.addColorStop(0.35, acc); g.addColorStop(1, "rgba(0,0,0,.45)");
      ctx.beginPath(); ctx.arc(0, 0, R, 0, 6.3); ctx.fillStyle = acc; ctx.fill(); ctx.fillStyle = g; ctx.fill();
      ctx.strokeStyle = "rgba(20,12,8,.6)"; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.moveTo(-R, 0); ctx.lineTo(R, 0); ctx.moveTo(0, -R); ctx.lineTo(0, R); ctx.arc(-R * 1.15, 0, R * 0.95, -0.9, 0.9); ctx.arc(R * 1.15, 0, R * 0.95, Math.PI - 0.9, Math.PI + 0.9); ctx.stroke();
      ctx.restore();
    };
    const frame = (now: number) => {
      raf = requestAnimationFrame(frame);
      const dt = Math.min(0.033, (now - (last || now)) / 1000); last = now;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
      if (state === "rest" || state === "aim") {
        const hm = home();
        if (state === "rest") { b.x = hm.x; b.y = hm.y + Math.sin(now / 420) * 2.5; }
        if (state === "aim") {
          // a dashed aim line from the ball toward the pointer
          const dx = aimAt.x - hm.x, dy = aimAt.y - hm.y, l = Math.hypot(dx, dy) || 1;
          ctx.strokeStyle = ink; ctx.lineWidth = 2; ctx.setLineDash([5, 7]); ctx.globalAlpha = 0.7;
          ctx.beginPath(); ctx.moveTo(hm.x + (dx / l) * (R + 4), hm.y + (dy / l) * (R + 4)); ctx.lineTo(hm.x + (dx / l) * Math.min(l, 130), hm.y + (dy / l) * Math.min(l, 130)); ctx.stroke();
          ctx.setLineDash([]); ctx.globalAlpha = 1;
        }
        ball(b.x, b.y);
      } else if (state === "fly") {
        if (dt > 0) {
          const n = 3; let sc = false;
          for (let i = 0; i < n && !sc; i++) sc = step(dt / n);
          if (sc) { scored = true; state = "done"; done = now; setSwish((v) => v + 1); setBurst((v) => v + 1); }
        }
        ball(b.x, b.y);
        const out = b.y > H + 60 || (bounces >= 2 && Math.hypot(b.vx, b.vy) < 120) || now - born > 3200;
        if (out && state === "fly") { setMisses((m) => m + 1); state = "rest"; b = { ...home(), vx: 0, vy: 0 }; }
      } else {
        // dropping through the net, then the file is attached
        const g = geo();
        b.vx *= 0.9; b.vy = Math.min(b.vy, 260); b.y += b.vy * dt; b.vy += 600 * dt;
        const k = Math.min(1, (now - done) / 520);
        ball(b.x, Math.min(b.y, g.nb - 6), 1 - k);
        if (k >= 1) { cancelAnimationFrame(raf); attachNow(true); return; }
      }
    };
    raf = requestAnimationFrame(frame);

    const pos = (e: PointerEvent) => { const r = z.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; };
    const down = (e: PointerEvent) => {
      if (state !== "rest") return;
      lock.current = Date.now() + 2500; state = "aim"; pid = e.pointerId; c.setPointerCapture(pid); aimAt = pos(e); e.preventDefault();
    };
    const move = (e: PointerEvent) => {
      if (state === "rest" && e.pointerType === "mouse") { aimAt = pos(e); return; }
      if (state !== "aim" || e.pointerId !== pid) return;
      aimAt = pos(e);
    };
    const up = (e: PointerEvent) => {
      if (state !== "aim" || e.pointerId !== pid) return;
      lock.current = Date.now() + 2500;
      try { c.releasePointerCapture(pid); } catch {}
      aimAt = pos(e);
      const hm = home(); b = { ...hm, vx: 0, vy: 0 };
      const rim = rimFor();
      const thUser = Math.atan2(hm.y - aimAt.y, aimAt.x - hm.x); // up is positive
      const thRim = Math.atan2(hm.y - rim.y, rim.x - hm.x);
      if (Math.abs(thUser - thRim) < (45 * Math.PI) / 180 || Math.hypot(aimAt.x - rim.x, aimAt.y - rim.y) < 90) {
        // anywhere near the basket: power is set for you, and it goes in
        const dx = rim.x - hm.x, upd = hm.y - rim.y;
        let th = Math.min((78 * Math.PI) / 180, Math.max(thUser, thRim + (14 * Math.PI) / 180, (40 * Math.PI) / 180));
        let den = 2 * Math.cos(th) ** 2 * (dx * Math.tan(th) - upd);
        if (den <= 1) { th = (70 * Math.PI) / 180; den = Math.max(1, 2 * Math.cos(th) ** 2 * (dx * Math.tan(th) - upd)); }
        const v = Math.sqrt((G * dx * dx) / den);
        perfect = true; launch(Math.cos(th) * v, -Math.sin(th) * v);
      } else {
        perfect = false; launch(Math.cos(thUser) * 700, -Math.sin(thUser) * 700);
      }
    };
    c.addEventListener("pointerdown", down); c.addEventListener("pointermove", move); c.addEventListener("pointerup", up); c.addEventListener("pointercancel", up);
    return () => { cancelAnimationFrame(raf); ro.disconnect(); api.current = null; c.removeEventListener("pointerdown", down); c.removeEventListener("pointermove", move); c.removeEventListener("pointerup", up); c.removeEventListener("pointercancel", up); };
  }, [pending, attachNow]);

  const onDrop = (e: React.DragEvent) => {
    e.preventDefault();
    setOver(false);
    acceptFile(e.dataTransfer.files?.[0], { x: e.clientX, y: e.clientY });
  };

  const size = file ? (file.size > 1e6 ? (file.size / 1e6).toFixed(1) + " MB" : Math.max(1, Math.round(file.size / 1e3)) + " KB") : "";

  return (
    <div className="hu" data-over={over} data-has={!!file} data-busy={busy}>
      <div className="hu-head">
        <div>
          <b>Upload your work</b>
          <small>Drop a PDF, or take the shot.</small>
        </div>
        <span className="hu-count" aria-live="polite">{file ? "1 attached" : "0 attached"}</span>
      </div>

      <div
        ref={zone}
        className="hu-zone"
        onDragOver={(e) => { e.preventDefault(); setOver(true); }}
        onDragLeave={() => setOver(false)}
        onDrop={onDrop}
        onClick={(e) => {
          // Only an idle zone opens the picker. While a file is waiting to be shot (the release of a shot also
          // fires a click on the canvas) or once it is attached, clicks must not reopen it.
          if (file || pendingRef.current || pending || Date.now() < lock.current) return;
          if (!(e.target as HTMLElement).closest("label,input,canvas,button")) input.current?.click();
        }}
      >
        <input
          ref={input}
          id={id}
          type="file"
          accept={accept}
          className="hu-input"
          onChange={(e) => { acceptFile(e.target.files?.[0], undefined); e.target.value = ""; }}
        />

        <div className="hu-dots" aria-hidden>
          {Array.from({ length: 9 }, (_, i) => <i key={i} style={{ "--i": i } as React.CSSProperties} />)}
        </div>

        {pending && !file ? (
          <div className="hu-aim">
            <b>Aim and shoot</b>
            <small title={pending.name}>Aim at the hoop and tap or release to shoot{misses > 0 ? ` · ${misses} miss${misses > 1 ? "es" : ""}` : ""}</small>
          </div>
        ) : !file ? (
          <label htmlFor={id} className="hu-prompt">
            <Upload className="h-4 w-4" aria-hidden />
            <b>Drop your PDF here</b>
            <small>or choose a file, then take the shot</small>
          </label>
        ) : (
          <div className="hu-file" key={file.name + file.size}>
            <div className="hu-file-top">
              <span className="hu-pdf">PDF</span>
              <b title={file.name}>{file.name}</b>
              <button type="button" className="hu-x" onClick={() => onFile(null)} aria-label="Remove the file" disabled={busy}><X className="h-3.5 w-3.5" aria-hidden /></button>
            </div>
            <div className="hu-bar" role="progressbar" aria-label={busy ? "Checking your work" : "File attached"} aria-valuemin={0} aria-valuemax={100} aria-valuenow={busy ? undefined : 100}>
              <i />
            </div>
            <div className="hu-file-foot">
              <span>{busy ? "Checking your work..." : <><Check className="inline h-3 w-3" aria-hidden /> File attached</>}</span>
              <span>{size}</span>
            </div>
          </div>
        )}

        <div ref={hoop} className="hu-hoop" aria-hidden>
          <svg viewBox="0 0 120 150" width="100%" height="100%" fill="none" strokeLinecap="round" strokeLinejoin="round">
            <rect x="28" y="4" width="64" height="48" rx="5" className="hu-board" strokeWidth="2.5" />
            <rect x="48" y="24" width="24" height="18" rx="2" className="hu-board" strokeWidth="2" />
            <g key={swish} className="hu-net" data-s={swish > 0} strokeWidth="1.4">
              <path d="M36 66 46 140M50 68 54 140M64 68 64 140M78 68 74 140M92 66 82 140" />
              <path d="M39 84H89M42 102H86M45 120H83" />
            </g>
            <ellipse cx="64" cy="64" rx="29" ry="7" className="hu-rim" strokeWidth="4" />
          </svg>
        </div>

        {pending && !file && <canvas ref={cv} className="hu-canvas" aria-label="Basketball. Drag back from the ball and release to shoot." />}
        <span ref={chip} className="hu-chip" aria-hidden><FileText className="h-4 w-4" /></span>
        <span className="hu-burst" key={burst} data-on={burst > 0} aria-hidden>
          {Array.from({ length: 10 }, (_, i) => <i key={i} style={{ "--a": `${i * 36}deg` } as React.CSSProperties} />)}
        </span>
      </div>
      {pending && !file && (
        <div className="hu-actions">
          <button type="button" className="hu-ghost" onClick={() => api.current?.auto()}>{misses >= 2 ? "Need a hand? Auto-aim" : "Auto-aim"}</button>
          <button type="button" className="hu-ghost" onClick={() => attachNow(false)}>Attach without shooting</button>
          <button type="button" className="hu-ghost" onClick={() => { pendingRef.current = null; setPending(null); }}>Cancel</button>
        </div>
      )}
      <p className="hu-note" role="status">{note}</p>
    </div>
  );
}
