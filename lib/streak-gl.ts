/**
 * The streak: one continuous curtain of hundreds of fine luminous filaments. It sweeps in from the top right, folds
 * back on itself in one bright pinch near the top of the page, then flows on down the whole page in a long S.
 * The geometry lives in page coordinates and is built once on the CPU; every frame the GPU only slides it by the
 * scroll offset and ripples it, so it costs almost nothing. Plain WebGL1, no dependencies, no CPU work per frame.
 */
import { readPalette, onPaletteChange, mixRGB, type RGB } from "@/lib/palette-colors";

export interface StreakHandle { destroy(): void; setEnabled(on: boolean): void; }

/* The twist at the bright point. Half-turns must stay an odd whole number so a knot lands on the bright point. */
const TWIST_HALF_TURNS = 3; // number of knots: 1, 3, 5
const TWIST_SPAN = 0.23; // how far the knots spread along the streak (fraction of the streak's base width)
const TWIST_DEPTH = 0.28; // how fat each knot stays: 0 pinches to a line, 1 is a round rope

const VS = `
attribute vec2 aBase; attribute vec2 aNorm; attribute vec4 aP; attribute vec2 aOA; attribute float aB;
uniform vec2 uView; uniform float uScroll; uniform float uTime; uniform float uHalf;
varying float vSide; varying float vS; varying float vB; varying float vX; varying float vSoft;
void main(){
  float wob = sin(aP.x*38.0 + uTime*0.45*(0.55+0.45*fract(aP.z*3.1)) + aP.z*6.2831) * aOA.y;
  float soft = 0.0;
  vec2 p = aBase + aNorm*((aOA.x + wob)*(1.0+soft*0.8) + aP.w*uHalf*(1.0+soft*1.4));
  vec2 s = vec2(p.x, p.y - uScroll);
  gl_Position = vec4(s.x/uView.x*2.0-1.0, 1.0 - s.y/uView.y*2.0, 0.0, 1.0);
  vSide = aP.w; vS = aP.y; vB = aB; vX = aP.x; vSoft = soft;
}`;
const FS = `
precision mediump float;
uniform vec3 uC1; uniform vec3 uC2; uniform vec3 uC3; uniform float uAlpha; uniform float uDark; uniform float uFront; uniform float uSoftGain;
varying float vSide; varying float vS; varying float vB; varying float vX; varying float vSoft;
void main(){
  float e = 1.0 - vSide*vSide;
  vec3 col = mix(uC1, uC2, smoothstep(-1.0, 0.05, vS));
  col = mix(col, uC3, smoothstep(0.1, 1.0, vS));
  col = mix(col, vec3(1.0), pow(vB, 4.0) * 0.15 * uDark);
  float rv = 1.0 - smoothstep(uFront - 0.22, uFront, vX);
  col = mix(col, vec3(1.0), (1.0 - smoothstep(0.0, 0.12, uFront - vX)) * 0.5 * uDark * step(vX, uFront));
  col = mix(col, uC3, vSoft*0.45);
  float a = uAlpha * vB * (1.0 - 0.5*abs(vS)) * e * rv * mix(1.0, uSoftGain, vSoft);
  gl_FragColor = vec4(col * a, a);
}`;
const GVS = `
attribute vec2 aQ; uniform vec2 uView; uniform vec2 uC; uniform float uScroll; uniform float uR; varying vec2 vQ;
void main(){ vec2 p = uC + aQ*uR*2.2; p.y -= uScroll; gl_Position = vec4(p.x/uView.x*2.0-1.0, 1.0-p.y/uView.y*2.0, 0.0, 1.0); vQ = aQ; }`;
const GFS = `
precision mediump float; uniform vec3 uC1; uniform vec3 uC2; uniform float uI; varying vec2 vQ;
void main(){ float d = length(vQ*vec2(0.62,1.0)*2.2); float edge = 1.0 - smoothstep(0.5, 1.0, length(vQ)); edge = edge*edge; float g = (exp(-d*d*3.0)*0.6 + exp(-d*d*10.0)*0.28) * edge; vec3 c = mix(uC1,uC2,0.6); float a = g*uI; gl_FragColor = vec4(mix(c, vec3(1.0), exp(-d*d*12.0)*0.22)*a, a); }`;

function compile(gl: WebGLRenderingContext, vs: string, fs: string) {
  const mk = (t: number, src: string) => { const s = gl.createShader(t)!; gl.shaderSource(s, src); gl.compileShader(s); return s; };
  const p = gl.createProgram()!;
  gl.attachShader(p, mk(gl.VERTEX_SHADER, vs)); gl.attachShader(p, mk(gl.FRAGMENT_SHADER, fs));
  gl.linkProgram(p);
  return p;
}

function rnd(seed: number) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }

/** Catmull-Rom through the control points, resampled to even spacing. */
function samplePath(pts: [number, number][], step: number) {
  const dense: [number, number][] = [];
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
    for (let k = 0; k < 24; k++) {
      const t = k / 24, t2 = t * t, t3 = t2 * t;
      dense.push([
        0.5 * (2 * p1[0] + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
        0.5 * (2 * p1[1] + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3),
      ]);
    }
  }
  dense.push(pts[pts.length - 1]);
  const out: [number, number][] = [dense[0]];
  let acc = 0;
  for (let i = 1; i < dense.length; i++) {
    const dx = dense[i][0] - dense[i - 1][0], dy = dense[i][1] - dense[i - 1][1];
    acc += Math.hypot(dx, dy);
    if (acc >= step) { out.push(dense[i]); acc = 0; }
  }
  return out;
}

/**
 * Phone version: a calm ribbon of fine filaments that enters at the top-right corner, flows down the screen in one
 * soft S and leaves at the bottom right. Plain 2D canvas (no WebGL, no heavy geometry), it drifts a little with the
 * scroll and redraws on every scroll frame so it never lags behind the finger.
 */
function startPhoneStreak(canvas: HTMLCanvasElement, opts: { intensity: number; reduce: boolean }): StreakHandle | null {
  const ctx = canvas.getContext("2d");
  if (!ctx) return null;
  let pal = readPalette();
  let W = 1, H = 1, dpr = 1, on = true, raf = 0, pend = 0, alive = true, last = 0;
  const t0 = performance.now();
  const N = 34;
  const phase = Array.from({ length: N }, (_, i) => Math.sin(i * 12.9898) * 0.5 + 0.5);

  const size = () => {
    W = innerWidth; H = innerHeight;
    dpr = Math.min(devicePixelRatio || 1, 2);
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    canvas.style.width = W + "px"; canvas.style.height = H + "px";
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  };
  const catmull = (pts: [number, number][], u: number): [number, number] => {
    const n = pts.length - 1, f = Math.min(n - 1e-6, Math.max(0, u * n)), i = Math.floor(f), t = f - i;
    const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(n, i + 2)];
    const c = (a: number, b: number, c2: number, d: number) => 0.5 * (2 * b + (-a + c2) * t + (2 * a - 5 * b + 4 * c2 - d) * t * t + (-a + 3 * b - 3 * c2 + d) * t * t * t);
    return [c(p0[0], p1[0], p2[0], p3[0]), c(p0[1], p1[1], p2[1], p3[1])];
  };

  const draw = (now: number) => {
    const T = (now - t0) / 1000;
    ctx.clearRect(0, 0, W, H);
    const dark = pal.dark;
    const sy = -(window.scrollY * 0.22) % (H * 3); // gentle parallax: moves with the page but slower
    const mid: [number, number][] = [
      [W * 1.08, -H * 0.06], [W * 0.92, H * 0.06], [W * 0.74, H * 0.2], [W * 0.56, H * 0.38],
      [W * 0.5, H * 0.58], [W * 0.62, H * 0.78], [W * 0.84, H * 0.96], [W * 1.05, H * 1.12],
    ];
    ctx.globalCompositeOperation = dark ? "lighter" : "source-over";
    const k = opts.intensity * (dark ? 1 : 0.8);
    const reveal = opts.reduce ? 1 : Math.min(1, T / 1.6);
    for (let j = 0; j < N; j++) {
      const o = (j / (N - 1)) * 2 - 1;
      const col = j % 3 === 0 ? pal.a3 : j % 3 === 1 ? pal.a : pal.a2;
      ctx.beginPath();
      const steps = 34;
      for (let s2 = 0; s2 <= steps; s2++) {
        const u = (s2 / steps) * reveal;
        const [x, y] = catmull(mid, u);
        const [x2, y2] = catmull(mid, Math.min(1, u + 0.01));
        let nx = -(y2 - y), ny = x2 - x; const nl = Math.hypot(nx, ny) || 1; nx /= nl; ny /= nl;
        // narrow at the corner, widening as it flows, a slow ripple along it
        const spread = (0.012 + 0.2 * Math.pow(u, 0.9)) * W;
        const rip = Math.sin(u * 9 + T * 0.5 + phase[j] * 6.28) * (0.012 + 0.03 * u) * W;
        const px = x + nx * (o * spread + rip), py = y + ny * (o * spread + rip) + sy * (0.3 + u * 0.7);
        if (s2 === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      const a = (dark ? 0.34 : 0.3) * k * (1 - Math.abs(o) * 0.55) * (0.55 + phase[j] * 0.6);
      ctx.strokeStyle = `rgba(${col[0]},${col[1]},${col[2]},${a * 0.18})`; // soft halo under the thin line
      ctx.lineWidth = 5;
      ctx.stroke();
      ctx.strokeStyle = `rgba(${col[0]},${col[1]},${col[2]},${a})`;
      ctx.lineWidth = 1.2;
      ctx.stroke();
    }
    // soft glow in the corner the streak comes from
    const g = ctx.createRadialGradient(W * 1.02, 0, 0, W * 1.02, 0, W * 0.7);
    g.addColorStop(0, `rgba(${pal.a3[0]},${pal.a3[1]},${pal.a3[2]},${(dark ? 0.22 : 0.12) * k})`);
    g.addColorStop(1, `rgba(${pal.a3[0]},${pal.a3[1]},${pal.a3[2]},0)`);
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  };

  const frame = (now: number) => {
    raf = requestAnimationFrame(frame);
    if (now - last < 60 || document.hidden || !on) return; // ~16 fps drift is plenty
    last = now; draw(now);
  };
  const onScroll = () => {
    if (pend || !on) return;
    pend = requestAnimationFrame(() => { pend = 0; if (!document.hidden) draw(performance.now()); });
  };
  const onResize = () => { size(); draw(performance.now()); };
  const offPal = onPaletteChange(() => { pal = readPalette(); draw(performance.now()); });
  size(); draw(performance.now());
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onResize);
  if (!opts.reduce) raf = requestAnimationFrame(frame);

  return {
    destroy() { alive = false; cancelAnimationFrame(raf); cancelAnimationFrame(pend); offPal(); window.removeEventListener("scroll", onScroll); window.removeEventListener("resize", onResize); void alive; },
    setEnabled(v: boolean) { on = v; if (!v) ctx.clearRect(0, 0, W, H); else draw(performance.now()); },
  };
}

export function startStreak(canvas: HTMLCanvasElement, opts: { intensity: number; phone: boolean; reduce: boolean }): StreakHandle | null {
  if (opts.phone) return startPhoneStreak(canvas, opts);
  const gl = canvas.getContext("webgl", { alpha: true, premultipliedAlpha: true, antialias: false, powerPreference: "low-power" });
  if (!gl) return null;
  const prog = compile(gl, VS, FS), gprog = compile(gl, GVS, GFS);
  const loc = (n: string) => gl.getAttribLocation(prog, n);
  const uni = (p: WebGLProgram, n: string) => gl.getUniformLocation(p, n);
  const U = { view: uni(prog, "uView"), scroll: uni(prog, "uScroll"), time: uni(prog, "uTime"), half: uni(prog, "uHalf"), c1: uni(prog, "uC1"), c2: uni(prog, "uC2"), c3: uni(prog, "uC3"), alpha: uni(prog, "uAlpha"), front: uni(prog, "uFront"), sg: uni(prog, "uSoftGain"), dark: uni(prog, "uDark") };
  const G = { view: uni(gprog, "uView"), c: uni(gprog, "uC"), scroll: uni(gprog, "uScroll"), r: uni(gprog, "uR"), c1: uni(gprog, "uC1"), c2: uni(gprog, "uC2"), i: uni(gprog, "uI") };

  const vbuf = gl.createBuffer()!, ibuf = gl.createBuffer()!, qbuf = gl.createBuffer()!;
  gl.bindBuffer(gl.ARRAY_BUFFER, qbuf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);

  let totalLen = 1, W = 1, H = 1, dpr = 1, docH = 1, indexCount = 0, apex: [number, number] = [0, 0], apexR = 100;
  let pal = readPalette();
  let on = true, raf = 0, last = 0, scrollY = 0, alive = true, t0 = performance.now();

  const build = () => {
    W = innerWidth; H = innerHeight;
    docH = Math.max(document.documentElement.scrollHeight, H);
    const portrait = W < 720 && H > W * 1.05;
    const H0 = portrait ? Math.max(480, H) : Math.max(560, Math.min(H, 900));
    const bx = (f: number) => f * W;
    // the hero: sweep in from the top right CORNER, one pinch, then away to the lower right.
    // On a tall phone screen the same wide-screen curve would start off to the side and cross mid-screen,
    // so portrait gets its own path: it enters at the corner, arcs to the left edge and leaves bottom right.
    const ctrl: [number, number][] = portrait
      ? [
          [bx(1.04), -0.03 * H0], [bx(0.98), 0.02 * H0], [bx(0.88), 0.12 * H0], [bx(0.72), 0.26 * H0],
          [bx(0.54), 0.42 * H0], [bx(0.44), 0.58 * H0], [bx(0.52), 0.76 * H0], [bx(0.74), 0.9 * H0], [bx(0.95), 1.03 * H0],
        ]
      : [
          [bx(1.15), -0.15 * H0], [bx(0.95), 0.05 * H0], [bx(0.74), 0.25 * H0], [bx(0.55), 0.42 * H0],
          [bx(0.4), 0.6 * H0], [bx(0.33), 0.8 * H0], [bx(0.4), 1.0 * H0], [bx(0.58), 1.14 * H0], [bx(0.8), 1.24 * H0], [bx(0.95), 1.4 * H0],
        ];
    const turns = portrait ? 1 : TWIST_HALF_TURNS; // phone: a single cross at the corner, no knotted rope down the screen
    const apexIdx = portrait ? 1 : 5; // phone: the bright point sits in the top-right corner, the curtain fans out from it
    apex = ctrl[apexIdx];
    // then it flows on down the page in a long, gentle S
    let y = ctrl[ctrl.length - 1][1], k = 0;
    while (y < docH + 400) {
      y += H0 * 0.62;
      k++;
      ctrl.push([bx(0.78 + 0.17 * Math.sin(k * 1.15 + 0.4) * (k % 2 ? 1 : 0.8)), y]);
    }
    const len0 = 9000;
    const step = Math.max(opts.phone ? 24 : 18, (docH * 1.3) / (opts.phone ? 200 : 260));
    const raw = samplePath(ctrl, step);
    const coarse = raw.map((q, i) => { let sx = 0, sy = 0, n = 0; for (let j = Math.max(0, i - 9); j <= Math.min(raw.length - 1, i + 9); j++) { sx += raw[j][0]; sy += raw[j][1]; n++; } return [sx / n, sy / n] as [number, number]; });
    const base = portrait ? Math.min(W * 1.05, 420) : Math.min(W, 1400);
    // the twist spreads over this arc length either side of the bright point
    const twistSpan = base * TWIST_SPAN;
    // the twisted stretch needs much finer steps than the long tail, or its crossings come out faceted
    const path: [number, number][] = [];
    coarse.forEach((q, i) => {
      path.push(q);
      const n = coarse[i + 1];
      if (!n || Math.hypot(q[0] - apex[0], q[1] - apex[1]) > twistSpan * 3) return;
      const sub = Math.ceil(Math.hypot(n[0] - q[0], n[1] - q[1]) / (base / 100));
      for (let f = 1; f < sub; f++) path.push([q[0] + ((n[0] - q[0]) * f) / sub, q[1] + ((n[1] - q[1]) * f) / sub]);
    });
    const M = path.length;
    const cum: number[] = [0];
    for (let i = 1; i < M; i++) cum.push(cum[i - 1] + Math.hypot(path[i][0] - path[i - 1][0], path[i][1] - path[i - 1][1]));
    totalLen = cum[M - 1] / 4000;
    // nearest sample to the apex, for the bright pinch
    let ai = 0, ad = Infinity;
    path.forEach((p, i) => { const d = (p[0] - apex[0]) ** 2 + (p[1] - apex[1]) ** 2; if (d < ad) { ad = d; ai = i; } });
    apex = path[ai]; // the glow sits exactly on the streak's own bright point
    const N = opts.phone ? 44 : 100;
    const r = rnd(5);
    const floats: number[] = [];
    const idx: number[] = [];
    const sCoord: number[] = [];
    for (let j = 0; j < N; j++) { const u = (j / (N - 1)) * 2 - 1; sCoord.push(Math.sign(u) * Math.pow(Math.abs(u), 1.25) + (r() - 0.5) * 0.06); }
    const phase: number[] = sCoord.map(() => r());
    const gain: number[] = sCoord.map(() => 0.25 + Math.pow(r(), 2) * 1.2);
    apexR = base * 0.065;
    for (let j = 0; j < N; j++) {
      const s = sCoord[j];
      for (let i = 0; i < M; i++) {
        const p = path[i], a = path[Math.max(0, i - 16)], b = path[Math.min(M - 1, i + 16)];
        let tx = b[0] - a[0], ty = b[1] - a[1];
        const tl = Math.hypot(tx, ty) || 1; tx /= tl; ty /= tl;
        const nx = -ty, ny = tx;
        const t = cum[i] / cum[M - 1];
        const d = (cum[i] - cum[ai]) / Math.max(1, cum[M - 1] * 0.045);
        // the curtain turns like a wrung ribbon: filaments cross at each knot, one of them on the bright point.
        // It settles to no rotation past the last knot, so the long tail down the page is unchanged.
        const x = (cum[i] - cum[ai]) / twistSpan;
        const c = Math.cosh(x);
        const twist = turns * Math.PI * 0.5 * (Math.tanh(x) - 1) + ((phase[j] - 0.5) * 0.5) / (c * c);
        const cosT = Math.cos(twist), sinT = Math.sin(twist);
        const across = s * cosT + Math.sqrt(Math.max(0, 1 - s * s)) * (j % 2 ? 1 : -1) * TWIST_DEPTH * sinT;
        const knot = 0.5 + 0.5 * Math.abs(cosT); // filaments bunch up at a knot: dim each one so it glows rather than clips
        // half-width of the curtain: narrow at the pinch, wide on the arms and along the tail
        const w = base * (0.05 + 0.095 * (1 - Math.exp(-d * d * 0.1)));
        const fade = 1 - Math.min(1, Math.max(0, (t - 0.86) / 0.14));
        const bright = (0.3 + 0.32 * Math.exp(-d * d * 1.1)) * fade * gain[j] * knot;
        for (const side of [-1, 1]) {
          floats.push(p[0], p[1], nx, ny, cum[i] / 4000, s, phase[j], side, across * w, w * 0.2 * (1 - Math.exp(-d * d * 0.2)), bright);
        }
        if (i < M - 1) {
          const v = (j * M + i) * 2;
          idx.push(v, v + 1, v + 2, v + 1, v + 3, v + 2);
        }
      }
    }
    gl.bindBuffer(gl.ARRAY_BUFFER, vbuf);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(floats), gl.STATIC_DRAW);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ibuf);
    const need32 = floats.length / 11 > 65000;
    if (need32 && !gl.getExtension("OES_element_index_uint")) { indexCount = 0; return; }
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, need32 ? new Uint32Array(idx) : new Uint16Array(idx), gl.STATIC_DRAW);
    (build as unknown as { u32: boolean }).u32 = need32;
    indexCount = idx.length;
    dpr = document.documentElement.getAttribute("data-lite") === "on" ? 0.75 : Math.min(window.devicePixelRatio || 1, opts.phone ? 1 : 1.25);
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    canvas.style.width = W + "px"; canvas.style.height = H + "px";
    gl.viewport(0, 0, canvas.width, canvas.height);
  };

  const bindStrip = () => {
    gl.useProgram(prog);
    gl.bindBuffer(gl.ARRAY_BUFFER, vbuf);
    const S = 11 * 4;
    const set = (n: string, size: number, off: number) => { const l = loc(n); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, size, gl.FLOAT, false, S, off * 4); };
    set("aBase", 2, 0); set("aNorm", 2, 2); set("aP", 4, 4); set("aOA", 2, 8); set("aB", 1, 10);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ibuf);
  };

  const col = (c: RGB): [number, number, number] => [c[0] / 255, c[1] / 255, c[2] / 255];

  const draw = (now: number) => {
    gl.clearColor(0, 0, 0, 0);
    gl.clear(gl.COLOR_BUFFER_BIT);
    if (!indexCount) return;
    const dark = pal.dark;
    const c1 = dark ? pal.a2 : mixRGB(pal.a2, pal.ink, 0.35), c2 = dark ? pal.a : mixRGB(pal.a, pal.ink, 0.3), c3 = dark ? mixRGB(pal.a3, pal.a2, 0.4) : mixRGB(pal.a3, pal.ink, 0.35);
    const k = opts.intensity * (dark ? 1 : 0.85);
    gl.enable(gl.BLEND);
    gl.blendFunc(dark ? gl.ONE : gl.ONE, dark ? gl.ONE : gl.ONE_MINUS_SRC_ALPHA);
    // soft pinch glow
    gl.useProgram(gprog);
    gl.bindBuffer(gl.ARRAY_BUFFER, qbuf);
    const q = gl.getAttribLocation(gprog, "aQ"); gl.enableVertexAttribArray(q); gl.vertexAttribPointer(q, 2, gl.FLOAT, false, 0, 0);
    gl.uniform2f(G.view, W, H); gl.uniform2f(G.c, apex[0], apex[1]); gl.uniform1f(G.scroll, scrollY); gl.uniform1f(G.r, apexR);
    gl.uniform3fv(G.c1, col(c1)); gl.uniform3fv(G.c2, col(c2)); gl.uniform1f(G.i, (dark ? 0.9 : 0.35) * opts.intensity * Math.min(1, (now - t0) / 1300));
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    gl.disableVertexAttribArray(q);
    // filaments: a wide soft pass, then a thin bright core
    bindStrip();
    gl.uniform2f(U.view, W, H); gl.uniform1f(U.scroll, scrollY); gl.uniform1f(U.time, (now - t0) / 1000);
    gl.uniform1f(U.front, opts.reduce ? 99 : Math.min(totalLen + 0.4, -0.15 + ((now - t0 - 150) / 1000) * 0.55 + Math.pow(Math.max(0, (now - t0 - 150) / 1000), 1.5) * 0.12));
    gl.uniform3fv(U.c1, col(c1)); gl.uniform3fv(U.c2, col(c2)); gl.uniform3fv(U.c3, col(c3)); gl.uniform1f(U.dark, dark ? 1 : 0);
    const type = (build as unknown as { u32: boolean }).u32 ? gl.UNSIGNED_INT : gl.UNSIGNED_SHORT;
    gl.uniform1f(U.sg, 3.2); gl.uniform1f(U.half, 16); gl.uniform1f(U.alpha, 0.05 * k);
    gl.drawElements(gl.TRIANGLES, indexCount, type, 0);
    gl.uniform1f(U.half, 6); gl.uniform1f(U.alpha, 0.07 * k);
    gl.drawElements(gl.TRIANGLES, indexCount, type, 0);
    gl.uniform1f(U.sg, 0.3); gl.uniform1f(U.half, 0.9); gl.uniform1f(U.alpha, 0.2 * k);
    gl.drawElements(gl.TRIANGLES, indexCount, type, 0);
  };

  /* Pacing: the beam only needs to look alive, not to run at screen speed. Slow devices draw ~15 times a second,
     everything backs off further after a few idle seconds, and if a frame ever costs too much the gap grows by itself. */
  const lite = typeof document !== "undefined" && document.documentElement.getAttribute("data-lite") === "on";
  let gap = lite ? 66 : opts.phone ? 50 : 33, cost = 0, lastInput = performance.now(), lastY = -1;
  const poke = () => { lastInput = performance.now(); };
  window.addEventListener("pointermove", poke, { passive: true });
  window.addEventListener("scroll", poke, { passive: true });
  const frame = (now: number) => {
    raf = requestAnimationFrame(frame);
    const idle = now - lastInput > 5000;
    if (now - last < (idle ? Math.max(gap, 125) : gap)) return;
    last = now;
    if (document.hidden || !on) return;
    scrollY = window.scrollY;
    const t1 = performance.now();
    draw(now);
    cost = cost * 0.9 + (performance.now() - t1) * 0.1; // moving average of what a frame costs
    if (cost > 12 && gap < 130) gap = Math.min(130, Math.round(gap * 1.25));
    lastY = scrollY;
  };
  const kick = () => { if (!raf && !opts.reduce) raf = requestAnimationFrame(frame); };
  const stop = () => { cancelAnimationFrame(raf); raf = 0; };

  let rt = 0;
  const rebuild = () => { window.clearTimeout(rt); rt = window.setTimeout(() => { if (!alive) return; build(); draw(performance.now()); }, 300); };
  const refit = () => { // phone URL-bar show/hide changes only the height: refit the canvas, keep the geometry
    H = innerHeight;
    canvas.height = Math.round(H * dpr); canvas.style.height = H + "px";
    gl.viewport(0, 0, canvas.width, canvas.height);
    draw(performance.now());
  };
  const onResize = () => { if (innerWidth !== W) rebuild(); else if (innerHeight !== H) refit(); };
  let lastDoc = 0;
  const poll = window.setInterval(() => { // pages grow as content loads
    const h = document.documentElement.scrollHeight;
    if (Math.abs(h - lastDoc) > 160 || innerWidth !== W) { lastDoc = h; rebuild(); }
  }, 1200);
  let pend = 0;
  const onScrollStill = () => { // follow the finger every frame so the streak moves with the page, never behind it
    if (pend || !on) return;
    pend = requestAnimationFrame(() => { pend = 0; if (document.hidden) return; scrollY = window.scrollY; draw(performance.now()); });
  };
  const offPal = onPaletteChange(() => { pal = readPalette(); if (opts.reduce) draw(performance.now()); });
  window.addEventListener("resize", onResize);
  window.addEventListener("scroll", onScrollStill, { passive: true });
  build(); lastDoc = document.documentElement.scrollHeight; scrollY = window.scrollY;
  draw(performance.now());
  kick();

  return {
    destroy() {
      alive = false; stop(); window.clearTimeout(rt); window.clearInterval(poll); offPal();
      window.removeEventListener("resize", onResize); window.removeEventListener("pointermove", poke); window.removeEventListener("scroll", poke); window.removeEventListener("scroll", onScrollStill); cancelAnimationFrame(pend);
      // only when the canvas has really left the page: Strict Mode's trial unmount reuses it, and a lost context can't come back
      if (!canvas.isConnected) gl.getExtension("WEBGL_lose_context")?.loseContext();
    },
    setEnabled(v: boolean) { on = v; if (v) { if (opts.reduce) draw(performance.now()); else kick(); } else stop(); },
  };
}
