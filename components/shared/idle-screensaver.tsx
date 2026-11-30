"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { usePathname } from "next/navigation";
import { Mascot } from "@/components/shared/mascot";
import { cn } from "@/lib/utils";

/** Minutes of no input before Atlas falls asleep. */
const IDLE_MS = 5 * 60 * 1000;
/** Pages where a sleeping screen would hide a running timer. */
const NEVER_SLEEP = [/\/practice-test/, /\/mock-exams/, /\/diagnostic/];

function themeRgb(name: string, fallback: [number, number, number]): [number, number, number] {
  const v = getComputedStyle(document.documentElement).getPropertyValue(name).trim().split(/\s+/).map(Number);
  return v.length >= 3 && v.every((n) => Number.isFinite(n)) ? [v[0], v[1], v[2]] : fallback;
}

/**
 * The Atlas streak, slowed right down: glowing filaments pinch to one bright point in the middle of the screen
 * and fan out on both sides, rippling gently. Colours come from the active theme.
 */
function startStreak(canvas: HTMLCanvasElement, reduced: boolean) {
  const ctx = canvas.getContext("2d");
  if (!ctx) return () => {};
  const bg = themeRgb("--color-bg", [11, 21, 18]);
  const ac = themeRgb("--color-accent", [76, 118, 98]);
  const tx = themeRgb("--color-text-primary", [236, 231, 218]);
  const dark = bg[0] + bg[1] + bg[2] < 380;
  // on a dark theme the lines glow (added light); on a light theme they are drawn as soft ink
  const line = dark ? [0, 1, 2].map((i) => Math.round(ac[i] * 0.55 + tx[i] * 0.45)) : ac;
  const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
  let W = 0, H = 0;
  const size = () => {
    W = window.innerWidth; H = window.innerHeight;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  };
  size();
  window.addEventListener("resize", size);

  const N = W < 700 ? 38 : 64;
  const draw = (t: number) => {
    const cx = W / 2, cy = H / 2;
    ctx.globalCompositeOperation = "source-over";
    ctx.clearRect(0, 0, W, H); // transparent: the page shows through the frosted overlay
    ctx.globalCompositeOperation = dark ? "lighter" : "source-over";
    const fan = Math.min(H * 0.34, W * 0.28);
    for (let k = 0; k < N; k++) {
      const o = (k / (N - 1)) * 2 - 1; // -1..1 across the bundle
      const alpha = (dark ? 0.2 : 0.16) * (1 - Math.abs(o) * 0.55);
      ctx.beginPath();
      for (let x = 0; x <= W; x += 14) {
        const d = (x - cx) / (W / 2); // -1..1
        const spread = Math.pow(Math.abs(d), 0.9);
        const wave = Math.sin(d * 3.2 + t * 0.00055 + k * 0.22) * 0.5 + Math.sin(d * 5.1 - t * 0.0004 + k * 0.4) * 0.25;
        const y = cy + (o * fan + wave * fan * 0.35) * spread + Math.sin(t * 0.0004 + o * 2) * 6 * (1 - spread);
        if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = `rgba(${line[0]},${line[1]},${line[2]},${alpha})`;
      ctx.lineWidth = 1.2;
      ctx.stroke();
    }
    // the bright point the filaments leave from
    const g = ctx.createRadialGradient(cx, cy, 0, cx, cy, Math.max(W, H) * 0.22);
    const pulse = 0.85 + Math.sin(t * 0.0012) * 0.15;
    g.addColorStop(0, `rgba(${line[0]},${line[1]},${line[2]},${(dark ? 0.32 : 0.2) * pulse})`);
    g.addColorStop(1, `rgba(${line[0]},${line[1]},${line[2]},0)`);
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);
  };

  let raf = 0, last = 0;
  const frame = (t: number) => {
    raf = requestAnimationFrame(frame);
    if (t - last < 33) return;
    last = t;
    draw(t);
  };
  if (reduced) draw(0); else raf = requestAnimationFrame(frame);
  return () => { cancelAnimationFrame(raf); window.removeEventListener("resize", size); };
}

/**
 * Liquid screensaver: a real-time fluid simulation (stable fluids on the GPU). Moving the cursor stirs coloured ink through
 * water; with no input, three slow "currents" keep it moving by themselves. Colours come from the active theme and a
 * glassy highlight is lit from the dye's own height. Returns null when WebGL2 float rendering is not available, so the
 * caller can fall back to the filament streak.
 */
function startFluid(canvas: HTMLCanvasElement, reduced: boolean): (() => void) | null {
  const gl = canvas.getContext("webgl2", { alpha: false, antialias: false, depth: false, stencil: false, powerPreference: "high-performance" });
  if (!gl) return null;
  if (!gl.getExtension("EXT_color_buffer_float") && !gl.getExtension("EXT_color_buffer_half_float")) return null;

  const bg = themeRgb("--color-bg", [11, 21, 18]).map((n) => n / 255);
  const ac = themeRgb("--color-accent", [76, 118, 98]).map((n) => n / 255);
  const tx = themeRgb("--color-text-primary", [236, 231, 218]).map((n) => n / 255);
  const dark = bg[0] + bg[1] + bg[2] < 1.5;
  const lite = (navigator.hardwareConcurrency || 8) <= 4 || window.innerWidth < 700;
  const SIM = lite ? 96 : 128, DYE = lite ? 384 : 640, ITER = lite ? 14 : 20;
  const mixc = (a: number[], b: number[], t: number) => a.map((v, i) => v + (b[i] - v) * t);
  // three ink colours drawn from the theme; splats blend between them over time
  const hi = mixc(ac, tx, dark ? 0.45 : 0.1);
  const inks = [hi, mixc(hi, tx, 0.6), mixc(ac, [1, 0.78, 0.5], dark ? 0.55 : 0.2)];

  const VS = `#version 300 es
  precision highp float; uniform vec2 texel; out vec2 vUv, vL, vR, vT, vB;
  void main(){ vec2 p = vec2(float((gl_VertexID<<1)&2), float(gl_VertexID&2)); vUv=p; vL=p-vec2(texel.x,0.); vR=p+vec2(texel.x,0.); vT=p+vec2(0.,texel.y); vB=p-vec2(0.,texel.y); gl_Position=vec4(p*2.-1.,0.,1.); }`;
  const FS = (body: string) => `#version 300 es
  precision highp float; precision highp sampler2D; in vec2 vUv, vL, vR, vT, vB; out vec4 o; ${body}`;

  const compile = (type: number, src: string) => { const s = gl.createShader(type)!; gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s) || "shader"); return s; };
  const vs = compile(gl.VERTEX_SHADER, VS);
  const programs: WebGLProgram[] = [];
  const make = (body: string) => {
    const p = gl.createProgram()!; gl.attachShader(p, vs); gl.attachShader(p, compile(gl.FRAGMENT_SHADER, FS(body))); gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p) || "link");
    programs.push(p);
    const cache: Record<string, WebGLUniformLocation | null> = {};
    return { p, u: (n: string) => (n in cache ? cache[n] : (cache[n] = gl.getUniformLocation(p, n))) };
  };

  type Prog = ReturnType<typeof make>;
  let pSplat: Prog, pAdv: Prog, pDiv: Prog, pCurl: Prog, pVort: Prog, pPress: Prog, pGrad: Prog, pClear: Prog, pShow: Prog;
  try {
    pSplat = make(`uniform sampler2D uTarget; uniform float aspect, radius; uniform vec3 color; uniform vec2 point;
      void main(){ vec2 p=vUv-point; p.x*=aspect; o=vec4(texture(uTarget,vUv).xyz+exp(-dot(p,p)/radius)*color,1.); }`);
    pAdv = make(`uniform sampler2D uVelocity, uSource; uniform vec2 velTexel; uniform float dt, dissipation;
      void main(){ vec2 c=vUv-dt*texture(uVelocity,vUv).xy*velTexel; o=texture(uSource,c)/(1.+dissipation*dt); }`);
    pDiv = make(`uniform sampler2D uVelocity;
      void main(){ float L=texture(uVelocity,vL).x, R=texture(uVelocity,vR).x, T=texture(uVelocity,vT).y, B=texture(uVelocity,vB).y; vec2 C=texture(uVelocity,vUv).xy;
        if(vL.x<0.)L=-C.x; if(vR.x>1.)R=-C.x; if(vT.y>1.)T=-C.y; if(vB.y<0.)B=-C.y; o=vec4(.5*(R-L+T-B),0.,0.,1.); }`);
    pCurl = make(`uniform sampler2D uVelocity;
      void main(){ float L=texture(uVelocity,vL).y, R=texture(uVelocity,vR).y, T=texture(uVelocity,vT).x, B=texture(uVelocity,vB).x; o=vec4(.5*(R-L-T+B),0.,0.,1.); }`);
    pVort = make(`uniform sampler2D uVelocity, uCurl; uniform float curl, dt;
      void main(){ float L=texture(uCurl,vL).x, R=texture(uCurl,vR).x, T=texture(uCurl,vT).x, B=texture(uCurl,vB).x, C=texture(uCurl,vUv).x;
        vec2 f=.5*vec2(abs(T)-abs(B),abs(R)-abs(L)); f/=length(f)+.0001; f*=curl*C; f.y*=-1.;
        vec2 v=texture(uVelocity,vUv).xy+f*dt; o=vec4(clamp(v,-1000.,1000.),0.,1.); }`);
    pPress = make(`uniform sampler2D uPressure, uDivergence;
      void main(){ float L=texture(uPressure,vL).x, R=texture(uPressure,vR).x, T=texture(uPressure,vT).x, B=texture(uPressure,vB).x;
        o=vec4((L+R+B+T-texture(uDivergence,vUv).x)*.25,0.,0.,1.); }`);
    pGrad = make(`uniform sampler2D uPressure, uVelocity;
      void main(){ float L=texture(uPressure,vL).x, R=texture(uPressure,vR).x, T=texture(uPressure,vT).x, B=texture(uPressure,vB).x;
        o=vec4(texture(uVelocity,vUv).xy-vec2(R-L,T-B),0.,1.); }`);
    pClear = make(`uniform sampler2D uTexture; uniform float value; void main(){ o=value*texture(uTexture,vUv); }`);
    pShow = make(`uniform sampler2D uDye; uniform vec3 uBg, uAcc, uInk; uniform float uDark, uTime;
      float h(vec2 uv){ return dot(texture(uDye,uv).rgb, vec3(.3,.5,.2)); }
      void main(){
        vec3 d=texture(uDye,vUv).rgb; float lum=h(vUv);
        vec2 e=vec2(dFdx(vUv.x),dFdy(vUv.y))*1.5;
        vec3 n=normalize(vec3((h(vUv-vec2(e.x,0.))-h(vUv+vec2(e.x,0.)))*7.,(h(vUv-vec2(0.,e.y))-h(vUv+vec2(0.,e.y)))*7.,1.));
        vec3 Ld=normalize(vec3(-.45,.55,.7)); float spec=pow(max(dot(reflect(-Ld,n),vec3(0.,0.,1.)),0.),22.); float rim=1.-n.z;
        float k=clamp(lum*2.,0.,1.);
        vec3 col;
        if(uDark>.5){ col=uBg+d*1.15+uInk*spec*k*.55+uAcc*rim*k*1.4; }
        else { vec3 ink=clamp(d*1.9,0.,1.); col=uBg*(1.-ink)+uAcc*.5*ink; col+=spec*k*.28; col-=rim*k*.12; }
        vec2 q=vUv-.5; col*=1.-.3*dot(q,q)*1.6;
        o=vec4(clamp(col,0.,1.),1.);
      }`);
  } catch { programs.forEach((p) => gl.deleteProgram(p)); return null; }

  type FBO = { tex: WebGLTexture; fbo: WebGLFramebuffer; w: number; h: number; texel: [number, number] };
  const created: FBO[] = [];
  let bad = false;
  const fbo = (w: number, h: number): FBO => {
    const tex = gl.createTexture()!; gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA16F, w, h, 0, gl.RGBA, gl.HALF_FLOAT, null);
    const f = gl.createFramebuffer()!; gl.bindFramebuffer(gl.FRAMEBUFFER, f);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0);
    if (gl.checkFramebufferStatus(gl.FRAMEBUFFER) !== gl.FRAMEBUFFER_COMPLETE) bad = true;
    gl.viewport(0, 0, w, h); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT);
    const o = { tex, fbo: f, w, h, texel: [1 / w, 1 / h] as [number, number] }; created.push(o); return o;
  };
  const dbl = (w: number, h: number) => { let r = fbo(w, h), x = fbo(w, h); return { get read() { return r; }, get write() { return x; }, swap() { const t = r; r = x; x = t; }, w, h, texel: r.texel }; };

  const W = canvas.width, H = canvas.height, aspect = W / H;
  const dim = (res: number): [number, number] => (aspect > 1 ? [Math.round(res * aspect), res] : [res, Math.round(res / aspect)]);
  const [sw, sh] = dim(SIM), [dw, dh] = dim(DYE);
  const vel = dbl(sw, sh), dye = dbl(dw, dh), press = dbl(sw, sh), div = fbo(sw, sh), curl = fbo(sw, sh);
  if (bad) { created.forEach((f) => { gl.deleteTexture(f.tex); gl.deleteFramebuffer(f.fbo); }); programs.forEach((p) => gl.deleteProgram(p)); return null; }

  const bindTex = (t: WebGLTexture, unit: number) => { gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t); return unit; };
  const blit = (target: FBO | null) => {
    gl.bindFramebuffer(gl.FRAMEBUFFER, target ? target.fbo : null);
    gl.viewport(0, 0, target ? target.w : W, target ? target.h : H);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  };
  const use = (pr: Prog, texel: [number, number]) => { gl.useProgram(pr.p); gl.uniform2f(pr.u("texel"), texel[0], texel[1]); };

  const radius = (0.0024) * (aspect > 1 ? aspect : 1);
  const splat = (x: number, y: number, dx: number, dy: number, c: number[]) => {
    use(pSplat, vel.texel);
    gl.uniform1i(pSplat.u("uTarget"), bindTex(vel.read.tex, 0)); gl.uniform1f(pSplat.u("aspect"), aspect); gl.uniform2f(pSplat.u("point"), x, y);
    gl.uniform1f(pSplat.u("radius"), radius); gl.uniform3f(pSplat.u("color"), dx, dy, 0); blit(vel.write); vel.swap();
    use(pSplat, dye.texel);
    gl.uniform1i(pSplat.u("uTarget"), bindTex(dye.read.tex, 0)); gl.uniform3f(pSplat.u("color"), c[0], c[1], c[2]); blit(dye.write); dye.swap();
  };
  const ink = (t: number, amount: number) => {
    const a = (Math.sin(t) + 1) / 2, b = (Math.sin(t * 0.7 + 2) + 1) / 2;
    const c = mixc(mixc(inks[0], inks[1], a), inks[2], b * 0.7);
    return c.map((v) => v * amount);
  };

  const step = (dt: number, t: number) => {
    gl.disable(gl.BLEND);
    use(pCurl, vel.texel); gl.uniform1i(pCurl.u("uVelocity"), bindTex(vel.read.tex, 0)); blit(curl);
    use(pVort, vel.texel); gl.uniform1i(pVort.u("uVelocity"), bindTex(vel.read.tex, 0)); gl.uniform1i(pVort.u("uCurl"), bindTex(curl.tex, 1));
    gl.uniform1f(pVort.u("curl"), 26); gl.uniform1f(pVort.u("dt"), dt); blit(vel.write); vel.swap();
    use(pDiv, vel.texel); gl.uniform1i(pDiv.u("uVelocity"), bindTex(vel.read.tex, 0)); blit(div);
    use(pClear, vel.texel); gl.uniform1i(pClear.u("uTexture"), bindTex(press.read.tex, 0)); gl.uniform1f(pClear.u("value"), 0.8); blit(press.write); press.swap();
    use(pPress, vel.texel); gl.uniform1i(pPress.u("uDivergence"), bindTex(div.tex, 1));
    for (let i = 0; i < ITER; i++) { gl.uniform1i(pPress.u("uPressure"), bindTex(press.read.tex, 0)); blit(press.write); press.swap(); }
    use(pGrad, vel.texel); gl.uniform1i(pGrad.u("uPressure"), bindTex(press.read.tex, 0)); gl.uniform1i(pGrad.u("uVelocity"), bindTex(vel.read.tex, 1)); blit(vel.write); vel.swap();
    use(pAdv, vel.texel); gl.uniform2f(pAdv.u("velTexel"), vel.texel[0], vel.texel[1]);
    gl.uniform1i(pAdv.u("uVelocity"), bindTex(vel.read.tex, 0)); gl.uniform1i(pAdv.u("uSource"), bindTex(vel.read.tex, 1));
    gl.uniform1f(pAdv.u("dt"), dt); gl.uniform1f(pAdv.u("dissipation"), 0.25); blit(vel.write); vel.swap();
    use(pAdv, dye.texel); gl.uniform1i(pAdv.u("uVelocity"), bindTex(vel.read.tex, 0)); gl.uniform1i(pAdv.u("uSource"), bindTex(dye.read.tex, 1));
    gl.uniform1f(pAdv.u("dissipation"), 0.9); blit(dye.write); dye.swap();
    use(pShow, dye.texel);
    gl.uniform1i(pShow.u("uDye"), bindTex(dye.read.tex, 0)); gl.uniform3f(pShow.u("uBg"), bg[0], bg[1], bg[2]); gl.uniform3f(pShow.u("uAcc"), ac[0], ac[1], ac[2]);
    gl.uniform3f(pShow.u("uInk"), tx[0], tx[1], tx[2]); gl.uniform1f(pShow.u("uDark"), dark ? 1 : 0); gl.uniform1f(pShow.u("uTime"), t);
    blit(null);
  };

  // cursor: every movement drags the water along and leaves a trail of ink
  let px = -1, py = -1, lastMove = -1e9, hue = 0;
  const onMove = (e: PointerEvent) => {
    const x = e.clientX / window.innerWidth, y = 1 - e.clientY / window.innerHeight;
    if (px >= 0) {
      let dx = x - px, dy = y - py;
      if (aspect < 1) dx *= aspect; else dy /= aspect;
      const sp = Math.hypot(dx, dy);
      hue += sp * 6;
      splat(x, y, dx * 5200, dy * 5200, ink(hue, Math.min(0.32, 0.1 + sp * 18)));
    }
    px = x; py = y; lastMove = performance.now();
  };
  window.addEventListener("pointermove", onMove, { passive: true });

  // three slow currents keep the water alive when nobody is touching it
  const pilot = (i: number, t: number) => {
    const s = t * 0.00022 + i * 2.09;
    const x = 0.5 + 0.34 * Math.sin(s * 1.3 + i) * Math.cos(s * 0.5), y = 0.5 + 0.3 * Math.sin(s * 0.9 + i * 1.7);
    const vx = 0.34 * Math.cos(s * 1.3 + i) * 1.3, vy = 0.3 * Math.cos(s * 0.9 + i * 1.7) * 0.9;
    return { x, y, vx, vy };
  };
  const seed = () => { for (let i = 0; i < 7; i++) { const a = (i / 7) * Math.PI * 2; splat(0.5 + 0.22 * Math.cos(a), 0.5 + 0.22 * Math.sin(a), Math.cos(a + 1.6) * 520, Math.sin(a + 1.6) * 520, ink(i, 0.22)); } };
  seed();

  let raf = 0, last = performance.now(), breath = 0;
  const frame = (now: number) => {
    raf = requestAnimationFrame(frame);
    const dt = Math.min((now - last) / 1000, 0.033); last = now;
    if (dt <= 0) return;
    const quiet = now - lastMove > 1800;
    for (let i = 0; i < 3; i++) {
      const p = pilot(i, now);
      splat(p.x, p.y, p.vx * (quiet ? 150 : 60), p.vy * (quiet ? 150 : 60), ink(now * 0.0003 + i * 2, quiet ? 0.045 : 0.02));
    }
    breath += dt;
    if (breath > 5) { breath = 0; for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI * 2; splat(0.5, 0.5, Math.cos(a) * 380, Math.sin(a) * 380, ink(now * 0.001 + i, 0.1)); } } // a slow pulse out from Pip
    step(dt, now);
  };
  if (reduced) { for (let i = 0; i < 40; i++) step(0.016, i * 16); } else raf = requestAnimationFrame(frame);

  return () => {
    cancelAnimationFrame(raf); window.removeEventListener("pointermove", onMove);
    created.forEach((f) => { gl.deleteTexture(f.tex); gl.deleteFramebuffer(f.fbo); });
    programs.forEach((p) => gl.deleteProgram(p));
    gl.getExtension("WEBGL_lose_context")?.loseContext();
  };
}

/** After five quiet minutes Atlas dims to a water screensaver with Pip asleep; any tap, click or key wakes it. */
export function IdleScreensaver() {
  const path = usePathname() ?? "";
  const [asleep, setAsleep] = useState(false);
  const [shown, setShown] = useState(false);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const [liquid, setLiquid] = useState(true);
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const blocked = NEVER_SLEEP.some((r) => r.test(path));

  const arm = useCallback(() => {
    if (timer.current) clearTimeout(timer.current);
    if (blocked) return;
    timer.current = setTimeout(() => setAsleep(true), IDLE_MS);
  }, [blocked]);

  useEffect(() => {
    if (asleep) return;
    arm();
    const ev = ["pointerdown", "pointermove", "keydown", "wheel", "touchstart", "scroll"] as const;
    let lastReset = 0;
    const onAct = () => {
      const now = Date.now();
      if (now - lastReset < 1000) return; // throttle: one reset per second is enough
      lastReset = now;
      arm();
    };
    ev.forEach((e) => window.addEventListener(e, onAct, { passive: true, capture: true }));
    return () => {
      ev.forEach((e) => window.removeEventListener(e, onAct, { capture: true } as EventListenerOptions));
      if (timer.current) clearTimeout(timer.current);
    };
  }, [asleep, arm]);

  useEffect(() => {
    if (!asleep) { setShown(false); return; }
    const id = requestAnimationFrame(() => setShown(true));
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let stop: () => void = () => {};
    const cvs = canvasRef.current;
    if (cvs) {
      // size the drawing surface first; the liquid sim reads it
      const dpr = Math.min(window.devicePixelRatio || 1, 1.25);
      cvs.width = Math.round(window.innerWidth * dpr); cvs.height = Math.round(window.innerHeight * dpr);
      let fluid: (() => void) | null = null;
      try { fluid = startFluid(cvs, reduced); } catch { fluid = null; }
      if (fluid) { setLiquid(true); stop = fluid; }
      else {
        // no float-texture WebGL: draw the filament streak on a fresh canvas element
        setLiquid(false);
        stop = startStreak(cvs, reduced);
      }
    }
    const wake = (e: Event) => {
      e.preventDefault();
      setAsleep(false);
      // swallow the click that follows this press so it does not hit the page underneath
      const eat = (c: Event) => { c.stopPropagation(); c.preventDefault(); };
      window.addEventListener("click", eat, true);
      setTimeout(() => window.removeEventListener("click", eat, true), 400);
    };
    const t = setTimeout(() => {
      // short grace period so the click that happens to be in flight does not wake it immediately
      window.addEventListener("pointerdown", wake, true);
      window.addEventListener("keydown", wake, true);
      window.addEventListener("touchstart", wake, true);
      window.addEventListener("wheel", wake, true);
    }, 600);
    return () => {
      cancelAnimationFrame(id);
      clearTimeout(t);
      stop();
      window.removeEventListener("pointerdown", wake, true);
      window.removeEventListener("keydown", wake, true);
      window.removeEventListener("touchstart", wake, true);
      window.removeEventListener("wheel", wake, true);
    };
  }, [asleep]);

  if (!asleep) return null;
  return (
    <div
      role="status"
      aria-label="Atlas is sleeping. Press any key or tap to wake it."
      className={cn("fixed inset-0 z-[9999] overflow-hidden transition-opacity duration-1000", liquid ? "bg-bg" : "bg-bg/70 backdrop-blur-md", shown ? "opacity-100" : "opacity-0")}
    >
      <canvas ref={canvasRef} className="absolute inset-0 h-full w-full" aria-hidden />
      <div className="pointer-events-none absolute inset-0 flex flex-col items-center justify-center px-6 text-center">
        <div className="grid h-36 w-36 place-items-center rounded-full border border-border/60 bg-surface/50 shadow-xl ring-8 ring-accent/10 backdrop-blur-sm sm:h-44 sm:w-44">
          <Mascot pose="sleep" float className="w-24 sm:w-28" />
        </div>
        <h2 className="mt-7 font-display text-4xl font-medium text-text-primary sm:text-5xl">Atlas is sleeping</h2>
        <p className="mt-3 max-w-sm text-sm text-text-muted sm:text-base">Pip is resting. Move your cursor to stir the water, then click or press any key to wake up.</p>
      </div>
    </div>
  );
}
