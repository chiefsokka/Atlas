/* eslint-disable @typescript-eslint/no-explicit-any */
/**
 * Atlas Plaza, campus edition: Pip crosses a university campus at dusk. Hold W / up arrow and he hops along the
 * path, then takes off and flies; he lands by himself at five buildings, each one an Atlas tool, and finishes in
 * the central quad. Same controls and state as the original night-town drive (plaza-scene.ts, kept as a backup).
 */
import { readPalette, onPaletteChange, type RGB } from "@/lib/palette-colors";
import type { PlazaHandle, PlazaState } from "./plaza-scene";

const css = (c: RGB) => `rgb(${c[0]},${c[1]},${c[2]})`;
const mix = (a: RGB, b: RGB, t: number): RGB => [0, 1, 2].map((i) => Math.round(a[i] + (b[i] - a[i]) * t)) as RGB;
const smooth = (a: number, b: number, x: number) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const TAU = Math.PI * 2;
const STOPS = [0.15, 0.32, 0.49, 0.66, 0.83], END = 0.985, VMAX = 10.5, HW = 2.3;
const SIGNS = ["THE LIBRARY", "MEMORY CONSERVATORY", "PIP’S CLOCK TOWER", "COURSEWORK STUDIO", "THE MAP ROOM"];

export async function startCampus(canvas: HTMLCanvasElement, onState: (s: PlazaState) => void, pipSvg?: string): Promise<PlazaHandle> {
  const url = "/vendor/three.module.min.js";
  const THREE: any = await import(/* webpackIgnore: true */ url);
  const low = window.innerWidth < 760;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: "high-performance" });
  renderer.outputColorSpace = THREE.LinearSRGBColorSpace; renderer.toneMapping = THREE.NoToneMapping;
  renderer.shadowMap.enabled = !low; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(50, 1, 0.1, 500);
  let pal = readPalette();
  const col = (c: RGB) => new THREE.Color(css(c));
  const fog = new THREE.FogExp2(0x000000, 0.011); scene.fog = fog;
  let seed = 23; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const cv = (w: number, h = w) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return c; };
  const tex = (c: HTMLCanvasElement, srgb = true, rep = true) => { const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; };

  // environment for reflections: a dusk sky box with a warm horizon
  { const env = new THREE.Scene(); env.add(new THREE.Mesh(new THREE.BoxGeometry(20, 12, 20), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.1, 0.13, 0.22), side: THREE.BackSide })));
    const pl = (w: number, h: number, x: number, y: number, z: number, c: any) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: c, side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); env.add(m); };
    pl(18, 3, 0, -1, -9.5, new THREE.Color(2.2, 1.2, 0.6)); pl(18, 3, 0, -1, 9.5, new THREE.Color(0.9, 0.6, 0.6)); pl(10, 5, 0, 5.8, 0, new THREE.Color(0.5, 0.65, 1.1)); pl(3, 5, -9.5, 1, 0, new THREE.Color(1.4, 1.0, 0.7));
    const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(env, 0.04).texture; pm.dispose(); }

  // ---------- the path ----------
  const P: [number, number][] = [[0, 78], [0, 52], [9, 30], [20, 8], [15, -18], [0, -34], [-19, -41], [-36, -30], [-42, -7], [-32, 14], [-15, 21], [-5, 11], [0, 3.5]];
  const curve = new THREE.CatmullRomCurve3(P.map(([x, z]) => new THREE.Vector3(x, 0, z)), false, "catmullrom", 0.5);
  const LEN = curve.getLength(), UP = new THREE.Vector3(0, 1, 0);
  const NS = 700, samples: any[] = []; for (let i = 0; i <= NS; i++) samples.push(curve.getPointAt(i / NS));
  const distToRoad = (x: number, z: number) => { let m = 1e9; for (let i = 0; i <= NS; i += 4) { const s = samples[i], d = (s.x - x) ** 2 + (s.z - z) ** 2; if (d < m) m = d; } return Math.sqrt(m); };
  const frameAt = (u: number) => { const k = Math.min(1, Math.max(0, u)), p = curve.getPointAt(k), t = curve.getTangentAt(k).normalize(), r = new THREE.Vector3().crossVectors(t, UP).normalize(); return { p, t, r }; };
  const ribbon = (o1: number, y1: number, o2: number, y2: number, mat: any, uvk: number, up = true) => {
    const pos: number[] = [], nor: number[] = [], uv: number[] = [], idx: number[] = [];
    for (let i = 0; i <= NS; i++) { const { p, r } = frameAt(i / NS), d = ((i / NS) * LEN) / uvk;
      pos.push(p.x + r.x * o1, y1, p.z + r.z * o1, p.x + r.x * o2, y2, p.z + r.z * o2); uv.push(0, d, Math.abs(o2 - o1) / uvk, d);
      const n = up ? UP : new THREE.Vector3(-r.x * Math.sign(o1), 0, -r.z * Math.sign(o1)); nor.push(n.x, n.y, n.z, n.x, n.y, n.z); if (i < NS) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
    const m = new THREE.Mesh(g, mat); scene.add(m); return m;
  };

  // ---------- textures ----------
  const paveTex = (() => { const c = cv(256), x = c.getContext("2d")!; x.fillStyle = "#8f8a82"; x.fillRect(0, 0, 256, 256);
    for (let j = 0; j < 8; j++) for (let i = -1; i < 4; i++) { const v = 150 + rnd() * 60, w2 = 64, h2 = 32, ox = (j % 2) * 32; x.fillStyle = `rgb(${v},${v - 4},${v - 12})`; x.fillRect(i * w2 + ox + 1.5, j * h2 + 1.5, w2 - 3, h2 - 3); }
    for (let i = 0; i < 2600; i++) { const v = 90 + rnd() * 120; x.fillStyle = `rgba(${v},${v},${v},.25)`; x.fillRect(rnd() * 256, rnd() * 256, 1.5, 1.5); } return tex(c); })();
  const grassTex = (() => { const c = cv(256), x = c.getContext("2d")!; x.fillStyle = "#c8c8c8"; x.fillRect(0, 0, 256, 256);
    for (let i = 0; i < 14000; i++) { const v = 140 + rnd() * 110; x.fillStyle = `rgba(${v},${v},${v},.4)`; x.fillRect(rnd() * 256, rnd() * 256, 1, 2 + rnd() * 4); }
    for (let i = 0; i < 60; i++) { x.fillStyle = `rgba(${rnd() < 0.5 ? "255,255,255" : "70,70,70"},.07)`; x.beginPath(); x.arc(rnd() * 256, rnd() * 256, 10 + rnd() * 34, 0, TAU); x.fill(); }
    const t = tex(c); t.repeat.set(70, 70); return t; })();
  const stoneTex = (() => { const c = cv(256), x = c.getContext("2d")!; x.fillStyle = "#b9b2a6"; x.fillRect(0, 0, 256, 256);
    for (let j = 0; j < 4; j++) for (let i = -1; i < 3; i++) { const v = 205 + rnd() * 36; x.fillStyle = `rgb(${v},${v - 5},${v - 16})`; x.fillRect(i * 128 + (j % 2) * 64 + 1.5, j * 64 + 1.5, 125, 61); }
    for (let i = 0; i < 2500; i++) { const v = 150 + rnd() * 90; x.fillStyle = `rgba(${v},${v},${v},.22)`; x.fillRect(rnd() * 256, rnd() * 256, 2, 2); } return tex(c); })();
  // one 4x4 sheet of window bays: brick, a stone-framed sash window; a twin sheet says which windows are lit
  const [facadeTex, facadeGlow] = (() => { const c = cv(512), x = c.getContext("2d")!, e = cv(512), y = e.getContext("2d")!; y.fillStyle = "#000"; y.fillRect(0, 0, 512, 512);
    x.fillStyle = "#c9b8ad"; x.fillRect(0, 0, 512, 512);
    for (let j = 0; j < 64; j++) for (let i = -1; i < 17; i++) { const r2 = 150 + rnd() * 50; x.fillStyle = `rgb(${r2},${r2 * 0.62},${r2 * 0.52})`; x.fillRect(i * 32 + (j % 2) * 16 + 1, j * 8 + 1, 30, 6); }
    for (let r = 0; r < 4; r++) for (let k = 0; k < 4; k++) { const ox = k * 128, oy = r * 128;
      x.fillStyle = "#e9e2d4"; x.fillRect(ox + 34, oy + 18, 60, 92); x.fillRect(ox + 28, oy + 106, 72, 8); x.fillRect(ox + 30, oy + 12, 68, 8);
      x.fillStyle = "#141a22"; x.fillRect(ox + 41, oy + 25, 46, 78);
      const lit = rnd() > 0.38; if (lit) { const g = y.createLinearGradient(0, oy + 25, 0, oy + 103); const w = 190 + rnd() * 50; g.addColorStop(0, `rgb(255,${w},${w - 80})`); g.addColorStop(1, `rgb(255,${w - 30},${w - 110})`); y.fillStyle = g; y.globalAlpha = 0.55 + rnd() * 0.45; y.fillRect(ox + 41, oy + 25, 46, 78); y.globalAlpha = 1; }
      for (const cx2 of [x, y]) { cx2.fillStyle = cx2 === x ? "#e9e2d4" : "#000"; cx2.fillRect(ox + 62, oy + 25, 4, 78); cx2.fillRect(ox + 41, oy + 62, 46, 4); cx2.fillRect(ox + 41, oy + 43, 46, 2); cx2.fillRect(ox + 41, oy + 83, 46, 2); } }
    return [tex(c), tex(e)]; })();
  const glowTex = (() => { const c = cv(128), x = c.getContext("2d")!, g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(0.25, "rgba(255,255,255,.35)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
  const glowMat = new THREE.SpriteMaterial({ map: glowTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: true, opacity: 0.5 });

  // ---------- materials ----------
  const M = {
    stone: new THREE.MeshStandardMaterial({ map: stoneTex, roughness: 0.82, side: THREE.DoubleSide }),
    brick: new THREE.MeshStandardMaterial({ map: facadeTex, roughness: 0.88, emissive: 0xffffff, emissiveMap: facadeGlow, emissiveIntensity: 1.9 }),
    roof: new THREE.MeshStandardMaterial({ roughness: 0.55, metalness: 0.25 }),
    brass: new THREE.MeshPhysicalMaterial({ metalness: 1, roughness: 0.28 }),
    glass: new THREE.MeshPhysicalMaterial({ roughness: 0.06, metalness: 0, transparent: true, opacity: 0.3, envMapIntensity: 2.2 }),
    warm: new THREE.MeshBasicMaterial({ fog: true }), glow: new THREE.MeshBasicMaterial({ fog: false }), dark: new THREE.MeshStandardMaterial({ color: 0x0c0d10, roughness: 0.6 }),
    leafA: new THREE.MeshStandardMaterial({ roughness: 0.95 }), leafB: new THREE.MeshStandardMaterial({ roughness: 0.95 }), leafC: new THREE.MeshStandardMaterial({ roughness: 0.95 }),
    hedge: new THREE.MeshStandardMaterial({ roughness: 1 }), trunk: new THREE.MeshStandardMaterial({ color: 0x2c221a, roughness: 1 }),
    pole: new THREE.MeshStandardMaterial({ color: 0x121416, roughness: 0.45, metalness: 0.7 }), wood: new THREE.MeshStandardMaterial({ color: 0x5a4030, roughness: 0.8 }),
    banner: new THREE.MeshStandardMaterial({ roughness: 0.8, side: THREE.DoubleSide }), water: new THREE.MeshPhysicalMaterial({ roughness: 0.04, metalness: 0.2, envMapIntensity: 2.4 }),
    pave: new THREE.MeshStandardMaterial({ map: paveTex, roughness: 0.6, metalness: 0.04, envMapIntensity: 0.8, side: THREE.DoubleSide }),
    grass: new THREE.MeshStandardMaterial({ map: grassTex, roughness: 1 }),
  };

  // ---------- ground and path ----------
  { const g = new THREE.Mesh(new THREE.CircleGeometry(300, 64), M.grass); g.rotation.x = -Math.PI / 2; scene.add(g); }
  ribbon(-HW, 0.04, HW, 0.04, M.pave, 2.6);
  for (const s of [-1, 1]) { ribbon(s * HW, 0.0, s * HW, 0.1, M.stone, 6, false); ribbon(s * HW, 0.1, s * (HW + 0.28), 0.1, M.stone, 6); ribbon(s * (HW + 0.28), 0.1, s * (HW + 0.28), 0.0, M.stone, 6, false); }

  // ---------- helpers ----------
  const campus = new THREE.Group(); scene.add(campus);
  const box = (w: number, h: number, d: number, mat: any, x: number, y: number, z: number, parent: any) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); parent.add(m); return m; };
  const cyl = (rt: number, rb: number, h: number, seg: number, mat: any, x: number, y: number, z: number, parent: any) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), mat); m.position.set(x, y, z); parent.add(m); return m; };
  /** A gabled roof: triangle of `span` x `h`, running `len` along x. */
  const gable = (span: number, h: number, len: number, mat: any, x: number, y: number, z: number, parent: any, alongZ = false) => {
    const s = new THREE.Shape(); s.moveTo(-span / 2, 0); s.lineTo(span / 2, 0); s.lineTo(0, h); s.closePath();
    const g = new THREE.ExtrudeGeometry(s, { depth: len, bevelEnabled: false }); g.translate(0, 0, -len / 2); if (!alongZ) g.rotateY(Math.PI / 2);
    const m = new THREE.Mesh(g, mat); m.position.set(x, y, z); parent.add(m); return m; };
  const lamp = (x: number, y: number, z: number, parent: any, s = 3) => { const sp = new THREE.Sprite(glowMat); sp.scale.set(s, s, 1); sp.position.set(x, y, z); parent.add(sp); };
  const sign = (text: string, w: number, parent: any, x: number, y: number, z: number) => { const c = cv(1024, 128), g = c.getContext("2d")!; g.fillStyle = "#0d0f12"; g.fillRect(0, 0, 1024, 128); g.strokeStyle = "#c9a96a"; g.lineWidth = 4; g.strokeRect(8, 8, 1008, 112);
    g.fillStyle = "#e8d7ac"; g.font = "500 62px Georgia, 'Times New Roman', serif"; g.textAlign = "center"; g.textBaseline = "middle"; (g as any).letterSpacing = "10px"; g.fillText(text, 512, 68, 960);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, w / 8), new THREE.MeshBasicMaterial({ map: tex(c, true, false), fog: true })); m.position.set(x, y, z); parent.add(m); };
  /** Scale a box's UVs so the facade sheet shows `bays` x `floors` windows. */
  const facadeBox = (w: number, h: number, d: number, bays: number, floors: number) => { const g = new THREE.BoxGeometry(w, h, d), uv = g.attributes.uv, ox = Math.floor(rnd() * 4) / 4, oy = Math.floor(rnd() * 4) / 4;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (bays / 4) + ox, uv.getY(i) * (floors / 4) + oy); return g; };
  const occupied: [number, number, number][] = [];
  const free = (x: number, z: number, r: number) => distToRoad(x, z) > r + HW + 0.6 && Math.hypot(x, z) > r + 13 && occupied.every(([ox, oz, or]) => Math.hypot(ox - x, oz - z) > or + r);
  const place = (g: any, u: number, side: number, off: number, r = 9) => { const { p, r: rt } = frameAt(u); g.position.set(p.x + rt.x * off * side, 0, p.z + rt.z * off * side); g.lookAt(p.x, 0, p.z); campus.add(g); occupied.push([g.position.x, g.position.z, r]); return g; };
  const steps = (w: number, d: number, n: number, parent: any, z: number) => { for (let i = 0; i < n; i++) box(w + (n - i) * 0.5, 0.2, d + (n - i) * 0.45, M.stone, 0, 0.1 + i * 0.2, z + (n - i) * 0.2, parent); };
  const door = (w: number, h: number, parent: any, y: number, z: number) => { box(w + 0.5, h + 0.4, 0.3, M.stone, 0, y + h / 2 + 0.1, z, parent); box(w, h, 0.34, M.warm, 0, y + h / 2, z, parent); box(0.08, h, 0.38, M.dark, 0, y + h / 2, z, parent); };

  // ---------- the five buildings ----------
  const places: any[] = [];
  // 1. The Library (question bank): a stone temple front with six columns and a copper dome
  { const g = new THREE.Group(); box(15, 6.2, 9, M.stone, 0, 3.6, -2.5, g); box(15.6, 0.5, 9.6, M.stone, 0, 6.95, -2.5, g); steps(11, 2.2, 3, g, 2.4);
    box(11.5, 0.6, 3.4, M.stone, 0, 0.5, 3.2, g); for (let i = 0; i < 6; i++) { const x = -4.75 + i * 1.9; cyl(0.33, 0.38, 5, 20, M.stone, x, 3.3, 4.2, g); box(0.95, 0.24, 0.95, M.stone, x, 5.9, 4.2, g); box(0.95, 0.2, 0.95, M.stone, x, 0.9, 4.2, g); }
    box(11.8, 0.7, 3.6, M.stone, 0, 6.35, 3.2, g); gable(11.8, 2.1, 3.6, M.stone, 0, 6.7, 3.2, g, true); door(2.2, 3.8, g, 0.8, 2.05);
    for (const x of [-5.4, -3.2, 3.2, 5.4]) box(1.1, 3, 0.2, M.warm, x, 3.6, 2.06, g);
    cyl(3.6, 3.9, 1.2, 40, M.stone, 0, 7.7, -2.5, g); const dome = new THREE.Mesh(new THREE.SphereGeometry(3.5, 40, 20, 0, TAU, 0, Math.PI / 2), M.roof); dome.position.set(0, 8.3, -2.5); g.add(dome); cyl(0.12, 0.3, 1.2, 10, M.brass, 0, 12.2, -2.5, g);
    sign(SIGNS[0], 7.5, g, 0, 6.38, 5.02); lamp(0, 3.4, 5.6, g, 9); places.push(place(g, STOPS[0], -1, 14.5, 10)); }
  // 2. The Memory Conservatory (flashcards): a glass palm house with brass ribs, lit from inside
  { const g = new THREE.Group(); box(13, 0.9, 7, M.stone, 0, 0.45, 0, g); box(12.2, 3, 6.2, M.glass, 0, 2.4, 0, g);
    const vault = new THREE.Mesh(new THREE.CylinderGeometry(3.1, 3.1, 12.2, 40, 1, false, 0, Math.PI), M.glass); vault.rotation.z = Math.PI / 2; vault.rotation.y = 0; vault.position.y = 3.9; g.add(vault);
    for (let i = 0; i <= 8; i++) { const rib = new THREE.Mesh(new THREE.TorusGeometry(3.12, 0.06, 8, 40, Math.PI), M.brass); rib.rotation.y = Math.PI / 2; rib.position.set(-6.1 + i * 1.525, 3.9, 0); g.add(rib); cyl(0.06, 0.06, 3, 8, M.brass, -6.1 + i * 1.525, 2.4, 3.1, g); cyl(0.06, 0.06, 3, 8, M.brass, -6.1 + i * 1.525, 2.4, -3.1, g); }
    box(12.3, 0.1, 0.1, M.brass, 0, 3.9, 3.1, g); box(12.3, 0.1, 0.1, M.brass, 0, 7, 0, g); box(10.5, 2.4, 4.6, M.warm, 0, 2.2, 0, g).scale.setScalar(0.5);
    for (let i = 0; i < 7; i++) { const t = cyl(0.1, 0.14, 2.2, 8, M.trunk, -4.5 + i * 1.5, 2, (i % 2 ? 0.9 : -0.9), g); t.rotation.z = (rnd() - 0.5) * 0.3; const c = new THREE.Mesh(new THREE.SphereGeometry(0.9, 12, 8), M.leafA); c.scale.set(1.3, 0.6, 1.3); c.position.set(t.position.x, 3.3, t.position.z); g.add(c); }
    box(3, 3.8, 1.4, M.stone, 0, 1.9, 3.6, g); door(1.6, 2.8, g, 0.3, 4.32); sign(SIGNS[1], 6.4, g, 0, 4.3, 4.34); lamp(0, 3, 0, g, 16); places.push(place(g, STOPS[1], -1, 12, 9)); }
  // 3. Pip's Clock Tower (the AI tutor): a tall stone tower, four glowing faces, an owl's roost on top
  let clockHands: any[] = [];
  { const g = new THREE.Group(); box(9, 5, 7, M.brick, 0, 2.5, -1, g).geometry = facadeBox(9, 5, 7, 3, 1.6); gable(7, 2.2, 9.4, M.roof, 0, 5, -1, g); box(9.3, 0.3, 7.3, M.stone, 0, 5, -1, g); box(9.2, 0.6, 7.2, M.stone, 0, 0.3, -1, g);
    box(4.4, 15, 4.4, M.stone, 0, 7.5, 1.4, g); box(4.9, 0.4, 4.9, M.stone, 0, 11.2, 1.4, g); box(4.9, 0.5, 4.9, M.stone, 0, 15.1, 1.4, g);
    const face = (() => { const c = cv(256), x = c.getContext("2d")!; x.fillStyle = "#fff3d6"; x.beginPath(); x.arc(128, 128, 124, 0, TAU); x.fill(); x.strokeStyle = "#2a2118"; x.lineWidth = 8; x.beginPath(); x.arc(128, 128, 116, 0, TAU); x.stroke();
      x.translate(128, 128); for (let i = 0; i < 12; i++) { x.rotate(TAU / 12); x.fillStyle = "#2a2118"; x.fillRect(-3, -108, 6, i % 3 === 2 ? 26 : 14); } return tex(c, true, false); })();
    for (let k = 0; k < 4; k++) { const piv = new THREE.Group(); piv.position.set(0, 13.1, 1.4); piv.rotation.y = (k * Math.PI) / 2; g.add(piv);
      const f = new THREE.Mesh(new THREE.CircleGeometry(1.55, 48), new THREE.MeshBasicMaterial({ map: face, fog: true, color: new THREE.Color(1.5, 1.4, 1.2) })); f.position.z = 2.23; piv.add(f);
      const ring = new THREE.Mesh(new THREE.TorusGeometry(1.6, 0.1, 10, 48), M.brass); ring.position.z = 2.23; piv.add(ring);
      if (k === 0) { const hh = new THREE.Group(), mh = new THREE.Group(); hh.position.z = mh.position.z = 2.26; piv.add(hh, mh); box(0.1, 0.85, 0.03, M.dark, 0, 0.42, 0, hh); box(0.06, 1.25, 0.03, M.dark, 0, 0.62, 0, mh); hh.rotation.z = -1.1; mh.rotation.z = 0.7; clockHands = [hh, mh]; } }
    for (const [x, z] of [[-1.9, -0.5], [1.9, -0.5], [-1.9, 3.3], [1.9, 3.3]]) cyl(0.22, 0.26, 2.6, 10, M.stone, x, 16.6, z, g);
    box(4.9, 0.3, 4.9, M.stone, 0, 17.9, 1.4, g); const spire = new THREE.Mesh(new THREE.ConeGeometry(3.3, 4.4, 4), M.roof); spire.position.set(0, 20.2, 1.4); spire.rotation.y = Math.PI / 4; g.add(spire); cyl(0.05, 0.1, 1.6, 8, M.brass, 0, 23.1, 1.4, g);
    box(3.2, 1.8, 3.2, M.warm, 0, 16.5, 1.4, g).scale.setScalar(0.6); door(1.7, 3, g, 0, 3.5); sign(SIGNS[2], 4.2, g, 0, 4.2, 3.64); lamp(0, 13.1, 4.2, g, 12); lamp(0, 16.6, 1.4, g, 9); places.push(place(g, STOPS[2], -1, 12.5, 9)); }
  // 4. The Coursework Studio: a brick workshop with a saw-tooth roof and tall studio windows
  { const g = new THREE.Group(); const b = box(15, 5.4, 8, M.brick, 0, 2.7, -1.5, g); b.geometry = facadeBox(15, 5.4, 8, 5, 1.6); box(15.3, 0.6, 8.3, M.stone, 0, 0.3, -1.5, g); box(15.3, 0.3, 8.3, M.stone, 0, 5.5, -1.5, g);
    for (let i = 0; i < 4; i++) { const s = new THREE.Shape(); s.moveTo(0, 0); s.lineTo(3.75, 0); s.lineTo(0, 2); s.closePath(); const sg = new THREE.ExtrudeGeometry(s, { depth: 8, bevelEnabled: false }); const m = new THREE.Mesh(sg, M.roof); m.position.set(-7.5 + i * 3.75, 5.6, -5.5); g.add(m);
      const w = box(0.08, 1.7, 7.4, M.warm, -7.46 + i * 3.75, 6.5, -1.5, g); w.scale.x = 1; }
    cyl(0.5, 0.65, 5, 16, M.brick, 5.6, 8.4, -3.6, g); cyl(0.58, 0.58, 0.3, 16, M.stone, 5.6, 11, -3.6, g);
    box(5.6, 3.6, 0.2, M.warm, 0, 2.5, 2.54, g); for (let i = -2; i <= 2; i++) box(0.1, 3.6, 0.26, M.dark, i * 1.12, 2.5, 2.56, g); box(5.7, 0.1, 0.26, M.dark, 0, 2.6, 2.56, g); box(6.1, 0.35, 0.5, M.stone, 0, 4.5, 2.6, g);
    box(1.6, 1.9, 0.9, M.wood, -4.6, 0.95, 3.4, g).rotation.y = 0.3; const easel = box(1.3, 1.7, 0.06, M.stone, 4.6, 1.6, 3.6, g); easel.rotation.x = -0.2; cyl(0.04, 0.04, 2.2, 6, M.wood, 4.6, 1.1, 3.3, g).rotation.x = 0.25;
    sign(SIGNS[3], 6, g, 0, 4.95, 2.66); lamp(0, 3, 3.6, g, 10); places.push(place(g, STOPS[3], -1, 12.5, 10)); }
  // 5. The Map Room (study plan): a round pavilion ringed with columns, a glowing globe under the dome
  { const g = new THREE.Group(); cyl(6.4, 6.8, 0.5, 48, M.stone, 0, 0.25, 0, g); cyl(6, 6.2, 0.4, 48, M.stone, 0, 0.7, 0, g); cyl(4.1, 4.1, 5, 48, M.stone, 0, 3.4, 0, g);
    for (let i = 0; i < 14; i++) { const a = (i / 14) * TAU + TAU / 28; cyl(0.28, 0.32, 4.8, 16, M.stone, Math.sin(a) * 5.4, 3.3, Math.cos(a) * 5.4, g); }
    cyl(6.1, 6.1, 0.6, 48, M.stone, 0, 6, 0, g); cyl(4.6, 5.9, 0.8, 48, M.roof, 0, 6.7, 0, g); const dome = new THREE.Mesh(new THREE.SphereGeometry(4.3, 48, 20, 0, TAU, 0, Math.PI / 2), M.roof); dome.position.y = 7.1; g.add(dome);
    cyl(0.9, 1.1, 1.3, 16, M.glass, 0, 11.9, 0, g); cyl(0.5, 0.5, 1, 12, M.warm, 0, 11.9, 0, g); const cap = new THREE.Mesh(new THREE.ConeGeometry(1.1, 0.9, 16), M.brass); cap.position.y = 13; g.add(cap);
    for (const a of [0, 0.55, -0.55]) { const w = box(1.3, 3.2, 0.2, M.warm, Math.sin(a) * 4.06, 3.2, Math.cos(a) * 4.06, g); w.rotation.y = a; }
    const globe = new THREE.Mesh(new THREE.SphereGeometry(0.9, 24, 16), M.glow); globe.position.set(0, 2.3, 5.3); globe.scale.setScalar(0.5); g.add(globe); const gr = new THREE.Mesh(new THREE.TorusGeometry(0.62, 0.035, 8, 40), M.brass); gr.position.copy(globe.position); gr.rotation.x = 1.2; g.add(gr); cyl(0.1, 0.3, 1.5, 12, M.brass, 0, 1.25, 5.3, g);
    sign(SIGNS[4], 4.6, g, 0, 5.98, 6.14); lamp(0, 3, 5.4, g, 10); places.push(place(g, STOPS[4], -1, 13, 9)); }
  const placeLights = places.map((g, i) => { const l = new THREE.PointLight(0xffffff, 90, 34, 2); const { p } = frameAt(STOPS[i]); l.position.copy(g.position).lerp(new THREE.Vector3(p.x, 0, p.z), 0.45); l.position.y = 4.6; scene.add(l); return l; });

  // ---------- the quad at the end: paving, a fountain and the Atlas compass ----------
  const quad = new THREE.Group(); scene.add(quad);
  { const pv = new THREE.Mesh(new THREE.CircleGeometry(11, 64), M.pave); pv.rotation.x = -Math.PI / 2; pv.position.y = 0.045; pv.geometry.attributes.uv.array.forEach((_: number, i: number, a: any) => { a[i] *= 8; }); quad.add(pv);
    const rim = new THREE.Mesh(new THREE.TorusGeometry(4.2, 0.32, 14, 64), M.stone); rim.rotation.x = Math.PI / 2; rim.position.y = 0.45; quad.add(rim); cyl(4.2, 4.3, 0.5, 64, M.stone, 0, 0.25, 0, quad);
    const water = new THREE.Mesh(new THREE.CircleGeometry(4, 64), M.water); water.rotation.x = -Math.PI / 2; water.position.y = 0.56; quad.add(water);
    cyl(0.9, 1.2, 1.5, 24, M.stone, 0, 1, 0, quad); cyl(1.5, 0.5, 0.3, 32, M.stone, 0, 1.9, 0, quad);
    for (let i = 0; i < 6; i++) { const a = (i / 6) * TAU; const b = new THREE.Group(); b.position.set(Math.sin(a) * 8.4, 0, Math.cos(a) * 8.4); b.rotation.y = a + Math.PI; box(2, 0.1, 0.6, M.wood, 0, 0.55, 0, b); box(2, 0.5, 0.08, M.wood, 0, 0.9, -0.28, b); box(0.1, 0.55, 0.6, M.pole, -0.9, 0.27, 0, b); box(0.1, 0.55, 0.6, M.pole, 0.9, 0.27, 0, b); quad.add(b); } }
  const mRing = new THREE.Mesh(new THREE.TorusGeometry(1.5, 0.13, 20, 96), M.brass); mRing.position.y = 3.9; quad.add(mRing);
  const mNeedle = new THREE.Mesh(new THREE.OctahedronGeometry(1, 0), M.glow); mNeedle.scale.set(0.16, 1.3, 0.16); mNeedle.position.y = 3.9; quad.add(mNeedle);
  const mGlow = new THREE.Sprite(glowMat.clone()); mGlow.scale.set(13, 13, 1); mGlow.position.y = 3.9; quad.add(mGlow);
  const mLight = new THREE.PointLight(0xffffff, 200, 50, 2); mLight.position.y = 5; quad.add(mLight);
  occupied.push([0, 0, 12]);

  // ---------- college halls, trees, hedges, lamps and benches ----------
  { for (let u = 0.03; u < 0.97; u += 0.034) for (const side of [-1, 1]) { const { p, r } = frameAt(u), w = 10 + rnd() * 7, h = 5.5 + Math.floor(rnd() * 2) * 2.6, d = 6.5 + rnd() * 2, off = 15 + d / 2 + rnd() * 9, x = p.x + r.x * off * side, z = p.z + r.z * off * side;
      if (!free(x, z, Math.max(w, d) * 0.62)) continue; const g = new THREE.Group(), bays = Math.round(w / 2.6), floors = Math.round(h / 2.7);
      const b = new THREE.Mesh(facadeBox(w, h, d, bays, floors), M.brick); b.position.y = h / 2; g.add(b); box(w + 0.3, 0.5, d + 0.3, M.stone, 0, 0.25, 0, g); box(w + 0.35, 0.28, d + 0.35, M.stone, 0, h, 0, g);
      gable(d + 0.3, 2.3 + rnd(), w + 0.3, M.roof, 0, h + 0.1, 0, g); door(1.5, 2.6, g, 0, d / 2 + 0.02);
      for (const cx2 of [-w * 0.3, w * 0.32]) box(0.7, 2.6, 0.7, M.brick, cx2, h + 2, -d * 0.15, g);
      if (rnd() < 0.45) { const tw = 3.2; box(tw, h + 3, tw, M.stone, w / 2 - tw / 2, (h + 3) / 2, d / 2 - tw / 2 + 0.4, g); const cp = new THREE.Mesh(new THREE.ConeGeometry(tw * 0.8, 2.6, 4), M.roof); cp.position.set(w / 2 - tw / 2, h + 4.3, d / 2 - tw / 2 + 0.4); cp.rotation.y = Math.PI / 4; g.add(cp); box(0.9, 1.8, 0.1, M.warm, w / 2 - tw / 2, h + 1.4, d / 2 + 0.46, g); }
      g.position.set(x, 0, z); g.lookAt(p.x, 0, p.z); campus.add(g); occupied.push([x, z, Math.max(w, d) * 0.62]); }
    const crown = new THREE.SphereGeometry(1, 14, 10); { const a = crown.attributes.position; for (let i = 0; i < a.count; i++) { const k = 1 + (Math.sin(a.getX(i) * 7.1 + a.getY(i) * 5.3) * Math.cos(a.getZ(i) * 6.7)) * 0.14; a.setXYZ(i, a.getX(i) * k, a.getY(i) * k, a.getZ(i) * k); } crown.computeVertexNormals(); }
    const trunkG = new THREE.CylinderGeometry(0.13, 0.24, 1, 8), leaves = [M.leafA, M.leafB, M.leafC];
    for (let i = 0; i < (low ? 70 : 150); i++) { const u = rnd(), side = rnd() < 0.5 ? -1 : 1, { p, r } = frameAt(u), off = HW + 2.6 + rnd() * 26, x = p.x + r.x * off * side, z = p.z + r.z * off * side; if (!free(x, z, 1.7)) continue;
      const h = 2.6 + rnd() * 2.4, g = new THREE.Group(), t = new THREE.Mesh(trunkG, M.trunk), lm = leaves[Math.floor(rnd() * 3)]; t.scale.y = h; t.position.y = h / 2; g.add(t);
      for (let k = 0; k < 4; k++) { const c = new THREE.Mesh(crown, lm), s = (1.7 - k * 0.25) * (0.8 + rnd() * 0.4); c.scale.set(s, s * 0.9, s); c.position.set((rnd() - 0.5) * 1.5, h + 0.5 + k * 0.55 + rnd() * 0.3, (rnd() - 0.5) * 1.5); c.rotation.y = rnd() * 6; g.add(c); }
      g.position.set(x, 0, z); campus.add(g); occupied.push([x, z, 1.1]); }
    // clipped hedges beside the path, broken where a building's forecourt is
    for (let u = 0.03; u < 0.95; u += 0.0125) { if (STOPS.some((s) => Math.abs(s - u) < 0.03)) continue; for (const side of [-1, 1]) { if (rnd() < 0.25) continue; const { p, r, t } = frameAt(u), x = p.x + r.x * (HW + 1.5) * side, z = p.z + r.z * (HW + 1.5) * side; if (Math.hypot(x, z) < 13) continue;
        const hgt = box(0.8, 0.8, 3.1, M.hedge, x, 0.4, z, campus); hgt.rotation.y = Math.atan2(t.x, t.z); } }
    const poleG = new THREE.CylinderGeometry(0.05, 0.08, 3.6, 8), headG = new THREE.SphereGeometry(0.2, 14, 10), capG = new THREE.ConeGeometry(0.26, 0.2, 10);
    for (let i = 0; i < 40; i++) { const u = 0.012 + (i / 40) * 0.965, side = i % 2 ? 1 : -1, { p, r, t } = frameAt(u), x = p.x + r.x * (HW + 0.7) * side, z = p.z + r.z * (HW + 0.7) * side; if (STOPS.some((s) => Math.abs(s - u) < 0.024)) continue;
      const pole = new THREE.Mesh(poleG, M.pole); pole.position.set(x, 1.8, z); campus.add(pole); const hd = new THREE.Mesh(headG, M.glow); hd.position.set(x, 3.75, z); campus.add(hd); const cp = new THREE.Mesh(capG, M.pole); cp.position.set(x, 4.02, z); campus.add(cp); lamp(x, 3.75, z, campus, 3.4);
      if (i % 3 === 0) { const bn = new THREE.Mesh(new THREE.PlaneGeometry(0.46, 1.15), M.banner); bn.position.set(x + r.x * 0.33 * side, 2.85, z + r.z * 0.33 * side); bn.rotation.y = Math.atan2(t.x, t.z) + Math.PI / 2; campus.add(bn); box(0.05, 0.05, 0.7, M.pole, x + r.x * 0.3 * side, 3.45, z + r.z * 0.3 * side, campus).rotation.y = bn.rotation.y + Math.PI / 2; }
      if (i % 4 === 1 && !STOPS.some((s) => Math.abs(s - u) < 0.02)) { const b = new THREE.Group(); b.position.set(p.x + r.x * (HW + 0.95) * -side, 0.1, p.z + r.z * (HW + 0.95) * -side); b.lookAt(p.x, 0.1, p.z); box(1.8, 0.09, 0.5, M.wood, 0, 0.48, 0, b); box(1.8, 0.45, 0.07, M.wood, 0, 0.8, -0.24, b); box(0.08, 0.48, 0.5, M.pole, -0.8, 0.24, 0, b); box(0.08, 0.48, 0.5, M.pole, 0.8, 0.24, 0, b); campus.add(b); } } }

  // light pools under the lamps (one instanced draw)
  const poolMat = new THREE.MeshBasicMaterial({ map: glowTex, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: true, opacity: 0.4, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
  { const flat = new THREE.PlaneGeometry(1, 1); flat.rotateX(-Math.PI / 2); const pools = new THREE.InstancedMesh(flat, poolMat, 40), m = new THREE.Matrix4();
    for (let i = 0; i < 40; i++) { const u = 0.012 + (i / 40) * 0.965, side = i % 2 ? 1 : -1, { p, r } = frameAt(u), k = STOPS.some((s) => Math.abs(s - u) < 0.024) ? 0.001 : 8; m.makeScale(k, 1, k); m.setPosition(p.x + r.x * (HW - 0.3) * side, 0.12, p.z + r.z * (HW - 0.3) * side); pools.setMatrixAt(i, m); }
    pools.frustumCulled = false; pools.renderOrder = 2; scene.add(pools); }

  // ---------- sky, stars, mist, fireflies, falling leaves ----------
  const skyMat = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, fog: false,
    uniforms: { uHor: { value: new THREE.Color() }, uTop: { value: new THREE.Color() }, uGlow: { value: new THREE.Color() }, uSun: { value: new THREE.Vector3(0.55, 0.02, -0.83).normalize() }, uMoon: { value: new THREE.Vector3(-0.5, 0.42, 0.6).normalize() }, uMoonC: { value: new THREE.Color(0.7, 0.8, 1) }, uTime: { value: 0 } },
    vertexShader: `varying vec3 vP; void main(){ vP = position; vec4 p = projectionMatrix * vec4(mat3(viewMatrix) * position, 1.); gl_Position = p.xyww; }`,
    fragmentShader: `uniform vec3 uHor,uTop,uGlow,uSun,uMoon,uMoonC; uniform float uTime; varying vec3 vP;
      float h2(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
      float nz(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
      float fbm(vec2 p){ float a=.5, s=0.; for(int i=0;i<5;i++){ s+=a*nz(p); p=p*2.03+7.1; a*=.5; } return s; }
      void main(){ vec3 d = normalize(vP); float h = clamp(d.y,0.,1.);
        vec3 c = mix(uHor, uTop, pow(h,.42)); float s = max(dot(normalize(vec3(d.x,0.,d.z)), normalize(vec3(uSun.x,0.,uSun.z))),0.);
        c += uGlow * exp(-h*5.) * (.35 + 1.3*pow(s,3.)); c += uGlow * vec3(1.,.7,.5) * pow(max(dot(d,uSun),0.),40.) * 1.2;
        float m = max(dot(d,uMoon),0.); c += uMoonC * (pow(m,700.)*4. + pow(m,80.)*.14);
        vec2 st = d.xz/(d.y+.3)*90.; float star = step(.9965, h2(floor(st))) * smoothstep(.15,.5,d.y); c += vec3(star)*.7*h2(floor(st)+3.);
        vec2 q = d.xz/(d.y+.2)*1.2 + vec2(uTime*.005, uTime*.002); float n = fbm(q*1.5); float cl = smoothstep(.45,.8,n) * smoothstep(.0,.2,d.y);
        vec3 cc = mix(uHor*.8, uGlow*1.6 + uHor*.4, pow(s,2.)*(1.-h)); c = mix(c, cc, cl*.6);
        gl_FragColor = vec4(c,1.); }` });
  { const sky = new THREE.Mesh(new THREE.SphereGeometry(50, 32, 16), skyMat); sky.frustumCulled = false; sky.renderOrder = -10; scene.add(sky); }
  const mistTex = (() => { const c = cv(256), x = c.getContext("2d")!; for (let i = 0; i < 30; i++) { const px = 40 + rnd() * 176, py = 70 + rnd() * 110, r = 30 + rnd() * 60, g = x.createRadialGradient(px, py, 0, px, py, r); g.addColorStop(0, "rgba(255,255,255,.2)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 256, 256); } return new THREE.CanvasTexture(c); })();
  const mistMat = new THREE.SpriteMaterial({ map: mistTex, transparent: true, depthWrite: false, opacity: 0.22, fog: true });
  for (let i = 0; i < (low ? 10 : 20); i++) { const u = (i + rnd()) / (low ? 10 : 20), { p, r } = frameAt(u), s = new THREE.Sprite(mistMat), off = (rnd() - 0.5) * 30; s.position.set(p.x + r.x * off, 0.8 + rnd(), p.z + r.z * off); s.scale.set(20 + rnd() * 14, 5 + rnd() * 3, 1); scene.add(s); }
  // fireflies along the path; leaves drifting down around the camera. Both are animated in the vertex shader.
  const flyMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, uniforms: { uTime: { value: 0 }, uC: { value: new THREE.Color(1, 0.85, 0.4) }, uPx: { value: 1 } },
    vertexShader: `attribute float aS; uniform float uTime,uPx; varying float vA; void main(){ vec3 p = position; p.x += sin(uTime*.6+aS*40.)*.7; p.y += sin(uTime*.9+aS*70.)*.35; p.z += cos(uTime*.5+aS*55.)*.7; vec4 mv = modelViewMatrix*vec4(p,1.); vA = (.5+.5*sin(uTime*2.+aS*90.)) * smoothstep(70.,25.,-mv.z); gl_PointSize = uPx*46./max(1.,-mv.z); gl_Position = projectionMatrix*mv; }`,
    fragmentShader: `uniform vec3 uC; varying float vA; void main(){ float d = length(gl_PointCoord-.5); gl_FragColor = vec4(uC*2., smoothstep(.5,.0,d)*vA); }` });
  { const N = low ? 120 : 280, a = new Float32Array(N * 3), s = new Float32Array(N); for (let i = 0; i < N; i++) { const { p, r } = frameAt(rnd()), off = (rnd() - 0.5) * 22; a[i * 3] = p.x + r.x * off; a[i * 3 + 1] = 0.5 + rnd() * 2.2; a[i * 3 + 2] = p.z + r.z * off; s[i] = rnd(); }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(a, 3)); g.setAttribute("aS", new THREE.BufferAttribute(s, 1)); const pts = new THREE.Points(g, flyMat); pts.frustumCulled = false; pts.renderOrder = 4; scene.add(pts); }
  const leafMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, fog: false, uniforms: { uTime: { value: 0 }, uCam: { value: new THREE.Vector3() }, uA: { value: new THREE.Color() }, uB: { value: new THREE.Color() }, uPx: { value: 1 } },
    vertexShader: `attribute vec3 aSeed; uniform float uTime,uPx; uniform vec3 uCam; varying float vA; varying float vK; varying float vR;
      void main(){ const vec3 B = vec3(40.,16.,40.); vec3 w; float t = uTime*(.5+aSeed.y*.5);
        w.x = uCam.x - B.x*.5 + mod(aSeed.x*B.x + sin(t+aSeed.z*20.)*1.4 + uTime*.5 - uCam.x, B.x); w.z = uCam.z - B.z*.5 + mod(aSeed.z*B.z + cos(t*.8+aSeed.x*20.)*1.4 - uCam.z, B.z); w.y = mod(aSeed.y*B.y - uTime*(.7+aSeed.x*.6), B.y);
        vec4 mv = viewMatrix*vec4(w,1.); float dist = -mv.z; vA = smoothstep(26.,10.,dist)*smoothstep(.6,2.5,dist)*smoothstep(0.,.6,w.y); vK = aSeed.z; vR = t*2.+aSeed.x*30.; gl_PointSize = uPx*(60.+aSeed.y*50.)/max(1.,dist); gl_Position = projectionMatrix*mv; }`,
    fragmentShader: `uniform vec3 uA,uB; varying float vA; varying float vK; varying float vR; void main(){ vec2 p = gl_PointCoord-.5; float c = cos(vR), s = sin(vR); p = vec2(p.x*c-p.y*s, p.x*s+p.y*c); p.y *= 1.9+sin(vR*.7); float d = length(p); if(d>.5) discard; gl_FragColor = vec4(mix(uA,uB,vK), vA*.9); }` });
  { const N = low ? 180 : 420, a = new Float32Array(N * 3), s = new Float32Array(N * 3); for (let i = 0; i < N * 3; i++) s[i] = rnd();
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(a, 3)); g.setAttribute("aSeed", new THREE.BufferAttribute(s, 3)); const pts = new THREE.Points(g, leafMat); pts.frustumCulled = false; pts.renderOrder = 5; scene.add(pts); }

  // ---------- lights ----------
  const hemi = new THREE.HemisphereLight(0xffffff, 0x000000, 1.5); scene.add(hemi);
  const sun = new THREE.DirectionalLight(0xffffff, 2.2); scene.add(sun); scene.add(sun.target);
  if (!low) { sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0005; sun.shadow.normalBias = 0.05; const c = sun.shadow.camera; c.left = -34; c.right = 34; c.top = 34; c.bottom = -34; c.near = 1; c.far = 160; c.updateProjectionMatrix(); }
  const SUN_DIR = new THREE.Vector3(0.55, 0.36, -0.75).normalize();

  // ---------- performance: bake the static campus into a few big meshes (same pixels, far fewer draw calls) ----------
  {
    scene.updateMatrixWorld(true);
    const keep = new Set<any>([mRing, mNeedle, ...clockHands.flatMap((h: any) => h.children)]);
    const buckets = new Map<string, { mat: any; list: any[] }>(), pw = new THREE.Vector3();
    scene.traverse((o: any) => {
      if (!o.isMesh || o.isInstancedMesh || keep.has(o) || Array.isArray(o.material) || !o.material || o.material.transparent || o.material.isShaderMaterial) return;
      const g = o.geometry; if (!g?.attributes?.position || !g.attributes.normal || !g.attributes.uv || g.attributes.position.count > 80000) return;
      pw.setFromMatrixPosition(o.matrixWorld);
      const key = `${o.material.uuid}:${Math.floor(pw.x / 70)}:${Math.floor(pw.z / 70)}`;
      let b = buckets.get(key); if (!b) { b = { mat: o.material, list: [] }; buckets.set(key, b); } b.list.push(o);
    });
    const nm = new THREE.Matrix3(), v3 = new THREE.Vector3(), olds = new Set<any>();
    buckets.forEach((b) => {
      if (b.list.length < 2) return;
      let nv = 0, ni = 0; for (const m of b.list) { const g = m.geometry; nv += g.attributes.position.count; ni += g.index ? g.index.count : g.attributes.position.count; }
      const Pz = new Float32Array(nv * 3), N = new Float32Array(nv * 3), UV = new Float32Array(nv * 2), IDX = new Uint32Array(ni);
      let vo = 0, io = 0;
      for (const m of b.list) {
        const g = m.geometry, pos = g.attributes.position, nor = g.attributes.normal, uv = g.attributes.uv; nm.getNormalMatrix(m.matrixWorld);
        for (let i = 0; i < pos.count; i++) {
          v3.fromBufferAttribute(pos, i).applyMatrix4(m.matrixWorld); Pz[(vo + i) * 3] = v3.x; Pz[(vo + i) * 3 + 1] = v3.y; Pz[(vo + i) * 3 + 2] = v3.z;
          v3.fromBufferAttribute(nor, i).applyMatrix3(nm).normalize(); N[(vo + i) * 3] = v3.x; N[(vo + i) * 3 + 1] = v3.y; N[(vo + i) * 3 + 2] = v3.z;
          UV[(vo + i) * 2] = uv.getX(i); UV[(vo + i) * 2 + 1] = uv.getY(i);
        }
        if (g.index) for (let i = 0; i < g.index.count; i++) IDX[io++] = g.index.getX(i) + vo; else for (let i = 0; i < pos.count; i++) IDX[io++] = vo + i;
        vo += pos.count; olds.add(m);
      }
      const mg = new THREE.BufferGeometry(); mg.setAttribute("position", new THREE.BufferAttribute(Pz, 3)); mg.setAttribute("normal", new THREE.BufferAttribute(N, 3)); mg.setAttribute("uv", new THREE.BufferAttribute(UV, 2)); mg.setIndex(new THREE.BufferAttribute(IDX, 1));
      mg.computeBoundingSphere(); const mm = new THREE.Mesh(mg, b.mat); mm.matrixAutoUpdate = false; scene.add(mm);
    });
    olds.forEach((m: any) => m.removeFromParent());
    scene.traverse((o: any) => { if (o.isMesh && !o.isInstancedMesh && !o.material.transparent && !o.material.isShaderMaterial) { o.receiveShadow = !o.material.isMeshBasicMaterial; o.castShadow = !o.material.isMeshBasicMaterial && o.material !== M.grass && o.material !== M.pave && o.material !== M.water; } });
  }

  // ---------- Pip: a 3D owl whose face is the real Pip artwork, wrapped onto his front ----------
  const pip = new THREE.Group(), pipBody = new THREE.Group(); pip.add(pipBody); scene.add(pip);
  const PM = { front: new THREE.MeshStandardMaterial({ roughness: 0.7, emissive: 0xffffff, emissiveIntensity: 0.28 }), body: new THREE.MeshStandardMaterial({ roughness: 0.75 }), wing: new THREE.MeshStandardMaterial({ roughness: 0.75 }), gold: new THREE.MeshStandardMaterial({ roughness: 0.45, metalness: 0.3 }) };
  const wings: any[] = [], feet: any[] = [];
  { const egg = (g: any) => { const a = g.attributes.position; let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; for (let i = 0; i < a.count; i++) { const y = a.getY(i), k = 1 - 0.16 * y; a.setXYZ(i, a.getX(i) * 0.5 * k, y * 0.6, a.getZ(i) * 0.47 * k); }
      for (let i = 0; i < a.count; i++) { x0 = Math.min(x0, a.getX(i)); x1 = Math.max(x1, a.getX(i)); y0 = Math.min(y0, a.getY(i)); y1 = Math.max(y1, a.getY(i)); }
      const uv = g.attributes.uv; for (let i = 0; i < a.count; i++) uv.setXY(i, (a.getX(i) - x0) / (x1 - x0), (a.getY(i) - y0) / (y1 - y0)); g.computeVertexNormals(); return g; };
    const front = new THREE.Mesh(egg(new THREE.SphereGeometry(1, 48, 32, 0, Math.PI)), PM.front), back = new THREE.Mesh(egg(new THREE.SphereGeometry(1, 48, 32, Math.PI, Math.PI)), PM.body); pipBody.add(front, back);
    for (const s of [-1, 1]) { const ear = new THREE.Mesh(new THREE.ConeGeometry(0.115, 0.3, 4), PM.wing); ear.position.set(s * 0.25, 0.6, 0); ear.rotation.set(0, Math.PI / 4, s * -0.2); pipBody.add(ear);
      const tip = new THREE.Mesh(new THREE.ConeGeometry(0.07, 0.2, 4), PM.gold); tip.position.set(s * 0.25, 0.6, 0.035); tip.rotation.copy(ear.rotation); pipBody.add(tip);
      const piv = new THREE.Group(); piv.position.set(s * 0.44, 0.1, -0.02); const wg = new THREE.SphereGeometry(1, 20, 14); wg.scale(0.07, 0.4, 0.27); wg.translate(0, -0.34, 0); const w = new THREE.Mesh(wg, PM.wing); piv.add(w); pipBody.add(piv); wings.push(piv);
      const ft = new THREE.Mesh(new THREE.SphereGeometry(0.085, 12, 8), PM.gold); ft.scale.set(1, 0.45, 1.5); ft.position.set(s * 0.15, -0.6, 0.08); pipBody.add(ft); feet.push(ft); }
    const tail = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 10), PM.wing); tail.scale.set(0.2, 0.045, 0.3); tail.position.set(0, -0.4, -0.5); tail.rotation.x = 0.55; pipBody.add(tail);
    pipBody.traverse((o: any) => { if (o.isMesh) o.castShadow = !low; }); pip.scale.setScalar(1.12); }
  const blob = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: glowTex, color: 0x000000, transparent: true, depthWrite: false, opacity: 0.5, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 })); blob.rotation.x = -Math.PI / 2; blob.renderOrder = 3; scene.add(blob);
  const pipLight = new THREE.PointLight(0xfff0d8, 16, 10, 2); scene.add(pipLight);
  async function paintPip() {
    const cs = getComputedStyle(document.documentElement), pv = (n: string, f: RGB) => cs.getPropertyValue(n).trim() || css(f);
    const cBody = pv("--pip-body", mix(pal.b1, [0, 0, 0], 0.25)), cWing = pv("--pip-wing", mix(pal.b1, pal.a2, 0.25)), cGold = pv("--pip-gold", pal.a);
    PM.body.color.set(0xffffff); PM.wing.color.set(cWing); PM.gold.color.set(cGold); PM.front.color.set(0xffffff); PM.wing.emissive.set(cWing); PM.wing.emissiveIntensity = 0.3; PM.gold.emissive.set(cGold); PM.gold.emissiveIntensity = 0.25;
    { // his back: the body colour with rows of soft feather scallops, so he reads as an owl from behind
      const c = cv(256, 310), g = c.getContext("2d")!; g.fillStyle = cBody; g.fillRect(0, 0, 256, 310); g.strokeStyle = pv("--pip-line", pal.a2); g.globalAlpha = 0.5; g.lineWidth = 2.2; g.lineCap = "round";
      for (let row = 0; row < 7; row++) for (let k = -1; k < 6; k++) { const x = k * 44 + (row % 2) * 22 + 18, y = 96 + row * 30; g.beginPath(); g.arc(x, y, 20, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke(); }
      g.globalAlpha = 0.18; g.fillStyle = "#000"; g.fillRect(0, 250, 256, 60); g.globalAlpha = 1;
      const t = tex(c, true, false); PM.body.map?.dispose?.(); PM.body.map = t; PM.body.emissive.set(0xffffff); PM.body.emissiveMap = t; PM.body.emissiveIntensity = 0.3; PM.body.needsUpdate = true; }
    if (!pipSvg) { PM.front.color.set(cBody); PM.front.emissive.set(0x000000); return; }
    const swap: [string, string][] = [["#1C3A31", cBody], ["#2B5145", cWing], ["#5E8572", pv("--pip-line", pal.a2)], ["#C9A96A", cGold], ["#8C6E3A", pv("--pip-gold-dk", mix(pal.a, [0, 0, 0], 0.35))], ["#0F1F1A", pv("--pip-belly", mix(pal.bg, [0, 0, 0], 0.2))]];
    let svg = pipSvg.replace(/<g fill="none" stroke="#C9A96A"[^>]*>.*?<\/g>/, ""); for (const d of ["M32 112", "M168 112", "M50 62", "M150 62", "M60 34", "M140 34"]) svg = svg.replace(new RegExp(`<path d="${d}[^>]*/>`), "");
    for (const [from, to] of swap) svg = svg.split(from).join(to);
    svg = svg.replace(/viewBox="[^"]*"/, 'viewBox="28 38 144 174" preserveAspectRatio="none"').replace("<svg ", '<svg width="512" height="620" ');
    const img = new Image(); await new Promise<void>((res, rej) => { img.onload = () => res(); img.onerror = () => rej(new Error("pip")); img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg); });
    const c = cv(512, 620), g = c.getContext("2d")!; g.fillStyle = cBody; g.fillRect(0, 0, 512, 620); g.drawImage(img, 0, 0, 512, 620);
    const t = tex(c, true, false); PM.front.map?.dispose?.(); PM.front.map = t; PM.front.emissiveMap = t; PM.front.needsUpdate = true;
  }

  // everything but Pip, the compass and the clock hands is static: stop re-computing thousands of matrices every frame
  scene.updateMatrixWorld(true); scene.matrixWorldAutoUpdate = false;

  // ---------- post: tone map, speed blur, bloom, grade, vignette, grain ----------
  const rt = new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: low ? 0 : 4 });
  const post = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false,
    uniforms: { tD: { value: rt.texture }, uRes: { value: new THREE.Vector2(1, 1) }, uBlur: { value: 0 }, uTime: { value: 0 }, uFade: { value: 0 }, uFog: { value: new THREE.Color() } },
    vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy,0.,1.); }`,
    fragmentShader: `uniform sampler2D tD; uniform vec2 uRes; uniform vec3 uFog; uniform float uBlur,uTime,uFade; varying vec2 vUv;
      float h2(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
      void main(){ vec2 d = vUv-vec2(.5,.5); float r2 = dot(d,d); vec3 c = vec3(0.); vec2 px = 1./uRes; float jn = h2(vUv*uRes);
        if(uBlur < .001){ c = texture2D(tD, vUv).rgb; } else { for(int i=0;i<7;i++){ float s = 1.-uBlur*r2*4.*float(i)/6.; c += texture2D(tD, vec2(.5)+d*s).rgb; } c /= 7.; }
        float ca = .0004+r2*.001; c.r = mix(c.r, texture2D(tD,vec2(.5)+d*(1.+ca)).r,.7); c.b = mix(c.b, texture2D(tD,vec2(.5)+d*(1.-ca)).b,.7);
        vec3 g = vec3(0.); for(int i=0;i<6;i++){ float a = float(i)*1.0472+jn*6.2832; g += max(texture2D(tD,vUv+vec2(cos(a),sin(a))*px*(8.+jn*8.)).rgb-1.3,0.); } c += min(g*.07,vec3(.7));
        vec3 g2 = vec3(0.); for(int i=0;i<6;i++){ float a = float(i)*1.0472+jn*6.2832+.5; g2 += max(texture2D(tD,vUv+vec2(cos(a),sin(a))*px*(20.+jn*20.)).rgb-1.6,0.); } c += min(g2*.05,vec3(.45));
        c = clamp((c*(2.51*c+.03))/(c*(2.43*c+.59)+.14),0.,1.);
        float lum = dot(c,vec3(.3,.59,.11)); c = mix(c*vec3(.93,1.,1.09), c*vec3(1.06,1.,.92), smoothstep(.1,.65,lum)); c = mix(vec3(lum), c, 1.08);
        c *= 1.-.5*smoothstep(.1,.9,r2*1.7); c = mix(uFog,c,uFade);
        c += (h2(vUv*uRes+fract(uTime)*91.)-.5)*.02; gl_FragColor = vec4(pow(c,vec3(1./2.2)),1.); }` });
  const pScene = new THREE.Scene(), pCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); { const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), post); q.frustumCulled = false; pScene.add(q); }

  function applyPalette() {
    pal = readPalette();
    const k = pal.dark ? 1 : 1.5;
    const hor = col(mix(mix(pal.b1, [74, 84, 128], 0.55), pal.a, 0.12)).multiplyScalar(0.62 * k), top = col(mix(pal.bg, [14, 20, 52], 0.6)).multiplyScalar(0.55 * k), glowC = col(mix(pal.a, [255, 140, 70], 0.55)).multiplyScalar(0.9);
    skyMat.uniforms.uHor.value.copy(hor); skyMat.uniforms.uTop.value.copy(top); skyMat.uniforms.uGlow.value.copy(glowC); skyMat.uniforms.uMoonC.value.copy(col(mix(pal.a2, [205, 220, 255], 0.6)));
    fog.color.copy(hor).multiplyScalar(0.8); scene.background = fog.color.clone(); post.uniforms.uFog.value.copy(fog.color);
    hemi.color.copy(col(mix(pal.a2, [150, 170, 255], 0.65))); hemi.groundColor.copy(col(mix(pal.b1, [40, 50, 40], 0.5))).multiplyScalar(0.5); sun.color.copy(col(mix(pal.a3, [255, 170, 110], 0.6)));
    M.stone.color.copy(col(mix([226, 214, 194], pal.b1, 0.16))); M.brick.color.copy(col(mix([214, 170, 150], pal.b1, 0.2))); M.roof.color.copy(col(mix([52, 62, 76], pal.b1, 0.3)));
    M.brass.color.copy(col(mix(pal.a, [255, 214, 150], 0.25))); M.warm.color.copy(col(mix(pal.a3, [255, 196, 120], 0.6))).multiplyScalar(1.9); M.glow.color.copy(col(mix(pal.a3, [255, 220, 170], 0.4))).multiplyScalar(3.2);
    M.leafA.color.copy(col(mix([58, 92, 52], pal.b1, 0.3))); M.leafB.color.copy(col(mix([150, 104, 44], pal.a, 0.25))); M.leafC.color.copy(col(mix([128, 62, 40], pal.a, 0.15))); M.hedge.color.copy(col(mix([34, 62, 38], pal.b1, 0.3)));
    M.grass.color.copy(col(mix([70, 104, 58], pal.b1, 0.3))).multiplyScalar(0.8); M.pave.color.copy(col(mix([214, 204, 190], pal.b1, 0.12))); M.banner.color.copy(col(pal.a)); M.water.color.copy(col(mix(pal.b1, [20, 40, 60], 0.5)));
    glowMat.color.copy(col(mix(pal.a3, [255, 206, 150], 0.5))); poolMat.color.copy(col(mix(pal.a3, [255, 196, 130], 0.5))); mGlow.material.color.copy(col(pal.a)); mGlow.material.opacity = 0.35; mLight.color.copy(col(pal.a3));
    placeLights.forEach((l) => l.color.copy(col(mix(pal.a3, [255, 200, 140], 0.6)))); mistMat.color.copy(hor).multiplyScalar(1.6); flyMat.uniforms.uC.value.copy(col(mix(pal.a3, [255, 230, 120], 0.5)));
    leafMat.uniforms.uA.value.copy(col(mix([190, 120, 40], pal.a, 0.3))); leafMat.uniforms.uB.value.copy(col(mix([150, 60, 36], pal.a, 0.2)));
    paintPip().catch(() => { /* keeps the plain colours */ });
  }
  applyPalette(); const offPal = onPaletteChange(applyPalette);

  // ---------- flying ----------
  let W = 1, H = 1, raf = 0, running = true, last = performance.now(), time = 0, mx = 0, my = 0, drive = 0, u = 0, v = 0, parked = -1, look = 0, fade = 0, q = 1, frames = 0, slow = 0, fly = 0, flapT = 0, flaps = 0, heading = 0, bank = 0, camInit = false;
  const visited = new Array(STOPS.length).fill(false);
  function resize() { W = Math.max(1, canvas.clientWidth || canvas.getBoundingClientRect().width); H = Math.max(1, canvas.clientHeight || canvas.getBoundingClientRect().height); const dpr = Math.min(window.devicePixelRatio || 1, 1.5) * q; renderer.setPixelRatio(dpr); renderer.setSize(W, H, false); rt.setSize(Math.round(W * dpr), Math.round(H * dpr)); post.uniforms.uRes.value.set(W * dpr, H * dpr); flyMat.uniforms.uPx.value = leafMat.uniforms.uPx.value = (H * dpr) / 900; camera.aspect = W / H; camera.updateProjectionMatrix(); }
  resize();
  let sizeDirty = false; const ro = typeof ResizeObserver !== "undefined" ? new ResizeObserver(() => { sizeDirty = true; }) : null; ro?.observe(canvas);
  const onMove = (e: PointerEvent) => { mx = (e.clientX / window.innerWidth) * 2 - 1; my = (e.clientY / window.innerHeight) * 2 - 1; };
  window.addEventListener("pointermove", onMove, { passive: true }); window.addEventListener("resize", resize);
  const state: PlazaState & { flaps: number } = { u: 0, speed: 0, parked: -1, visited, done: false, near: 0, flaps: 0 };
  const camPos = new THREE.Vector3(), camTgt = new THREE.Vector3(), wantPos = new THREE.Vector3(), wantTgt = new THREE.Vector3(), tmp = new THREE.Vector3();

  function frame(now: number) {
    raf = requestAnimationFrame(frame); if (!running || document.hidden) { last = now; return; }
    if (sizeDirty) { sizeDirty = false; resize(); }
    const raw = (now - last) / 1000, dt = Math.min(0.05, raw); last = now; time += dt;
    if (raw < 0.2) { frames++; if (raw > 0.03) slow++; if (frames >= 90) { if (slow > 45 && q > 0.6) { q -= 0.15; resize(); } frames = slow = 0; } }
    fade = Math.min(1, fade + dt / 1.6);
    const next = visited.indexOf(false), limit = next >= 0 ? STOPS[next] : END;
    let want = parked >= 0 ? 0 : drive * VMAX;
    const gap = (limit - u) * LEN; if (want > 0) want = Math.min(want, Math.max(0, gap) * 0.9 + 0.5);
    if (want < 0) want *= 0.4;
    v += (want - v) * (1 - Math.exp(-dt * (Math.abs(want) > Math.abs(v) ? 1.3 : 2.6)));
    u = Math.min(limit, Math.max(0, u + (v * dt) / LEN)); if (u <= 0 && v < 0) v = 0;
    if (parked < 0 && next >= 0 && gap < 0.5 && drive >= 0 && fade >= 1) { parked = next; v = 0; }
    const done = next < 0 && u >= END - 0.002;

    const { p, t, r } = frameAt(u), sp = Math.abs(v) / VMAX, landed = parked >= 0 || done;
    // slow = hopping along the path, faster = airborne
    fly += (smooth(0.16, 0.42, sp) - fly) * (1 - Math.exp(-dt * 3));
    look += ((landed ? 1 : 0) - look) * (1 - Math.exp(-dt * 2.2));
    const hop = Math.abs(Math.sin(time * 9.5)) * 0.16 * (1 - fly) * smooth(0.01, 0.08, sp);
    const alt = 0.78 + fly * (1.75 + Math.sin(time * 1.7) * 0.12) + hop + (landed ? Math.abs(Math.sin(time * 2.2)) * 0.03 : 0);
    pip.position.set(p.x, alt, p.z);
    // heading: along the path; when he lands he turns round to face you
    const yawPath = Math.atan2(t.x, t.z) + (v < -0.05 ? Math.PI : 0), yawCam = Math.atan2(camPos.x - p.x, camPos.z - p.z);
    let dy = (landed ? yawCam : yawPath) - heading; dy = Math.atan2(Math.sin(dy), Math.cos(dy)); heading += dy * (1 - Math.exp(-dt * (landed ? 3 : 6)));
    const a2 = frameAt(Math.min(1, u + 0.012)).t; bank += (((t.x * a2.z - t.z * a2.x) * 7) * fly * Math.sign(v || 1) - bank) * 0.08;
    pip.rotation.set(0, heading, 0); pipBody.rotation.set(fly * 0.5 + hop * 0.6, 0, -bank * 0.9);
    // wings: folded on the ground, beating in the air, a wave when he lands
    const rate = 6.5 + sp * 5; flapT += dt * rate * (fly > 0.05 ? 1 : 0); const beat = Math.sin(flapT);
    if (fly > 0.3 && Math.floor((flapT + Math.PI / 2) / TAU) !== flaps) { flaps = Math.floor((flapT + Math.PI / 2) / TAU); state.flaps = flaps; }
    const spread = fly * (1.25 + beat * 0.62) + (1 - fly) * (0.1 + hop * 2.2);
    wings[0].rotation.z = -spread; wings[1].rotation.z = spread + look * (0.9 + Math.sin(time * 7) * 0.45) * (1 - fly);
    wings[0].rotation.x = wings[1].rotation.x = fly * 0.25; wings[0].scale.y = wings[1].scale.y = 1 + fly * 0.45;
    feet[0].position.y = -0.6 + fly * 0.1 + Math.max(0, Math.sin(time * 9.5)) * 0.06 * (1 - fly) * smooth(0.01, 0.08, sp); feet[1].position.y = -0.6 + fly * 0.1 + Math.max(0, -Math.sin(time * 9.5)) * 0.06 * (1 - fly) * smooth(0.01, 0.08, sp);
    pip.updateMatrixWorld(true);
    blob.position.set(p.x, 0.07, p.z); const bs = 1.5 + fly * 1.3; blob.scale.set(bs, bs, 1); blob.material.opacity = 0.55 - fly * 0.3; blob.updateMatrixWorld();
    pipLight.position.set(p.x + t.x * 0.6, alt + 1.2, p.z + t.z * 0.6); pipLight.updateMatrixWorld();

    // camera: a chase camera with a little lag; at each stop it swings round to frame Pip and the building
    const back = 7.6 + fly * 1.6 + sp * 1.2, hgt = 3.1 + fly * 0.9;
    wantPos.copy(p).addScaledVector(t, -back).addScaledVector(r, mx * 2.2); wantPos.y = hgt - my * 0.9;
    wantTgt.copy(p).addScaledVector(t, 3.2); wantTgt.y = alt + 0.25;
    if (look > 0.002) { const pi = parked >= 0 ? parked : done ? -1 : Math.max(0, visited.lastIndexOf(true));
      const bx = pi >= 0 ? places[pi].position : quad.position, side = pi >= 0 ? 1 : 0.4;
      tmp.copy(p).addScaledVector(r, 9.6 * side).addScaledVector(t, -1.2 + mx * 1.5); tmp.y = 3.3 - my * 0.6; wantPos.lerp(tmp, look);
      tmp.copy(p).lerp(bx, 0.2); tmp.y = pi >= 0 ? 2.0 : 1.8; wantTgt.lerp(tmp, look); }
    if (!camInit) { camInit = true; camPos.copy(wantPos); camTgt.copy(wantTgt); }
    camPos.lerp(wantPos, 1 - Math.exp(-dt * 3.2)); camTgt.lerp(wantTgt, 1 - Math.exp(-dt * 5));
    camera.position.copy(camPos); camera.lookAt(camTgt); camera.fov = 50 + sp * 7 * fly;
    if (look > 0.01) { const wide = W >= 760; camera.setViewOffset(W, H, wide ? W * 0.17 * look : 0, wide ? 0 : H * 0.2 * look, W, H); } else if (camera.view) camera.clearViewOffset();
    camera.updateProjectionMatrix();

    sun.target.position.copy(p); sun.position.copy(p).addScaledVector(SUN_DIR, 70); sun.updateMatrixWorld(); sun.target.updateMatrixWorld();
    mRing.rotation.y = time * 0.3; mNeedle.rotation.y = -time * 0.5; mRing.updateMatrixWorld(); mNeedle.updateMatrixWorld(); mGlow.material.opacity = 0.3 + Math.sin(time * 1.4) * 0.05;
    if (clockHands.length) { clockHands[1].rotation.z = -time * 0.1; clockHands[0].rotation.z = -1.1 - time * 0.0083; clockHands[0].updateMatrixWorld(true); clockHands[1].updateMatrixWorld(true); }
    places.forEach((_, i) => { const k = i === parked ? 2.2 : visited[i] ? 0.6 : 0.85; placeLights[i].intensity += (90 * k - placeLights[i].intensity) * 0.05; });

    skyMat.uniforms.uTime.value = time; flyMat.uniforms.uTime.value = time; leafMat.uniforms.uTime.value = time; leafMat.uniforms.uCam.value.copy(camPos);
    post.uniforms.uTime.value = time; post.uniforms.uBlur.value = Math.max(0, sp - 0.3) * 0.16 * fly; post.uniforms.uFade.value = fade * fade;
    renderer.setRenderTarget(rt); renderer.render(scene, camera); renderer.setRenderTarget(null); renderer.render(pScene, pCam);
    state.u = u; state.speed = Math.abs(v) * 3.6; state.parked = parked; state.done = done; state.near = next >= 0 ? Math.max(0, gap) : Math.max(0, (END - u) * LEN);
    onState(state);
  }
  try { if (renderer.compileAsync) { renderer.setRenderTarget(rt); await renderer.compileAsync(scene, camera); renderer.setRenderTarget(null); } } catch { /* compile on first frame */ }
  last = performance.now(); raf = requestAnimationFrame(frame);

  return {
    drive(x: number) { drive = Math.max(-1, Math.min(1, x)); },
    resume() { if (parked >= 0) { visited[parked] = true; parked = -1; } },
    restart() { visited.fill(false); parked = -1; u = 0; v = 0; fade = 0; camInit = false; },
    stop() { running = false; cancelAnimationFrame(raf); offPal(); ro?.disconnect(); window.removeEventListener("pointermove", onMove); window.removeEventListener("resize", resize);
      scene.traverse((o: any) => { o.geometry?.dispose?.(); (Array.isArray(o.material) ? o.material : [o.material]).forEach((m: any) => { m?.map?.dispose?.(); m?.dispose?.(); }); }); scene.environment?.dispose?.(); rt.dispose(); post.dispose(); renderer.dispose(); },
  };
}
