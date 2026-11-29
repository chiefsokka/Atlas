/* eslint-disable @typescript-eslint/no-explicit-any */
/**
 * Compass anatomy v2: an immersive real-time scene. The compass floats over a charted (contour-lined) landscape
 * in fog, comes apart into a column as the page scrolls, and the camera swings from part to part. A light streak
 * spirals around the column, a post pass adds chromatic aberration, motion blur, tech displacement, glow and grain,
 * and at the end a cloud of particles forms Pip, who reacts to the cursor.
 * three.js is loaded at runtime from /vendor (no npm dependency), so everything here is typed loosely.
 * Parts, top to bottom: lens, bezel, needle, dial, cards, papers, route, case.
 */
import { readPalette, onPaletteChange, type RGB } from "@/lib/palette-colors";

export const PART_COUNT = 8;
export interface FrameState {
  hover: number; drag: boolean; mx: number; my: number; intro: number;
  p: number; explode: number; overview: number; side: number; cross: number; final: number;
  focus: number[];
  anchors: { x: number; y: number; r: number }[];
}
export interface CompassHandle { stop(): void; setProgress(p: number): void; resize(): void; snap(p: number): void; picked(): number; skipIntro(): void }

const SEG0 = 0.2, SEG = 0.085, END = SEG0 + SEG * PART_COUNT;
export const segmentCentre = (i: number) => SEG0 + SEG * (i + 0.5);
export const STOPS = [0, 0.172, ...Array.from({ length: PART_COUNT }, (_, i) => segmentCentre(i)), 1];
const smooth = (a: number, b: number, x: number) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const css = (c: RGB) => `rgb(${c[0]},${c[1]},${c[2]})`;
const mix = (a: RGB, b: RGB, t: number): RGB => [0, 1, 2].map((i) => Math.round(a[i] + (b[i] - a[i]) * t)) as RGB;
const TAU = Math.PI * 2;

export async function startCompass(canvas: HTMLCanvasElement, onFrame: (s: FrameState) => void, getProgress?: () => number, pipSvg?: string, cinematic = false, safe = false, lite = false): Promise<CompassHandle> {
  const url = "/vendor/three.module.min.js";
  const THREE: any = await import(/* webpackIgnore: true */ url);
  const phone = () => window.innerWidth < 760;
  const lowEnd = phone() || safe || lite;   // `safe` is the retry after a failed start: no MSAA, lighter everything

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: false, powerPreference: "high-performance" });
  renderer.outputColorSpace = THREE.LinearSRGBColorSpace;          // the post pass tone-maps and encodes
  renderer.toneMapping = THREE.NoToneMapping;
  renderer.transmissionResolutionScale = 0.6;
  renderer.shadowMap.enabled = !lite;   // lite: no shadow pass at all
  renderer.shadowMap.autoUpdate = false;   // the key light is static and the parts move slowly: refresh the shadow map every other frame (see frame())
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(32, 1, 0.1, 140);
  let pal = readPalette();
  const col = (c: RGB) => new THREE.Color(css(c));
  const fog = new THREE.FogExp2(0x000000, 0.052); scene.fog = fog;

  // ---------- studio environment for believable metal and glass ----------
  function buildEnv() {
    const env = new THREE.Scene();
    env.add(new THREE.Mesh(new THREE.BoxGeometry(20, 12, 20), new THREE.MeshBasicMaterial({ color: col(mix(pal.bg, [0, 0, 0], 0.2)), side: THREE.BackSide })));
    const box = (w: number, h: number, x: number, y: number, z: number, c: any, k: number) => {
      const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: c.clone().multiplyScalar(k), side: THREE.DoubleSide }));
      m.position.set(x, y, z); m.lookAt(0, 0, 0); env.add(m);
    };
    const white = new THREE.Color(1, 0.97, 0.92);
    box(9, 5, 0, 5.6, 2, white, 5.5); box(3, 7, -8, 1, 3, white, 5); box(3, 7, 8, 2, -2, col(pal.a3), 4);
    box(6, 2, 0, -1, 9, col(pal.a2), 2.2); box(8, 3, 0, 3, -9, white, 3);
    const pm = new THREE.PMREMGenerator(renderer);
    const tex = pm.fromScene(env, 0.035).texture; pm.dispose();
    env.traverse((o: any) => { o.geometry?.dispose(); o.material?.dispose(); });
    return tex;
  }

  // ---------- canvas textures ----------
  const texOf = (c: HTMLCanvasElement) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const cv = (s = 1024, h = s) => { const c = document.createElement("canvas"); c.width = s; c.height = h; return c; };

  function drawDial(c: HTMLCanvasElement) {
    const g = c.getContext("2d")!, S = c.width, m = S / 2;
    const paper: RGB = pal.dark ? [226, 218, 200] : [240, 236, 226];
    const ink = mix(pal.b1, [10, 16, 14], 0.45);
    const rg = g.createRadialGradient(m, m, 0, m, m, m);
    rg.addColorStop(0, css(paper)); rg.addColorStop(1, css(mix(paper, pal.a, 0.22)));
    g.fillStyle = rg; g.fillRect(0, 0, S, S);
    g.translate(m, m); g.strokeStyle = css(ink); g.fillStyle = css(ink);
    for (let d = 0; d < 360; d += 2) {
      const a = (d * Math.PI) / 180, big = d % 30 === 0, mid = d % 10 === 0;
      g.lineWidth = big ? 4 : mid ? 2.4 : 1.2; g.globalAlpha = big ? 1 : mid ? 0.8 : 0.45;
      const r1 = big ? 0.84 : mid ? 0.87 : 0.9;
      g.beginPath(); g.moveTo(Math.sin(a) * m * 0.93, -Math.cos(a) * m * 0.93); g.lineTo(Math.sin(a) * m * r1, -Math.cos(a) * m * r1); g.stroke();
    }
    g.globalAlpha = 1; g.textAlign = "center"; g.textBaseline = "middle";
    g.font = `500 ${S * 0.034}px ui-monospace, Menlo, Consolas, monospace`;
    for (let d = 0; d < 360; d += 30) { const a = (d * Math.PI) / 180; g.save(); g.translate(Math.sin(a) * m * 0.77, -Math.cos(a) * m * 0.77); g.rotate(a); g.globalAlpha = 0.7; g.fillText(String(d).padStart(3, "0"), 0, 0); g.restore(); }
    g.globalAlpha = 1;
    const star = (len: number, w: number, fill: string, off: number) => {
      for (let i = 0; i < 4; i++) {
        const a = off + (i * Math.PI) / 2; g.save(); g.rotate(a);
        g.beginPath(); g.moveTo(0, -len); g.lineTo(w, 0); g.lineTo(0, 0); g.closePath(); g.fillStyle = fill; g.fill();
        g.beginPath(); g.moveTo(0, -len); g.lineTo(-w, 0); g.lineTo(0, 0); g.closePath(); g.globalAlpha = 0.55; g.fill(); g.globalAlpha = 1; g.restore();
      }
    };
    star(m * 0.4, m * 0.07, css(mix(pal.a, ink, 0.25)), Math.PI / 4); star(m * 0.62, m * 0.085, css(ink), 0);
    g.strokeStyle = css(ink); g.lineWidth = 1.6; g.globalAlpha = 0.5;
    [0.66, 0.3].forEach((r) => { g.beginPath(); g.arc(0, 0, m * r, 0, 7); g.stroke(); });
    g.globalAlpha = 1; g.fillStyle = css(ink); g.font = `600 ${S * 0.085}px "Cormorant Garamond", Georgia, serif`;
    ([["N", 0], ["E", 90], ["S", 180], ["W", 270]] as [string, number][]).forEach(([t, d]) => { const a = (d * Math.PI) / 180; g.fillText(t, Math.sin(a) * m * 0.7, -Math.cos(a) * m * 0.7 + S * 0.006); });
    g.setTransform(1, 0, 0, 1, 0, 0);
  }
  const ROUTE: [number, number][] = [[0.2, 0.74], [0.3, 0.52], [0.24, 0.32], [0.44, 0.22], [0.6, 0.36], [0.52, 0.56], [0.68, 0.7], [0.8, 0.5], [0.76, 0.28]];
  function drawRouteBase(c: HTMLCanvasElement) {
    const g = c.getContext("2d")!, S = c.width, m = S / 2;
    g.fillStyle = "#fff"; g.fillRect(0, 0, S, S);
    g.strokeStyle = "rgba(40,28,8,.55)"; g.lineWidth = 2;
    for (let r = 0.12; r < 1; r += 0.11) { g.beginPath(); g.arc(m, m, m * r, 0, 7); g.stroke(); }
    g.lineWidth = 1.2; g.strokeStyle = "rgba(40,28,8,.35)";
    for (let i = 0; i < 24; i++) { const a = (i * Math.PI) / 12; g.beginPath(); g.moveTo(m + Math.cos(a) * m * 0.12, m + Math.sin(a) * m * 0.12); g.lineTo(m + Math.cos(a) * m * 0.95, m + Math.sin(a) * m * 0.95); g.stroke(); }
    g.strokeStyle = "rgba(40,28,8,.5)"; g.lineWidth = 1.6;
    for (let k = 0; k < 7; k++) { g.beginPath(); for (let a = 0; a <= 6.3; a += 0.05) { const r = m * (0.18 + k * 0.045 + 0.03 * Math.sin(a * 3 + k) + 0.02 * Math.cos(a * 5 - k * 2)); const x = S * 0.62 + Math.cos(a) * r, y = S * 0.42 + Math.sin(a) * r * 0.8; a === 0 ? g.moveTo(x, y) : g.lineTo(x, y); } g.stroke(); }
  }
  function drawRouteGlow(c: HTMLCanvasElement, t: number) {
    const g = c.getContext("2d")!, S = c.width;
    g.fillStyle = "#000"; g.fillRect(0, 0, S, S);
    const pts = ROUTE.map(([x, y]) => [x * S, y * S]), segs = pts.length - 1, upto = t * segs;
    g.lineCap = "round"; g.lineJoin = "round"; g.strokeStyle = css(pal.a3); g.shadowColor = css(pal.a3); g.shadowBlur = 26; g.lineWidth = 9;
    g.beginPath(); g.moveTo(pts[0][0], pts[0][1]);
    for (let i = 0; i < segs; i++) { const f = Math.min(1, Math.max(0, upto - i)); if (f <= 0) break; g.lineTo(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f); }
    g.stroke();
    pts.forEach((q, i) => { if (i <= upto + 0.001) { g.beginPath(); g.fillStyle = "#fff"; g.arc(q[0], q[1], i === 0 || i === segs ? 17 : 11, 0, 7); g.fill(); } });
    g.shadowBlur = 0;
  }
  function drawPaper(c: HTMLCanvasElement, variant: number) {
    const g = c.getContext("2d")!, S = c.width;
    g.fillStyle = "#d6cebb"; g.fillRect(0, 0, S, S); g.fillStyle = "rgba(60,52,40,.6)";
    let y = S * 0.24;
    for (let i = 0; i < 15; i++) {
      const half = Math.sqrt(Math.max(0, 0.2 - Math.pow(y / S - 0.5, 2))) * S * 0.86;
      const w = half * 2 * (0.72 + ((i * 37 + variant * 11) % 23) / 100), x = S / 2 - half;
      if (variant === 0 && (i === 4 || i === 9)) { g.fillStyle = `rgba(${pal.a[0]},${pal.a[1]},${pal.a[2]},.45)`; g.fillRect(x - 6, y - 8, w * 0.7 + 12, 24); g.fillStyle = "rgba(60,52,40,.6)"; }
      g.fillRect(x, y, w, 7); y += S * 0.037;
    }
    if (variant === 0) { g.strokeStyle = css(mix(pal.a, [120, 60, 20], 0.3)); g.lineWidth = 5; g.beginPath(); g.ellipse(S * 0.68, S * 0.33, S * 0.11, S * 0.045, -0.12, 0, 7); g.stroke(); }
  }
  function drawCard(c: HTMLCanvasElement, back: boolean) {
    const g = c.getContext("2d")!, W = c.width, H = c.height;
    if (back) {
      g.fillStyle = css(pal.b1); g.fillRect(0, 0, W, H); g.strokeStyle = css(pal.a); g.lineWidth = 6; g.strokeRect(18, 18, W - 36, H - 36);
      g.translate(W / 2, H / 2); g.fillStyle = css(pal.a);
      for (let i = 0; i < 4; i++) { g.rotate(Math.PI / 2); g.beginPath(); g.moveTo(0, -70); g.lineTo(16, 0); g.lineTo(-16, 0); g.fill(); }
      g.setTransform(1, 0, 0, 1, 0, 0);
    } else {
      g.fillStyle = "#e6dfcf"; g.fillRect(0, 0, W, H); g.fillStyle = css(pal.a); g.fillRect(34, 40, 90, 12);
      g.fillStyle = "rgba(50,44,34,.7)"; [0, 1, 2].forEach((i) => g.fillRect(34, 96 + i * 40, W - 68 - i * 50, 14));
      g.fillStyle = "rgba(50,44,34,.25)"; g.fillRect(34, H - 70, W - 68, 3);
    }
  }
  // brushed-metal roughness (streaks run around the ring)
  const tBrush = (() => { const c = cv(512, 128), g = c.getContext("2d")!; g.fillStyle = "#9a9a9a"; g.fillRect(0, 0, 512, 128);
    for (let i = 0; i < 900; i++) { const y = Math.random() * 128, v = 110 + Math.random() * 110; g.strokeStyle = `rgba(${v},${v},${v},.35)`; g.lineWidth = Math.random() * 1.2 + 0.2; g.beginPath(); g.moveTo(0, y); g.lineTo(512, y + (Math.random() - 0.5) * 3); g.stroke(); }
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1, 3); return t; })();

  // ---------- materials ----------
  const mat = {
    brass: new THREE.MeshPhysicalMaterial({ metalness: 1, roughness: 0.34, roughnessMap: tBrush, envMapIntensity: 1.25, clearcoat: 0.3, clearcoatRoughness: 0.2 }),
    brassSoft: new THREE.MeshPhysicalMaterial({ metalness: 1, roughness: 0.55, roughnessMap: tBrush, envMapIntensity: 1.05 }),
    knurl: new THREE.MeshPhysicalMaterial({ metalness: 1, roughness: 0.55, envMapIntensity: 0.7 }),
    ceramic: new THREE.MeshPhysicalMaterial({ metalness: 0, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.1, envMapIntensity: 1.15 }),
    glass: lowEnd
      ? new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.02, transparent: true, opacity: 0.2, clearcoat: 1, envMapIntensity: 2.4, depthWrite: false, side: THREE.DoubleSide })
      : new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.04, transmission: 1, thickness: 0.45, ior: 1.5, iridescence: 1, iridescenceIOR: 1.3, iridescenceThicknessRange: [120, 420], envMapIntensity: 1.6, side: THREE.DoubleSide }),
    dial: new THREE.MeshPhysicalMaterial({ roughness: 0.55, clearcoat: 0.35, clearcoatRoughness: 0.4 }),
    route: new THREE.MeshPhysicalMaterial({ metalness: 1, roughness: 0.5, envMapIntensity: 0.75, emissive: 0xffffff, emissiveIntensity: 1.6 }),
    paper: [0, 1, 2].map(() => new THREE.MeshStandardMaterial({ roughness: 0.92 })),
    cardF: new THREE.MeshStandardMaterial({ roughness: 0.8 }), cardB: new THREE.MeshStandardMaterial({ roughness: 0.6 }),
    cardEdge: new THREE.MeshStandardMaterial({ color: 0xd9d1c0, roughness: 0.9 }),
    needleN: new THREE.MeshPhysicalMaterial({ metalness: 0.2, roughness: 0.3, clearcoat: 1 }),
    needleS: new THREE.MeshPhysicalMaterial({ color: 0xe9e4d8, metalness: 0.9, roughness: 0.25 }),
    core: new THREE.MeshStandardMaterial({ emissiveIntensity: 5, roughness: 0.3 }),
    tray: new THREE.MeshPhysicalMaterial({ metalness: 0.6, roughness: 0.5 }),
    stone: new THREE.MeshStandardMaterial({ roughness: 0.9, metalness: 0.25, envMapIntensity: 0.9 }),
    glow: new THREE.MeshBasicMaterial({ fog: false }),
  };
  { const c = cv(512), g = c.getContext("2d")!, im = g.createImageData(512, 512); let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    const grid = Array.from({ length: 33 * 33 }, rnd), grid2 = Array.from({ length: 129 * 129 }, rnd);
    const samp = (gr: number[], n: number, x: number, y: number) => { const fx = x * n, fy = y * n, ix = Math.floor(fx), iy = Math.floor(fy), tx = fx - ix, ty = fy - iy, a = gr[iy * (n + 1) + ix], b = gr[iy * (n + 1) + ix + 1], c2 = gr[(iy + 1) * (n + 1) + ix], d = gr[(iy + 1) * (n + 1) + ix + 1]; return a + (b - a) * tx + (c2 - a) * ty + (a - b - c2 + d) * tx * ty; };
    for (let y = 0; y < 512; y++) for (let x = 0; x < 512; x++) { const v = 0.55 * samp(grid, 32, x / 512.01, y / 512.01) + 0.3 * samp(grid2, 128, x / 512.01, y / 512.01) + 0.15 * rnd(); const k = (y * 512 + x) * 4, q2 = Math.round(90 + v * 150); im.data[k] = im.data[k + 1] = im.data[k + 2] = q2; im.data[k + 3] = 255; }
    g.putImageData(im, 0, 0); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(4, 1); mat.stone.bumpMap = t; mat.stone.bumpScale = 2.2; mat.stone.roughnessMap = t; }
  const cDial = cv(), cRoute = cv(), cGlow = cv(512), cPaper = [cv(512), cv(512), cv(512)], cCardF = cv(360, 520), cCardB = cv(360, 520);
  const tDial = texOf(cDial), tRoute = texOf(cRoute), tGlow = texOf(cGlow), tPaper = cPaper.map((c) => texOf(c)), tCardF = texOf(cCardF), tCardB = texOf(cCardB);
  mat.dial.map = tDial; mat.route.map = tRoute; mat.route.emissiveMap = tGlow; mat.route.bumpMap = tRoute; mat.route.bumpScale = 1.5;
  mat.paper.forEach((m: any, i: number) => (m.map = tPaper[i])); mat.cardF.map = tCardF; mat.cardB.map = tCardB;
  let routeT = -1;

  // ---------- world: charted landscape, pedestal, ring light ----------
  const height = (x: number, z: number) => {
    const r = Math.hypot(x, z), flat = smooth(4.5, 15, r);
    return flat * (1.5 * Math.sin(x * 0.21 + 1.3) * Math.cos(z * 0.17) + 0.9 * Math.sin(x * 0.47 - z * 0.39) + 0.45 * Math.sin(z * 0.9 + x * 0.3) + Math.pow(r / 26, 2) * 5.5) - 0.02;
  };
  const terrainGeo = new THREE.PlaneGeometry(120, 120, lowEnd ? 110 : 180, lowEnd ? 110 : 180); terrainGeo.rotateX(-Math.PI / 2);
  { const a = terrainGeo.attributes.position; for (let i = 0; i < a.count; i++) a.setY(i, height(a.getX(i), a.getZ(i))); }
  const terrainMat = new THREE.ShaderMaterial({
    uniforms: { uLow: { value: new THREE.Color() }, uHigh: { value: new THREE.Color() }, uLine: { value: new THREE.Color() }, uFog: { value: new THREE.Color() }, uDen: { value: 0.052 }, uTime: { value: 0 } },
    vertexShader: `varying vec3 vW; void main(){ vec4 w = modelMatrix*vec4(position,1.); vW = w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `uniform vec3 uLow,uHigh,uLine,uFog; uniform float uDen,uTime; varying vec3 vW;
      float hs(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
      float vn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y); }
      void main(){ float h = vW.y; vec3 n = normalize(cross(dFdx(vW), dFdy(vW))); float l = clamp(dot(n, normalize(vec3(.35,1.,.45))),0.,1.);
        float dn = vn(vW.xz*1.3)*.5+vn(vW.xz*4.1)*.3+vn(vW.xz*13.)*.2; vec3 c = mix(uLow,uHigh,smoothstep(-1.,5.,h))*(.3+.7*l)*(.62+.76*dn);
        float f = h*2.6; float ln = 1.-smoothstep(0.,1.6,abs(fract(f)-.5)/fwidth(f));
        float f2 = h*0.52; float major = 1.-smoothstep(0.,2.2,abs(fract(f2)-.5)/fwidth(f2));
        float r = length(vW.xz); float pulse = smoothstep(.0,.5,1.-abs(fract(r*.06-uTime*.05)-.5)*8.);
        c += uLine*(ln*.1+major*.3)*(.5+.5*pulse)*smoothstep(3.5,7.,r);
        float d = length(vW-cameraPosition); float fg = 1.-exp(-d*d*uDen*uDen); gl_FragColor = vec4(mix(c,uFog,fg),1.); }`,
  });
  scene.add(new THREE.Mesh(terrainGeo, terrainMat));
  const pedestal = new THREE.Group(); scene.add(pedestal);
  [[3.6, 0.06], [2.7, 0.18], [1.75, 0.3]].forEach(([r, y]) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r + 0.06, 0.12, 96), mat.stone); m.position.y = y; m.receiveShadow = true; pedestal.add(m); });
  [[3.5, 0.125], [2.6, 0.245], [1.6, 0.365], [0.9, 0.365]].forEach(([r, y]) => { const m = new THREE.Mesh(new THREE.TorusGeometry(r, 0.012, 8, 160), mat.brass); m.rotation.x = Math.PI / 2; m.position.y = y; pedestal.add(m); });
  const floorRing = new THREE.Mesh(new THREE.TorusGeometry(2.15, 0.014, 8, 160), mat.glow); floorRing.rotation.x = Math.PI / 2; floorRing.position.y = 0.25; pedestal.add(floorRing);
  const ringLight = new THREE.Mesh(new THREE.TorusGeometry(1.9, 0.06, 12, 120), mat.glow); ringLight.rotation.x = Math.PI / 2; ringLight.position.y = 9.2; scene.add(ringLight);
  const haloTex = (() => { const c = cv(256), g = c.getContext("2d")!; const r = g.createRadialGradient(128, 128, 0, 128, 128, 128); r.addColorStop(0, "rgba(255,255,255,.6)"); r.addColorStop(0.4, "rgba(255,255,255,.15)"); r.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = r; g.fillRect(0, 0, 256, 256); return new THREE.CanvasTexture(c); })();
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: haloTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
  halo.scale.set(26, 16, 1); halo.position.set(0, 3, -16); scene.add(halo);
  const beam = new THREE.Sprite(new THREE.SpriteMaterial({ map: haloTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, opacity: 0.25 }));
  beam.scale.set(5, 13, 1); beam.position.set(0, 4.6, 0); scene.add(beam);

  const mistTex = (() => { const c = cv(256), g = c.getContext("2d")!; for (let i = 0; i < 26; i++) { const x = 40 + Math.random() * 176, y = 90 + Math.random() * 76, r = 30 + Math.random() * 60; const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, "rgba(255,255,255,.16)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); } return new THREE.CanvasTexture(c); })();
  const mist = new THREE.Group(); scene.add(mist); const mistMat = new THREE.SpriteMaterial({ map: mistTex, transparent: true, depthWrite: false, fog: false, opacity: 0.09 });
  for (let i = 0; i < (lowEnd ? 8 : 16); i++) { const sp = new THREE.Sprite(mistMat), a = (i / 16) * TAU * 1.7, r = 4.5 + (i % 5) * 2.6; sp.position.set(Math.sin(a) * r, 0.5 + (i % 4) * 0.5, Math.cos(a) * r); const w = 9 + (i % 3) * 5; sp.scale.set(w, w * 0.42, 1); mist.add(sp); }
  const coneMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { uC: { value: new THREE.Color() }, uTime: { value: 0 }, uK: { value: 0.1 } },
    vertexShader: `varying vec2 vUv; varying vec3 vN; varying vec3 vV; void main(){ vUv = uv; vec4 mv = modelViewMatrix*vec4(position,1.); vN = normalize(normalMatrix*normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }`,
    fragmentShader: `uniform vec3 uC; uniform float uTime,uK; varying vec2 vUv; varying vec3 vN; varying vec3 vV; void main(){ float fr = pow(abs(dot(vN,vV)),1.6); float ray = .6+.4*sin(vUv.x*75.+sin(vUv.x*31.)*2.+uTime*.25); gl_FragColor = vec4(uC*fr*ray*pow(vUv.y,1.4)*smoothstep(0.,.08,vUv.y)*uK,1.); }` });
  const cone = new THREE.Mesh(new THREE.CylinderGeometry(1.9, 3.3, 8.9, 64, 1, true), coneMat); cone.position.y = 4.75; scene.add(cone);

  // blurred "ghost" lettering floating in the fog
  const ghosts: any[] = [];
  ["ATLAS / 00", "N 23°48′  E 90°24′", "CRITERION  A  B  C  D", "MYP 4 — 5", "THE MYP, CHARTED", "CHARTED", "BEARING 045", "PIP ONLINE"].forEach((t, i) => {
    const c = cv(1024, 160), g = c.getContext("2d")!; (g as any).filter = "blur(5px)"; g.fillStyle = "#fff"; g.font = "600 92px ui-monospace, Menlo, Consolas, monospace"; g.textBaseline = "middle"; g.fillText(t, 20, 84);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(9, 1.4), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, opacity: 0.06, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending }));
    const a = (i / 8) * TAU + 0.4, r = 10 + (i % 3) * 3.2; m.position.set(Math.sin(a) * r, 1.6 + ((i * 2.3) % 6.5), Math.cos(a) * r); m.lookAt(0, m.position.y, 0); m.userData.y = m.position.y; scene.add(m); ghosts.push(m);
  });

  // ---------- the compass ----------
  const rig = new THREE.Group(), spin = new THREE.Group(); rig.add(spin); scene.add(rig);
  const parts: any[] = [];
  const disc = (r: number, h: number, m: any, seg = 96) => new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, seg), m.isMaterial ? m : [m.side, m.top, m.bottom]);
  const mk = (rest: number, apart: number, radius: number) => { const g = new THREE.Group(); g.userData = { rest, apart, radius, y: rest }; spin.add(g); parts.push(g); return g; };
  const lens = mk(0.075, 2.45, 0.92);
  { const R = 1.75, rim = 0.92, cap = new THREE.Mesh(new THREE.SphereGeometry(R, 72, 24, 0, TAU, 0, Math.asin(rim / R)), mat.glass); cap.position.y = -Math.sqrt(R * R - rim * rim); cap.userData.glass = true; lens.add(cap);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(rim, 0.018, 12, 120), mat.brass); ring.rotation.x = Math.PI / 2; lens.add(ring); }
  const bezel = mk(0.06, 1.8, 1.06);
  { const t = new THREE.Mesh(new THREE.TorusGeometry(0.985, 0.075, 28, 160), mat.brass); t.rotation.x = Math.PI / 2; bezel.add(t);
    const n = 180, teeth = new THREE.InstancedMesh(new THREE.BoxGeometry(0.016, 0.05, 0.03), mat.knurl, n), o = new THREE.Object3D();
    for (let i = 0; i < n; i++) { const a = (i / n) * TAU; o.position.set(Math.cos(a) * 1.052, 0, Math.sin(a) * 1.052); o.rotation.set(0, -a, 0); o.updateMatrix(); teeth.setMatrixAt(i, o.matrix); }
    bezel.add(teeth);
    const mark = new THREE.Mesh(new THREE.ConeGeometry(0.035, 0.09, 3), mat.needleN); mark.position.set(0, 0.07, -0.985); mark.rotation.x = Math.PI; bezel.add(mark); }
  const needle = mk(0.012, 1.15, 0.8);
  const needleArm = new THREE.Group(); needle.add(needleArm);
  { const half = (m: any, dir: number) => { const s = new THREE.Shape(); s.moveTo(0, 0.78 * dir); s.lineTo(0.075, 0); s.lineTo(-0.075, 0); s.closePath(); const h = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: 0.016, bevelEnabled: true, bevelSize: 0.006, bevelThickness: 0.006, bevelSegments: 2 }), m); h.rotation.x = Math.PI / 2; h.position.y = 0.014; return h; };
    needleArm.add(half(mat.needleN, -1), half(mat.needleS, 1));
    needle.add(new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.06, 0.05, 32), mat.brass));
    const core = new THREE.Mesh(new THREE.SphereGeometry(0.045, 32, 16), mat.core); core.position.y = 0.04; needle.add(core); }
  const coreLight = new THREE.PointLight(0xffffff, 0, 3, 2); coreLight.position.y = 0.2; needle.add(coreLight);
  const dial = mk(-0.05, 0.5, 0.9); dial.add(disc(0.9, 0.022, { side: mat.brassSoft, top: mat.dial, bottom: mat.brassSoft }));
  const cards = mk(-0.092, -0.28, 0.9); cards.add(disc(0.9, 0.012, mat.tray));
  const cardPivots: any[] = [];
  { const n = 10, geo = new THREE.BoxGeometry(0.3, 0.008, 0.44);
    for (let i = 0; i < n; i++) { const a = (i / n) * TAU, holder = new THREE.Group(), pivot = new THREE.Group(), flip = new THREE.Group();
      holder.rotation.y = -a; holder.position.set(Math.sin(a) * 0.28, 0.012, -Math.cos(a) * 0.28);
      flip.position.z = -0.24; flip.add(new THREE.Mesh(geo, [mat.cardEdge, mat.cardEdge, mat.cardF, mat.cardB, mat.cardEdge, mat.cardEdge])); pivot.add(flip); holder.add(pivot); cards.add(holder); cardPivots.push({ pivot, flip }); } }
  const papers = mk(-0.125, -0.98, 0.9);
  const sheets = [0, 1, 2].map((i) => { const d = disc(0.9, 0.006, { side: mat.cardEdge, top: mat.paper[i], bottom: mat.cardEdge }); d.position.y = 0.012 - i * 0.012; papers.add(d); return d; });
  const route = mk(-0.175, -1.68, 0.92); route.add(disc(0.92, 0.028, { side: mat.brassSoft, top: mat.route, bottom: mat.brassSoft }));
  const body = mk(0, -2.45, 1.08);
  { const pts = [[0, -0.34], [0.86, -0.34], [1.0, -0.29], [1.07, -0.18], [1.08, -0.04], [1.05, 0.03], [0.99, 0.045], [0.955, 0.03], [0.955, -0.2], [0, -0.2]].map(([x, y]) => new THREE.Vector2(x, y));
    body.add(new THREE.Mesh(new THREE.LatheGeometry(pts, 128), mat.ceramic));
    const lip = new THREE.Mesh(new THREE.TorusGeometry(1.02, 0.022, 12, 160), mat.brass); lip.rotation.x = Math.PI / 2; lip.position.y = 0.04; body.add(lip);
    const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.09, 0.2, 32), mat.brass); stem.rotation.x = Math.PI / 2; stem.position.set(0, -0.14, -1.16); body.add(stem);
    const crown = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.09, 40), mat.brassSoft); crown.rotation.x = Math.PI / 2; crown.position.set(0, -0.14, -1.29); body.add(crown);
    const bow = new THREE.Mesh(new THREE.TorusGeometry(0.17, 0.028, 16, 64), mat.brass); bow.rotation.x = Math.PI / 2; bow.position.set(0, -0.14, -1.46); body.add(bow); }
  rig.traverse((o: any) => { if (o.isMesh) { o.castShadow = !o.userData.glass; o.receiveShadow = !o.userData.glass; } });

  // lights
  const key = new THREE.DirectionalLight(0xfff4e2, 1.05); key.position.set(4, 13, 5); key.target.position.set(0, 3, 0); scene.add(key, key.target);
  key.castShadow = true; key.shadow.mapSize.set(lowEnd ? 1024 : 2048, lowEnd ? 1024 : 2048); key.shadow.bias = -0.0004; key.shadow.normalBias = 0.02; key.shadow.radius = 4;
  { const c = key.shadow.camera; c.left = -4.5; c.right = 4.5; c.top = 5; c.bottom = -5; c.near = 1; c.far = 30; }
  const rimL = new THREE.DirectionalLight(0xffffff, 0.6); rimL.position.set(-5, 3, -4); scene.add(rimL);
  const hemi = new THREE.HemisphereLight(0xffffff, 0x000000, 0.35); scene.add(hemi);
  const cursorLight = new THREE.PointLight(0xffffff, 0, 7, 2); scene.add(cursorLight);

  // ---------- the streak: filaments of light spiralling around the column ----------
  const NF = lowEnd ? 36 : 72, NP = lowEnd ? 90 : 150;
  const sT = new Float32Array(NF * (NP - 1) * 2), sS = new Float32Array(NF * (NP - 1) * 6);
  { let k = 0; for (let f = 0; f < NF; f++) { const s = [Math.random(), Math.random(), Math.random()]; for (let i = 0; i < NP - 1; i++) for (let e = 0; e < 2; e++) { sT[k] = (i + e) / (NP - 1); sS[k * 3] = s[0]; sS[k * 3 + 1] = s[1]; sS[k * 3 + 2] = s[2]; k++; } } }
  const streakGeo = new THREE.BufferGeometry();
  streakGeo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(sT.length * 3), 3));
  streakGeo.setAttribute("aT", new THREE.BufferAttribute(sT, 1)); streakGeo.setAttribute("aSeed", new THREE.BufferAttribute(sS, 3));
  const streakMat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    uniforms: { uTime: { value: 0 }, uEnergy: { value: 0 }, uA: { value: new THREE.Color() }, uB: { value: new THREE.Color() }, uGain: { value: 1 }, uTwist: { value: 0 } },
    vertexShader: `attribute float aT; attribute vec3 aSeed; uniform float uTime,uEnergy,uTwist; varying float vA; varying float vM;
      void main(){ float t = aT; float bell = sin(t*3.14159);
        float ang = t*6.2831*(1.5+uTwist) + .6 + aSeed.x*.7 + uTime*.12;
        float rad = mix(13., 1.55 + aSeed.y*1.2, pow(bell,.55));
        float y = mix(12.5,-.2,t) + (aSeed.z-.5)*1.1*bell;
        vec3 p = vec3(cos(ang)*rad, y, sin(ang)*rad);
        p += .1*vec3(sin(t*21.+uTime*1.3+aSeed.x*30.), cos(t*17.+uTime+aSeed.y*30.), sin(t*13.-uTime*1.1+aSeed.z*30.))*(.5+uEnergy*1.5);
        float head = fract(t - uTime*(.07+aSeed.x*.06)*(1.+uEnergy*2.) - aSeed.y*3.);
        vA = (.018 + pow(head,9.)*1.1) * bell * (.5+uEnergy*1.1); vM = aSeed.z;
        gl_Position = projectionMatrix*modelViewMatrix*vec4(p,1.); }`,
    fragmentShader: `uniform vec3 uA,uB; uniform float uGain; varying float vA; varying float vM; void main(){ gl_FragColor = vec4(mix(uA,uB,vM)*vA*uGain,1.); }`,
  });
  const streak = new THREE.LineSegments(streakGeo, streakMat); streak.frustumCulled = false; scene.add(streak);

  // ---------- Pip, drawn from the real mascot art as a dense volume of particles; the cursor vaporises him ----------
  let pip: any = null, pipMat: any = null, trailI = 0, trailT = 0;
  const trail = Array.from({ length: 8 }, () => new THREE.Vector4(99, 99, 99, 0));
  let pipSrc = "";
  async function buildPip(svg0: string) {
    // Pip wears the active theme: the same colour slots the site recolours (--pip-*), with a palette-derived fallback
    const cs = getComputedStyle(document.documentElement), pv = (n: string, f: RGB) => cs.getPropertyValue(n).trim() || css(f);
    const swap: [string, string][] = [["#1C3A31", pv("--pip-body", mix(pal.b1, [0, 0, 0], 0.25))], ["#2B5145", pv("--pip-wing", mix(pal.b1, pal.a2, 0.25))], ["#5E8572", pv("--pip-line", pal.a2)],
      ["#C9A96A", pv("--pip-gold", pal.a)], ["#8C6E3A", pv("--pip-gold-dk", mix(pal.a, [0, 0, 0], 0.35))], ["#0F1F1A", pv("--pip-belly", mix(pal.bg, [0, 0, 0], 0.2))], ["#14201B", css(mix(pal.bg, [0, 0, 0], 0.3))]];
    let svg = svg0; for (const [from, to] of swap) svg = svg.split(from).join(to);
    const h = 250, w = Math.round((h * 212) / 230);
    const img = new Image();
    await new Promise<void>((res, rej) => { img.onload = () => res(); img.onerror = () => rej(new Error("pip")); img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg.replace("<svg ", `<svg width="${w}" height="${h}" `)); });
    const c = cv(w, h), g = c.getContext("2d", { willReadFrequently: true })!; g.drawImage(img, 0, 0, w, h);
    const d = g.getImageData(0, 0, w, h).data, dist = new Float32Array(w * h), inside: number[] = [];
    for (let k = 0; k < w * h; k++) { if (d[k * 4 + 3] > 128) { dist[k] = 1e4; inside.push(k); } }
    if (inside.length < 500) return;
    for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { const k = y * w + x; if (dist[k]) dist[k] = Math.min(dist[k], dist[k - 1] + 1, dist[k - w] + 1, dist[k - w - 1] + 1.4, dist[k - w + 1] + 1.4); }
    for (let y = h - 2; y > 0; y--) for (let x = w - 2; x > 0; x--) { const k = y * w + x; if (dist[k]) dist[k] = Math.min(dist[k], dist[k + 1] + 1, dist[k + w] + 1, dist[k + w + 1] + 1.4, dist[k + w - 1] + 1.4); }
    let maxD = 1; for (const k of inside) if (dist[k] < 1e4 && dist[k] > maxD) maxD = dist[k];
    const N = lite ? 9000 : lowEnd ? 14000 : 44000, H3 = 2.75, W3 = (H3 * w) / h;
    const pos = new Float32Array(N * 3), colr = new Float32Array(N * 3), seed = new Float32Array(N * 3);
    for (let i = 0; i < N; i++) {
      const k = inside[(Math.random() * inside.length) | 0], px = k % w, py = (k / w) | 0;
      const t = Math.sqrt(Math.min(1, dist[k] / (maxD * 0.6))), front = Math.random() < 0.72;
      pos[i * 3] = ((px + Math.random()) / w - 0.5) * W3; pos[i * 3 + 1] = (1 - (py + Math.random()) / h) * H3;
      pos[i * 3 + 2] = (front ? 1 : -1) * 0.46 * t * (0.8 + 0.2 * Math.random());
      const sh = front ? 1 : 0.55; colr[i * 3] = (d[k * 4] / 255) * sh; colr[i * 3 + 1] = (d[k * 4 + 1] / 255) * sh; colr[i * 3 + 2] = (d[k * 4 + 2] / 255) * sh;
      seed[i * 3] = Math.random(); seed[i * 3 + 1] = Math.random(); seed[i * 3 + 2] = Math.random();
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("aCol", new THREE.BufferAttribute(colr, 3)); geo.setAttribute("aSeed", new THREE.BufferAttribute(seed, 3));
    pipMat = new THREE.ShaderMaterial({
      uniforms: { uTime: { value: 0 }, uForm: { value: 0 }, uSize: { value: 1 }, uTrail: { value: trail }, uGlow: { value: col(pal.a3) }, uGain: { value: 1.25 } },
      vertexShader: `attribute vec3 aSeed; attribute vec3 aCol; uniform float uTime,uForm,uSize; uniform vec4 uTrail[8]; uniform vec3 uGlow; varying vec3 vC; varying float vA;
        void main(){ vec3 home = position; home.y += sin(uTime*1.4)*.02*smoothstep(.2,2.,home.y); home.xz *= 1.+sin(uTime*1.4)*.01;
          float f = smoothstep(aSeed.x*.55, aSeed.x*.55+.45, uForm);
          float ang = aSeed.y*6.2831 + uTime*(.25+aSeed.z*.4); float rad = 1.6 + aSeed.x*4.5;
          vec3 p = mix(vec3(cos(ang)*rad, .4+aSeed.z*7., sin(ang)*rad), home, f);
          float k = 0.; vec2 away = vec2(0.,1.);
          for(int i=0;i<8;i++){ vec2 dd = p.xy-uTrail[i].xy; float w = smoothstep(.6,.1,length(dd))*uTrail[i].w; if(w>k){ k = w; away = dd; } }
          k *= f; float ph = fract(uTime*(.3+aSeed.y*.45)+aSeed.x*7.);
          vec3 n = vec3(sin(uTime*2.+aSeed.x*50.+p.y*4.), cos(uTime*1.7+aSeed.y*50.+p.x*4.), sin(uTime*2.3+aSeed.z*50.));
          p += k*(vec3(normalize(away+vec2(.001))*(.2+ph*.95), .4*ph) + vec3(0.,ph*1.35,0.) + n*(.1+ph*.4));
          vA = (1.-k*ph*.92)*smoothstep(0.,.25,uForm+f*.2);
          vC = mix(aCol, uGlow, clamp(k*.55 + (1.-f)*.8, 0., 1.));
          vec4 mv = modelViewMatrix*vec4(p,1.); gl_Position = projectionMatrix*mv; gl_PointSize = uSize*(.85+aSeed.z*.5)*(1.-k*ph*.55)/(-mv.z); }`,
      fragmentShader: `uniform float uGain; varying vec3 vC; varying float vA; void main(){ vec2 c = gl_PointCoord-.5; float r = length(c); if(r>.5) discard;
          if(vA < fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)) discard;
          gl_FragColor = vec4(pow(vC,vec3(2.2))*uGain*(1.-r*.7),1.); }`,
    });
    if (pip) { scene.remove(pip); pip.geometry.dispose(); pip.material.dispose(); }
    pip = new THREE.Points(geo, pipMat); pip.frustumCulled = false; pip.position.set(0, 0.36, 0); pip.visible = false; scene.add(pip);
  }

  // dust
  const DUST = lowEnd ? 140 : 300, dustGeo = new THREE.BufferGeometry(), dp = new Float32Array(DUST * 3);
  for (let i = 0; i < DUST; i++) { dp[i * 3] = (Math.random() - 0.5) * 22; dp[i * 3 + 1] = Math.random() * 10; dp[i * 3 + 2] = (Math.random() - 0.5) * 22; }
  dustGeo.setAttribute("position", new THREE.BufferAttribute(dp, 3));
  const dustMat = new THREE.PointsMaterial({ size: 0.014, transparent: true, opacity: 0.35, depthWrite: false, blending: THREE.AdditiveBlending, sizeAttenuation: true });
  const dust = new THREE.Points(dustGeo, dustMat); scene.add(dust);

  // ---------- post: aberration, motion blur, tech displacement, glow, grain, tone map ----------
  const rt = new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: lowEnd ? 0 : 4 });
  rt.depthTexture = new THREE.DepthTexture(4, 4);
  const postMat = new THREE.ShaderMaterial({
    depthTest: false, depthWrite: false,
    uniforms: { tD: { value: rt.texture }, tZ: { value: rt.depthTexture }, uRes: { value: new THREE.Vector2(1, 1) }, uBlur: { value: 0 }, uCA: { value: 0.0015 }, uGlitch: { value: 0 }, uTime: { value: 0 }, uC: { value: new THREE.Vector2(0.5, 0.5) }, uExp: { value: 1 }, uVig: { value: 0.5 },
      uNear: { value: 0.1 }, uFar: { value: 140 }, uFocus: { value: 6 }, uDof: { value: 1 }, uFade: { value: 0 }, uFog: { value: new THREE.Color() } },
    vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy,0.,1.); }`,
    fragmentShader: `uniform sampler2D tD,tZ; uniform vec2 uRes,uC; uniform vec3 uFog; uniform float uBlur,uCA,uGlitch,uTime,uExp,uVig,uNear,uFar,uFocus,uDof,uFade; varying vec2 vUv;
      float h1(float n){ return fract(sin(n)*43758.5453); } float h2(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
      float lin(float d){ float z = d*2.-1.; return 2.*uNear*uFar/(uFar+uNear-z*(uFar-uNear)); }
      void main(){ vec2 uv = vUv;
        float band = floor(uv.y*26.) + floor(uTime*14.)*7.; float bx = floor(uv.x*9. + h1(band)*9.);
        float on = step(1.-uGlitch*.75, h1(band*1.7)); uv.x += (h1(band+bx*3.1)-.5)*.06*uGlitch*on;
        vec2 px = 1./uRes; vec2 d = uv-uC; float r2 = dot(d,d);
        float z = .2*(lin(texture2D(tZ,uv).x)+lin(texture2D(tZ,uv+px*vec2(2.5,0.)).x)+lin(texture2D(tZ,uv-px*vec2(2.5,0.)).x)+lin(texture2D(tZ,uv+px*vec2(0.,2.5)).x)+lin(texture2D(tZ,uv-px*vec2(0.,2.5)).x)); float coc = clamp(abs(z-uFocus)/uFocus-.1,0.,1.)*uDof; float R = coc*${lowEnd ? "7." : "10."};
        vec3 c = vec3(0.); const int N = ${lowEnd ? 6 : 11}; float jit = 0.;
        if(R < .3 && uBlur < .0015){ c = texture2D(tD, uv).rgb; } else {
        for(int i=0;i<N;i++){ float fi = float(i); float rr = sqrt((fi+.5)/float(N)); float a = fi*2.39996+jit; float s = 1.-uBlur*fi/float(N-1);
          c += texture2D(tD, uC + (d + vec2(cos(a),sin(a))*rr*R*px)*s).rgb; }
        c /= float(N); }
        float ca = uCA*(1.+r2*3.) + uGlitch*.01*on;
        c.r = mix(c.r, texture2D(tD,uC+d*(1.+ca)).r, .75); c.b = mix(c.b, texture2D(tD,uC+d*(1.-ca)).b, .75);
        vec3 g = vec3(0.);
        for(int i=0;i<6;i++){ float a = float(i)*1.0472+jit; g += max(texture2D(tD,uv+vec2(cos(a),sin(a))*px*12.).rgb-1.25,0.); }
        c += min(g*.07, vec3(.7));
        c *= uExp; c = clamp((c*(2.51*c+.03))/(c*(2.43*c+.59)+.14),0.,1.);
        c *= 1.-uVig*smoothstep(.12,.95,r2*1.6);
        c = mix(uFog, c, uFade);
        c += (h2(vUv*uRes+fract(uTime)*91.)-.5)*.022;
        gl_FragColor = vec4(pow(c,vec3(1./2.2)),1.); }`,
  });
  const postScene = new THREE.Scene(), postCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  { const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), postMat); q.frustumCulled = false; postScene.add(q); }

  function applyPalette() {
    pal = readPalette();
    const old = scene.environment; scene.environment = buildEnv(); old?.dispose?.();
    const brass = mix(pal.a, [255, 214, 150], 0.25);
    mat.brass.color.copy(col(brass)); mat.brassSoft.color.copy(col(mix(brass, pal.b2, 0.25))); mat.knurl.color.copy(col(mix(brass, pal.b2, 0.55)));
    mat.ceramic.color.copy(col(mix(pal.b1, [0, 0, 0], 0.15))); 
    mat.route.color.copy(col(mix(brass, pal.b2, 0.35)));
    mat.needleN.color.copy(col(mix(pal.a, [190, 60, 40], 0.45))); mat.core.color.copy(col(pal.a3)); mat.core.emissive.copy(col(pal.a3));
    mat.tray.color.copy(col(mix(pal.b1, pal.a, 0.25))); mat.stone.color.copy(col(mix(pal.bg, pal.b1, 0.45)));
    mat.glow.color.copy(col(pal.a3)).multiplyScalar(pal.dark ? 2.4 : 1.4);
    drawDial(cDial); drawRouteBase(cRoute); cPaper.forEach((c, i) => drawPaper(c, i)); drawCard(cCardF, false); drawCard(cCardB, true);
    [tDial, tRoute, ...tPaper, tCardF, tCardB].forEach((t) => (t.needsUpdate = true)); routeT = -1;
    const fogC = col(pal.dark ? mix(pal.bg, pal.b1, 0.3) : mix(pal.bg, pal.mute, 0.15));
    fog.color.copy(fogC); scene.background = fogC.clone(); postMat.uniforms.uFog.value.copy(fogC); mistMat.color.copy(col(mix(pal.bg, pal.a2, pal.dark ? 0.35 : 0.1))); coneMat.uniforms.uC.value.copy(col(pal.a3)); cursorLight.color.copy(col(mix(pal.a3, [255, 255, 255], 0.5)));
    terrainMat.uniforms.uFog.value.copy(fogC); terrainMat.uniforms.uLow.value.copy(col(mix(pal.bg, [0, 0, 0], pal.dark ? 0.35 : 0.0)));
    terrainMat.uniforms.uHigh.value.copy(col(mix(pal.bg, pal.b1, 0.75))); terrainMat.uniforms.uLine.value.copy(col(pal.a));
    halo.material.color.copy(col(pal.a2)); halo.material.opacity = pal.dark ? 0.2 : 0.14; beam.material.color.copy(col(pal.a3));
    dustMat.color.copy(col(pal.a3)); coreLight.color.copy(col(pal.a3)); hemi.color.copy(col(mix(pal.a2, [255, 255, 255], 0.5))); hemi.groundColor.copy(col(pal.bg));
    streakMat.uniforms.uA.value.copy(col(pal.a)); streakMat.uniforms.uB.value.copy(col(pal.a2)); streakMat.uniforms.uGain.value = pal.dark ? 0.8 : 0.4;
    if (pipMat) pipMat.uniforms.uGlow.value.copy(col(pal.a3));
    if (pipSrc) window.setTimeout(() => { if (running) buildPip(pipSrc).then(resize).catch(() => {}); }, 160);
    ghosts.forEach((g) => g.material.color.copy(col(pal.ink)));
    postMat.uniforms.uExp.value = pal.dark ? 0.82 : 0.75; postMat.uniforms.uVig.value = pal.dark ? 0.55 : 0.2;
  }
  applyPalette();
  const offPal = onPaletteChange(applyPalette);

  // ---------- camera framing per part: [distance, elevation] ----------
  const FRAME: [number, number][] = [[5.2, 0.34], [5.4, 0.44], [4.4, 0.72], [5.0, 0.78], [5.0, 0.56], [5.2, 0.6], [5.0, 0.76], [5.6, 0.4]];
  const HOVER = 1.75, LIFT = 1.7;

  let W = 1, H = 1, q = lite ? 0.75 : 1, target = 0, p = 0, raf = 0, running = true, visible = true, last = performance.now(), time = 0, mx = 0, my = 0, vel = 0, idle = 0, slow = 0, frames = 0;
  const cur = parts.map((g) => g.userData.rest as number);
  let shadowTick = 0, sizeDirty = false;
  const io = new IntersectionObserver((es) => { for (const e of es) visible = e.isIntersecting; });
  io.observe(canvas);
  const ro = new ResizeObserver(() => { sizeDirty = true; });
  ro.observe(canvas);
  function resize() {
    const r = canvas.getBoundingClientRect(); W = Math.max(1, r.width); H = Math.max(1, r.height);
    const dpr = Math.min(window.devicePixelRatio || 1, lite ? 1 : 1.5) * q;
    renderer.setPixelRatio(dpr); renderer.setSize(W, H, false); rt.setSize(Math.round(W * dpr), Math.round(H * dpr)); postMat.uniforms.tZ.value = rt.depthTexture;
    postMat.uniforms.uRes.value.set(W * dpr, H * dpr); if (pipMat) pipMat.uniforms.uSize.value = H * dpr * 0.046;
    camera.aspect = W / H; camera.updateProjectionMatrix();
  }
  resize();
  let cine = cinematic, introDur = cinematic ? 9 : 1.5;
  let dragging = false, moved = 0, dAz = 0, dEl = 0, vAz = 0, vEl = 0, lx0 = 0, ly0 = 0, hover = -1, pick = -1, sx = 0, sy = 0, intro = 0;
  const hov = new Array(PART_COUNT).fill(0);
  const onMove = (e: PointerEvent) => {
    mx = (e.clientX / window.innerWidth) * 2 - 1; my = (e.clientY / window.innerHeight) * 2 - 1; sx = e.clientX; sy = e.clientY;
    if (dragging) { const ddx = e.clientX - lx0, ddy = e.clientY - ly0; lx0 = e.clientX; ly0 = e.clientY; moved += Math.abs(ddx) + Math.abs(ddy); vAz = -ddx * 0.006; vEl = ddy * 0.004; dAz += vAz; dEl = Math.max(-0.5, Math.min(0.7, dEl + vEl)); }
  };
  const onDown = (e: PointerEvent) => { if (e.button !== 0 || e.pointerType === "touch") return; const t = e.target as Element; if (t.closest("a,button,.cx-panel,header,footer,.cx-label")) return; const r = canvas.getBoundingClientRect(); if (r.top > 4 || r.bottom < window.innerHeight - 4) return; dragging = true; moved = 0; lx0 = e.clientX; ly0 = e.clientY; };
  const onUp = () => { if (dragging && moved < 6 && hover >= 0) pick = hover; dragging = false; };
  window.addEventListener("pointermove", onMove, { passive: true }); window.addEventListener("pointerdown", onDown); window.addEventListener("pointerup", onUp); window.addEventListener("pointercancel", onUp);
  window.addEventListener("resize", resize);
  const v = new THREE.Vector3(), v2 = new THREE.Vector3(), right = new THREE.Vector3(), ray = new THREE.Raycaster(), plane = new THREE.Plane(), nrm = new THREE.Vector3();
  const state: FrameState = { hover: -1, drag: false, mx: 0, my: 0, intro: 0, p: 0, explode: 0, overview: 0, side: 0, cross: 0, final: 0, focus: new Array(PART_COUNT).fill(0), anchors: parts.map(() => ({ x: 0, y: 0, r: 0 })) };

  function frame(now: number, force = false) {
    if (!force) raf = requestAnimationFrame((t) => frame(t));
    if (!force && getProgress) target = Math.min(1, Math.max(0, getProgress()));   // cached by the page on scroll/resize: no layout read here
    if (!force && (!running || !visible || document.hidden)) { last = now; return; }
    if (sizeDirty && !force) { sizeDirty = false; resize(); }
    if (lite && !force && now - last < 30) return;   // lite: cap at ~30 fps, which halves GPU and CPU load
    const raw = (now - last) / 1000, dt = force ? 0.016 : Math.min(0.05, raw); last = now; time += dt;
    // adaptive quality: step the resolution down if frames are slow
    if (!force && raw < 0.2) { frames++; if (raw > 0.03) slow++; if (frames >= 90) { if (slow > 45 && q > 0.6) { q -= 0.15; resize(); } frames = slow = 0; } }
    const p0 = p; p += (target - p) * (1 - Math.exp(-dt * (phone() ? 6 : 10)));
    intro = force ? 1 : Math.min(1, intro + Math.min(0.1, raw) / introDur); const inE = cine ? Math.pow(smooth(0.04, 1, intro), 1.7) : 1 - Math.pow(1 - intro, 3);
    if (intro >= 1) cine = false;
    fog.density = 0.052 + (cine ? (1 - inE) * 0.1 : 0); terrainMat.uniforms.uDen.value = fog.density;
    vel += (Math.abs(p - p0) / Math.max(dt, 0.001) - vel) * 0.1; if (force) vel = 0;
    const isPhone = phone();

    // timeline
    const explode = smooth(0.05, 0.16, p) * (1 - smooth(END + 0.005, 0.955, p));
    let sum = 0, cross = 0;
    for (let i = 0; i < PART_COUNT; i++) {
      const a = SEG0 + SEG * i, b = a + SEG;
      const w = smooth(a - SEG * 0.18, a + SEG * 0.3, p) * (1 - smooth(b - SEG * 0.3, b + SEG * 0.18, p));
      state.focus[i] = w; sum += w;
    }
    if (sum > 1) { for (let i = 0; i < PART_COUNT; i++) state.focus[i] /= sum; sum = 1; }
    for (let i = 0; i < PART_COUNT - 1; i++) cross += 4 * state.focus[i] * state.focus[i + 1];
    const enter = 4 * smooth(SEG0 - SEG * 0.18, SEG0 + SEG * 0.3, p) * (1 - smooth(SEG0 - SEG * 0.18, SEG0 + SEG * 0.3, p));
    const leave = 4 * smooth(END - SEG * 0.3, END + SEG * 0.18, p) * (1 - smooth(END - SEG * 0.3, END + SEG * 0.18, p));
    cross = Math.min(1, cross + enter * 0.7 + leave * 0.7);
    const heroW = 1 - smooth(0.02, 0.12, p), finalW = smooth(0.9, 0.975, p);
    const overview = explode * (1 - sum) * (1 - smooth(END - 0.02, END + 0.02, p));
    const rest = 1 - sum, f = state.focus;

    // column layout (parts lag a little behind their targets so the stack feels alive)
    rig.position.y = HOVER + LIFT * explode + finalW * 0.15 + Math.sin(time * 0.7) * 0.05;
    rig.position.x = -2.05 * finalW; rig.position.z = 0.4 * finalW;
    rig.scale.setScalar(1 - finalW * 0.55);
    for (let i = 0; i < PART_COUNT; i++) {
      const g = parts[i], u = g.userData; let y = u.rest + (u.apart - u.rest) * explode;
      for (let j = 0; j < PART_COUNT; j++) if (j !== i) y += f[j] * (i < j ? 1.4 : -1.4);
      cur[i] = force ? y : cur[i] + (y - cur[i]) * (1 - Math.exp(-dt * (16 - i * 1.2)));
      hov[i] += ((hover === i ? 1 : 0) - hov[i]) * (1 - Math.exp(-dt * 10));
      u.y = cur[i]; g.position.y = cur[i] + Math.sin(time * 0.8 + i * 1.7) * 0.035 * explode + hov[i] * 0.07 + u.apart * (cine ? 1.25 : 0.16) * (1 - inE);
      g.scale.setScalar(1 + hov[i] * 0.07);
      g.rotation.z = Math.sin(time * 0.6 + i * 2.1) * 0.035 * explode * (1 - f[i]);
    }
    rig.rotation.x = (1 - explode) * (1.12 - finalW * 0.25) + my * 0.04 * (1 - explode);
    rig.rotation.y = (Math.sin(time * 0.4) * 0.12 + mx * 0.22) * (1 - explode);
    idle += dt * 0.14 * explode;
    spin.rotation.y = idle * explode + Math.round(idle / TAU) * TAU * (1 - explode) + (1 - inE) * (cine ? 10 : 2.4);

    // camera: orbit the column, swinging round between parts
    let ty = 0, dist = 0, el = 0;
    for (let i = 0; i < PART_COUNT; i++) { ty += f[i] * (rig.position.y + parts[i].userData.y); dist += f[i] * FRAME[i][0] * (isPhone ? 1.5 : 1); el += f[i] * FRAME[i][1]; }
    const heroDist = isPhone ? 11.5 : 7.4, overDist = isPhone ? 19 : 15;
    ty += rest * (rig.position.y - finalW * 0.25);
    dist += rest * (heroDist + (overDist - heroDist) * explode + finalW * (isPhone ? 0.5 : 1.6));
    el += rest * (0.07 + 0.1 * explode + finalW * 0.06);
    dist -= cross * 1.1;                                                   // dolly through on the way to the next part
    let az = 0.45 * smooth(0.05, 0.16, p) + (TAU * 2 - 0.45 - 1.2 * PART_COUNT) * smooth(END, 0.96, p);
    for (let i = 0; i < PART_COUNT; i++) { const a = SEG0 + SEG * i; az += 1.2 * smooth(a - SEG * 0.32, a + SEG * 0.3, p); }
    if (!dragging) { dAz += vAz; vAz *= Math.exp(-dt * 4); dAz *= Math.exp(-dt * 1.6); dEl *= Math.exp(-dt * 1.6); if (Math.abs(dAz) > Math.PI) dAz -= Math.sign(dAz) * TAU; }
    az += mx * 0.1 + dAz; el = Math.max(0.03, Math.min(1.25, el - my * 0.04 + dEl)); dist += (1 - inE) * (cine ? 30 : 5); if (cine) { az -= (1 - inE) * 1.9; el += (1 - inE) * 0.22; }
    camera.fov = 32 + Math.min(6, vel * 20) + cross * 4; camera.updateProjectionMatrix();
    camera.position.set(Math.sin(az) * Math.cos(el) * dist, ty + Math.sin(el) * dist, Math.cos(az) * Math.cos(el) * dist);
    if (camera.position.y < 0.6) camera.position.y = 0.6;
    camera.lookAt(0, ty, 0);
    let ci = 0; for (let i = 0; i < PART_COUNT; i++) if (f[i] > f[ci]) ci = i;
    camera.rotateZ(cross * 0.1 * (ci % 2 ? 1 : -1));
    const side = Math.min(1, overview + sum);
    const panelW = Math.min(430, W * 0.38), margin = Math.max(W * 0.05, 24);
    if (isPhone) camera.setViewOffset(W, H, W * 0.2 * overview, H * (0.2 * sum - 0.02 * overview + 0.15 * heroW + 0.16 * finalW), W, H);
    else camera.setViewOffset(W, H, ((panelW + margin) / 2) * sum + 130 * overview - Math.min(W * 0.2, H * 0.42) * (heroW + finalW), H * (0.05 * heroW + 0.02 * finalW), W, H);

    // part behaviour
    lens.rotation.x = -0.3 * f[0] * Math.sin(time * 0.8);
    bezel.rotation.y = f[1] * (Math.floor(time * 2) / 60) * TAU * 3;
    needleArm.rotation.y = -spin.rotation.y - rig.rotation.y + 0.35 + Math.sin(time * 1.3) * 0.06 + mx * 0.5 + f[2] * Math.sin(time * 2.2) * 0.5;
    mat.core.emissiveIntensity = 2.4 + Math.sin(time * 2.4) * 0.6 + f[2] * 2.5; coreLight.intensity = 0.8 + f[2] * 2.4;
    dial.rotation.y = f[3] * Math.sin(time * 0.5) * 0.25;
    cardPivots.forEach((c, i) => { const k = smooth(0, 1, f[4] * 1.6 - i * 0.05); c.pivot.rotation.x = k * (0.55 + 0.12 * Math.sin(time * 1.2 + i)); c.flip.rotation.z = i === 0 ? smooth(0.55, 1, f[4]) * Math.PI * (0.5 + 0.5 * Math.sin(time * 0.9 - 1.2)) : 0; });
    sheets.forEach((s, i) => { s.position.y = 0.012 - i * 0.012 - i * 0.34 * f[5] + (i === 0 ? 0.1 * f[5] : 0); s.rotation.y = i * 0.5 * f[5]; });
    const rtv = Math.round(smooth(0.15, 0.95, f[6] + overview * 0.4) * 60) / 60;
    if (rtv !== routeT) { routeT = rtv; drawRouteGlow(cGlow, rtv); tGlow.needsUpdate = true; }

    // atmosphere
    const energy = Math.min(1, vel * 3 + cross * 0.6 + (cine ? (1 - inE) * 0.8 : 0));
    streakMat.uniforms.uTime.value = time; streakMat.uniforms.uEnergy.value += (energy - streakMat.uniforms.uEnergy.value) * 0.12; streakMat.uniforms.uTwist.value = p * 0.6;
    streak.rotation.y = -az * 0.35 + time * 0.03;
    terrainMat.uniforms.uTime.value = time; dust.rotation.y = time * 0.015;
    ghosts.forEach((g, i) => { g.position.y = g.userData.y + Math.sin(time * 0.2 + i) * 0.3; });
    ringLight.rotation.z = time * 0.1; floorRing.scale.setScalar(1 + Math.sin(time * 1.5) * 0.01);
    beam.material.opacity = 0.05 + 0.08 * explode + 0.06 * finalW;

    // Pip: forms at the end; wherever the cursor passes he turns to vapour and re-forms
    for (const t of trail) t.w *= Math.exp(-dt * 1.5);
    if (pip) {
      pipMat.uniforms.uTime.value = time; pipMat.uniforms.uForm.value = smooth(0.905, 0.985, p); pip.visible = p > 0.885;
      pip.rotation.y = az + mx * 0.3; pip.rotation.x = my * 0.1;
      if (finalW > 0.05 && !isPhone) {
        camera.updateMatrixWorld(); pip.updateMatrixWorld(); camera.getWorldDirection(nrm); plane.setFromNormalAndCoplanarPoint(nrm, v.set(0, 1.7, 0));
        ray.setFromCamera(v2.set(mx, -my, 0), camera);
        const hit = ray.ray.intersectPlane(plane, v);
        if (hit) { pip.worldToLocal(hit); trailT += dt; const cur2 = trail[trailI]; if (trailT > 0.05 && Math.hypot(cur2.x - hit.x, cur2.y - hit.y) > 0.07) { trailT = 0; trailI = (trailI + 1) % 8; } trail[trailI].set(hit.x, hit.y, hit.z, 1); }
      }
    }

    // cursor: a light that follows the pointer, and hover on parts in the overview
    camera.updateMatrixWorld(); camera.getWorldDirection(nrm); plane.setFromNormalAndCoplanarPoint(nrm, v.set(0, ty, 0));
    ray.setFromCamera(v2.set(mx, -my, 0), camera);
    if (ray.ray.intersectPlane(plane, v)) { v.addScaledVector(nrm, -1.4); cursorLight.position.lerp(v, 1 - Math.exp(-dt * 12)); }
    cursorLight.intensity = (isPhone ? 0 : 2.4) * (0.35 + 0.65 * side) * (1 - finalW);
    hover = -1;
    if (overview > 0.6 && !isPhone && !dragging) { const r = canvas.getBoundingClientRect(); for (let i = 0; i < PART_COUNT; i++) { const a = state.anchors[i]; if (Math.abs(sy - r.top - a.y) < Math.max(18, H * 0.028) && Math.abs(sx - r.left - a.x) < a.r * 1.05) { hover = i; break; } } }
    coneMat.uniforms.uTime.value = time; coneMat.uniforms.uK.value = (pal.dark ? 0.16 : 0.06) * (0.5 + 0.5 * explode + 0.4 * finalW);
    mist.rotation.y = time * 0.012;
    postMat.uniforms.uNear.value = camera.near; postMat.uniforms.uFar.value = camera.far; postMat.uniforms.uFocus.value = dist;
    postMat.uniforms.uDof.value = (0.55 + 0.45 * sum) * (1 - 0.5 * overview); postMat.uniforms.uFade.value = smooth(0, cine ? 0.22 : 0.55, intro);

    // render + post
    postMat.uniforms.uTime.value = time;
    postMat.uniforms.uBlur.value = Math.min(0.045, vel * 0.16 + cross * 0.016);
    postMat.uniforms.uCA.value = 0.0006 + Math.min(0.004, vel * 0.012) + cross * 0.002;
    postMat.uniforms.uGlitch.value = Math.min(0.55, Math.max(0, cross - 0.55) * 1.6 * Math.min(1, vel * 5));
    renderer.shadowMap.needsUpdate = (++shadowTick & 1) === 0 || force;
    renderer.setRenderTarget(rt); renderer.render(scene, camera);
    renderer.setRenderTarget(null); renderer.render(postScene, postCam);

    // screen anchors for captions
    camera.updateMatrixWorld(); right.setFromMatrixColumn(camera.matrixWorld, 0);
    for (let i = 0; i < PART_COUNT; i++) {
      parts[i].getWorldPosition(v); v2.copy(v).addScaledVector(right, parts[i].userData.radius * rig.scale.x);
      v.project(camera); v2.project(camera);
      const a = state.anchors[i]; a.x = (v.x * 0.5 + 0.5) * W; a.y = (-v.y * 0.5 + 0.5) * H; a.r = Math.abs(v2.x - v.x) * 0.5 * W;
    }
    state.intro = intro; state.hover = hover; state.drag = dragging; state.mx = sx; state.my = sy;
    state.p = p; state.explode = explode; state.overview = overview; state.side = side; state.cross = cross; state.final = finalW;
    onFrame(state);
  }
  if (pipSvg) { try { pipSrc = pipSvg; await buildPip(pipSvg); resize(); } catch { /* Pip is optional */ } }
  // compile shaders without blocking the page, then start
  try { if (renderer.compileAsync) { renderer.setRenderTarget(rt); await renderer.compileAsync(scene, camera); await renderer.compileAsync(postScene, postCam); renderer.setRenderTarget(null); } } catch { /* fall through: compile on first frame */ }
  last = performance.now();
  raf = requestAnimationFrame((t) => frame(t));

  return {
    setProgress(x: number) { target = Math.min(1, Math.max(0, x)); },
    resize,
    picked() { const k = pick; pick = -1; return k; },
    skipIntro() { introDur = Math.min(introDur, 1.6); },
    snap(x: number) { target = p = Math.min(1, Math.max(0, x)); frame(performance.now(), true); },
    stop() {
      running = false; cancelAnimationFrame(raf); offPal(); io.disconnect(); ro.disconnect();
      window.removeEventListener("pointermove", onMove); window.removeEventListener("pointerdown", onDown); window.removeEventListener("pointerup", onUp); window.removeEventListener("pointercancel", onUp); window.removeEventListener("resize", resize);
      scene.traverse((o: any) => { o.geometry?.dispose?.(); (Array.isArray(o.material) ? o.material : [o.material]).forEach((m: any) => { m?.map?.dispose?.(); m?.dispose?.(); }); });
      scene.environment?.dispose?.(); rt.dispose(); postMat.dispose(); renderer.dispose();
    },
  };
}
