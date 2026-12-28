/** space, airliner and battery models */
import React from 'react';
import * as THREE from 'three';
import type {V3} from '../kit';
import {Ball, Box, Cyl, Tor, Lathe, Ext, Puff, Cloud, Terrain, Backdrop, M, hash, diskTex, sunTex, m87Tex, skyTex, fieldTex, asphaltTex, windowsTex} from './real';

const P = Math.PI;
const Gas: React.FC<{a: number; o?: number; ei?: number; arc?: [number, number]}> = ({a, o = 1, ei = 2.2, arc}) => <mesh material={M({basic: true, add: true, map: diskTex(), ei, o, side: THREE.DoubleSide})}><ringGeometry args={[a * 0.42, a, 128, 8, arc?.[0] ?? 0, arc?.[1] ?? P * 2]} /></mesh>;
const fixUV = (g: THREE.RingGeometry) => g;
void fixUV;
export const Hole: React.FC<{p: V3; f: number; s?: number}> = ({p, f, s = 1}) => <group position={p} scale={s}><Ball a={0.5} basic c="#000000" />{/* light from the far side bent up and over */}<group position={[0, 0, -0.05]} rotation={[0, 0, f * 0.004]}><Gas a={1.08} ei={2.4} /></group><Tor a={0.525} t={0.011} basic c="#ffe6bd" ei={5} /><Tor a={0.56} t={0.004} basic c="#ffb45a" ei={3} /><group rotation={[-P / 2 + 0.17, 0.12, 0]}><group rotation={[0, 0, -f * 0.03]}><Gas a={1.75} ei={2.6} /></group><group position={[0, 0, 0.012]} rotation={[0, 0, -f * 0.047 + 2]}><Gas a={1.45} ei={1.8} o={0.8} /></group><group position={[0, 0, -0.012]} rotation={[0, 0, -f * 0.021 + 4]}><Gas a={1.95} ei={1.2} o={0.6} /></group></group><Puff p={[0, 0, -0.4]} w={3.6} c="#a8480a" o={0.22} add /></group>;
export const Sun: React.FC<{p: V3; a: number; f: number}> = ({p, a, f}) => <group position={p}><group rotation={[0, f * 0.01, 0]}><Ball a={a} basic map={sunTex()} ei={1.7} /></group>{[2.6, 3.8].map((k, i) => <Puff key={k} p={[0, 0, 0]} w={a * k} c={i ? '#ff7a10' : '#ffc04a'} o={i ? 0.3 : 0.55} add />)}</group>;
export const M87: React.FC<{p: V3; s?: number}> = ({p, s = 1}) => <group position={p} scale={s}><mesh><planeGeometry args={[2.3, 2.3]} /><meshBasicMaterial map={m87Tex()} toneMapped={false} /></mesh></group>;
export const Marble: React.FC<{p: V3; a: number; f: number}> = ({p, a, f}) => <group position={p} rotation={[0.3, f * 0.02, 0]}><Ball a={a} c="#bfe6ff" r={0.02} coat={1} o={0.45} /><Tor a={a * 0.45} t={a * 0.13} rot={[0.7, 0.3, 0]} c="#1a8ae0" r={0.2} /><Tor a={a * 0.45} t={a * 0.1} rot={[-0.8, 1.2, 0]} c="#ffb02a" r={0.2} /><Ball a={a * 0.14} p={[-a * 0.4, a * 0.45, a * 0.75]} basic c="#ffffff" ei={2} /></group>;

/* ---- airliner ---- */
const white = {c: '#eef1f5', r: 0.24, m: 0.15, coat: 0.8};
export const Airliner: React.FC<{p: V3; r?: V3; s?: number; f: number; smoke?: boolean; gear?: boolean}> = ({p, r, s = 1, f, smoke, gear}) => <group position={p} rotation={r} scale={s}>
  <Lathe k="fus" pr={[[-1.55, 0.015], [-1.42, 0.05], [-1.1, 0.13], [-0.7, 0.19], [-0.2, 0.2], [0.85, 0.2], [1.1, 0.185], [1.3, 0.13], [1.42, 0.07], [1.47, 0.001]]} {...white} />
  <Lathe k="belly" pr={[[-0.6, 0.08], [-0.3, 0.14], [0.5, 0.14], [0.8, 0.07]]} p={[0, -0.075, 0]} c="#c3cad6" r={0.3} m={0.4} />
  {[-1, 1].map((q) => <group key={q}>
    {[...Array(34)].map((_, i) => <Box key={i} d={[0.026, 0.038, 0.01]} e={0.012} p={[-0.75 + i * 0.05, 0.045, q * 0.195]} c="#10202f" r={0.08} m={0.7} />)}
    <Box d={[1.75, 0.014, 0.008]} p={[0.12, 0.002, q * 0.199]} c="#c0271f" r={0.3} coat={0.8} />
    {[-0.82, 1.0].map((x) => <Box key={x} d={[0.07, 0.13, 0.008]} e={0.01} p={[x, 0.01, q * 0.197]} c="#aab2bf" r={0.4} />)}
    {[0, 1, 2].map((i) => <Box key={i} d={[0.05 - i * 0.006, 0.042, 0.01]} p={[1.17 + i * 0.05, 0.085 - i * 0.008, q * (0.163 - i * 0.022)]} rot={[0, q * (0.4 + i * 0.12), 0]} c="#0c1826" r={0.05} m={0.8} />)}
    <group rotation={[q * (P / 2 - 0.09), 0, 0]} position={[0, -0.07, q * 0.15]}>
      <Ext k="wing" t={0.028} bev={0.012} pts={[[0.42, 0], [-0.3, 1.45], [-0.5, 1.45], [-0.3, 0.55], [-0.28, 0]]} c="#cfd5df" r={0.3} m={0.55} />
      <Ext k="tip" t={0.012} bev={0.004} pts={[[-0.3, 1.45], [-0.5, 1.45], [-0.6, 1.5], [-0.48, 1.52]]} c="#c0271f" r={0.3} />
    </group>
    {[0.0, 0.38, 0.72].map((u, i) => <Ball key={i} a={0.035 - i * 0.006} s={[4, 0.6, 0.6]} p={[-0.2 - u * 0.33, -0.09 + u * 0.05, q * (0.45 + u * 0.6)]} c="#b9c0cc" m={0.6} r={0.35} />)}
    <group position={[0.16, -0.24, q * 0.55]}>
      <Lathe k="nac" pr={[[-0.24, 0.065], [-0.12, 0.11], [0.12, 0.125], [0.22, 0.118], [0.25, 0.1]]} {...white} />
      <Tor a={0.102} t={0.017} p={[0.245, 0, 0]} rot={[0, P / 2, 0]} c="#d5dbe6" m={1} r={0.15} />
      <Cyl a={0.09} h={0.01} p={[0.21, 0, 0]} rot={[0, 0, P / 2]} c="#0a0d12" r={0.6} />
      <group position={[0.225, 0, 0]} rotation={[f * 0.12, 0, 0]}>{[...Array(14)].map((_, i) => <group key={i} rotation={[(i / 14) * P * 2, 0, 0]}><Box d={[0.012, 0.082, 0.02]} p={[0, 0.05, 0]} rot={[0, 0.5, 0]} c="#8b93a2" m={1} r={0.3} /></group>)}<Lathe k="spin" pr={[[0, 0.03], [0.055, 0.001]]} c="#e8ecf2" m={0.6} /></group>
      <Box d={[0.2, 0.09, 0.03]} p={[-0.04, 0.12, 0]} {...white} />
      {smoke && [...Array(14)].map((_, i) => { const u = (f * 0.022 + i / 14) % 1; return <Puff key={i} p={[-0.3 - u * 1.5, u * u * 0.35 + (hash(i, 3) - 0.5) * 0.08, 0]} w={0.12 + u * 0.45} c="#4a4f58" o={0.55 * (1 - u)} />; })}
    </group>
    <group rotation={[q * (P / 2), 0, 0]} position={[-1.15, 0.05, q * 0.08]}><Ext k="stab" t={0.018} bev={0.006} pts={[[0.14, 0], [-0.22, 0.55], [-0.34, 0.55], [-0.2, 0]]} c="#cfd5df" r={0.3} m={0.5} /></group>
  </group>)}
  <Ext k="fin" t={0.03} bev={0.01} pts={[[-0.72, 0.12], [-1.28, 0.72], [-1.5, 0.72], [-1.36, 0.08]]} c="#c0271f" r={0.25} coat={0.8} />
  {gear && [[0.95, 0], [-0.1, 0.2], [-0.1, -0.2]].map(([x, z]) => <group key={x + '' + z} position={[x, -0.3, z]}><Cyl a={0.016} h={0.2} c="#9aa2b0" m={1} />{[-0.04, 0.04].map((w) => <Cyl key={w} a={0.055} h={0.04} p={[0, -0.1, w]} rot={[P / 2, 0, 0]} c="#14161a" r={0.8} />)}</group>)}
</group>;
export const Sky: React.FC<{f: number; v?: number}> = ({f, v = 0.012}) => <><Backdrop map={skyTex('day', [[0, '#1c4f9e'], [0.45, '#6aa8e4'], [0.72, '#cfe6fa'], [1, '#e9eef0']])} z={-9} w={18} h={17} />{[...Array(11)].map((_, i) => <Cloud key={i} seed={i} s={0.55 + hash(i, 6) * 0.9} p={[5 - ((f * v * (0.6 + hash(i, 2)) + hash(i, 1) * 10) % 10), -0.3 + hash(i, 3) * 4.6, -2.5 - hash(i, 4) * 4]} o={0.42} />)}</>;
export const Land: React.FC<{f: number; y: number; v?: number}> = ({f, y, v = 0}) => <group position={[0, y, -3]}><mesh rotation={[-P / 2, 0, 0]} position={[0, 0, (f * v) % 4]} receiveShadow><planeGeometry args={[30, 26]} /><meshStandardMaterial map={fieldTex()} roughness={0.95} /></mesh>{[...Array(60)].map((_, i) => <Ball key={i} n={10} a={0.05 + hash(i, 8) * 0.07} s={[1, 0.8, 1]} p={[(hash(i, 1) - 0.5) * 7, 0.05, (hash(i, 2) - 0.5) * 8]} c="#2f5a28" r={0.95} />)}</group>;
export const Runway: React.FC = () => <group><mesh rotation={[-P / 2, 0, 0]} position={[0, 0.01, -3]} receiveShadow><planeGeometry args={[1.7, 14]} /><meshStandardMaterial map={asphaltTex()} roughness={0.85} /></mesh>{[...Array(14)].map((_, i) => <Box key={i} d={[0.06, 0.006, 0.42]} p={[0, 0.02, 2 - i * 0.8]} c="#e8e8e0" />)}{[-0.6, -0.45, -0.3, 0.3, 0.45, 0.6].map((x) => <Box key={x} d={[0.08, 0.006, 0.7]} p={[x, 0.02, 1.3]} c="#e8e8e0" />)}{[...Array(18)].map((_, i) => [-0.9, 0.9].map((x) => <Ball key={x + '-' + i} n={8} a={0.025} p={[x, 0.04, 2 - i * 0.6]} basic c="#ffd25a" ei={3} />))}</group>;
export const City: React.FC = () => <>{[-1, 1].map((q) => [...Array(22)].map((_, i) => { const w = 0.4 + hash(q, i, 1) * 0.35, h = 0.7 + hash(q, i, 2) * 2.2; return <mesh key={q + '-' + i} position={[q * (2.1 + (i % 3) * 0.6 + hash(q, i, 3) * 0.3), h / 2, -1.5 - Math.floor(i / 3) * 1.05]} castShadow receiveShadow><boxGeometry args={[w, h, w]} /><meshStandardMaterial map={windowsTex(i)} roughness={0.35} metalness={0.35} /></mesh>; }))}</>;
export const Water: React.FC<{f: number}> = ({f}) => <><mesh rotation={[-P / 2, 0, 0]} position={[0, 0, -3]} receiveShadow><planeGeometry args={[30, 24]} /><meshStandardMaterial color="#1c5470" roughness={0.08} metalness={0.75} /></mesh>{[...Array(140)].map((_, i) => <Box key={i} d={[0.08 + hash(i, 4) * 0.25, 0.006, 0.016]} p={[(hash(i, 1) - 0.5) * 5 + Math.sin(f * 0.03 + i) * 0.04, 0.008, 2 - hash(i, 2) * 8]} c="#bfe6f4" r={0.1} o={0.45} />)}</>;

/* ---- battery cutaway and car ---- */
export const Cell: React.FC<{f: number; side: number; lost?: number; hot?: boolean}> = ({f, side, lost = 0, hot}) => <group position={[0, 1.8, 0]} rotation={[0.08, -0.22, 0]}>
  <Box d={[0.07, 2, 1]} p={[-1.04, 0, 0]} c="#c67a42" m={1} r={0.28} />
  <Box d={[0.07, 2, 1]} p={[1.04, 0, 0]} c="#cfd4dc" m={1} r={0.3} />
  {[...Array(11)].map((_, i) => <group key={i} position={[-0.8, -0.9 + i * 0.18, 0]}><Box d={[0.4, 0.035, 0.96]} e={0.008} c="#2b2f36" r={0.45} m={0.6} />{[...Array(5)].map((_, k) => <Cyl key={k} a={0.026} h={0.04} n={6} p={[-0.14 + k * 0.07, 0.022, 0.42]} c="#4a505a" m={0.7} />)}</group>)}
  {[...Array(7)].map((_, i) => <group key={i} position={[0.8, -0.84 + i * 0.28, 0]}><Box d={[0.4, 0.05, 0.96]} e={0.01} c="#3f5f8a" r={0.35} m={0.7} />{[...Array(5)].map((_, k) => <Ball key={k} n={14} a={0.038} p={[-0.14 + k * 0.07, 0.055, 0.42]} c="#c0364a" r={0.3} m={0.3} />)}</group>)}
  {[...Array(10)].map((_, i) => <Box key={i} d={[0.02, 0.11, 0.98]} p={[0, -0.9 + i * 0.2, 0]} c="#e8f0f8" o={0.3} r={0.3} />)}
  <Box d={[2.2, 0.06, 1.08]} p={[0, -1.05, 0]} c="#6a717e" m={1} r={0.35} />
  <Box d={[2.2, 2.14, 0.05]} p={[0, 0, -0.56]} c="#5a616e" m={1} r={0.4} />
  {[...Array(30)].map((_, i) => { const t = Math.min(1, Math.max(0, (side - (i % 10) / 18) / 0.45)), k = t * t * (3 - 2 * t), dead = i < lost, x = dead ? -0.56 : -0.56 + 1.12 * k + Math.sin(f * 0.19 + i) * 0.035, y = -0.82 + Math.floor(i / 3) * 0.18 + Math.sin(f * 0.14 + i * 2) * 0.022, z = 0.28 + (i % 3) * 0.09; return <group key={i} position={[x, y, z]}><Ball a={0.05} n={20} c={dead ? '#3a3f49' : hot ? '#ff7a3a' : '#7affe0'} r={0.25} em={dead ? undefined : hot ? '#ff4a10' : '#18d8b0'} ei={1.8} />{!dead && <Puff p={[0, 0, 0.03]} w={0.24} c={hot ? '#ff5a10' : '#2affd0'} o={0.4} add />}</group>; })}
</group>;
export const Car: React.FC<{p: V3; s?: number}> = ({p, s = 1}) => <group position={p} scale={s}>
  <Ext k="body" t={0.92} bev={0.09} pts={[[-1.3, 0.28], [-1.28, 0.62], [-0.85, 0.7], [-0.45, 1.08], [0.38, 1.1], [0.78, 0.72], [1.24, 0.6], [1.33, 0.36], [1.25, 0.26], [0.95, 0.26], [0.9, 0.44], [0.75, 0.55], [0.6, 0.44], [0.55, 0.26], [-0.55, 0.26], [-0.6, 0.44], [-0.75, 0.55], [-0.9, 0.44], [-0.95, 0.26]]} c="#9a1420" r={0.22} m={0.6} coat={1} />
  {[-1, 1].map((q) => <group key={q}>
    <Ext k={'glassA'} t={0.02} bev={0.004} pts={[[-0.72, 0.7], [-0.4, 1.01], [-0.05, 1.02], [-0.05, 0.71]]} p={[0, 0, q * 0.56]} c="#152433" r={0.04} m={0.9} />
    <Ext k={'glassB'} t={0.02} bev={0.004} pts={[[0.03, 0.71], [0.03, 1.02], [0.34, 1.02], [0.64, 0.72]]} p={[0, 0, q * 0.56]} c="#152433" r={0.04} m={0.9} />
    {[-0.75, 0.75].map((x) => <group key={x} position={[x, 0.27, q * 0.49]}><Tor a={0.19} t={0.085} c="#111215" r={0.85} /><Cyl a={0.14} h={0.12} rot={[P / 2, 0, 0]} c="#c6ccd8" m={1} r={0.2} />{[0, 1, 2, 3, 4].map((i) => <Box key={i} d={[0.035, 0.24, 0.03]} p={[0, 0, q * 0.066]} rot={[0, 0, (i / 5) * P]} c="#8d95a4" m={1} r={0.25} />)}<Cyl a={0.035} h={0.16} rot={[P / 2, 0, 0]} c="#2a2e36" m={1} /></group>)}
    <Box d={[0.1, 0.09, 0.05]} p={[1.3, 0.5, q * 0.33]} basic c="#fff6d8" ei={1.4} />
    <Box d={[0.06, 0.09, 0.05]} p={[-1.33, 0.55, q * 0.33]} basic c="#ff2a1a" ei={1.6} />
    <Box d={[0.14, 0.08, 0.1]} p={[0.55, 0.78, q * 0.63]} c="#9a1420" m={0.6} r={0.25} coat={1} />
    <Box d={[0.12, 0.022, 0.02]} p={[-0.22, 0.63, q * 0.565]} c="#d8dde6" m={1} r={0.2} />
  </group>)}
</group>;
export {Terrain};
