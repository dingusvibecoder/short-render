import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {font} from './font';

type W = [string, number, number];
type Line = {id: string; text: string; start: number; dur: number; words: W[]};
const KEY = /^(ten|thousand|metres|millions|moving|entire|civilization|impossible|connecting|100|99|nobody|controls|real|something|underneath|responded)$/i;

const MAX = 34; // letters on screen at once: one or two short lines
const len = (w: W[]) => w.map((x) => x[0]).join(' ').length;

/** split one sentence into the fewest even pieces, preferably after a comma, never leaving one short word alone */
const split = (w: W[]): W[][] => {
  const n = Math.ceil(len(w) / MAX);
  if (n <= 1) return [w];
  let best: W[][] = [w];
  let low = Infinity;
  const go = (from: number, parts: W[][]) => {
    if (parts.length > n + 1) return;
    if (from === w.length) {
      const goal = len(w) / parts.length;
      const cost = parts.reduce((c, p, i) => {
        const L = len(p);
        const comma = i < parts.length - 1 && /[,.]$/.test(p[p.length - 1][0]);
        const weak = i < parts.length - 1 && /^(a|an|the|of|to|and|even|that|is|with|our|ten|trying|transport|we|than)$/i.test(p[p.length - 1][0]);
        return c + ((L - goal) / 8) ** 2 + (L > MAX ? 99 : 0) + (p.length === 1 || L < 9 ? 6 : 0) - (comma ? 2.5 : 0) + (weak ? 3 : 0) + (i > 0 && /^(us|it|them|me|him|her)$/i.test(p[0][0]) ? 9 : 0);
      }, parts.length * 1.5);
      if (cost < low) { low = cost; best = parts; }
      return;
    }
    for (let k = from + 1; k <= w.length && len(w.slice(from, k)) <= MAX; k++) go(k, [...parts, w.slice(from, k)]);
  };
  go(0, []);
  return best;
};

/** real spoken word times, punctuation from the script, whole phrases */
type Data = {lines: unknown; shots: {shot: string; start: number}[]};
const chunksOf = (tl: Data) => (tl.lines as Line[]).flatMap((l) => {
  const script = l.text.split(/\s+/);
  const words: W[] = script.length === l.words.length ? l.words.map((w, i) => [script[i], w[1], w[2]]) : l.words;
  const sentences: W[][] = [[]];
  words.forEach((w, i) => {
    sentences[sentences.length - 1].push(w);
    const end = /[.?!]$/.test(w[0]) && !/\.\.\.$/.test(w[0]);
    if (end && i < words.length - 1) sentences.push([]);
  });
  const out = sentences.flatMap(split).map((w) => ({a: w[0][1], b: w[w.length - 1][2], w}));
  return out.map((c, i) => ({...c, b: i + 1 < out.length ? out[i + 1].a : l.start + l.dur + 0.15}));
});

/** `cool`: shots between these two times use the cold highlight colour */
export const Subtitles: React.FC<{data: Data; until: number; cool?: [number, number]; keys?: RegExp}> = ({data, until, cool = [1e9, 1e9], keys = KEY}) => {
  const chunks = React.useMemo(() => chunksOf(data), [data]);
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const c = chunks.find((x) => t >= x.a - 0.03 && t < x.b - 0.03);
  if (!c || t > until) return null;
  const pop = interpolate(t - c.a, [-0.03, 0.08], [0.9, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 1250, left: 70, right: 70, textAlign: 'center', textWrap: 'balance', transform: `scale(${pop})`, fontFamily: font, fontWeight: 800, fontSize: 74, lineHeight: 1.16, color: 'white', WebkitTextStroke: '10px rgba(4,12,24,.9)', paintOrder: 'stroke fill', textShadow: '0 6px 22px rgba(0,0,0,.65)'}}>
        {c.w.map((w, i) => (
          <span key={i} style={{color: keys.test(w[0].replace(/[^a-z0-9]/gi, '')) ? (t >= cool[0] && t < cool[1] ? '#9df3ff' : '#ffd34d') : 'white'}}>{w[0] + (i + 1 < c.w.length ? ' ' : '')}</span>
        ))}
      </div>
    </AbsoluteFill>
  );
};
