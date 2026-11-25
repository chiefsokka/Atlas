// Premium stationery art: full-page backgrounds (obsidian + ivory) and the small orbit mark for the email signature.
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";
const dir = path.dirname(fileURLToPath(import.meta.url));
const sharp = createRequire(import.meta.url)("sharp");
const W = 1654, H = 2339; // A4 at 200 dpi

function rings(cx, cy, R, stroke, op) {
  let s = "";
  const N = 14;
  for (let i = 0; i < N; i++) {
    const t = i / N, ry = 80 + (R - 90) * Math.abs(Math.cos(t * Math.PI));
    s += `<ellipse cx="${cx}" cy="${cy}" rx="${R}" ry="${ry.toFixed(1)}" transform="rotate(${((i * 180) / N).toFixed(1)} ${cx} ${cy})" fill="none" stroke="${stroke}" stroke-width="1.6" opacity="${(op * (0.5 + 0.5 * (1 - t))).toFixed(3)}"/>`;
  }
  s += `<path d="M${cx} ${cy - R * 0.85} L${cx + 18} ${cy - 18} L${cx + R * 0.85} ${cy} L${cx + 18} ${cy + 18} L${cx} ${cy + R * 0.85} L${cx - 18} ${cy + 18} L${cx - R * 0.85} ${cy} L${cx - 18} ${cy - 18} Z" fill="none" stroke="${stroke}" stroke-width="1.6" opacity="${op}"/>`;
  return s;
}
function ticks(cx, cy, r, stroke, op) {
  let s = "";
  for (let i = 0; i < 120; i++) {
    const a = (i * 3 * Math.PI) / 180, long = i % 10 === 0, l = long ? 26 : 12;
    s += `<line x1="${(cx + Math.sin(a) * r).toFixed(1)}" y1="${(cy - Math.cos(a) * r).toFixed(1)}" x2="${(cx + Math.sin(a) * (r - l)).toFixed(1)}" y2="${(cy - Math.cos(a) * (r - l)).toFixed(1)}" stroke="${stroke}" stroke-width="${long ? 2 : 1}" opacity="${long ? op : op * 0.6}"/>`;
  }
  return s;
}
const frame = (c, op) => {
  const m = 70, l = 46;
  const corner = (x, y, sx, sy) => `<path d="M${x} ${y + sy * l} V${y} H${x + sx * l}" fill="none" stroke="${c}" stroke-width="2" opacity="${op}"/>`;
  return corner(m, m, 1, 1) + corner(W - m, m, -1, 1) + corner(m, H - m, 1, -1) + corner(W - m, H - m, -1, -1);
};

const dark = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}"><defs>
<radialGradient id="bg" cx="85%" cy="8%" r="95%"><stop offset="0" stop-color="#143328"/><stop offset=".45" stop-color="#0A1713"/><stop offset="1" stop-color="#050B08"/></radialGradient>
<linearGradient id="rule" x1="0" x2="1"><stop offset="0" stop-color="#C9A96A" stop-opacity="0"/><stop offset=".15" stop-color="#E6CB8B"/><stop offset=".85" stop-color="#C9A96A"/><stop offset="1" stop-color="#C9A96A" stop-opacity="0"/></linearGradient></defs>
<rect width="${W}" height="${H}" fill="url(#bg)"/>
<g>${rings(W - 120, 260, 640, "#C9A96A", 0.2)}${ticks(W - 120, 260, 700, "#C9A96A", 0.28)}</g>
<g>${rings(160, H - 120, 420, "#C9A96A", 0.08)}</g>
${frame("#C9A96A", 0.55)}
<rect x="170" y="380" width="${W - 340}" height="2" fill="url(#rule)"/>
<rect x="170" y="${H - 250}" width="${W - 340}" height="1.5" fill="url(#rule)" opacity=".7"/>
</svg>`;
const ivory = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}"><defs>
<radialGradient id="bg" cx="85%" cy="8%" r="100%"><stop offset="0" stop-color="#FBF8F0"/><stop offset="1" stop-color="#F1EBDC"/></radialGradient>
<linearGradient id="rule" x1="0" x2="1"><stop offset="0" stop-color="#B08A3E" stop-opacity="0"/><stop offset=".15" stop-color="#B08A3E"/><stop offset=".85" stop-color="#B08A3E"/><stop offset="1" stop-color="#B08A3E" stop-opacity="0"/></linearGradient></defs>
<rect width="${W}" height="${H}" fill="url(#bg)"/>
<g>${rings(W - 120, 260, 640, "#1C3A31", 0.1)}${ticks(W - 120, 260, 700, "#1C3A31", 0.16)}</g>
${frame("#B08A3E", 0.7)}
<rect x="170" y="380" width="${W - 340}" height="2" fill="url(#rule)"/>
<rect x="170" y="${H - 250}" width="${W - 340}" height="1.5" fill="url(#rule)" opacity=".8"/>
</svg>`;

async function render(svg, out) {
  const base = await sharp(Buffer.from(svg)).png().toBuffer();
  const noise = Buffer.alloc(W * H * 3);
  for (let i = 0; i < noise.length; i += 3) { const v = 128 + Math.round((Math.random() - 0.5) * 36); noise[i] = noise[i + 1] = noise[i + 2] = v; }
  const grain = await sharp(noise, { raw: { width: W, height: H, channels: 3 } }).png().toBuffer();
  await sharp(base).composite([{ input: grain, blend: "soft-light" }]).jpeg({ quality: 92 }).toFile(path.join(dir, out));
}
await render(dark, "page-obsidian.jpg");
await render(ivory, "page-ivory.jpg");

// signature mark: round crop of the orbit logo
const S = 168;
const mask = Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${S}" height="${S}"><circle cx="${S / 2}" cy="${S / 2}" r="${S / 2}" fill="#fff"/></svg>`);
await sharp(path.join(dir, "../atlas-logo-orbit.png")).resize(S, S).composite([{ input: mask, blend: "dest-in" }]).png().toFile(path.join(dir, "../../public/brand/atlas-orbit-sig.png"));
console.log("done");
