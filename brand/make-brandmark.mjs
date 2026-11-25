// Atlas brandmark (Instagram avatar): the landing-page pocket compass, drawn flat. Gold bezel + ring, cream dial,
// forest compass rose, a tilted needle with the accent north half, and a glass glint.
// Run: node brand/make-brandmark.mjs   -> atlas-brandmark.svg / .png (1080) and atlas-brandmark-transparent.png
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";
const dir = path.dirname(fileURLToPath(import.meta.url));
const sharp = createRequire(import.meta.url)("sharp");
const CX = 500, CY = 585;

let ticks = "";
for (let i = 0; i < 72; i++) {
  const a = (i * 5 * Math.PI) / 180, major = i % 18 === 0, mid = i % 6 === 0;
  const r1 = 268, r2 = major ? 236 : mid ? 248 : 258;
  ticks += `<line x1="${(CX + Math.sin(a) * r1).toFixed(1)}" y1="${(CY - Math.cos(a) * r1).toFixed(1)}" x2="${(CX + Math.sin(a) * r2).toFixed(1)}" y2="${(CY - Math.cos(a) * r2).toFixed(1)}" stroke="#1C3A31" stroke-width="${major ? 5 : 2.4}" stroke-linecap="round" opacity="${major ? 0.95 : mid ? 0.7 : 0.4}"/>`;
}
const pt = (len, w, rot, c1, c2) => `<g transform="rotate(${rot} ${CX} ${CY})"><path d="M${CX} ${CY - len} L${CX - w} ${CY} L${CX} ${CY} Z" fill="${c1}"/><path d="M${CX} ${CY - len} L${CX + w} ${CY} L${CX} ${CY} Z" fill="${c2}"/></g>`;
const rose =
  [45, 135, 225, 315].map((r) => pt(150, 24, r, "#8C6E3A", "#C9A96A")).join("") +
  [0, 90, 180, 270].map((r) => pt(232, 40, r, "#14302A", "#3E6B5C")).join("");

const inner = (bg) => `
<defs>
  <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FBE9A8"/><stop offset=".35" stop-color="#D4AF5F"/><stop offset=".65" stop-color="#9C7430"/><stop offset="1" stop-color="#F0D17E"/></linearGradient>
  <linearGradient id="gold2" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6DF96"/><stop offset=".5" stop-color="#B58B3C"/><stop offset="1" stop-color="#E8C976"/></linearGradient>
  <radialGradient id="dial" cx="42%" cy="35%" r="75%"><stop offset="0" stop-color="#FBF7EA"/><stop offset=".7" stop-color="#E3DCC6"/><stop offset="1" stop-color="#C9C1A6"/></radialGradient>
  <radialGradient id="bg" cx="50%" cy="48%" r="72%"><stop offset="0" stop-color="#25503F"/><stop offset=".6" stop-color="#12261F"/><stop offset="1" stop-color="#0A120F"/></radialGradient>
  <radialGradient id="core" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#FFF3C2"/><stop offset="1" stop-color="#B58B3C"/></radialGradient>
  <radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFE7A0" stop-opacity=".55"/><stop offset="1" stop-color="#FFE7A0" stop-opacity="0"/></radialGradient>
  <linearGradient id="glint" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9B0" stop-opacity=".22"/><stop offset=".6" stop-color="#FFE9B0" stop-opacity=".05"/><stop offset="1" stop-color="#FFE9B0" stop-opacity="0"/></linearGradient>
  <linearGradient id="streak" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C9A96A" stop-opacity="0"/><stop offset=".5" stop-color="#E8CE8E" stop-opacity=".55"/><stop offset="1" stop-color="#C9A96A" stop-opacity="0"/></linearGradient>
  <radialGradient id="halo" cx="50%" cy="50%" r="50%"><stop offset=".55" stop-color="#E8C976" stop-opacity=".16"/><stop offset="1" stop-color="#E8C976" stop-opacity="0"/></radialGradient>
  <filter id="blur2" x="-5%" y="-20%" width="110%" height="140%"><feGaussianBlur stdDeviation="1.4"/></filter>
  <filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14"/></filter>
</defs>
${bg}
<!-- landing-page atmosphere: a cone of light from above and slow gold streaks -->
<polygon points="430,0 570,0 860,1000 140,1000" fill="url(#cone)"/>
<g fill="none" stroke="url(#streak)" stroke-linecap="round" filter="url(#blur2)">
  <path d="M-40 320 C 250 180, 650 230, 1060 90" stroke-width="3"/>
  <path d="M-60 470 C 300 300, 700 380, 1080 210" stroke-width="2.2"/>
  <path d="M-40 640 C 280 520, 760 560, 1060 400" stroke-width="2"/>
  <path d="M-60 120 C 300 60, 600 90, 1040 -20" stroke-width="2.6"/>
</g>
<ellipse cx="${CX}" cy="${CY}" rx="470" ry="440" fill="url(#halo)"/>
<!-- pedestal rings, as on the landing page -->
<g fill="none" stroke="#C9A96A" opacity=".5"><ellipse cx="500" cy="930" rx="400" ry="52" stroke-width="3"/><ellipse cx="500" cy="930" rx="300" ry="38" stroke-width="2.2"/><ellipse cx="500" cy="930" rx="190" ry="24" stroke-width="2"/></g>
<ellipse cx="500" cy="905" rx="300" ry="30" fill="#000" opacity=".35" filter="url(#soft)"/>
<!-- crown + loop -->
<rect x="470" y="238" width="60" height="62" rx="10" fill="url(#gold2)"/>
<circle cx="500" cy="196" r="60" fill="none" stroke="url(#gold)" stroke-width="26"/>
<circle cx="500" cy="196" r="60" fill="none" stroke="#7A5A22" stroke-width="2" opacity=".5"/>
<!-- bezel -->
<circle cx="${CX}" cy="${CY}" r="330" fill="url(#gold)"/>
<circle cx="${CX}" cy="${CY}" r="330" fill="none" stroke="#6B4E1C" stroke-width="3" opacity=".6"/>
<circle cx="${CX}" cy="${CY}" r="306" fill="url(#gold2)"/>
<circle cx="${CX}" cy="${CY}" r="292" fill="url(#dial)" stroke="#7A5A22" stroke-width="4"/>
<circle cx="${CX}" cy="${CY}" r="226" fill="none" stroke="#1C3A31" stroke-width="1.6" opacity=".35"/>
${ticks}
<path d="M500 ${CY - 292} l-17 -30 h34 Z" fill="#D8574A"/>
${rose}
<!-- needle -->
<g transform="rotate(-24 ${CX} ${CY})"><path d="M${CX} ${CY - 214} L${CX + 24} ${CY} L${CX - 24} ${CY} Z" fill="#D8574A" stroke="#7E2A22" stroke-width="3" stroke-linejoin="round"/><path d="M${CX} ${CY + 214} L${CX + 24} ${CY} L${CX - 24} ${CY} Z" fill="#F4EFE0" stroke="#6B7A70" stroke-width="3" stroke-linejoin="round"/></g>
<circle cx="${CX}" cy="${CY}" r="90" fill="url(#glow)"/>
<circle cx="${CX}" cy="${CY}" r="30" fill="url(#core)" stroke="#6B4E1C" stroke-width="3"/>
<circle cx="${CX}" cy="${CY}" r="9" fill="#14201B"/>
<!-- glass glint -->
<path d="M${CX - 250} ${CY - 70} A 262 262 0 0 1 ${CX + 40} ${CY - 258} A 330 330 0 0 0 ${CX - 250} ${CY - 70} Z" fill="url(#glint)"/>`;

const bg = `<rect width="1000" height="1000" fill="url(#bg)"/>`;
const svg = (b) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">${inner(b)}</svg>`;

fs.writeFileSync(path.join(dir, "atlas-brandmark.svg"), svg(bg));
fs.writeFileSync(path.join(dir, "atlas-brandmark-transparent.svg"), svg(""));
// Post: bloom on the bright parts, film grain and a vignette, like the landing page
const S = 1080;
const base = await sharp(Buffer.from(svg(bg))).resize(S, S).png().toBuffer();
const bloom = await sharp(base).blur(22).linear(0.3, 0).png().toBuffer();
const noise = Buffer.alloc(S * S * 3);
for (let i = 0; i < noise.length; i += 3) { const v = 128 + Math.round((Math.random() + Math.random() + Math.random() - 1.5) * 70); noise[i] = noise[i + 1] = noise[i + 2] = Math.max(0, Math.min(255, v)); }
const grain = await sharp(noise, { raw: { width: S, height: S, channels: 3 } }).png().toBuffer();
const vig = Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${S}" height="${S}"><defs><radialGradient id="v" cx="50%" cy="50%" r="72%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient></defs><rect width="${S}" height="${S}" fill="url(#v)"/></svg>`);
await sharp(base)
  .composite([{ input: bloom, blend: "screen" }, { input: grain, blend: "soft-light" }, { input: vig, blend: "over" }])
  .png().toFile(path.join(dir, "atlas-brandmark.png"));
await sharp(Buffer.from(svg(""))).resize(1080, 1080).png().toFile(path.join(dir, "atlas-brandmark-transparent.png"));
console.log("done");
