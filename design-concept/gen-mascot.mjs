// Atlas mascot: "Pip", a small owl in the site palette. His ear tufts are the brand's thumb-index tab shape,
// his belly carries contour lines and a compass pendant.
// Generates: ../components/shared/mascot-art.ts (for React) and mascot.json (for the landing template).
// Run: node gen-mascot.mjs
import { writeFileSync } from "node:fs";

const C = {
  ink: "#14201B",
  deep: "#0F1F1A",
  forest: "#1C3A31",
  wing: "#2B5145",
  sage: "#9DB1A0",
  sageLine: "#B7C3B3",
  ivory: "#F4F0E8",
  belly: "#EFE9DB",
  gold: "#C9A96A",
  goldDeep: "#8C6E3A",
  white: "#FFFFFF",
  rim: "#5E8572",
};

const body = `<path d="M100 38C150 38 172 80 172 130C172 185 142 212 100 212C58 212 28 185 28 130C28 80 50 38 100 38Z" fill="${C.forest}" stroke="${C.rim}" stroke-width="2.5"/>
<path d="M52 150C52 190 76 212 100 212C124 212 148 190 148 150C130 176 70 176 52 150Z" fill="${C.deep}" opacity=".35"/>`;

// ear tufts = the atlas tab trapezoid
const tufts = `<path d="M50 62L56 30H82L86 50Z" fill="${C.forest}" stroke="${C.rim}" stroke-width="2.5" stroke-linejoin="round"/><path d="M150 62L144 30H118L114 50Z" fill="${C.forest}" stroke="${C.rim}" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M60 34H78L81 46L64 52Z" fill="${C.gold}" opacity=".9"/><path d="M140 34H122L119 46L136 52Z" fill="${C.gold}" opacity=".9"/>`;

const belly = `<ellipse cx="100" cy="152" rx="46" ry="50" fill="${C.belly}"/>
<g fill="none" stroke="${C.sageLine}" stroke-width="2.2" stroke-linecap="round">
<path d="M62 150C82 138 118 142 138 154"/><path d="M58 166C82 154 118 158 142 170"/><path d="M66 184C86 174 114 176 134 186"/></g>
<circle cx="100" cy="132" r="8" fill="${C.belly}" stroke="${C.goldDeep}" stroke-width="2"/>
<path d="M100 125L103 132L100 139L97 132Z" fill="${C.goldDeep}"/>`;

const faceDiscs = `<circle cx="76" cy="92" r="28" fill="${C.belly}"/><circle cx="124" cy="92" r="28" fill="${C.belly}"/>`;

const beak = `<path d="M92 104H108L100 122Z" fill="${C.gold}"/>`;

const feet = `<g fill="none" stroke="${C.gold}" stroke-width="4" stroke-linecap="round"><path d="M82 212v6M74 220l8-2 8 2"/><path d="M118 212v6M110 220l8-2 8 2"/></g>`;

const eyes = (dx = 0, dy = 0) =>
  `<g class="m-eyes"><circle cx="${76 + dx}" cy="${94 + dy}" r="12.5" fill="${C.ink}"/><circle cx="${124 + dx}" cy="${94 + dy}" r="12.5" fill="${C.ink}"/>
<circle cx="${81 + dx}" cy="${89 + dy}" r="4.2" fill="${C.white}"/><circle cx="${129 + dx}" cy="${89 + dy}" r="4.2" fill="${C.white}"/></g>`;

const happyEyes = `<g fill="none" stroke="${C.ink}" stroke-width="5" stroke-linecap="round"><path d="M62 98Q76 80 90 98"/><path d="M110 98Q124 80 138 98"/></g>`;
const sleepEyes = `<g fill="none" stroke="${C.ink}" stroke-width="5" stroke-linecap="round"><path d="M62 92Q76 104 90 92"/><path d="M110 92Q124 104 138 92"/></g>`;
const brows = `<g fill="none" stroke="${C.ink}" stroke-width="4.5" stroke-linecap="round"><path d="M60 72L90 80"/><path d="M140 72L110 80"/></g>`;

const wingL = `<path d="M32 112C12 134 18 180 46 192C54 170 52 138 44 110Z" fill="${C.wing}" stroke="${C.rim}" stroke-width="2" stroke-linejoin="round"/>`;
const wingR = `<path d="M168 112C188 134 182 180 154 192C146 170 148 138 156 110Z" fill="${C.wing}" stroke="${C.rim}" stroke-width="2" stroke-linejoin="round"/>`;
const wingRUp = `<path d="M164 118C186 108 198 80 190 52C174 62 164 84 154 110Z" fill="${C.wing}" stroke="${C.rim}" stroke-width="2" stroke-linejoin="round"/>`;
const wingLUp = `<path d="M36 118C14 108 2 80 10 52C26 62 36 84 46 110Z" fill="${C.wing}" stroke="${C.rim}" stroke-width="2" stroke-linejoin="round"/>`;
const wingRChin = `<path d="M168 122C192 114 178 82 146 98C138 102 132 110 128 120C142 118 152 128 160 140Z" fill="${C.wing}" stroke="${C.rim}" stroke-width="2" stroke-linejoin="round"/>`;

const book = `<path d="M54 166L100 176L146 166V204L100 214L54 204Z" fill="${C.ivory}" stroke="${C.goldDeep}" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M100 176V214" stroke="${C.goldDeep}" stroke-width="2.5"/>
<g stroke="${C.sage}" stroke-width="2" stroke-linecap="round"><path d="M66 180L90 185"/><path d="M66 190L90 195"/><path d="M134 180L110 185"/><path d="M134 190L110 195"/></g>`;

const thought = `<g><circle cx="158" cy="62" r="3.5" fill="${C.sage}"/><circle cx="168" cy="46" r="5.5" fill="${C.sage}"/>
<ellipse cx="184" cy="22" rx="14" ry="11" fill="${C.ivory}" stroke="${C.sage}" stroke-width="2"/>
<circle cx="177" cy="22" r="2" fill="${C.forest}"/><circle cx="184" cy="22" r="2" fill="${C.forest}"/><circle cx="191" cy="22" r="2" fill="${C.forest}"/></g>`;

const zzz = `<g fill="none" stroke="${C.gold}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M152 52h14l-14 16h14"/><path d="M174 28h10l-10 12h10"/></g>`;
const sweat = `<path d="M158 70C164 80 168 85 168 90A8 8 0 0 1 152 90C152 85 156 80 158 70Z" fill="${C.sageLine}"/>`;
const sparks = `<g stroke="${C.gold}" stroke-width="3.5" stroke-linecap="round"><path d="M14 40v14M7 47h14"/><path d="M186 30v12M180 36h12"/><path d="M26 16v8M22 20h8"/></g>`;

const pose = (parts, label) =>
  `<svg class="mascot-svg" viewBox="-6 0 212 230" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${label}">${parts.join("")}</svg>`;

const base = (wl, wr, eye, extra = []) => [feet, wl, wr, body, tufts, faceDiscs, belly, beak, eye, ...extra];
// wings go above the body for the raised poses, behind it for the resting ones
const rest = (eye, extra = []) => [feet, wingL, wingR, body, tufts, faceDiscs, belly, beak, eye, ...extra];

export const POSES = {
  idle: pose(rest(eyes()), "Pip the owl, the Atlas mascot"),
  wave: pose([feet, wingL, body, tufts, faceDiscs, belly, beak, eyes(), wingRUp], "Pip waving"),
  cheer: pose([feet, body, tufts, faceDiscs, belly, beak, happyEyes, wingLUp, wingRUp, sparks], "Pip cheering"),
  think: pose([feet, wingL, body, tufts, faceDiscs, belly, beak, eyes(-4, -4), wingRChin, thought], "Pip thinking"),
  read: pose([feet, body, tufts, faceDiscs, belly, beak, eyes(0, 5), book, wingL, wingR], "Pip reading a book"),
  sleep: pose(rest(sleepEyes, [zzz]), "Pip asleep"),
  oops: pose(rest(eyes(0, 2), [brows, sweat]), "Pip looking worried"),
};

writeFileSync(
  "../components/shared/mascot-art.ts",
  "// GENERATED by design-concept/gen-mascot.mjs: edit that file, not this one.\nexport type MascotPose = " +
    Object.keys(POSES).map((k) => JSON.stringify(k)).join(" | ") +
    ";\nexport const MASCOT_ART: Record<MascotPose, string> = " +
    JSON.stringify(POSES) +
    ";\n"
);
writeFileSync("mascot.json", JSON.stringify(POSES));

// standalone preview sheet
const cells = Object.entries(POSES)
  .map(([k, s]) => `<figure style="margin:0;text-align:center"><div style="width:220px">${s}</div><figcaption style="font:14px sans-serif;color:#3E4C44">${k}</figcaption></figure>`)
  .join("");
writeFileSync(
  "mascot-preview.html",
  `<!doctype html><meta charset="utf-8"><body style="background:#F4F0E8;display:flex;gap:28px;flex-wrap:wrap;padding:32px;font-family:sans-serif">${cells}</body>`
);
console.log("poses:", Object.keys(POSES).join(", "));
