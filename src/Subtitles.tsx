import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import tl from '../timeline.json';
import {font} from './font';

type W = [string, number, number];
type Line = {id: string; text: string; start: number; dur: number; words: W[]};
const KEY = /^(ten|thousand|metres|millions|moving|entire|civilization|impossible|connecting)$/i;

/** real spoken word times, punctuation from the script, 2 to 4 words at a time */
const chunks = (tl.lines as unknown as Line[]).flatMap((l) => {
  const script = l.text.split(/\s+/);
  const words: W[] = script.length === l.words.length ? l.words.map((w, i) => [script[i], w[1], w[2]]) : l.words;
  const out: {a: number; b: number; w: W[]}[] = [];
  let cur: W[] = [];
  words.forEach((w, i) => {
    cur.push(w);
    const len = cur.map((x) => x[0]).join(' ').length;
    const next = words[i + 1];
    if (!next || /[.,?!]$/.test(w[0]) || len + next[0].length > 17 || cur.length >= 4) {
      out.push({a: cur[0][1], b: w[2], w: cur});
      cur = [];
    }
  });
  return out.map((c, i) => ({...c, b: i + 1 < out.length ? out[i + 1].a : l.start + l.dur + 0.12}));
});

export const Subtitles: React.FC<{until: number}> = ({until}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const under = tl.shots.find((s) => s.shot === 's5a')!.start;
  const room = tl.shots.find((s) => s.shot === 's6a')!.start;
  const c = chunks.find((x) => t >= x.a - 0.03 && t < x.b - 0.03);
  if (!c || t > until) return null;
  const pop = interpolate(t - c.a, [-0.03, 0.08], [0.9, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 1270, left: 70, right: 70, textAlign: 'center', transform: `scale(${pop})`, fontFamily: font, fontWeight: 800, fontSize: 74, lineHeight: 1.16, color: 'white', WebkitTextStroke: '10px rgba(4,12,24,.9)', paintOrder: 'stroke fill', textShadow: '0 6px 22px rgba(0,0,0,.65)'}}>
        {c.w.map((w, i) => (
          <span key={i} style={{color: KEY.test(w[0].replace(/[^a-z]/gi, '')) ? (t >= under && t < room ? '#9df3ff' : '#ffd34d') : 'white'}}>{w[0] + (i + 1 < c.w.length ? ' ' : '')}</span>
        ))}
      </div>
    </AbsoluteFill>
  );
};
