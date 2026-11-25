// Two more Atlas logos: a cute Pip badge, and a striking "orbit" mark (armillary rings + compass star). Run: node brand/make-logos-2.mjs
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";
const dir = path.dirname(fileURLToPath(import.meta.url));
const sharp = createRequire(import.meta.url)("sharp");
const S = 1080;

/* ---------- 1) cute Pip ---------- */
let pip = fs.readFileSync(path.join(dir, "../app/icon.svg"), "utf8").replace(/<rect x="10" y="14"[^>]*\/>/, "").replace('viewBox="10 14 180 190"', 'viewBox="10 14 180 214"');
// blush + sparkle cheeks inside Pip's own coordinate system, added before the closing tag
pip = pip.replace("</svg>", `<ellipse cx="56" cy="116" rx="9" ry="5.5" fill="#F29C9C" opacity=".85"/><ellipse cx="144" cy="116" rx="9" ry="5.5" fill="#F29C9C" opacity=".85"/></svg>`);
const pipPng = await sharp(Buffer.from(pip), { density: 400 }).resize({ height: 720 }).png().toBuffer();
const pm = await sharp(pipPng).metadata();
const star = (x, y, r, c, rot = 0) => `<path transform="translate(${x} ${y}) rotate(${rot})" d="M0 ${-r} L${r * 0.28} ${-r * 0.28} L${r} 0 L${r * 0.28} ${r * 0.28} L0 ${r} L${-r * 0.28} ${r * 0.28} L${-r} 0 L${-r * 0.28} ${-r * 0.28} Z" fill="${c}"/>`;
let dots = "";
const rnd = (() => { let s = 7; return () => ((s = (s * 16807) % 2147483647) / 2147483647); })();
for (let i = 0; i < 46; i++) dots += `<circle cx="${(rnd() * S).toFixed(0)}" cy="${(rnd() * S).toFixed(0)}" r="${(3 + rnd() * 7).toFixed(1)}" fill="${["#fff", "#FFE49A", "#F7B7B7", "#CFEFE0"][i % 4]}" opacity="${(0.45 + rnd() * 0.4).toFixed(2)}"/>`;
const cuteBg = `<svg xmlns="http://www.w3.org/2000/svg" width="${S}" height="${S}"><defs><radialGradient id="g" cx="50%" cy="38%" r="75%"><stop offset="0" stop-color="#D9F3E5"/><stop offset=".55" stop-color="#A9DCC4"/><stop offset="1" stop-color="#6FB89B"/></radialGradient></defs>
<rect width="${S}" height="${S}" fill="url(#g)"/>${dots}
<ellipse cx="540" cy="945" rx="260" ry="34" fill="#2B5145" opacity=".28"/>
${star(215, 235, 62, "#FFD36B", -10)}${star(850, 200, 44, "#fff", 12)}${star(880, 480, 30, "#FFD36B", 0)}${star(160, 560, 34, "#fff", 8)}${star(790, 800, 52, "#FFD36B", 14)}
<circle cx="540" cy="540" r="496" fill="none" stroke="#fff" stroke-width="10" opacity=".7"/></svg>`;
await sharp(Buffer.from(cuteBg)).composite([{ input: await sharp(pipPng).rotate(-5, { background: { r: 0, g: 0, b: 0, alpha: 0 } }).toBuffer(), left: Math.round((S - pm.width) / 2) - 8, top: 175 }]).png().toFile(path.join(dir, "atlas-logo-cute-pip.png"));

/* ---------- 2) striking orbit mark ---------- */
const C = 540;
let rings = "";
const N = 16;
for (let i = 0; i < N; i++) {
  const rot = (i * 180) / N, t = i / N;
  const ry = 90 + 330 * Math.abs(Math.cos(t * Math.PI));
  rings += `<ellipse cx="${C}" cy="${C}" rx="430" ry="${ry.toFixed(1)}" transform="rotate(${rot.toFixed(1)} ${C} ${C})" fill="none" stroke="url(#gl)" stroke-width="${(1.6 + 2.4 * (1 - t)).toFixed(2)}" opacity="${(0.35 + 0.55 * (1 - Math.abs(t - 0.4))).toFixed(2)}"/>`;
}
const flare = `<g transform="translate(${C} ${C})">
 <path d="M0 -330 L26 -26 L330 0 L26 26 L0 330 L-26 26 L-330 0 L-26 -26 Z" fill="url(#st)"/>
 <path d="M0 -190 L14 -14 L190 0 L14 14 L0 190 L-14 14 L-190 0 L-14 -14 Z" fill="#fff" opacity=".9" transform="rotate(45)"/>
 <circle r="46" fill="url(#core)"/><circle r="16" fill="#fff"/></g>`;
const orbit = `<svg xmlns="http://www.w3.org/2000/svg" width="${S}" height="${S}"><defs>
<radialGradient id="bg" cx="50%" cy="50%" r="70%"><stop offset="0" stop-color="#1F5A47"/><stop offset=".45" stop-color="#0F2A22"/><stop offset="1" stop-color="#050C09"/></radialGradient>
<linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE9A8"/><stop offset=".5" stop-color="#E0B85A"/><stop offset="1" stop-color="#FFF4CF"/></linearGradient>
<linearGradient id="st" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF8DC"/><stop offset=".6" stop-color="#E7C46B"/><stop offset="1" stop-color="#B98A32"/></linearGradient>
<radialGradient id="core" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#FFE7A0"/><stop offset="1" stop-color="#E0B85A" stop-opacity="0"/></radialGradient>
<radialGradient id="aura" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFE7A0" stop-opacity=".5"/><stop offset=".5" stop-color="#E0B85A" stop-opacity=".12"/><stop offset="1" stop-color="#E0B85A" stop-opacity="0"/></radialGradient></defs>
<rect width="${S}" height="${S}" fill="url(#bg)"/>
<circle cx="${C}" cy="${C}" r="520" fill="url(#aura)"/>
${rings}${flare}</svg>`;
const base = await sharp(Buffer.from(orbit)).png().toBuffer();
const bloom = await sharp(base).blur(26).linear(0.9, 0).png().toBuffer();
const bloom2 = await sharp(base).blur(6).linear(0.35, 0).png().toBuffer();
const noise = Buffer.alloc(S * S * 3);
for (let i = 0; i < noise.length; i += 3) { const v = 128 + Math.round((Math.random() + Math.random() + Math.random() - 1.5) * 60); noise[i] = noise[i + 1] = noise[i + 2] = Math.max(0, Math.min(255, v)); }
const grain = await sharp(noise, { raw: { width: S, height: S, channels: 3 } }).png().toBuffer();
const vig = Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${S}" height="${S}"><defs><radialGradient id="v" cx="50%" cy="50%" r="50%"><stop offset=".7" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient></defs><rect width="${S}" height="${S}" fill="url(#v)"/></svg>`);
await sharp(base).composite([{ input: bloom, blend: "screen" }, { input: bloom2, blend: "screen" }, { input: grain, blend: "soft-light" }, { input: vig }]).png().toFile(path.join(dir, "atlas-logo-orbit.png"));
console.log("done");
