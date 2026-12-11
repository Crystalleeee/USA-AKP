// Shared AKP deck styling — design system #26 (Arte kids park), LINE Seed Sans KR
// Rules: white bg, no decorative color lines, 1px #D6D6D6 borders / light fills only,
// text >= 10.5pt (14px), ink text on yellow/orange/pink/sky/teal fills.
const pptxgen = require("pptxgenjs");

const K = {
  c1: "0065B2", c2: "FFDF00", c3: "E41E2E", c4: "00913B", c5: "FF8000", c6: "ED92B9", c7: "62B5E5", c8: "00A7B5",
  ink: "111111", sub: "353535", mute: "626262", line: "D6D6D6", fill: "F2F2F2", fill2: "F7F7F7", white: "FFFFFF",
};
const FONT = "LINE Seed Sans KR";
const THEME = {
  name: "Arte Kids Park #26",
  headFontFace: FONT,
  bodyFontFace: FONT,
  colors: {
    dk1: K.ink, lt1: K.white, dk2: K.sub, lt2: K.fill,
    accent1: K.c1, accent2: K.c7, accent3: K.c4, accent4: K.c5, accent5: K.c3, accent6: K.c8,
    hlink: K.c1, folHlink: K.c1,
  },
};
const W = 13.333, H = 7.5, MX = 0.6, CW = W - 2 * MX;
const MIN = 10.5; // pt floor (14px)

function makePres({ eyebrow, footer, title }) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.theme = { headFontFace: FONT, bodyFontFace: FONT };
  pres.title = title;
  pres.author = "d'strict";
  pres.company = "d'strict";

  pres.defineSlideMaster({
    title: "COVER",
    background: { color: K.white },
    objects: [
      { text: { text: "d'strict", options: { x: W - 2.6, y: 0.35, w: 2.0, h: 0.35, fontSize: 13, bold: true, color: K.ink, align: "right", fontFace: FONT, isTextBox: true, margin: 0 } } },
      { text: { text: "Arte Kids Park", options: { x: MX, y: 0.35, w: 4, h: 0.35, fontSize: 13, bold: true, color: K.ink, fontFace: FONT, isTextBox: true, margin: 0 } } },
      { placeholder: { options: { name: "title", type: "title", x: MX, y: 2.35, w: CW, h: 1.5, fontSize: 40, bold: true, color: K.ink, fontFace: FONT, valign: "top", align: "left", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: MX, y: 3.95, w: CW, h: 1.0, fontSize: 18, color: K.sub, fontFace: FONT, valign: "top", align: "left", margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "DIVIDER",
    background: { color: K.c5 },
    objects: [
      { text: { text: "d'strict", options: { x: W - 2.6, y: 0.35, w: 2.0, h: 0.35, fontSize: 13, bold: true, color: K.ink, align: "right", fontFace: FONT, isTextBox: true, margin: 0 } } },
      { placeholder: { options: { name: "title", type: "title", x: MX, y: 3.1, w: CW, h: 0.8, fontSize: 32, color: K.ink, align: "center", fontFace: FONT, margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: MX, y: 3.95, w: CW, h: 0.5, fontSize: 16, color: K.ink, align: "center", fontFace: FONT, margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENT",
    background: { color: K.white },
    slideNumber: { x: W - 1.1, y: 7.0, w: 0.5, h: 0.3, fontSize: MIN, color: K.mute, fontFace: FONT, align: "right" },
    objects: [
      { text: { text: eyebrow, options: { x: MX, y: 0.35, w: 5, h: 0.3, fontSize: 12, color: K.mute, fontFace: FONT, isTextBox: true, margin: 0 } } },
      { text: { text: "d'strict", options: { x: W - 2.6, y: 0.35, w: 2.0, h: 0.35, fontSize: 13, bold: true, color: K.ink, align: "right", fontFace: FONT, isTextBox: true, margin: 0 } } },
      { text: { text: footer, options: { x: MX, y: 7.0, w: 10, h: 0.3, fontSize: MIN, color: K.mute, fontFace: FONT, isTextBox: true, margin: 0 } } },
      { placeholder: { options: { name: "title", type: "title", x: MX, y: 0.75, w: CW, h: 0.6, fontSize: 28, bold: true, color: K.ink, fontFace: FONT, valign: "top", align: "left", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: MX, y: 1.4, w: CW, h: 0.7, fontSize: 14, color: K.sub, fontFace: FONT, valign: "top", align: "left", margin: 0, lineSpacingMultiple: 1.15 }, text: "" } },
    ],
  });
  return pres;
}

function slide(pres, masterName, section) {
  if (!pres._akpSecs) pres._akpSecs = new Set();
  if (!pres._akpSecs.has(section)) { pres.addSection({ title: section }); pres._akpSecs.add(section); }
  return pres.addSlide({ masterName, sectionTitle: section });
}

function content(pres, section, title, sub) {
  const s = slide(pres, "CONTENT", section);
  s.addText(title, { placeholder: "title", align: "left" });
  if (sub) s.addText(sub, { placeholder: "body", align: "left" });
  return s;
}

function t(s, text, o) {
  s.addText(text, Object.assign({ isTextBox: true, margin: 0, fontFace: FONT, fontSize: 13, color: K.ink, valign: "top" }, o));
}

// Section label — C1 bold uppercase/short, no rule
function label(s, text, x, y, w) {
  t(s, text, { x, y, w: w || 5, h: 0.3, fontSize: 12, bold: true, color: K.c1 });
}

// Status tag (rounded, filled). kind: info|danger|success|warn|yellow|sky|teal|pink|line
function tag(s, text, x, y, kind, w) {
  const map = {
    info: [K.c1, K.white], danger: [K.c3, K.white], success: [K.c4, K.white], warn: [K.c5, K.ink],
    yellow: [K.c2, K.ink], sky: [K.c7, K.ink], teal: [K.c8, K.ink], pink: [K.c6, K.ink], line: [K.white, K.sub],
  };
  const [bg, fg] = map[kind] || map.info;
  const ww = w || Math.max(0.7, 0.2 + text.length * 0.16);
  s.addText(text, {
    shape: "roundRect", rectRadius: 0.05, x, y, w: ww, h: 0.3, fill: { color: bg },
    line: kind === "line" ? { color: K.line, width: 1 } : { type: "none" },
    fontFace: FONT, fontSize: MIN, bold: true, color: fg, align: "center", valign: "middle", margin: 0,
  });
  return ww;
}

// Dot + word status (DSKR pill style)
function status(s, text, x, y, color) {
  s.addShape("ellipse", { x, y: y + 0.09, w: 0.12, h: 0.12, fill: { color }, line: { type: "none" } });
  t(s, text, { x: x + 0.18, y, w: 1.4, h: 0.3, fontSize: 12, bold: true, color: K.ink, valign: "middle" });
}

// Card: white with 1px gray border, or light fill
function card(s, x, y, w, h, filled) {
  s.addShape("roundRect", {
    x, y, w, h, rectRadius: 0.08,
    fill: { color: filled ? K.fill : K.white },
    line: filled ? { type: "none" } : { color: K.line, width: 1 },
  });
}

// Round number badge C1 white text
function badge(s, n, x, y, d) {
  const dd = d || 0.34;
  s.addText(String(n), { shape: "ellipse", x, y, w: dd, h: dd, fill: { color: K.c1 }, line: { type: "none" }, fontFace: FONT, fontSize: 12, bold: true, color: K.white, align: "center", valign: "middle", margin: 0 });
}

function kpi(s, x, y, w, lab, val, unit, cap, color) {
  card(s, x, y, w, 1.35, false);
  t(s, lab, { x: x + 0.2, y: y + 0.15, w: w - 0.4, h: 0.3, fontSize: 12, color: K.mute });
  t(s, [{ text: val, options: { fontSize: 26, bold: true, color: color || K.c1 } }, { text: unit ? " " + unit : "", options: { fontSize: 13, color: K.sub } }],
    { x: x + 0.2, y: y + 0.42, w: w - 0.4, h: 0.5, valign: "middle" });
  if (cap) t(s, cap, { x: x + 0.2, y: y + 0.92, w: w - 0.4, h: 0.35, fontSize: MIN, color: K.mute });
}

// Table with C1 header, thin gray row lines
function table(s, rows, o) {
  const head = rows[0].map((c) => ({ text: c, options: { bold: true, color: K.white, fill: { color: K.c1 }, fontSize: 12 } }));
  const body = rows.slice(1).map((r, i) => r.map((c) => {
    if (c && typeof c === "object" && !Array.isArray(c)) return c;
    return { text: c, options: { fontSize: o.fontSize || 12 } };
  }));
  s.addTable([head, ...body], Object.assign({
    fontFace: FONT, color: K.ink, valign: "middle", margin: [0.06, 0.1, 0.06, 0.1],
    border: { type: "solid", pt: 0.75, color: K.line }, autoPage: false,
  }, o));
}

// Source caption with hyperlinks: items = [[label,url],...] or strings
function source(s, items, y, prefix) {
  const runs = [{ text: (prefix || "출처") + ": ", options: { color: K.mute } }];
  items.forEach((it, i) => {
    if (i) runs.push({ text: " · ", options: { color: K.mute } });
    if (Array.isArray(it)) runs.push({ text: it[0], options: { color: K.c1, hyperlink: { url: it[1] } } });
    else runs.push({ text: it, options: { color: K.mute } });
  });
  t(s, runs, { x: MX, y: y || 6.45, w: CW, h: 0.5, fontSize: MIN, valign: "bottom" });
}

module.exports = { pptxgen, K, FONT, THEME, W, H, MX, CW, MIN, makePres, slide, content, t, label, tag, status, card, badge, kpi, table, source };
