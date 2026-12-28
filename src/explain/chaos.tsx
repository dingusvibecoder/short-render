/** googly faces, shakes, flashes and comic pop-ups on top of an explainer scene */
import React from 'react';
import {useCurrentFrame} from 'remotion';
import type {V3} from '../kit';
import {FONT} from '../kit';
import {Ball, Box, Tor} from './real';
import type {S} from './Full';
export type Face = [number, number, number, number, 'scream' | 'happy' | 'angry'];
const Googly: React.FC<{v: Face; f: number; k: number}> = ({v: [x, y, z, s, mood], f, k}) => {
  const j = (n: number) => Math.sin(f * (0.9 + n * 0.23) + k * 3 + n) * 0.045, hop = Math.abs(Math.sin(f * 0.23 + k)) * 0.05;
  return <group position={[x, y + hop * s, z]} scale={s} rotation={[0, 0, Math.sin(f * 0.17 + k * 2) * 0.08]}>
    {[-1, 1].map((q) => <group key={q} position={[q * 0.24, 0.12, 0]}><Ball a={0.2} n={24} c="#ffffff" r={0.25} /><Ball a={0.085} n={16} p={[j(q + 1), j(q + 4), 0.17]} basic c="#0a0a0e" /><Ball a={0.025} n={8} p={[j(q + 1) + 0.03, j(q + 4) + 0.035, 0.255]} basic c="#ffffff" />
      {mood !== 'happy' && <Box d={[0.3, 0.06, 0.06]} p={[0, 0.25, 0.12]} rot={[0, 0, mood === 'angry' ? q * 0.45 : -q * 0.35]} c="#14100c" />}</group>)}
    {mood === 'scream' ? <group position={[0, -0.22, 0.06]} scale={[1, 1 + Math.abs(Math.sin(f * 0.6)) * 0.35, 0.35]}><Ball a={0.17} n={20} basic c="#1a0508" /><Ball a={0.08} n={12} p={[0, -0.07, 0.15]} basic c="#e8455a" /></group>
      : mood === 'happy' ? <Tor a={0.17} t={0.035} arc={Math.PI} rot={[0, 0, Math.PI]} p={[0, -0.13, 0.08]} basic c="#14100c" /> : <Box d={[0.28, 0.06, 0.06]} p={[0, -0.22, 0.08]} c="#14100c" />}
  </group>;
};
const Faces: React.FC<{list: Face[]}> = ({list}) => { const f = useCurrentFrame(); return <>{list.map((v, k) => <Googly key={k} v={v} f={f} k={k} />)}</>; };
const Pop: React.FC<{t: string; u: number; i: number}> = ({t, u, i}) => {
  const k = u - 8; if (!t || k < 0 || k > 34) return null;
  const s = k < 5 ? 0.3 + k * 0.2 : 1 + Math.sin(k * 0.9) * 0.05;
  return <div style={{position: 'absolute', top: 600, left: 0, right: 0, display: 'flex', justifyContent: i % 2 ? 'flex-end' : 'flex-start', padding: '0 70px'}}><div style={{fontFamily: FONT, fontSize: 120, color: ['#ffe03a', '#ff5a5a', '#5affb0'][i % 3], WebkitTextStroke: '14px #111', paintOrder: 'stroke fill', transform: `scale(${s}) rotate(${i % 2 ? 9 : -9}deg)`}}>{t}</div></div>;
};
export const chaos = (sc: S, words: string[], faces: (i: number, u: number, d: number, f: number) => Face[]): S => (i, u, d, f) => {
  const s = sc(i, u, d, f), l = s.look ?? [0, 1.7, 0], punch = 1 - 0.2 * Math.exp(-Math.max(0, u) / 4) + Math.sin(f * 0.21) * 0.012;
  return {...s, cam: s.cam.map((v, n) => l[n] + (v - l[n]) * punch) as V3, sh: u < 9 ? 1.6 : s.sh,
    body: <>{s.body}<Faces list={faces(i, u, d, f)} /></>,
    over: <>{s.over}<Pop t={words[i] ?? ''} u={u} i={i} />{u < 5 && <div style={{position: 'absolute', inset: 0, background: '#ffffff', opacity: Math.max(0, 0.45 - u * 0.1)}} />}</>};
};
