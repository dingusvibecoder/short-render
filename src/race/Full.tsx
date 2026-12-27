/** red against blue: who gets out first? */
import React from 'react';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame} from 'remotion';
import {FONT} from '../kit';
import {Badge} from '../real/kit';
import tl from './timeline.json';

type Ball = {cy: number; escape: number; path: number[][]; phase: number[]; spd: number[]; bounces: number[][]; breaks: number[][]};
const T = tl as any as {total: number; winner: number; r0: number; dr: number; n: number; br: number; gap: number; balls: Ball[]};
const COL = ['#ff4d6d', '#3fa8ff'], NAME = ['RED', 'BLUE'], CX = 540;
const rnd = (a: number, b: number) => { const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x); };
export const Race: React.FC = () => {
  const f = useCurrentFrame(), first = T.balls[T.winner].escape, won = f >= first;
  return <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 50%, #1b2140 0%, #090b16 55%, #04050a 100%)'}}>
    <svg width={1080} height={1920}>
      {T.balls.map((B, p) => { const done = B.breaks.filter((b) => b[0] <= f).length, [x, y] = B.path[Math.min(f, T.total - 1)], hit = B.bounces.filter((b) => b[0] <= f).pop(), age = hit ? f - hit[0] : 99, c = COL[p];
        return <g key={p}>
          {B.bounces.filter((b) => b[0] <= f).map((h, i) => <circle key={i} cx={h[1]} cy={h[2]} r={4} fill={c} opacity={0.5} />)}
          {[...Array(T.n)].map((_, i) => { if (i < done) return null; const R = T.r0 + T.dr * i, gc = B.phase[i] + B.spd[i] * f / 30, a = gc + T.gap / 2, b = gc - T.gap / 2, d = `M ${CX + R * Math.cos(a)} ${B.cy + R * Math.sin(a)} A ${R} ${R} 0 1 1 ${CX + R * Math.cos(b)} ${B.cy + R * Math.sin(b)}`, flash = hit && hit[3] === i && age < 6 ? 1 - age / 6 : 0; return <g key={i}><path d={d} fill="none" stroke={c} strokeWidth={28 + flash * 10} opacity={0.18} strokeLinecap="round" /><path d={d} fill="none" stroke={c} strokeWidth={11 + flash * 8} strokeLinecap="round" /></g>; })}
          {B.breaks.filter((b) => f >= b[0] && f - b[0] < 24).map(([bf, i]) => [...Array(40)].map((_, k) => { const u = f - bf, a = (k / 40) * Math.PI * 2, v = 4 + rnd(k, i + p) * 12, R = T.r0 + T.dr * i; return <circle key={i + '-' + k} cx={CX + Math.cos(a) * (R + u * v)} cy={B.cy + Math.sin(a) * (R + u * v) + u * u * 0.35} r={Math.max(0, 7 - u * 0.3)} fill={c} />; }))}
          {f < B.escape + 8 && [...Array(10)].map((_, k) => { const q = B.path[Math.max(0, Math.min(f, T.total - 1) - 10 + k)]; return <circle key={k} cx={q[0]} cy={q[1]} r={T.br * (0.25 + 0.06 * k)} fill={c} opacity={0.05 + 0.035 * k} />; })}
          {f < B.escape + 8 && <circle cx={x} cy={y} r={T.br * (age < 3 ? 1.25 : 1)} fill={c} stroke="#fff" strokeWidth={6} />}
          {p === T.winner && won && [...Array(90)].map((_, k) => { const u = f - first, a = rnd(k, 3) * Math.PI * 2, v = 6 + rnd(k, 4) * 18, px = CX + Math.cos(a) * u * v, py = B.cy + Math.sin(a) * u * v * 0.8 + u * u * 0.4; return <rect key={k} x={px} y={py} width={16} height={9} fill={k % 3 ? c : '#ffd23f'} transform={`rotate(${u * 14 + k * 30} ${px} ${py})`} />; })}
        </g>; })}
    </svg>
    <div style={{position: 'absolute', top: 120, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, color: '#fff', fontSize: 84, WebkitTextStroke: '14px #0a0c16', paintOrder: 'stroke fill'}}>
      {won ? <div style={{color: COL[T.winner], fontSize: 120}}>{NAME[T.winner]} WINS!</div> : <div><span style={{color: COL[0]}}>RED</span> or <span style={{color: COL[1]}}>BLUE?</span></div>}
      {!won && <div style={{fontSize: 46, color: '#cfd8f0'}}>pick one before it ends</div>}
    </div>
    {T.balls.map((B, p) => <div key={p} style={{position: 'absolute', left: 50, top: B.cy - 40, fontFamily: FONT, fontSize: 70, color: COL[p], WebkitTextStroke: '10px #0a0c16', paintOrder: 'stroke fill', textAlign: 'center'}}>{T.n - B.breaks.filter((b) => b[0] <= f).length}<div style={{fontSize: 34, color: '#fff'}}>left</div></div>)}
    <Badge a={first + 30} y={1780} />
  </AbsoluteFill>;
};
export const RaceSound: React.FC = () => <Audio src={staticFile('race.wav')} />;
export const RACE_N = T.total;
