/** shared film player: shot list, lighting looks, zoom punch on each cut, captions */
import React, {useMemo} from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import type {V3} from '../kit';
import {Cine} from '../cine/kit';
import {Sky, sm} from '../rbx/kit';
type Set = 'day' | 'dusk' | 'night' | 'in' | 'gold';
const LK: Record<Set, {bg: string; env: number; amb: [number, string]; sun: [number, string]; g: any}> = {
  day: {bg: '#8ac4f4', env: 0.6, amb: [0.55, '#bcd8ff'], sun: [2.8, '#ffdfa8'], g: {expo: 1.05, sat: 1.3, bloom: 0.22}},
  dusk: {bg: '#c8785a', env: 0.42, amb: [0.4, '#8a80d0'], sun: [2.6, '#ff9a48'], g: {expo: 1.1, sat: 1.3, bloom: 0.35}},
  night: {bg: '#0a1234', env: 0.22, amb: [0.34, '#5a70e0'], sun: [1.0, '#90a8ff'], g: {expo: 1.35, sat: 1.25, bloom: 0.6}},
  in: {bg: '#10122a', env: 0.3, amb: [0.3, '#6a78d8'], sun: [1.1, '#ffd0a0'], g: {expo: 1.2, sat: 1.25, bloom: 0.45}},
  gold: {bg: '#1a0c10', env: 0.4, amb: [0.35, '#d89880'], sun: [1.4, '#ffd890'], g: {expo: 1.15, sat: 1.35, bloom: 0.55}},
};
export type Shot = {cam: V3; look: V3; set: Set; roll?: number; fov?: number; body: React.ReactNode; blur?: number; dof?: number};
export type ShotList = [number, (t: number) => Shot][];
export const Film: React.FC<{SH: ShotList; N: number; lines: any[]; hot: RegExp}> = ({SH, N, lines, hot}) => { const f = useCurrentFrame(), C = useMemo(() => chunks(lines), [lines]);
  let i = 0; SH.forEach(([s], k) => { if (f >= s) i = k; });
  const [s0, make] = SH[i], s1 = SH[i + 1]?.[0] ?? N, t = Math.min(1, Math.max(0, (f - s0) / Math.max(1, s1 - s0))), q = make(t), L = LK[q.set];
  const punch = 1 + 0.16 * Math.exp(-(f - s0) / 2.6), cam = q.cam.map((c, k) => q.look[k] + (c - q.look[k]) * punch) as V3, outdoor = q.set !== 'in' && q.set !== 'gold', blur = q.blur ? q.blur * Math.max(0, 1 - (f - s0) / 5) : 0;
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: blur > 0.3 ? `blur(${blur}px)` : undefined, transform: blur > 0.3 ? 'scale(1.04)' : undefined}}>
      <Cine cam={cam} look={q.look} fov={q.fov ?? 40} roll={q.roll ?? 0} bg={L.bg} env={L.env} g={{...L.g, fog: 0, dof: q.dof ?? 0.55, vig: 0.72, rim: 0.9, ab: 0.0018}}>
        <ambientLight intensity={L.amb[0]} color={L.amb[1]} /><directionalLight position={[4, 7, 5]} intensity={L.sun[0]} color={L.sun[1]} castShadow={false} />
        <directionalLight position={[-5, 4, -3]} intensity={q.set === 'day' ? 0.6 : 1.3} color="#4a70ff" />
        {outdoor && <Sky mood={q.set as 'day' | 'dusk' | 'night'} />}{q.body}</Cine>
    </AbsoluteFill>
    <Words f={f} C={C} hot={hot} /></AbsoluteFill>; };
/** two or three words at a time; the loud one is yellow, scary ones red */
const chunks = (lines: any[]) => lines.flatMap((l: any) => { const o: {a: number; b: number; w: [string, number][]}[] = []; let c: [string, number][] = []; const push = () => { if (c.length) o.push({a: c[0][1], b: 0, w: c}); c = []; }; l.words.forEach((q: [string, number]) => { c.push(q); if (/[.,?!]$/.test(q[0]) || c.length >= 3 || c.map((x) => x[0]).join(' ').length > 13) push(); }); push(); o.forEach((q, i) => (q.b = o[i + 1]?.a ?? l.at + l.dur + 4)); return o; });
const Words: React.FC<{f: number; C: ReturnType<typeof chunks>; hot: RegExp}> = ({f, C, hot}) => { const q = C.find((c) => f >= c.a - 1 && f < c.b); if (!q) return null; const k = 0.86 + 0.14 * sm(q.a - 1, q.a + 3, f);
  return <div style={{position: 'absolute', left: 60, right: 60, top: 1240, textAlign: 'center', font: "900 76px 'Arial Black', Arial, sans-serif", textTransform: 'uppercase', color: '#fff', WebkitTextStroke: '13px #07080c', paintOrder: 'stroke fill', transform: `scale(${k})`, textShadow: '0 8px 16px rgba(0,0,0,.6)'}}>{q.w.map(([w], j) => <span key={j} style={{display: 'inline-block', margin: '0 10px', color: hot.test(w) ? '#ff3a30' : w.startsWith('*') ? '#ffd21f' : '#fff'}}>{w.replace(/\*/g, '')}</span>)}</div>; };
