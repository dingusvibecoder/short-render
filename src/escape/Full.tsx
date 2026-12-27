/** will the ball escape? */
import React from 'react';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame} from 'remotion';
import {FONT} from '../kit';
import {Badge} from '../real/kit';
import tl from './timeline.json';

const T = tl as any as {total: number; escape: number; path: [number, number][]; bounces: number[][]; breaks: number[][]; phase: number[]; spd: number[]; c: number[]; r0: number; dr: number; n: number; br: number; gap: number};
const [CX, CY] = T.c, COL = ['#ff4d6d', '#ff8a3d', '#ffd23f', '#5ce06a', '#3fd8e8', '#4f8bff', '#b46aff'];
const rnd = (a: number, b: number) => { const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x); };
const arc = (r: number, a: number, b: number) => `M ${CX + r * Math.cos(a)} ${CY + r * Math.sin(a)} A ${r} ${r} 0 1 1 ${CX + r * Math.cos(b)} ${CY + r * Math.sin(b)}`;
export const Escape: React.FC = () => {
  const f = useCurrentFrame(), t = f / 30, done = T.breaks.filter((b) => b[0] <= f).length, out = f >= T.escape;
  const [x, y] = T.path[Math.min(f, T.path.length - 1)], hits = T.bounces.filter((b) => b[0] <= f), last = hits[hits.length - 1], age = last ? f - last[0] : 99;
  const brk = T.breaks.filter((b) => f >= b[0] && f - b[0] < 26), shake = brk.some((b) => f - b[0] < 7) ? Math.sin(f * 2.7) * 9 : 0;
  const hue = COL[hits.length % COL.length];
  return <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 52%, #1b2140 0%, #090b16 55%, #04050a 100%)'}}>
    <svg width={1080} height={1920} style={{transform: `translate(${shake}px, ${shake * 0.6}px)`}}>
      <defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9" result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter></defs>
      {[...Array(90)].map((_, i) => <circle key={i} cx={rnd(i, 1) * 1080} cy={rnd(i, 2) * 1920} r={1 + rnd(i, 3) * 2.2} fill="#fff" opacity={0.15 + 0.3 * rnd(i, 4) * (0.6 + 0.4 * Math.sin(f * 0.06 + i))} />)}
      {/* every hit leaves a dot, so the picture fills up */}
      {hits.map((h, i) => <circle key={i} cx={h[1]} cy={h[2]} r={5} fill={COL[(i + 1) % COL.length]} opacity={0.55} />)}
      {[...Array(T.n)].map((_, i) => { if (i < done) return null; const R = T.r0 + T.dr * i, gc = T.phase[i] + T.spd[i] * t, flash = last && last[3] === i && age < 6 ? 1 - age / 6 : 0; return <g key={i} filter="url(#g)"><path d={arc(R, gc + T.gap / 2, gc - T.gap / 2)} fill="none" stroke={COL[i]} strokeWidth={13 + flash * 11} strokeLinecap="round" opacity={i === done ? 1 : 0.8} /></g>; })}
      {brk.map(([bf, i]) => { const u = f - bf, R = T.r0 + T.dr * i; return [...Array(54)].map((_, k) => { const a = (k / 54) * Math.PI * 2, v = 5 + rnd(k, i) * 15; return <circle key={i + '-' + k} cx={CX + Math.cos(a) * (R + u * v)} cy={CY + Math.sin(a) * (R + u * v) + u * u * 0.45} r={Math.max(0, 9 - u * 0.34)} fill={COL[i]} />; }); })}
      {[...Array(12)].map((_, k) => { const q = T.path[Math.max(0, Math.min(f, T.path.length - 1) - 12 + k)]; return <circle key={k} cx={q[0]} cy={q[1]} r={T.br * (0.25 + 0.6 * (k / 12))} fill={hue} opacity={0.05 + 0.03 * k} />; })}
      <g filter="url(#g)"><circle cx={x} cy={y} r={T.br * (age < 3 ? 1.22 : 1)} fill="#fff" /><circle cx={x} cy={y} r={T.br * 0.55} fill={hue} /></g>
      {out && [...Array(150)].map((_, k) => { const u = f - T.escape, a = rnd(k, 9) * Math.PI * 2, v = 8 + rnd(k, 8) * 22; return <rect key={k} x={CX + Math.cos(a) * u * v} y={CY + Math.sin(a) * u * v * 0.8 + u * u * 0.5} width={18} height={10} fill={COL[k % COL.length]} transform={`rotate(${u * 14 + k * 30} ${CX + Math.cos(a) * u * v} ${CY + Math.sin(a) * u * v * 0.8 + u * u * 0.5})`} />; })}
    </svg>
    <div style={{position: 'absolute', top: 180, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, color: '#fff', WebkitTextStroke: '14px #0a0c16', paintOrder: 'stroke fill'}}>
      <div style={{fontSize: 92}}>{out ? 'IT GOT OUT!' : <>will it <span style={{color: '#ffd23f'}}>ESCAPE?</span></>}</div>
      <div style={{fontSize: 58, marginTop: 14, color: out ? '#5ce06a' : '#cfd8f0'}}>{out ? `${hits.length} bounces` : `rings left: ${T.n - done}  |  bounces: ${hits.length}`}</div>
    </div>
    {out && <Badge a={T.escape + 18} y={1640} />}
  </AbsoluteFill>;
};
export const EscapeSound: React.FC = () => <Audio src={staticFile('escape.wav')} />;
export const ESCAPE_N = T.total;
