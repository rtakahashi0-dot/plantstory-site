import { readFile } from 'node:fs/promises';
import path from 'node:path';
import satori from 'satori';
import { Resvg } from '@resvg/resvg-js';

export const OG_WIDTH = 1200;
export const OG_HEIGHT = 630;

/** 既存の og.png と同じ紙色。figures.md の紙とも一致する。 */
const PAPER = '#F4F0E8';
const INK = '#1F1D1A';

const TEXT_LEFT = 80;
const TEXT_RIGHT = 80;
const TEXT_WIDTH = OG_WIDTH - TEXT_LEFT - TEXT_RIGHT;

const NOT_START = new Set(
  '、。，．,.!?）)]｝〕〉》」』】〙〗〟ーァィゥェォッャュョヮヵヶぁぃぅぇぉっゃゅょゎゕゖー〜？！'.split(''),
);
const NOT_END = new Set('（([｛〔〈《「『【〘〖〝'.split(''));

type Font = { name: string; data: ArrayBuffer; weight: 600; style: 'normal' };

let fontsPromise: Promise<Font[]> | undefined;
let wordmarkPromise: Promise<string> | undefined;

function fontPath(...parts: string[]) {
  return path.join(process.cwd(), 'node_modules', ...parts);
}

async function loadFonts(): Promise<Font[]> {
  const files = [
    fontPath('@fontsource', 'noto-serif-jp', 'files', 'noto-serif-jp-japanese-600-normal.woff'),
    fontPath('@fontsource', 'noto-serif-jp', 'files', 'noto-serif-jp-latin-600-normal.woff'),
    fontPath('@fontsource', 'noto-serif-jp', 'files', 'noto-serif-jp-latin-ext-600-normal.woff'),
  ];
  const fonts: Font[] = [];
  for (const file of files) {
    const buf = await readFile(file);
    fonts.push({
      name: 'Noto Serif JP',
      data: buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength) as ArrayBuffer,
      weight: 600,
      style: 'normal',
    });
  }
  return fonts;
}

function fonts() {
  fontsPromise ??= loadFonts();
  return fontsPromise;
}

/** ワードマークを高解像度の PNG データ URL にする（サイトのロゴそのもの）。 */
async function wordmarkDataUrl(height: number) {
  const svg = await readFile(path.join(process.cwd(), 'public', 'wordmark.svg'), 'utf8');
  const resvg = new Resvg(svg, {
    fitTo: { mode: 'height', value: Math.round(height * 2) },
    background: 'rgba(0,0,0,0)',
  });
  const png = resvg.render().asPng();
  return `data:image/png;base64,${Buffer.from(png).toString('base64')}`;
}

function wordmark() {
  wordmarkPromise ??= wordmarkDataUrl(98);
  return wordmarkPromise;
}

function isCjk(ch: string) {
  const c = ch.codePointAt(0) ?? 0;
  return (
    (c >= 0x3040 && c <= 0x30ff) ||
    (c >= 0x3400 && c <= 0x9fff) ||
    (c >= 0xf900 && c <= 0xfaff) ||
    (c >= 0xff00 && c <= 0xffef) ||
    c === 0x3000
  );
}

/** Noto Serif JP 600 の目安幅（em）。行の折り返し用で、描画そのものはフォントに任せる。 */
function charUnit(ch: string) {
  if (ch === '　' || ch === '—') return 1;
  if ('、。，．・：；,.!?）)]」』】'.includes(ch)) return 0.6;
  if ('（([「『【'.includes(ch)) return 0.6;
  if (ch === ' ') return 0.3;
  if (isCjk(ch)) return 1;
  return 0.58;
}

function units(s: string) {
  let n = 0;
  for (const ch of s) n += charUnit(ch);
  return n;
}

function isHira(s: string) {
  return /^[\u3040-\u309F]+$/.test(s);
}
function isKata(s: string) {
  return /^[\u30A0-\u30FF]+$/.test(s);
}
function isKanjiRun(s: string) {
  return /^[\u3400-\u9FFF\uF900-\uFAFF]+$/.test(s);
}
function isLatinRun(s: string) {
  return /^[A-Za-z0-9][A-Za-z0-9\-]*$/.test(s);
}

/** 単語に分け、助詞や漢字の熟語は一塊にする。 */
function tokenize(title: string) {
  const raw = [...new Intl.Segmenter('ja', { granularity: 'word' }).segment(title)].map((s) => s.segment).filter((s) => s.length);
  const glued: string[] = [];
  for (const seg of raw) {
    if (seg === '　') {
      glued.push(seg);
      continue;
    }
    if (seg === '（' || seg === '(' || seg === '「' || seg === '『') {
      glued.push(seg);
      continue;
    }
    const prev = glued.at(-1);
    if (prev && prev !== '　') {
      if (isKanjiRun(prev) && isKanjiRun(seg)) {
        glued[glued.length - 1] = prev + seg;
        continue;
      }
      if (isKata(prev) && isKata(seg)) {
        glued[glued.length - 1] = prev + seg;
        continue;
      }
      if ((isKanjiRun(prev) || /[0-9]$/.test(prev)) && isKanjiRun(seg)) {
        glued[glued.length - 1] = prev + seg;
        continue;
      }
      if (isKanjiRun(prev) && isLatinRun(seg)) {
        glued[glued.length - 1] = prev + seg;
        continue;
      }
      if (isLatinRun(prev) && isKata(seg)) {
        glued[glued.length - 1] = prev + seg;
        continue;
      }
      if (isKata(prev) && isKanjiRun(seg) && [...seg].length <= 2) {
        glued[glued.length - 1] = prev + seg;
        continue;
      }
      if (/[A-Za-z0-9]$/.test(prev) && (seg === '-' || /^-[A-Za-z0-9]/.test(seg))) {
        glued[glued.length - 1] = prev + seg;
        continue;
      }
      if (/[-A-Za-z0-9]$/.test(prev) && isLatinRun(seg)) {
        glued[glued.length - 1] = prev + seg;
        continue;
      }
      if ((prev.endsWith('（') || prev.endsWith('(') || prev.endsWith('「') || prev.endsWith('『') || /（[^）]*$/.test(prev) || /\([^)]*$/.test(prev) || /「[^」]*$/.test(prev)) && seg) {
        glued[glued.length - 1] = prev + seg;
        continue;
      }
    }
    glued.push(seg);
  }
  const tokens: string[] = [];
  for (const seg of glued) {
    if (seg === '　') {
      tokens.push(seg);
      continue;
    }
    if (tokens.length && tokens.at(-1) !== '　' && (isHira(seg) || '・：；、。，．）)]」』】'.includes(seg))) {
      tokens[tokens.length - 1] += seg;
      continue;
    }
    if ((seg.startsWith('（') || seg.startsWith('(') || seg.startsWith('「')) && tokens.length && tokens.at(-1) !== '　' && /[）)」]$/.test(seg) === false) {
      // keep opening groups as their own token; packing may break before them
    }
    tokens.push(seg);
  }
  return tokens.filter((t) => t.length);
}

/** 一行に収まらない括弧や中黒の列は、中黒の位置で割る。 */
function splitLongToken(token: string, maxUnits: number) {
  if (units(token) <= maxUnits) return [token];
  const parts = token.split(/(?<=・)/);
  if (parts.length < 2) return [token];
  const out: string[] = [];
  let cur = '';
  for (const part of parts) {
    if (cur && units(cur + part) > maxUnits) {
      out.push(cur);
      cur = part;
    } else cur += part;
  }
  if (cur) out.push(cur);
  return out;
}

/** 最終行が短すぎるときは、前の行の末尾を移して行の長さを近づける。 */
function rebalance(lines: string[], maxUnits: number) {
  const out = [...lines];
  if (out.length < 2) return out;
  const last = out.length - 1;
  const originalLast = out[last];
  if (units(originalLast) >= maxUnits * 0.45) return out;
  const prevTokens = tokenize(out[last - 1]);
  if (prevTokens.length < 2) return out;
  let best: [string, string] | undefined;
  let bestScore = Infinity;
  for (let take = 1; take < prevTokens.length; take += 1) {
    const moved = prevTokens.slice(prevTokens.length - take).join('');
    const kept = prevTokens.slice(0, prevTokens.length - take).join('');
    if (!kept) break;
    const newLast = moved + originalLast;
    if (units(newLast) > maxUnits) break;
    const score = Math.abs(units(kept) - units(newLast));
    if (score < bestScore) {
      bestScore = score;
      best = [kept, newLast];
    }
  }
  if (best && bestScore < Math.abs(units(out[last - 1]) - units(originalLast))) {
    out[last - 1] = best[0];
    out[last] = best[1];
  }
  return out;
}

function kinsoku(lines: string[]) {
  const out = [...lines];
  for (let i = 1; i < out.length; i += 1) {
    while (out[i] && NOT_START.has([...out[i]][0] ?? '') && out[i - 1]) {
      const prev = [...out[i - 1]];
      const cur = [...out[i]];
      const move = prev.pop();
      if (!move) break;
      out[i - 1] = prev.join('');
      out[i] = move + cur.join('');
    }
    while (out[i - 1] && NOT_END.has([...(out[i - 1])].at(-1) ?? '') && out[i]) {
      const prev = [...out[i - 1]];
      const cur = [...out[i]];
      const move = cur.shift();
      if (!move) break;
      out[i - 1] = prev.join('') + move;
      out[i] = cur.join('');
    }
  }
  return out.filter((l) => l.length);
}

function pack(tokens: string[], maxUnits: number) {
  const lines: string[] = [];
  let current = '';
  for (const token of tokens.flatMap((tok) => splitLongToken(tok, maxUnits))) {
    const startsParen = token.startsWith('（') || token.startsWith('(');
    const next = current + token;
    const breakBeforeParen = Boolean(current && startsParen && units(current) > maxUnits * 0.35 && units(next) > maxUnits * 0.85);
    if (current && (units(next) > maxUnits || breakBeforeParen)) {
      lines.push(current);
      current = token;
    } else current = next;
  }
  if (current) lines.push(current);
  return rebalance(kinsoku(lines), maxUnits);
}

/**
 * 題を折り返す。全角スペースがある題は、その後ろを最後の行の頭に置きやすいようにする。
 */
export function wrapTitle(title: string, fontSize: number) {
  const maxUnits = TEXT_WIDTH / fontSize;
  const parts = title.split('　').filter((p) => p.length);
  if (parts.length >= 2) {
    const last = parts.at(-1) ?? '';
    const head = parts.slice(0, -1).join('　');
    const headLines = pack(tokenize(head), maxUnits);
    if (units(last) <= maxUnits) return [...headLines, last];
    return [...headLines, ...pack(tokenize(last), maxUnits)];
  }
  return pack(tokenize(title), maxUnits);
}

export function pickFontSize(title: string) {
  for (const size of [60, 54, 48, 44]) {
    const lines = wrapTitle(title, size);
    if (lines.length <= 4 && lines.every((l) => units(l) <= TEXT_WIDTH / size + 0.05)) return { size, lines };
  }
  const size = 40;
  return { size, lines: wrapTitle(title, size) };
}

function el(type: string, props: Record<string, unknown>, ...children: unknown[]) {
  const flat = children.flat().filter((c) => c !== null && c !== undefined && c !== false);
  return { type, props: { ...props, children: flat.length <= 1 ? (flat[0] ?? undefined) : flat } };
}

async function renderSvg(svg: string) {
  const resvg = new Resvg(svg, {
    fitTo: { mode: 'width', value: OG_WIDTH },
    background: PAPER,
  });
  return Buffer.from(resvg.render().asPng());
}

export async function renderDefaultOg(): Promise<Buffer> {
  const [fontList, mark] = await Promise.all([fonts(), wordmark()]);
  // 既存 og.png のワードマークは幅 491px・高さ 98px。同じ大きさで、タグラインなしで中央に置く。
  const svg = await satori(
    el(
      'div',
      {
        style: {
          width: '100%',
          height: '100%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          background: PAPER,
        },
      },
      el('img', { src: mark, width: 491, height: 98, alt: 'plantstory' }),
    ),
    { width: OG_WIDTH, height: OG_HEIGHT, fonts: fontList },
  );
  return renderSvg(svg);
}

export async function renderArticleOg(title: string): Promise<Buffer> {
  const [fontList, mark] = await Promise.all([fonts(), wordmark()]);
  const { size, lines } = pickFontSize(title);
  const lineHeight = Math.round(size * 1.45);
  const svg = await satori(
    el(
      'div',
      {
        style: {
          width: '100%',
          height: '100%',
          display: 'flex',
          flexDirection: 'column',
          background: PAPER,
          padding: '72px 80px 64px',
        },
      },
      el('img', { src: mark, width: 246, height: 49, alt: 'plantstory' }),
      el(
        'div',
        {
          style: {
            display: 'flex',
            flexDirection: 'column',
            marginTop: 64,
            color: INK,
            fontFamily: 'Noto Serif JP',
            fontWeight: 600,
            fontSize: size,
            lineHeight: `${lineHeight}px`,
          },
        },
        ...lines.map((line) =>
          el(
            'div',
            {
              style: {
                display: 'flex',
                whiteSpace: 'pre',
              },
            },
            line,
          ),
        ),
      ),
    ),
    { width: OG_WIDTH, height: OG_HEIGHT, fonts: fontList },
  );
  return renderSvg(svg);
}
