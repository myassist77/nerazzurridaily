// Nerazzurri Daily ed99 — Motion Reel test. Pure function of time: window.seek(t) paints frame t.
// Same script and the same voice track as the posted ed99 short; only the picture is new.
// The grid is 0.5 s per beat with no offset, so beat = seconds * 2. Scenes are written in seconds.
import * as M from './lib/motion.js';

const { W, H, E, prog, lerp, clamp, SPRING, font, layout, glyph, text, fill, rrect, fitSize, wobble } = M;

const C = {
  nero: '#06080F', white: '#FFFFFF', kick: '#8A94AE', sub: '#AEB7CC', acc: '#4A7BE0', sky: '#8FB2F0',
  stripe: '#0F1526', azz: '#2B5BB8', pink: '#FBEAE7', brown: '#8C4034',
};
const D = 'Display', UI = 'UI';
const X = 72, RW = 858;                      // left edge and readable width inside the 9:16 safe area
const sp = (t, t0, cfg = SPRING.snappy) => M.spring(t - t0, cfg);

// scene starts (seconds), taken from the voice track
const T = { s1: 0, s2: 4.61, s3: 9.67, s4: 13.0, s5: 20.06, s6: 24.56, end: 30.9 };

const b = (s) => +(s * 2).toFixed(3);
const HITS = [
  [b(0.0), 'headline on', 'thud', { gain: 0.5 }],
  [b(2.3), 'ESPOSITO stamp', 'pop', { pitch: 'A4', gain: 0.5 }],
  [b(T.s2), 'cut to result', 'whoosh', { len: 0.45, from: 500, to: 2200, gain: 0.6 }],
  [b(5.25), 'score lands', 'thud', { gain: 0.6 }],
  [b(7.45), 'Esposito 73', 'tick'],
  [b(7.8), 'Esposito 90+1', 'tick'],
  [b(T.s3), 'cut to our take', 'whoosh', { len: 0.4, from: 2200, to: 600, gain: 0.6 }],
  [b(11.45), "that's a starter", 'thud', { gain: 0.55 }],
  [b(T.s4), 'cut to reported', 'whoosh', { len: 0.45, from: 500, to: 2200, gain: 0.6 }],
  [b(17.75), 'Esposito pushes in', 'thud', { gain: 0.5 }],
  [b(T.s5), 'cut to fixture', 'whoosh', { len: 0.4, from: 2200, to: 600, gain: 0.6 }],
  [b(22.25), 'kickoff time', 'pop', { pitch: 'D5', gain: 0.5 }],
  [b(T.s6), 'cut to question', 'whoosh', { len: 0.45, from: 500, to: 2200, gain: 0.6 }],
  [b(28.65), 'end card', 'thud', { gain: 0.6 }],
];

// ---------------------------------------------------------------- helpers
const F = (size) => font(size, 400, D);
const MONO = (size) => font(size, 500, UI);
const fitCache = new Map();
function fit(ctx, str, maxW, max = 520) {
  const k = `${str}|${maxW}|${max}`;
  if (!fitCache.has(k)) fitCache.set(k, fitSize(ctx, str, 400, D, maxW, max));
  return fitCache.get(k);
}
// One line rising out of a mask on its baseline, glyph by glyph.
function rise(ctx, str, x, base, size, color, t, t0, { stagger = 0.016, cfg = SPRING.snappy, out = null } = {}) {
  const f = F(size), L = layout(ctx, str, f);
  ctx.save();
  ctx.beginPath(); ctx.rect(x - 30, base - size * 1.05, L.width + 60, size * 1.05 + size * 0.14); ctx.clip();
  L.glyphs.forEach((g, j) => {
    const k = sp(t, t0 + j * stagger, cfg);
    if (k <= 0) return;
    const o = out === null ? 0 : E.inCubic(prog(t, out + j * 0.008, out + 0.2 + j * 0.008));
    glyph(ctx, g.ch, x + g.cx, base + (1 - k) * size * 1.1 - o * size * 1.2, f, color);
  });
  ctx.restore();
  return L.width;
}
// Mono kicker with a register dot.
function kicker(ctx, str, y, color, dot, t, t0, size = 28) {
  const p = E.outQuint(prog(t, t0, t0 + 0.35));
  if (p <= 0) return;
  ctx.save(); ctx.globalAlpha = p;
  const dx = (1 - p) * -30;
  ctx.fillStyle = dot; ctx.beginPath(); ctx.arc(X + 8 + dx, y - size * 0.32, 7, 0, M.TAU); ctx.fill();
  text(ctx, str, X + 30 + dx, y, MONO(size), color, 'left', 3);
  ctx.restore();
}
function mono(ctx, str, x, y, size, color, t, t0, track = 3) {
  const p = E.outQuint(prog(t, t0, t0 + 0.35));
  if (p <= 0) return;
  ctx.save(); ctx.globalAlpha = p;
  text(ctx, str, x, y + (1 - p) * 24, MONO(size), color, 'left', track);
  ctx.restore();
}
// The brand's sleeve: alternating blocks down the right edge, drifting upward all film long.
function sleeve(ctx, t, a, colA = C.stripe, colB = C.acc, alpha = 1) {
  const w = 96, x = W - w, bh = 250, off = (t * 46) % (bh * 2);
  ctx.save(); ctx.globalAlpha = alpha * a;
  for (let y = -bh * 2 - off, i = 0; y < H + bh; y += bh, i++) {
    ctx.fillStyle = i % 2 ? colB : colA;
    ctx.fillRect(x + (1 - a) * w, y, w, bh);
  }
  ctx.restore();
}
function footer(ctx, color, t, t0) {
  mono(ctx, 'FREE DAILY EMAIL  ·  NERAZZURRIDAILY.COM', X, 1462, 26, color, t, t0, 2.5);
}
// Slats of the next scene's colour drop in just before the cut and finish on it.
function wipe(ctx, t, tc, color) {
  const n = 6, sw = W / n;
  for (let i = 0; i < n; i++) {
    const p = E.inOutCubic(prog(t, tc - 0.34 + i * 0.03, tc - 0.16 + i * 0.03));
    if (p <= 0) continue;
    ctx.fillStyle = color;
    ctx.fillRect(i * sw - 0.5, 0, sw + 1, H * p);
  }
}

// ---------------------------------------------------------------- S1 stance (0 – 4.61)
function s1(ctx, t) {
  fill(ctx, C.nero);
  sleeve(ctx, t, 1);
  const z = 1 * (1.035 / 1) ** prog(t, 0, T.s2);          // slow push, constant rate
  ctx.save(); M.zoomAbout(ctx, z, X, 900);
  mono(ctx, 'EDITION NO. 99  ·  DECEMBER 9', X, 470, 28, C.kick, t, -0.5);
  // wordmark
  const wp = E.outQuint(prog(t, -0.5, -0.1));
  ctx.save(); ctx.globalAlpha = wp;
  const wm = layout(ctx, 'NERAZZURRI ', F(72));
  text(ctx, 'NERAZZURRI ', X, 570, F(72), C.white); text(ctx, 'DAILY', X + wm.width, 570, F(72), C.sky);
  ctx.restore();
  const w = RW - 40;
  const a = fit(ctx, 'INTER MUST START', w), bsz = fit(ctx, 'ESPOSITO', w), c = fit(ctx, 'IN DORTMUND.', w);
  let y = 640 + a * 0.98;
  rise(ctx, 'INTER MUST START', X, y, a, C.white, t, -1.0, { cfg: SPRING.gentle });
  y += bsz * 1.02;
  // ESPOSITO: lands with the others, then takes a stamp when the voice says his name
  const q = 0.05 * wobble((t - 2.3) * 2, 2.0, 4.5);
  const hot = E.outQuint(prog(t, 2.3, 2.55));
  ctx.save(); ctx.translate(X, y); ctx.scale(1 + q, 1 - q); ctx.translate(-X, -y);
  rise(ctx, 'ESPOSITO', X, y, bsz, M.mix(C.sky, C.acc, hot), t, -0.92, { cfg: SPRING.gentle });
  ctx.restore();
  // accent bar sweeps under the name on the stamp
  const bar = E.outExpo(prog(t, 2.3, 2.75));
  if (bar > 0) { ctx.fillStyle = C.acc; ctx.fillRect(X, y + 26, w * bar, 14); }
  y += c * 1.0 + 60;
  rise(ctx, 'IN DORTMUND.', X, y, c, C.white, t, -0.84, { cfg: SPRING.gentle });
  ctx.restore();
  footer(ctx, C.sky, t, -0.3);
}

// ---------------------------------------------------------------- S2 result (4.61 – 9.67)
function s2(ctx, t) {
  fill(ctx, C.azz);
  sleeve(ctx, t, 1, '#234C9C', '#3C6FD0');
  // the block tightens upward when the scorers come in
  const up = sp(t, 6.55, SPRING.gentle) * 70;
  ctx.save(); ctx.translate(0, 50 - up);
  kicker(ctx, 'CONFIRMED  ·  SERIE A  ·  MATCHDAY 14', 350, 'rgba(255,255,255,.86)', C.white, t, T.s2 + 0.05);
  rise(ctx, 'FROSINONE', X, 560, 170, C.white, t, T.s2 + 0.1);
  // score: digits count up and land
  const cnt = Math.round(4 * E.outCubic(prog(t, T.s2 + 0.2, 5.2)));
  const k = sp(t, T.s2 + 0.15, SPRING.snappy);
  const q = 0.06 * wobble((t - 5.25) * 2, 2.2, 5);
  const ssz = 470, base = 1000;
  if (k > 0) {
    ctx.save(); ctx.translate(X, base); ctx.scale(k * (1 + q), k * (1 - q)); ctx.translate(-X, -base);
    const L1 = layout(ctx, `${cnt}`, F(ssz));
    text(ctx, `${cnt}`, X, base, F(ssz), 'rgba(255,255,255,.62)');
    text(ctx, '–', X + L1.width + 14, base - 40, F(ssz * 0.6), 'rgba(255,255,255,.62)');
    const dash = layout(ctx, '–', F(ssz * 0.6));
    text(ctx, `${cnt}`, X + L1.width + dash.width + 28, base, F(ssz), C.white);
    ctx.restore();
  }
  rise(ctx, 'INTER', X, 1180, 170, C.white, t, T.s2 + 0.3);
  ctx.restore();
  // scorers: four rows, the two Esposito rows flip to white on the word "twice"
  const rows = [['THURAM', "9'", 0], ['ESPOSITO', "73'", 7.45], ['L. HENRIQUE', "90'", 0], ['ESPOSITO', "90+1'", 7.8]];
  rows.forEach(([n, m, hi], i) => {
    const t0 = 6.6 + i * 0.09, p = sp(t, t0, SPRING.snappy);
    if (p <= 0) return;
    const y = 1240 + i * 74, h = 62, w = 640;
    const on = hi ? sp(t, hi, SPRING.bouncy) : 0;
    ctx.save(); ctx.globalAlpha = clamp(p * 1.6);
    ctx.translate((1 - p) * -120, 0);
    if (on > 0) { rrect(ctx, X - 4, y - h + 16, (w + 8) * clamp(on * 1.25), h, 8); ctx.fillStyle = C.white; ctx.fill(); }
    const col = on > 0.5 ? C.azz : 'rgba(255,255,255,.92)';
    text(ctx, n, X + 18, y, MONO(38), col, 'left', 3);
    text(ctx, m, X + w - 22, y, MONO(38), col, 'right', 2);
    ctx.restore();
  });
}

// ---------------------------------------------------------------- S3 our take (9.67 – 13.0)
function s3(ctx, t) {
  fill(ctx, C.nero);
  sleeve(ctx, t, 1);
  kicker(ctx, 'OUR TAKE', 580, C.sub, C.acc, t, T.s3 + 0.05);
  const w = RW - 40;
  const a = fit(ctx, 'OFF THE BENCH.', w);
  rise(ctx, 'TWO GOALS', X, 630 + a, a, C.white, t, 9.82);
  rise(ctx, 'OFF THE BENCH.', X, 630 + a * 2.02, a, C.white, t, 10.25);
  const c = fit(ctx, "THAT'S A STARTER.", w);
  const y = 630 + a * 2.02 + c * 1.25 + 40;
  const q = 0.05 * wobble((t - 11.45) * 2, 2.2, 5);
  ctx.save(); ctx.translate(X, y); ctx.scale(1 + q, 1 - q); ctx.translate(-X, -y);
  rise(ctx, "THAT'S A STARTER.", X, y, c, C.sky, t, 11.4, { cfg: SPRING.bouncy, stagger: 0.012 });
  ctx.restore();
  const bar = E.outExpo(prog(t, 11.55, 12.0));
  if (bar > 0) { ctx.fillStyle = C.acc; ctx.fillRect(X, y + 28, w * bar, 14); }
  footer(ctx, C.sky, t, T.s3 + 0.1);
}

// ---------------------------------------------------------------- S4 reported (13.0 – 20.06)
function s4(ctx, t) {
  fill(ctx, C.pink);
  sleeve(ctx, t, 1, '#F3D9D4', '#E7B4AE');
  kicker(ctx, 'REPORTED  ·  GAZZETTA DELLO SPORT', 330, 'rgba(140,64,52,.85)', C.brown, t, T.s4 + 0.05, 27);
  const w = RW - 40;
  // headline shrinks toward the top when the names arrive
  const m = sp(t, 16.55, SPRING.gentle);
  const sc = lerp(1, 0.62, m);
  const a = fit(ctx, 'HIS STRIKERS', w);
  ctx.save(); ctx.translate(X, 380); ctx.scale(sc, sc); ctx.translate(-X, -380);
  rise(ctx, 'CHIVU PICKS', X, 380 + a, a, C.brown, t, 13.2);
  rise(ctx, 'HIS STRIKERS', X, 380 + a * 2.02, a, C.brown, t, 13.75);
  rise(ctx, 'LATE.', X, 380 + a * 3.04, a, C.brown, t, 15.5, { cfg: SPRING.bouncy });
  ctx.restore();
  // three names: the two starters hold the top, Esposito's bar drives up into them
  const bh = 150, gap = 18, top = 870;
  const hitT = 17.75, push = sp(t, 17.3, { stiffness: 210, damping: 17 });
  const jolt = wobble((t - hitT) * 2, 2.4, 4.5) * (t >= hitT ? 1 : 0);
  [['LAUTARO', 16.75], ['THURAM', 16.95]].forEach(([n, t0], i) => {
    const p = sp(t, t0, SPRING.snappy);
    if (p <= 0) return;
    const y = top + i * (bh + gap) - jolt * (26 - i * 8);
    ctx.save(); ctx.globalAlpha = clamp(p * 1.5); ctx.translate((1 - p) * -160, 0);
    rrect(ctx, X, y, w, bh, 10); ctx.lineWidth = 5; ctx.strokeStyle = C.brown; ctx.stroke();
    text(ctx, n, X + 30, y + bh - 34, F(118), C.brown);
    ctx.restore();
  });
  if (push > 0) {
    const yRest = top + 2 * (bh + gap);
    const y = lerp(H - 300, yRest, push);
    ctx.save();
    rrect(ctx, X, y, w, bh, 10); ctx.fillStyle = C.brown; ctx.fill();
    text(ctx, 'ESPOSITO', X + 30, y + bh - 34, F(118), C.pink);
    // arrow chevrons on the right of his bar
    const cx = X + w - 86, cy = y + bh / 2;
    ctx.strokeStyle = C.pink; ctx.lineWidth = 12; ctx.lineCap = 'butt'; ctx.lineJoin = 'miter';
    for (let i = 0; i < 2; i++) {
      const oy = i * 30 - 6 - ((t * 60) % 30) * 0.0;
      ctx.beginPath(); ctx.moveTo(cx - 30, cy + oy + 8); ctx.lineTo(cx, cy + oy - 22); ctx.lineTo(cx + 30, cy + oy + 8); ctx.stroke();
    }
    ctx.restore();
  }
  mono(ctx, 'REPORTED  ·  PUSHING TO START', X, top + 3 * (bh + gap) + 34, 28, 'rgba(140,64,52,.9)', t, 18.2);
}

// ---------------------------------------------------------------- S5 fixture (20.06 – 24.56)
function s5(ctx, t) {
  fill(ctx, C.nero);
  sleeve(ctx, t, 1);
  kicker(ctx, 'TODAY  ·  CHAMPIONS LEAGUE', 530, C.sub, C.acc, t, T.s5 + 0.05);
  const w = RW - 40;
  const a = fit(ctx, 'DORTMUND', w);
  rise(ctx, 'DORTMUND', X, 580 + a, a, C.white, t, 20.3);
  mono(ctx, 'AWAY  ·  WED, DEC 9  ·  MATCHDAY 6', X, 580 + a + 76, 30, C.sub, t, 20.9);
  // kickoff time rolls up digit by digit when the voice says it
  const c = fit(ctx, '3:00 PM ET', w);
  const y = 580 + a + 150 + c;
  rise(ctx, '3:00 PM ET', X, y, c, C.sky, t, 22.2, { cfg: SPRING.bouncy, stagger: 0.035 });
  mono(ctx, '21:00 CET', X, y + 74, 30, C.sub, t, 22.7);
  // TV pill
  const p = sp(t, 23.1, SPRING.bouncy);
  if (p > 0) {
    const py = y + 120, ph = 92, label = 'US TV: PARAMOUNT+';
    ctx.save(); ctx.translate(X, py + ph / 2); ctx.scale(clamp(p, 0, 1.2), clamp(p, 0, 1.2)); ctx.translate(-X, -(py + ph / 2));
    ctx.font = MONO(40); ctx.letterSpacing = '3px'; const tw = ctx.measureText(label).width; ctx.letterSpacing = '0px';
    rrect(ctx, X, py, tw + 64, ph, 12); ctx.fillStyle = C.acc; ctx.fill();
    text(ctx, label, X + 32, py + 62, MONO(40), C.white, 'left', 3);
    ctx.restore();
  }
  footer(ctx, C.sky, t, T.s5 + 0.1);
}

// ---------------------------------------------------------------- S6 question + end card (24.56 – 30.9)
function s6(ctx, t) {
  fill(ctx, C.nero);
  sleeve(ctx, t, 1);
  const w = RW - 40;
  const a = fit(ctx, 'WHO PARTNERS', w), c = fit(ctx, 'LAUTARO?', w);
  const outT = 28.35;
  if (t < outT + 0.4) {
    kicker(ctx, 'YOUR CALL', 560, C.sub, C.acc, t, T.s6 + 0.05);
    rise(ctx, 'WHO PARTNERS', X, 610 + a, a, C.white, t, 24.78, { out: outT });
    rise(ctx, 'LAUTARO?', X, 610 + a + c * 1.03, c, C.sky, t, 25.35, { cfg: SPRING.bouncy, out: outT + 0.05 });
    const o = 1 - E.outQuint(prog(t, outT, outT + 0.25));
    ctx.save(); ctx.globalAlpha = o;
    mono(ctx, 'ANSWER IN THE COMMENTS', X, 610 + a + c * 1.03 + 96, 36, C.white, t, 27.2);
    const bar = E.outExpo(prog(t, 27.3, 27.75));
    if (bar > 0) { ctx.fillStyle = C.acc; ctx.fillRect(X, 610 + a + c * 1.03 + 120, 520 * bar, 10); }
    ctx.restore();
  }
  // end card
  const e0 = 28.6;
  if (t >= e0 - 0.05) {
    const wm = layout(ctx, 'NERAZZURRI ', F(110));
    const p = E.outQuint(prog(t, e0, e0 + 0.35));
    ctx.save(); ctx.globalAlpha = p; ctx.translate(0, (1 - p) * 40);
    text(ctx, 'NERAZZURRI ', X, 760, F(110), C.white); text(ctx, 'DAILY', X + wm.width, 760, F(110), C.sky);
    ctx.restore();
    mono(ctx, 'THE FREE DAILY INTER EMAIL', X, 840, 34, C.sub, t, e0 + 0.15);
    const u = fit(ctx, 'NERAZZURRIDAILY.COM', w);
    const q = 0.04 * wobble((t - e0 - 0.3) * 2, 2.2, 5) * (t > e0 + 0.3 ? 1 : 0);
    ctx.save(); ctx.translate(X, 1010); ctx.scale(1 + q, 1 - q); ctx.translate(-X, -1010);
    rise(ctx, 'NERAZZURRIDAILY.COM', X, 1010, u, C.sky, t, e0 + 0.25, { stagger: 0.012 });
    ctx.restore();
    const bar = E.outExpo(prog(t, e0 + 0.55, e0 + 1.0));
    if (bar > 0) { ctx.fillStyle = C.acc; ctx.fillRect(X, 1040, w * bar, 14); }
  }
}

M.film({
  fonts: [F(100), MONO(40)],
  hits: HITS,
  samples: 8,
  draw(ctx, u, t) {
    if (t < T.s2) { s1(ctx, t); wipe(ctx, t, T.s2, C.azz); }
    else if (t < T.s3) { s2(ctx, t); wipe(ctx, t, T.s3, C.nero); }
    else if (t < T.s4) { s3(ctx, t); wipe(ctx, t, T.s4, C.pink); }
    else if (t < T.s5) { s4(ctx, t); wipe(ctx, t, T.s5, C.nero); }
    else if (t < T.s6) { s5(ctx, t); wipe(ctx, t, T.s6, C.nero); }
    else s6(ctx, t);
  },
});
