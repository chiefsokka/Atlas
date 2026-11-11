/* eslint-disable @typescript-eslint/no-explicit-any */
/**
 * Atlas Plaza: a first-person drive through a small night town. The car runs on a road (hold W / up arrow),
 * brakes itself at five places, and each place shows how one Atlas tool works.
 * three.js is loaded at runtime from /vendor, same as the compass landing.
 */
import { readPalette, onPaletteChange, type RGB } from "@/lib/palette-colors";

export const STOP_COUNT = 5;
export interface PlazaState { u: number; speed: number; parked: number; visited: boolean[]; done: boolean; near: number; flaps?: number }
export interface PlazaHandle { stop(): void; drive(v: number): void; resume(): void; restart(): void }

const css = (c: RGB) => `rgb(${c[0]},${c[1]},${c[2]})`;
const mix = (a: RGB, b: RGB, t: number): RGB => [0, 1, 2].map((i) => Math.round(a[i] + (b[i] - a[i]) * t)) as RGB;
const TAU = Math.PI * 2;
const STOPS = [0.15, 0.32, 0.49, 0.66, 0.83], END = 0.985, VMAX = 15;

export async function startPlaza(canvas: HTMLCanvasElement, onState: (s: PlazaState) => void): Promise<PlazaHandle> {
  const url = "/vendor/three.module.min.js";
  const THREE: any = await import(/* webpackIgnore: true */ url);
  const low = window.innerWidth < 760;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: "high-performance" });
  renderer.outputColorSpace = THREE.LinearSRGBColorSpace; renderer.toneMapping = THREE.NoToneMapping;
  const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(58, 1, 0.1, 400);
  scene.add(camera);
  let pal = readPalette();
  const col = (c: RGB) => new THREE.Color(css(c));
  const fog = new THREE.FogExp2(0x000000, 0.017); scene.fog = fog;
  let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const cv = (w: number, h = w) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return c; };

  // environment for reflections
  { const env = new THREE.Scene(); env.add(new THREE.Mesh(new THREE.BoxGeometry(20, 12, 20), new THREE.MeshBasicMaterial({ color: col(mix(pal.bg, [0, 0, 0], 0.3)), side: THREE.BackSide })));
    const box = (w: number, h: number, x: number, y: number, z: number, c: any, k: number) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: c.clone().multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); env.add(m); };
    box(8, 4, 0, 5.6, 0, new THREE.Color(0.7, 0.8, 1), 2.2); box(3, 6, -8, 1, 3, col(pal.a3), 2.5); box(3, 6, 8, 2, -2, col(pal.a2), 2); box(8, 3, 0, 2, -9, new THREE.Color(1, 0.9, 0.8), 1.5);
    const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(env, 0.04).texture; pm.dispose(); }

  // ---------- the road ----------
  const P: [number, number][] = [[0, 78], [0, 52], [9, 30], [20, 8], [15, -18], [0, -34], [-19, -41], [-36, -30], [-42, -7], [-32, 14], [-15, 21], [-5, 11], [0, 3.5]];
  const curve = new THREE.CatmullRomCurve3(P.map(([x, z]) => new THREE.Vector3(x, 0, z)), false, "catmullrom", 0.5);
  const LEN = curve.getLength(), up = new THREE.Vector3(0, 1, 0);
  const NS = 700, samples: any[] = []; for (let i = 0; i <= NS; i++) samples.push(curve.getPointAt(i / NS));
  const distToRoad = (x: number, z: number) => { let m = 1e9; for (let i = 0; i <= NS; i += 4) { const s = samples[i], d = (s.x - x) ** 2 + (s.z - z) ** 2; if (d < m) m = d; } return Math.sqrt(m); };
  const frameAt = (u: number) => { const p = curve.getPointAt(Math.min(1, Math.max(0, u))), t = curve.getTangentAt(Math.min(1, Math.max(0, u))).normalize(), r = new THREE.Vector3().crossVectors(t, up).normalize(); return { p, t, r }; };
  { const pos: number[] = [], uv: number[] = [], idx: number[] = [], HW = 2.9;
    for (let i = 0; i <= NS; i++) { const { p, r } = frameAt(i / NS); pos.push(p.x - r.x * HW, 0.02, p.z - r.z * HW, p.x + r.x * HW, 0.02, p.z + r.z * HW); uv.push(0, (i / NS) * LEN / 9, 1, (i / NS) * LEN / 9); if (i < NS) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
    const c = cv(256, 512), x = c.getContext("2d")!; x.fillStyle = "#1b1c20"; x.fillRect(0, 0, 256, 512);
    for (let i = 0; i < 5000; i++) { const v = 20 + rnd() * 34; x.fillStyle = `rgba(${v},${v},${v + 4},.5)`; x.fillRect(rnd() * 256, rnd() * 512, 1.5, 1.5); }
    x.fillStyle = "#d8d2c2"; x.fillRect(10, 0, 5, 512); x.fillRect(241, 0, 5, 512); x.fillStyle = "#cbb37a"; x.fillRect(125, 40, 6, 210);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8;
    // wet asphalt: a roughness map with glossy puddles and patchy sheen, so lamps and sky pick up on the road
    const rc = cv(256, 512), rx = rc.getContext("2d")!; rx.fillStyle = "#a6a6a6"; rx.fillRect(0, 0, 256, 512);
    for (let i = 0; i < 260; i++) { const v = 100 + rnd() * 70; rx.fillStyle = `rgb(${v},${v},${v})`; rx.beginPath(); rx.ellipse(rnd() * 256, rnd() * 512, 6 + rnd() * 26, 4 + rnd() * 18, rnd() * 3, 0, TAU); rx.fill(); }
    for (let i = 0; i < 34; i++) { const gx = rx.createRadialGradient(0, 0, 0, 0, 0, 1); gx.addColorStop(0, "rgb(70,70,70)"); gx.addColorStop(0.7, "rgb(95,95,95)"); gx.addColorStop(1, "rgba(95,95,95,0)"); rx.save(); rx.translate(30 + rnd() * 196, rnd() * 512); rx.scale(14 + rnd() * 34, 10 + rnd() * 30); rx.rotate(rnd() * 3); rx.fillStyle = gx; rx.beginPath(); rx.arc(0, 0, 1, 0, TAU); rx.fill(); rx.restore(); }
    const rm = new THREE.CanvasTexture(rc); rm.wrapS = rm.wrapT = THREE.RepeatWrapping; rm.anisotropy = 8;
    scene.add(new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: t, roughnessMap: rm, roughness: 1, metalness: 0.04, envMapIntensity: 0.55 }))); }
  const gtex = (() => { const c = cv(256), x = c.getContext("2d")!; x.fillStyle = "#d4d4d4"; x.fillRect(0, 0, 256, 256);
    for (let i = 0; i < 9000; i++) { const v = 150 + rnd() * 100; x.fillStyle = `rgba(${v},${v},${v},.35)`; x.fillRect(rnd() * 256, rnd() * 256, 1 + rnd() * 2, 2 + rnd() * 5); }
    for (let i = 0; i < 70; i++) { x.fillStyle = `rgba(${rnd() < 0.5 ? "255,255,255" : "90,90,90"},.06)`; x.beginPath(); x.arc(rnd() * 256, rnd() * 256, 8 + rnd() * 30, 0, TAU); x.fill(); }
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(90, 90); t.anisotropy = 8; t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const groundMat = new THREE.MeshStandardMaterial({ map: gtex, roughness: 0.92, metalness: 0 });
  const ground = new THREE.Mesh(new THREE.CircleGeometry(260, 64), groundMat); ground.rotation.x = -Math.PI / 2; scene.add(ground);

  // ---------- materials ----------
  const M = {
    wall: new THREE.MeshPhysicalMaterial({ roughness: 0.45, clearcoat: 0.6, clearcoatRoughness: 0.3 }),
    wall2: new THREE.MeshStandardMaterial({ roughness: 0.8 }),
    roof: new THREE.MeshStandardMaterial({ roughness: 0.6, metalness: 0.3 }),
    brass: new THREE.MeshPhysicalMaterial({ metalness: 1, roughness: 0.3 }),
    glass: new THREE.MeshPhysicalMaterial({ roughness: 0.08, metalness: 0, transparent: true, opacity: 0.35, envMapIntensity: 2 }),
    warm: new THREE.MeshBasicMaterial({ fog: true }), glow: new THREE.MeshBasicMaterial({ fog: false }),
    leaf: new THREE.MeshStandardMaterial({ roughness: 0.95 }), trunk: new THREE.MeshStandardMaterial({ color: 0x2a211a, roughness: 1 }),
    pole: new THREE.MeshStandardMaterial({ color: 0x15171a, roughness: 0.5, metalness: 0.6 }),
    paper: new THREE.MeshStandardMaterial({ color: 0xd9d1c0, roughness: 0.9 }),
    car: new THREE.MeshPhysicalMaterial({ roughness: 0.25, clearcoat: 1, clearcoatRoughness: 0.08, metalness: 0.3 }),
    dash: new THREE.MeshStandardMaterial({ color: 0x0b0c0e, roughness: 0.7 }),
  };
  const winTex = (() => { const c = cv(128, 128), x = c.getContext("2d")!; x.fillStyle = "#000"; x.fillRect(0, 0, 128, 128);
    for (let r = 0; r < 3; r++) for (let k = 0; k < 3; k++) if (rnd() > 0.3) { x.fillStyle = `rgba(255,${190 + rnd() * 50},${110 + rnd() * 60},${0.5 + rnd() * 0.5})`; x.fillRect(14 + k * 38, 14 + r * 38, 24, 26); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; })();
  const houseMat = new THREE.MeshStandardMaterial({ roughness: 0.85, emissive: 0xffffff, emissiveMap: winTex, emissiveIntensity: 1.6 });
  const glowTex = (() => { const c = cv(128), x = c.getContext("2d")!, g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(0.25, "rgba(255,255,255,.35)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
  const glowMat = new THREE.SpriteMaterial({ map: glowTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: true });

  // ---------- town ----------
  const town = new THREE.Group(); scene.add(town);
  const used: [number, number, number][] = [];
  const free = (x: number, z: number, r: number) => distToRoad(x, z) > r + 3.4 && used.every(([a, b, c]) => (a - x) ** 2 + (b - z) ** 2 > (r + c) ** 2) && Math.hypot(x, z) > 9;
  const place = (g: any, u: number, side: number, off: number) => { const { p, r } = frameAt(u); g.position.set(p.x + r.x * off * side, 0, p.z + r.z * off * side); g.lookAt(p.x, 0, p.z); town.add(g); used.push([g.position.x, g.position.z, 6]); return g; };
  const lampLight = (x: number, y: number, z: number, parent: any, s = 3) => { const sp = new THREE.Sprite(glowMat); sp.scale.set(s, s, 1); sp.position.set(x, y, z); parent.add(sp); };
  const arch = (w: number, h: number, parent: any, z: number) => { const s = new THREE.Shape(); s.moveTo(-w / 2, 0); s.lineTo(-w / 2, h - w / 2); s.absarc(0, h - w / 2, w / 2, Math.PI, 0, true); s.lineTo(w / 2, 0); const m = new THREE.Mesh(new THREE.ShapeGeometry(s, 24), M.warm); m.position.z = z; parent.add(m); return m; };

  // the five places (each faces the road; +z is its front)
  const places: any[] = [];
  { // 1 Question Quarry: a drum with a dial for a roof
    const g = new THREE.Group(); const drum = new THREE.Mesh(new THREE.CylinderGeometry(4.2, 4.6, 5.2, 64), M.wall); drum.position.y = 2.6; g.add(drum);
    const rim = new THREE.Mesh(new THREE.TorusGeometry(4.25, 0.16, 12, 96), M.brass); rim.rotation.x = Math.PI / 2; rim.position.y = 5.2; g.add(rim);
    const c = cv(512), x = c.getContext("2d")!; x.fillStyle = "#e6dcc4"; x.fillRect(0, 0, 512, 512); x.translate(256, 256); x.strokeStyle = "#1c2a24";
    for (let d = 0; d < 360; d += 6) { x.lineWidth = d % 30 ? 2 : 6; x.beginPath(); x.moveTo(Math.sin(d * 0.01745) * 236, -Math.cos(d * 0.01745) * 236); x.lineTo(Math.sin(d * 0.01745) * (d % 30 ? 214 : 196), -Math.cos(d * 0.01745) * (d % 30 ? 214 : 196)); x.stroke(); }
    x.fillStyle = "#1c2a24"; for (let i = 0; i < 4; i++) { x.rotate(Math.PI / 2); x.beginPath(); x.moveTo(0, -170); x.lineTo(24, 0); x.lineTo(-24, 0); x.fill(); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const dial = new THREE.Mesh(new THREE.CircleGeometry(4.1, 64), new THREE.MeshStandardMaterial({ map: t, roughness: 0.6, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 0.25 })); dial.rotation.x = -Math.PI / 2 + 0.5; dial.position.set(0, 5.9, 0.6); g.add(dial);
    arch(1.8, 3.4, g, 4.62); lampLight(0, 2.4, 5.2, g, 5); places.push(place(g, STOPS[0], -1, 11)); }
  { // 2 Memory Gardens: a glass pavilion under a fan of cards
    const g = new THREE.Group(); const base = new THREE.Mesh(new THREE.BoxGeometry(8, 0.3, 6), M.wall2); base.position.y = 0.15; g.add(base);
    const box = new THREE.Mesh(new THREE.BoxGeometry(6.4, 3.2, 4.4), M.glass); box.position.y = 1.9; g.add(box);
    const core = new THREE.Mesh(new THREE.BoxGeometry(5.6, 2.6, 3.6), M.warm); core.position.y = 1.7; core.scale.setScalar(0.5); g.add(core);
    for (let i = 0; i < 7; i++) { const card = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.08, 3.4), M.paper); card.position.set((i - 3) * 1.15, 4.1 + Math.abs(i - 3) * -0.12, 0); card.rotation.set(0.12, 0, (i - 3) * -0.16); g.add(card); }
    for (let i = 0; i < 4; i++) { const col2 = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.1, 3.6, 12), M.brass); col2.position.set(i < 2 ? -3.2 : 3.2, 1.9, i % 2 ? -2.2 : 2.2); g.add(col2); }
    lampLight(0, 2, 2.6, g, 6); places.push(place(g, STOPS[1], -1, 11)); }
  { // 3 Pip's Observatory: a dome with a slit and a telescope
    const g = new THREE.Group(); const wall = new THREE.Mesh(new THREE.CylinderGeometry(3.8, 4, 3, 64), M.wall); wall.position.y = 1.5; g.add(wall);
    const dome = new THREE.Mesh(new THREE.SphereGeometry(3.8, 64, 32, 0.25, TAU - 0.5, 0, Math.PI / 2), M.roof); dome.position.y = 3; dome.rotation.y = -Math.PI / 2 + 0.25; g.add(dome);
    const inner = new THREE.Mesh(new THREE.SphereGeometry(3.6, 32, 16, 0, TAU, 0, Math.PI / 2), M.warm); inner.position.y = 3; inner.scale.setScalar(0.96); inner.material = new THREE.MeshBasicMaterial({ side: THREE.BackSide }); (inner.material as any).userData = { warm: 0.5 }; g.add(inner);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(3.85, 0.14, 12, 96), M.brass); ring.rotation.x = Math.PI / 2; ring.position.y = 3; g.add(ring);
    const scope = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.55, 4.4, 24), M.brass); scope.position.set(0, 5.4, 1.4); scope.rotation.x = 0.9; g.add(scope);
    arch(1.6, 2.5, g, 4.02); lampLight(0, 6.9, 3, g, 5); places.push(place(g, STOPS[2], -1, 11)); (g as any).userData.inner = inner; }
  { // 4 Coursework Foundry: a stack of leaves with a chimney
    const g = new THREE.Group();
    for (let i = 0; i < 5; i++) { const s = new THREE.Mesh(new THREE.BoxGeometry(7.5 - i * 0.5, 1, 5.4 - i * 0.3), i % 2 ? M.wall : M.wall2); s.position.set((i % 2 ? 0.4 : -0.3), 0.5 + i * 1.05, 0); s.rotation.y = (i - 2) * 0.05; g.add(s);
      const strip = new THREE.Mesh(new THREE.BoxGeometry(5.5 - i * 0.5, 0.36, 0.05), M.warm); strip.position.set(s.position.x, s.position.y, (5.4 - i * 0.3) / 2 + 0.03); strip.rotation.y = s.rotation.y; g.add(strip); }
    const ch = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.6, 4, 20), M.brass); ch.position.set(2.4, 7, -1); g.add(ch);
    lampLight(0, 2.4, 3.4, g, 6); places.push(place(g, STOPS[3], -1, 11)); }
  { // 5 Routeworks: a tower with a lit route on its face
    const g = new THREE.Group(); const tw = new THREE.Mesh(new THREE.BoxGeometry(4.6, 9, 4.6), M.wall); tw.position.y = 4.5; g.add(tw);
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 3.4, 2.2, 4), M.roof); cap.position.y = 10.1; cap.rotation.y = Math.PI / 4; g.add(cap);
    const pts = [[-1.5, 1.2], [-0.4, 2.6], [-1.3, 4.2], [0.6, 5], [1.4, 6.6], [0.2, 7.9]].map(([x, y]) => new THREE.Vector3(x, y, 2.36));
    g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 60, 0.07, 8), M.glow));
    pts.forEach((q) => { const d = new THREE.Mesh(new THREE.SphereGeometry(0.16, 12, 8), M.glow); d.position.copy(q); g.add(d); });
    lampLight(0, 5, 3, g, 7); places.push(place(g, STOPS[4], -1, 11)); }
  const placeLights = places.map((g) => { const l = new THREE.PointLight(0xffffff, 60, 30, 2); l.position.copy(g.position).add(new THREE.Vector3(0, 4.5, 0)); const { p } = frameAt(STOPS[places.indexOf(g)]); l.position.lerp(new THREE.Vector3(p.x, 4.5, p.z), 0.45); scene.add(l); return l; });

  // houses (gabled, lit windows), trees and lamps along the road
  { const body = new THREE.BoxGeometry(1, 1, 1); const tri = new THREE.Shape(); tri.moveTo(-0.5, 0); tri.lineTo(0.5, 0); tri.lineTo(0, 0.5); tri.closePath(); const roofG = new THREE.ExtrudeGeometry(tri, { depth: 1, bevelEnabled: false }); roofG.translate(0, 0, -0.5);
    for (let u = 0.02; u < 0.97; u += 0.021) for (const side of [-1, 1]) { const { p, r } = frameAt(u), off = 9 + rnd() * 9, x = p.x + r.x * off * side, z = p.z + r.z * off * side; if (!free(x, z, 4.2) || STOPS.some((s) => Math.abs(s - u) < 0.03)) continue;
      const w = 4.5 + rnd() * 3, h = 3 + rnd() * 2.6, d = 4.5 + rnd() * 2.5, g = new THREE.Group(); const b = new THREE.Mesh(body, houseMat); b.scale.set(w, h, d); b.position.y = h / 2; g.add(b);
      const rf = new THREE.Mesh(roofG, M.roof); rf.scale.set(w * 1.08, h * 0.9, d * 1.06); rf.position.y = h; g.add(rf); g.position.set(x, 0, z); g.lookAt(p.x, 0, p.z); g.rotation.y += (rnd() - 0.5) * 0.3; town.add(g); used.push([x, z, 4.2]); }
    const crown = new THREE.IcosahedronGeometry(1, 2), trunkG = new THREE.CylinderGeometry(0.12, 0.2, 1, 8);
    for (let i = 0; i < (low ? 70 : 150); i++) { const u = rnd(), side = rnd() < 0.5 ? -1 : 1, { p, r } = frameAt(u), off = 5.2 + rnd() * 22, x = p.x + r.x * off * side, z = p.z + r.z * off * side; if (!free(x, z, 1.4)) continue;
      const h = 2.4 + rnd() * 2.6, g = new THREE.Group(), t = new THREE.Mesh(trunkG, M.trunk); t.scale.y = h; t.position.y = h / 2; g.add(t);
      for (let k = 0; k < 3; k++) { const c = new THREE.Mesh(crown, M.leaf); const s = (1.5 - k * 0.32) * (0.8 + rnd() * 0.4); c.scale.set(s, s * 1.15, s); c.position.set((rnd() - 0.5) * 0.5, h + k * 0.85, (rnd() - 0.5) * 0.5); g.add(c); }
      g.position.set(x, 0, z); town.add(g); used.push([x, z, 1.4]); }
    const poleG = new THREE.CylinderGeometry(0.05, 0.08, 4.2, 8), headG = new THREE.SphereGeometry(0.17, 12, 8);
    for (let i = 0; i < 44; i++) { const u = 0.01 + (i / 44) * 0.97, side = i % 2 ? 1 : -1, { p, r } = frameAt(u), x = p.x + r.x * 3.8 * side, z = p.z + r.z * 3.8 * side;
      const pole = new THREE.Mesh(poleG, M.pole); pole.position.set(x, 2.1, z); town.add(pole); const hd = new THREE.Mesh(headG, M.glow); hd.position.set(x - r.x * 0.5 * side, 4.25, z - r.z * 0.5 * side); town.add(hd); lampLight(hd.position.x, 4.25, hd.position.z, town, 2.6); } }

  // the plaza itself: a compass monument where the road ends
  const monument = new THREE.Group(); scene.add(monument);
  [[7, 0.1], [5, 0.3], [3, 0.5]].forEach(([r, y]) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r + 0.15, 0.2, 72), M.wall2); m.position.y = y; monument.add(m); });
  const mRing = new THREE.Mesh(new THREE.TorusGeometry(2.3, 0.2, 20, 96), M.brass); mRing.position.y = 3.6; monument.add(mRing);
  const mNeedle = new THREE.Mesh(new THREE.OctahedronGeometry(1, 0), M.glow); mNeedle.scale.set(0.22, 1.9, 0.22); mNeedle.position.y = 3.6; monument.add(mNeedle);
  const mGlow = new THREE.Sprite(glowMat.clone()); mGlow.scale.set(16, 16, 1); mGlow.position.y = 3.6; monument.add(mGlow);
  const mLight = new THREE.PointLight(0xffffff, 220, 60, 2); mLight.position.y = 5; monument.add(mLight);

  // sky
  { const n = 900, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const th = rnd() * TAU, ph = rnd() * 1.2 + 0.1, R = 300; a[i * 3] = Math.cos(th) * Math.cos(ph) * R; a[i * 3 + 1] = Math.sin(ph) * R; a[i * 3 + 2] = Math.sin(th) * Math.cos(ph) * R; }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(a, 3)); scene.add(new THREE.Points(g, new THREE.PointsMaterial({ size: 1.1, sizeAttenuation: false, color: 0xffffff, transparent: true, opacity: 0.7, fog: false }))); }
  const moon = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, opacity: 0.3 })); moon.scale.set(90, 90, 1); moon.position.set(-120, 90, -220); scene.add(moon);
  const hemi = new THREE.HemisphereLight(0xffffff, 0x000000, 0.5); scene.add(hemi);
  const moonL = new THREE.DirectionalLight(0x9fb4ff, 0.5); moonL.position.set(-60, 80, -100); scene.add(moonL);


  // ---------- visual upgrade: kerbs and pavements, light pools, zebra crossings, sky, mist, rain, headlight beam ----------
  const ribbon = (o1: number, y1: number, o2: number, y2: number, side: number, mat: any, uvk: number, normal: any) => {
    const pos: number[] = [], nor: number[] = [], uv: number[] = [], idx: number[] = [];
    for (let i = 0; i <= NS; i++) { const { p, r } = frameAt(i / NS), d = ((i / NS) * LEN) / uvk;
      pos.push(p.x + r.x * o1 * side, y1, p.z + r.z * o1 * side, p.x + r.x * o2 * side, y2, p.z + r.z * o2 * side); uv.push(0, d, 1, d);
      const n = normal ?? new THREE.Vector3(-r.x * side, 0, -r.z * side); nor.push(n.x, n.y, n.z, n.x, n.y, n.z); if (i < NS) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
    const m = new THREE.Mesh(g, mat); scene.add(m); return m;
  };
  const paveTex = (() => { const c = cv(256), x = c.getContext("2d")!; x.fillStyle = "#cfcfcf"; x.fillRect(0, 0, 256, 256);
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { const v = 205 + rnd() * 40; x.fillStyle = `rgb(${v},${v},${v})`; x.fillRect(i * 64 + 2, j * 64 + 2, 60, 60); }
    for (let i = 0; i < 3000; i++) { const v = 150 + rnd() * 90; x.fillStyle = `rgba(${v},${v},${v},.4)`; x.fillRect(rnd() * 256, rnd() * 256, 1.5, 1.5); }
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const paveMat = new THREE.MeshStandardMaterial({ map: paveTex, roughness: 0.55, metalness: 0.05, envMapIntensity: 1.1, side: THREE.DoubleSide });
  const curbMat = new THREE.MeshStandardMaterial({ roughness: 0.6, metalness: 0.05, envMapIntensity: 1, side: THREE.DoubleSide });
  const UPN = new THREE.Vector3(0, 1, 0);
  for (const side of [-1, 1]) {
    ribbon(2.95, 0.15, 3.25, 0.15, side, curbMat, 9, UPN);          // kerb top
    ribbon(2.95, 0.02, 2.95, 0.15, side, curbMat, 9, null);         // kerb face
    ribbon(3.25, 0.15, 5.1, 0.15, side, paveMat, 3.2, UPN);         // pavement
  }

  // zebra crossings at each stop
  const zebraMat = new THREE.MeshStandardMaterial({ color: 0xd8d2c2, roughness: 0.5, metalness: 0.05, envMapIntensity: 1 });
  STOPS.forEach((su) => { const { p, t, r } = frameAt(su + 0.016); const yaw = Math.atan2(t.x, t.z);
    for (let k = -3; k <= 3; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.012, 2.6), zebraMat); b.position.set(p.x + r.x * k * 0.78, 0.034, p.z + r.z * k * 0.78); b.rotation.y = yaw + Math.PI / 2; scene.add(b); } });

  // light pools and wet-road streaks under every lamp (one instanced draw each)
  const poolTex = (() => { const c = cv(128), x = c.getContext("2d")!, g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, "rgba(255,255,255,.9)"); g.addColorStop(0.35, "rgba(255,255,255,.28)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
  const streakTex = (() => { const c = cv(64, 256), x = c.getContext("2d")!, g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, "rgba(255,255,255,0)"); g.addColorStop(0.35, "rgba(255,255,255,.55)"); g.addColorStop(0.5, "rgba(255,255,255,.9)"); g.addColorStop(0.7, "rgba(255,255,255,.4)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 64, 256);
    const h = x.createLinearGradient(0, 0, 64, 0); h.addColorStop(0, "rgba(0,0,0,1)"); h.addColorStop(0.5, "rgba(0,0,0,0)"); h.addColorStop(1, "rgba(0,0,0,1)"); x.globalCompositeOperation = "destination-out"; x.fillStyle = h; x.fillRect(0, 0, 64, 256); return new THREE.CanvasTexture(c); })();
  const glowFlat = (tex: any) => new THREE.MeshBasicMaterial({ map: tex, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: true, opacity: 0.5, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
  const poolMat = glowFlat(poolTex), streakMat = glowFlat(streakTex);
  { const LN = 44, flat = new THREE.PlaneGeometry(1, 1); flat.rotateX(-Math.PI / 2);
    const pools = new THREE.InstancedMesh(flat, poolMat, LN), streaks = new THREE.InstancedMesh(flat, streakMat, LN), m = new THREE.Matrix4(), q = new THREE.Quaternion(), sc = new THREE.Vector3(), ps = new THREE.Vector3();
    for (let i = 0; i < LN; i++) { const u = 0.01 + (i / LN) * 0.97, side = i % 2 ? 1 : -1, { p, t, r } = frameAt(u), yaw = Math.atan2(t.x, t.z); q.setFromAxisAngle(UPN, yaw);
      ps.set(p.x + r.x * 2.2 * side, 0.036, p.z + r.z * 2.2 * side); m.compose(ps, q, sc.set(7.5, 1, 7.5)); pools.setMatrixAt(i, m);
      ps.set(p.x + r.x * 0.9 * side, 0.04, p.z + r.z * 0.9 * side); m.compose(ps, q, sc.set(1.5, 1, 11)); streaks.setMatrixAt(i, m); }
    pools.frustumCulled = false; streaks.frustumCulled = false; pools.renderOrder = 2; streaks.renderOrder = 2; scene.add(pools, streaks); }

  // sky dome: horizon glow, a moon with a halo, slow clouds. Pinned to the far plane, so it never needs updating.
  const skyMat = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, fog: false,
    uniforms: { uHor: { value: new THREE.Color() }, uTop: { value: new THREE.Color() }, uGlow: { value: new THREE.Color() }, uMoon: { value: new THREE.Vector3(-0.43, 0.32, -0.79).normalize() }, uMoonC: { value: new THREE.Color(0.7, 0.8, 1) }, uTime: { value: 0 } },
    vertexShader: `varying vec3 vP; void main(){ vP = position; vec4 p = projectionMatrix * vec4(mat3(viewMatrix) * position, 1.); gl_Position = p.xyww; }`,
    fragmentShader: `uniform vec3 uHor,uTop,uGlow,uMoon,uMoonC; uniform float uTime; varying vec3 vP;
      float h2(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
      float nz(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
      float fbm(vec2 p){ float a=.5, s=0.; for(int i=0;i<4;i++){ s+=a*nz(p); p=p*2.03+7.1; a*=.5; } return s; }
      void main(){ vec3 d = normalize(vP); float h = clamp(d.y,0.,1.);
        vec3 c = mix(uHor, uTop, pow(h,.5)); c += uGlow * exp(-h*7.) * .55;
        float m = max(dot(d,uMoon),0.); c += uMoonC * (pow(m,500.)*3. + pow(m,60.)*.16 + pow(m,6.)*.02);
        vec2 q = d.xz/(d.y+.22)*1.1 + vec2(uTime*.006, uTime*.002); float n = fbm(q*1.6); float cl = smoothstep(.46,.82,n) * smoothstep(.02,.22,d.y) * (1.-h*.35);
        c = mix(c, uHor*.9 + uMoonC*(.05+m*.5), cl*.5);
        gl_FragColor = vec4(c,1.); }` });
  { const sky = new THREE.Mesh(new THREE.SphereGeometry(50, 32, 16), skyMat); sky.frustumCulled = false; sky.renderOrder = -10; scene.add(sky); }

  // low mist drifting along the road
  const mistTex = (() => { const c = cv(256), x = c.getContext("2d")!; for (let i = 0; i < 30; i++) { const px = 40 + rnd() * 176, py = 70 + rnd() * 110, r = 30 + rnd() * 60, g = x.createRadialGradient(px, py, 0, px, py, r); g.addColorStop(0, "rgba(255,255,255,.22)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 256, 256); } return new THREE.CanvasTexture(c); })();
  const mistMat = new THREE.SpriteMaterial({ map: mistTex, transparent: true, depthWrite: false, opacity: 0.35, fog: true });
  for (let i = 0; i < (low ? 14 : 26); i++) { const u = (i + rnd()) / (low ? 14 : 26), { p, r } = frameAt(u), s = new THREE.Sprite(mistMat), off = (rnd() - 0.5) * 16; s.position.set(p.x + r.x * off, 0.9 + rnd() * 1.1, p.z + r.z * off); s.scale.set(18 + rnd() * 14, 6 + rnd() * 4, 1); scene.add(s); }

  // fine rain, wrapped around the camera in the shader (no per-frame JS)
  const rainMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false,
    uniforms: { uTime: { value: 0 }, uCam: { value: new THREE.Vector3() }, uColor: { value: new THREE.Color(0.6, 0.7, 0.9) } },
    vertexShader: `attribute vec3 aSeed; attribute float aEnd; uniform float uTime; uniform vec3 uCam; varying float vA;
      void main(){ const vec3 B = vec3(34.,22.,34.); vec3 w; w.x = uCam.x - B.x*.5 + mod(aSeed.x*B.x - uCam.x, B.x); w.z = uCam.z - B.z*.5 + mod(aSeed.z*B.z - uCam.z, B.z);
        w.y = mod(aSeed.y*B.y - uTime*(17.+aSeed.x*6.), B.y) + aEnd*.7; float dist = length(vec2(w.x-uCam.x, w.z-uCam.z)); vA = (1.-smoothstep(6.,17.,dist)) * smoothstep(.2,2.,dist) * (1.-aEnd*.7);
        gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,
    fragmentShader: `uniform vec3 uColor; varying float vA; void main(){ gl_FragColor = vec4(uColor, vA*.22); }` });
  { const N = low ? 1200 : 2600, seed3 = new Float32Array(N * 2 * 3), end = new Float32Array(N * 2), pos = new Float32Array(N * 2 * 3);
    for (let i = 0; i < N; i++) { const a = rnd(), b = rnd(), c = rnd(); for (let k = 0; k < 2; k++) { seed3.set([a, b, c], (i * 2 + k) * 3); end[i * 2 + k] = k; } }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.setAttribute("aSeed", new THREE.BufferAttribute(seed3, 3)); g.setAttribute("aEnd", new THREE.BufferAttribute(end, 1));
    const rain = new THREE.LineSegments(g, rainMat); rain.frustumCulled = false; rain.renderOrder = 5; scene.add(rain); }

  // ---------- performance: bake the static town into a few big meshes ----------
  // Same pixels, far fewer draw calls: every opaque, static mesh that shares a material and a 90 m cell is merged into one.
  // (Moving parts, transparent glass and the car are left alone.)
  {
    scene.updateMatrixWorld(true);
    const keep = new Set<any>([mRing, mNeedle]);
    const buckets = new Map<string, { mat: any; list: any[] }>(), pw = new THREE.Vector3();
    scene.traverse((o: any) => {
      if (!o.isMesh || keep.has(o) || Array.isArray(o.material) || !o.material || o.material.transparent) return;
      const g = o.geometry; if (!g?.attributes?.position || g.attributes.position.count > 60000) return;
      pw.setFromMatrixPosition(o.matrixWorld);
      const key = `${o.material.uuid}:${Math.floor(pw.x / 90)}:${Math.floor(pw.z / 90)}`;
      let b = buckets.get(key); if (!b) { b = { mat: o.material, list: [] }; buckets.set(key, b); } b.list.push(o);
    });
    const nm = new THREE.Matrix3(), v3 = new THREE.Vector3(), olds = new Set<any>();
    buckets.forEach((b) => {
      if (b.list.length < 2) return;
      let nv = 0, ni = 0; for (const m of b.list) { const g = m.geometry; nv += g.attributes.position.count; ni += g.index ? g.index.count : g.attributes.position.count; }
      const P = new Float32Array(nv * 3), N = new Float32Array(nv * 3), UV = new Float32Array(nv * 2), IDX = new Uint32Array(ni);
      let vo = 0, io = 0;
      for (const m of b.list) {
        const g = m.geometry, pos = g.attributes.position, nor = g.attributes.normal, uv = g.attributes.uv; nm.getNormalMatrix(m.matrixWorld);
        for (let i = 0; i < pos.count; i++) {
          v3.fromBufferAttribute(pos, i).applyMatrix4(m.matrixWorld); P[(vo + i) * 3] = v3.x; P[(vo + i) * 3 + 1] = v3.y; P[(vo + i) * 3 + 2] = v3.z;
          if (nor) { v3.fromBufferAttribute(nor, i).applyMatrix3(nm).normalize(); N[(vo + i) * 3] = v3.x; N[(vo + i) * 3 + 1] = v3.y; N[(vo + i) * 3 + 2] = v3.z; }
          if (uv) { UV[(vo + i) * 2] = uv.getX(i); UV[(vo + i) * 2 + 1] = uv.getY(i); }
        }
        if (g.index) for (let i = 0; i < g.index.count; i++) IDX[io++] = g.index.getX(i) + vo; else for (let i = 0; i < pos.count; i++) IDX[io++] = vo + i;
        vo += pos.count; olds.add(m);
      }
      const mg = new THREE.BufferGeometry(); mg.setAttribute("position", new THREE.BufferAttribute(P, 3)); mg.setAttribute("normal", new THREE.BufferAttribute(N, 3)); mg.setAttribute("uv", new THREE.BufferAttribute(UV, 2)); mg.setIndex(new THREE.BufferAttribute(IDX, 1));
      mg.computeBoundingSphere(); const mm = new THREE.Mesh(mg, b.mat); mm.matrixAutoUpdate = false; scene.add(mm);
    });
    const geos = new Set<any>(); olds.forEach((m: any) => { geos.add(m.geometry); m.removeFromParent(); }); geos.forEach((g: any) => g.dispose());
  }

  // ---------- the car (seen from the driver's seat) ----------
  const car = new THREE.Group(); camera.add(car);
  { const hood = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 24), M.car); hood.scale.set(1.25, 0.2, 1.5); hood.position.set(0, -0.86, -2.15); car.add(hood);
    const dash = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 16), M.dash); dash.scale.set(1.7, 0.16, 0.55); dash.position.set(0, -0.72, -0.95); car.add(dash);
    const orn = new THREE.Mesh(new THREE.TorusGeometry(0.07, 0.014, 10, 32), M.brass); orn.position.set(0, -0.62, -2.9); car.add(orn);
    for (const s of [-1, 1]) { const pil = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.05, 1.7, 8), M.dash); pil.position.set(s * 1.28, 0.05, -1.0); pil.rotation.set(-0.5, 0, s * -0.22); car.add(pil); } }
  const head = new THREE.SpotLight(0xfff1d6, 900, 85, 0.52, 0.7, 1.6); head.position.set(0, -0.5, -1.5); camera.add(head); head.target.position.set(0, -2.2, -22); camera.add(head.target);

  // visible headlight beam in the mist and rain
  const beamMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, fog: false,
    uniforms: { uC: { value: new THREE.Color(1, 0.93, 0.8) } },
    vertexShader: `varying vec3 vN; varying vec3 vV; varying float vT; void main(){ vN = normalize(normalMatrix * normal); vec4 mv = modelViewMatrix * vec4(position,1.); vV = normalize(-mv.xyz); vT = clamp(-position.y/26., 0., 1.); gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `uniform vec3 uC; varying vec3 vN; varying vec3 vV; varying float vT; void main(){ float e = pow(abs(dot(normalize(vN), normalize(vV))), 1.6); gl_FragColor = vec4(uC, e * (1.-vT) * smoothstep(0.,.08,vT) * .07); }` });
  { const g = new THREE.ConeGeometry(5.2, 26, 40, 1, true); g.translate(0, -13, 0); g.rotateX(Math.PI / 2); const beam = new THREE.Mesh(g, beamMat); beam.position.set(0, -0.5, -1.5); beam.rotation.x = -0.09; beam.frustumCulled = false; beam.renderOrder = 6; camera.add(beam); }

  // everything except the camera rig and the two spinning monument parts is now static: stop re-computing thousands of matrices every frame
  scene.updateMatrixWorld(true); scene.matrixWorldAutoUpdate = false;

  // ---------- post: tone map, speed blur, aberration, vignette, grain ----------
  const rt = new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: low ? 0 : 4 });
  const post = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false,
    uniforms: { tD: { value: rt.texture }, uRes: { value: new THREE.Vector2(1, 1) }, uBlur: { value: 0 }, uTime: { value: 0 }, uFade: { value: 0 }, uFog: { value: new THREE.Color() } },
    vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy,0.,1.); }`,
    fragmentShader: `uniform sampler2D tD; uniform vec2 uRes; uniform vec3 uFog; uniform float uBlur,uTime,uFade; varying vec2 vUv;
      float h2(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
      void main(){ vec2 d = vUv-vec2(.5,.56); float r2 = dot(d,d); vec3 c = vec3(0.);
        if(uBlur < .001){ c = texture2D(tD, vUv).rgb; } else { for(int i=0;i<7;i++){ float s = 1.-uBlur*r2*4.*float(i)/6.; c += texture2D(tD, vec2(.5,.56)+d*s).rgb; } c /= 7.; }
        float ca = .0005+r2*.0012; c.r = mix(c.r, texture2D(tD,vec2(.5,.56)+d*(1.+ca)).r,.7); c.b = mix(c.b, texture2D(tD,vec2(.5,.56)+d*(1.-ca)).b,.7);
        vec3 g = vec3(0.); vec2 px = 1./uRes; for(int i=0;i<6;i++){ float a = float(i)*1.0472; g += max(texture2D(tD,vUv+vec2(cos(a),sin(a))*px*10.).rgb-1.2,0.); } c += min(g*.08,vec3(.8));
        float jn = h2(vUv*uRes); vec3 st = vec3(0.); for(int i=-4;i<=4;i++){ float f = float(i)+jn-.5; st += max(texture2D(tD, vUv+vec2(f*px.x*24.,0.)).rgb-2.4,0.) * (1.-abs(f)/5.); } c += min(st*.02, vec3(.35)) * vec3(.75,.88,1.);
        vec3 g2 = vec3(0.); for(int i=0;i<6;i++){ float a = float(i)*1.0472+jn*6.2832; g2 += max(texture2D(tD,vUv+vec2(cos(a),sin(a))*px*(18.+jn*18.)).rgb-1.6,0.); } c += min(g2*.05,vec3(.45));
        c = clamp((c*(2.51*c+.03))/(c*(2.43*c+.59)+.14),0.,1.); float lum = dot(c,vec3(.3,.59,.11)); c = mix(c*vec3(.92,1.,1.1), c*vec3(1.05,1.,.93), smoothstep(.12,.7,lum)); c *= 1.-.6*smoothstep(.1,.9,r2*1.7); c = mix(uFog,c,uFade);
        c += (h2(vUv*uRes+fract(uTime)*91.)-.5)*.024; gl_FragColor = vec4(pow(c,vec3(1./2.2)),1.); }` });
  const pScene = new THREE.Scene(), pCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); { const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), post); q.frustumCulled = false; pScene.add(q); }

  function applyPalette() {
    pal = readPalette();
    const night = col(mix(pal.bg, pal.b1, pal.dark ? 0.22 : 0.6)).multiplyScalar(pal.dark ? 1 : 0.35);
    fog.color.copy(night); scene.background = night.clone(); post.uniforms.uFog.value.copy(night);
    M.wall.color.copy(col(mix(pal.b1, [20, 24, 26], 0.35))); M.wall2.color.copy(col(mix(pal.bg, pal.b1, 0.5))); M.roof.color.copy(col(mix(pal.b1, [0, 0, 0], 0.5)));
    M.brass.color.copy(col(mix(pal.a, [255, 214, 150], 0.25))); M.leaf.color.copy(col(mix(pal.b1, [10, 30, 20], 0.5))); M.car.color.copy(col(mix(pal.b1, [0, 0, 0], 0.2)));
    M.warm.color.copy(col(mix(pal.a3, [255, 200, 120], 0.5))).multiplyScalar(1.6); M.glow.color.copy(col(pal.a3)).multiplyScalar(3);
    glowMat.color.copy(col(mix(pal.a3, [255, 210, 150], 0.4))); glowMat.opacity = 0.55; houseMat.color.copy(col(mix(pal.bg, pal.b1, 0.4)));
    groundMat.color.copy(col(mix(pal.bg, [0, 0, 0], 0.25))); mGlow.material.color.copy(col(pal.a)); mGlow.material.opacity = 0.35; mLight.color.copy(col(pal.a3));
    skyMat.uniforms.uHor.value.copy(night); skyMat.uniforms.uTop.value.copy(night).multiplyScalar(pal.dark ? 0.32 : 0.7); skyMat.uniforms.uGlow.value.copy(col(mix(pal.a, pal.b1, 0.5))).multiplyScalar(pal.dark ? 0.22 : 0.1);
    skyMat.uniforms.uMoonC.value.copy(col(mix(pal.a2, [200, 215, 255], 0.55))).multiplyScalar(pal.dark ? 1 : 0.6);
    poolMat.color.copy(col(mix(pal.a3, [255, 200, 130], 0.5))).multiplyScalar(0.7); streakMat.color.copy(col(mix(pal.a3, [255, 215, 160], 0.5))).multiplyScalar(0.8);
    paveMat.color.copy(col(mix(pal.bg, pal.b1, 0.35))).multiplyScalar(pal.dark ? 1.9 : 1.1); curbMat.color.copy(col(mix(pal.bg, pal.b1, 0.2))).multiplyScalar(pal.dark ? 2.6 : 1.3);
    mistMat.color.copy(col(mix(pal.bg, pal.a2, pal.dark ? 0.4 : 0.15))); rainMat.uniforms.uColor.value.copy(col(mix(pal.a2, [190, 205, 255], 0.6)));
    placeLights.forEach((l) => l.color.copy(col(mix(pal.a3, [255, 205, 140], 0.6)))); hemi.color.copy(col(mix(pal.a2, [140, 160, 255], 0.5))); hemi.groundColor.copy(col(pal.bg));
  }
  applyPalette(); const offPal = onPaletteChange(applyPalette);

  // ---------- driving ----------
  let W = 1, H = 1, raf = 0, running = true, last = performance.now(), time = 0, mx = 0, my = 0, drive = 0, u = 0, v = 0, parked = -1, look = 0, fade = 0, q = 1, frames = 0, slow = 0, yaw = 0;
  const visited = new Array(STOP_COUNT).fill(false);
  function resize() { W = Math.max(1, canvas.clientWidth || canvas.getBoundingClientRect().width); H = Math.max(1, canvas.clientHeight || canvas.getBoundingClientRect().height); const dpr = Math.min(window.devicePixelRatio || 1, 1.5) * q; renderer.setPixelRatio(dpr); renderer.setSize(W, H, false); rt.setSize(Math.round(W * dpr), Math.round(H * dpr)); post.uniforms.uRes.value.set(W * dpr, H * dpr); camera.aspect = W / H; camera.fov = W < H ? 74 : 58; camera.updateProjectionMatrix(); }
  resize();
  let sizeDirty = false; const ro = typeof ResizeObserver !== "undefined" ? new ResizeObserver(() => { sizeDirty = true; }) : null; ro?.observe(canvas);
  const onMove = (e: PointerEvent) => { mx = (e.clientX / window.innerWidth) * 2 - 1; my = (e.clientY / window.innerHeight) * 2 - 1; };
  window.addEventListener("pointermove", onMove, { passive: true }); window.addEventListener("resize", resize);
  const state: PlazaState = { u: 0, speed: 0, parked: -1, visited, done: false, near: 0 };
  const tmp = new THREE.Vector3(), tgt = new THREE.Vector3(), qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), mtx = new THREE.Matrix4();

  function frame(now: number) {
    raf = requestAnimationFrame(frame); if (!running || document.hidden) { last = now; return; }
    if (sizeDirty) { sizeDirty = false; resize(); }
    const raw = (now - last) / 1000, dt = Math.min(0.05, raw); last = now; time += dt;
    if (raw < 0.2) { frames++; if (raw > 0.03) slow++; if (frames >= 90) { if (slow > 45 && q > 0.6) { q -= 0.15; resize(); } frames = slow = 0; } }
    fade = Math.min(1, fade + dt / 1.6);
    const next = visited.indexOf(false), limit = next >= 0 ? STOPS[next] : END;
    let want = parked >= 0 ? 0 : drive * VMAX;
    const gap = (limit - u) * LEN; if (want > 0) want = Math.min(want, Math.max(0, gap) * 1.1 + 0.6);
    if (want < 0) want *= 0.45;
    v += (want - v) * (1 - Math.exp(-dt * (Math.abs(want) > Math.abs(v) ? 1.6 : 3.2)));
    u = Math.min(limit, Math.max(0, u + (v * dt) / LEN)); if (u <= 0 && v < 0) v = 0;
    if (parked < 0 && next >= 0 && gap < 0.5 && drive >= 0 && fade >= 1) { parked = next; v = 0; }
    const done = next < 0 && u >= END - 0.002;

    const { p, t, r } = frameAt(u);
    const sp = v / VMAX;
    camera.position.set(p.x, 1.28 + Math.sin(time * 9) * 0.012 * Math.abs(sp), p.z);
    tgt.copy(p).addScaledVector(t, 10); tgt.y = 1.15;
    mtx.lookAt(camera.position, tgt, up); qa.setFromRotationMatrix(mtx);
    look += ((parked >= 0 ? 1 : 0) - look) * (1 - Math.exp(-dt * 2.2));
    if (look > 0.002) { const pi = parked >= 0 ? parked : Math.max(0, visited.lastIndexOf(true)); tmp.copy(places[pi].position); tmp.y = 3.2; mtx.lookAt(camera.position, tmp, up); qb.setFromRotationMatrix(mtx); qa.slerp(qb, look * 0.62); }
    camera.quaternion.copy(qa);
    const a2 = frameAt(Math.min(1, u + 0.012)).t; yaw += ((t.x * a2.z - t.z * a2.x) * 6 - yaw) * 0.08;
    camera.rotateY(-mx * 0.42 * (1 - look * 0.5)); camera.rotateX(-my * 0.16); camera.rotateZ(yaw * sp * 0.5);
    car.rotation.set(my * 0.16 * 0.9, mx * 0.42 * (1 - look * 0.5) * 0.9, -yaw * sp * 0.5);   // the car keeps facing the road while you look around
    head.intensity = 900 * (0.75 + 0.25 * Math.sin(time * 40) * 0.02);
    mRing.rotation.y = time * 0.3; mNeedle.rotation.y = -time * 0.5; mGlow.material.opacity = 0.3 + Math.sin(time * 1.4) * 0.05;
    places.forEach((g, i) => { const k = i === parked ? 1 : visited[i] ? 0.55 : 0.8; placeLights[i].intensity += (60 * k * (i === parked ? 2.2 : 1) - placeLights[i].intensity) * 0.05; });

    skyMat.uniforms.uTime.value = time; rainMat.uniforms.uTime.value = time; rainMat.uniforms.uCam.value.copy(camera.position);
    post.uniforms.uTime.value = time; post.uniforms.uBlur.value = Math.max(0, sp) * 0.22; post.uniforms.uFade.value = fade * fade;
    camera.updateMatrixWorld(true); mRing.updateMatrixWorld(); mNeedle.updateMatrixWorld();
    renderer.setRenderTarget(rt); renderer.render(scene, camera); renderer.setRenderTarget(null); renderer.render(pScene, pCam);
    state.u = u; state.speed = Math.abs(v) * 3.2; state.parked = parked; state.done = done; state.near = next >= 0 ? Math.max(0, gap) : Math.max(0, (END - u) * LEN);
    onState(state);
  }
  try { if (renderer.compileAsync) { renderer.setRenderTarget(rt); await renderer.compileAsync(scene, camera); renderer.setRenderTarget(null); } } catch { /* compile on first frame */ }
  last = performance.now(); raf = requestAnimationFrame(frame);

  return {
    drive(x: number) { drive = Math.max(-1, Math.min(1, x)); },
    resume() { if (parked >= 0) { visited[parked] = true; parked = -1; } },
    restart() { visited.fill(false); parked = -1; u = 0; v = 0; fade = 0; },
    stop() { running = false; cancelAnimationFrame(raf); offPal(); ro?.disconnect(); window.removeEventListener("pointermove", onMove); window.removeEventListener("resize", resize);
      scene.traverse((o: any) => { o.geometry?.dispose?.(); (Array.isArray(o.material) ? o.material : [o.material]).forEach((m: any) => { m?.map?.dispose?.(); m?.dispose?.(); }); }); scene.environment?.dispose?.(); rt.dispose(); post.dispose(); renderer.dispose(); },
  };
}
