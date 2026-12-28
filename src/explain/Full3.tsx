/** "you now have a car, but..." - an object assembled one part per sentence */
import React from 'react';
import * as THREE from 'three';
import {interpolate} from 'remotion';
import type {V3} from '../kit';
import {FONT} from '../kit';
import {mk, type Shot} from './Full';
import {Box, Cyl, Ball, Tor, Ext, Path, Lathe, Puff, Cloud, Backdrop, Mesh, M, hash, paint, rr, txt, skyTex, fieldTex, asphaltTex} from './real';
import {Phone} from './models';
import carT from '../ex-bcar/timeline.json';
import planeT from '../ex-bplane/timeline.json';
import houseT from '../ex-bhouse/timeline.json';
import phoneT from '../ex-bphone/timeline.json';

const P = Math.PI;
type Has = (k: number) => number;
/** part that drops in and settles when its sentence starts */
export const In: React.FC<{t: number; from?: V3; children: React.ReactNode}> = ({t, from = [0, 1.2, 0], children}) => { if (t <= 0) return null; const k = Math.min(1, t / 16), e = 1 + 2.4 * (k - 1) ** 3 + 1.4 * (k - 1) ** 2, s = 0.4 + 0.6 * e; return <group position={[from[0] * (1 - e), from[1] * (1 - e), from[2] * (1 - e)]} scale={[s, s, s]}>{children}</group>; };
export const Ground: React.FC<{map: THREE.Texture}> = ({map}) => <mesh rotation={[-P / 2, 0, 0]} receiveShadow><circleGeometry args={[9, 64]} /><meshStandardMaterial map={map} roughness={0.9} /></mesh>;

export const Wheel: React.FC<{p: V3; spin: number}> = ({p, spin}) => <group position={p}><group rotation={[0, 0, spin]}><Tor a={0.25} t={0.1} c="#14161a" r={0.85} /><Cyl a={0.17} h={0.14} rot={[P / 2, 0, 0]} c="#c6ccd8" m={1} r={0.2} />{[0, 1, 2, 3, 4].map((i) => <Box key={i} d={[0.04, 0.3, 0.17]} rot={[0, 0, (i / 5) * P]} c="#8d95a4" m={1} r={0.25} />)}<Cyl a={0.05} h={0.2} rot={[P / 2, 0, 0]} c="#2a2e36" m={1} /></group></group>;
const woodBox = (p: V3, d: V3) => <Box p={p} d={d} e={0.03} c="#a8703c" r={0.7} />;
const Gear: React.FC<{p: V3; a: number; n: number; rot: number; c: string}> = ({p, a, n, rot, c}) => <group position={p} rotation={[0, 0, rot]}><Cyl a={a} h={0.09} rot={[P / 2, 0, 0]} c={c} m={1} r={0.3} />{[...Array(n)].map((_, i) => <Box key={i} d={[0.06, 0.08, 0.09]} p={[Math.cos((i / n) * P * 2) * (a + 0.02), Math.sin((i / n) * P * 2) * (a + 0.02), 0]} rot={[0, 0, (i / n) * P * 2]} c={c} m={1} r={0.3} />)}<Cyl a={a * 0.28} h={0.13} rot={[P / 2, 0, 0]} c="#14161a" /></group>;
const Spring: React.FC<{p: V3}> = ({p}) => <group position={p}>{[0, 1, 2, 3, 4].map((i) => <Tor key={i} a={0.09} t={0.022} p={[0, i * 0.05, 0]} rot={[P / 2, 0, 0]} c="#ffb020" m={0.8} r={0.3} />)}</group>;

export const CarBuild: React.FC<{has: Has; f: number}> = ({has, f}) => { const roll = has(3) > 0 ? f * 0.25 : f * 0.04, bob = has(5) > 0 ? Math.sin(f * 0.22) * 0.015 : 0;
  return <group position={[0, 0, 0]}>
    {[-0.8, 0.8].map((x) => [-0.6, 0.6].map((z) => <Wheel key={x + '' + z} p={[x, 0.35, z]} spin={-roll} />))}
    <group position={[0, bob, 0]}>
      {woodBox([0, 0.6, 0], [2.1, 0.24, 1.0])}
      <In t={has(1)}>{woodBox([-0.35, 0.86, 0], [0.55, 0.28, 0.6])}</In>
      <In t={has(2)}><group position={[0.35, 1.15, 0]} rotation={[0, 0, 0.6]}><Cyl a={0.025} h={0.6} p={[0, -0.25, 0]} c="#9aa2b0" m={1} /><group rotation={[0, P / 2, 0]} position={[0, 0.06, 0]}><group rotation={[0, 0, Math.sin(f * 0.09) * 0.8]}><Tor a={0.2} t={0.03} c="#14161a" r={0.5} />{[0, 2, 4].map((i) => <Box key={i} d={[0.024, 0.2, 0.024]} p={[Math.sin((i / 6) * P * 2) * 0.1, Math.cos((i / 6) * P * 2) * 0.1, 0]} rot={[0, 0, -(i / 6) * P * 2]} c="#9aa2b0" m={1} />)}</group></group></group></In>
      <In t={has(3)} from={[1.4, 1, 0]}><group position={[0.82, 0.95, 0]}><Box d={[0.5, 0.42, 0.62]} e={0.07} c="#4a515e" m={1} r={0.35} />{[-0.18, 0, 0.18].map((z) => <Cyl key={z} a={0.07} h={0.18} p={[0, 0.3 + Math.abs(Math.sin(f * 0.9 + z * 9)) * 0.04, z]} c="#c9d0da" m={1} r={0.2} />)}<Path k="exh" pts={[[0, -0.1, 0.34], [-0.6, -0.4, 0.45], [-1.9, -0.4, 0.45]]} a={0.05} c="#8d97a8" m={1} r={0.3} />{[0, 1, 2, 3].map((i) => { const q = (f * 0.05 + i / 4) % 1; return <Puff key={i} p={[-1.95 - q * 0.8, -0.4 + q * 0.3, 0.45]} w={0.12 + q * 0.4} c="#9aa0aa" o={0.45 * (1 - q)} />; })}</group></In>
      <In t={has(4)} from={[0, 0, 1.6]}>{[-0.8, 0.8].map((x) => <group key={x} position={[x, 0.35 - bob, 0.74]}><Cyl a={0.16} h={0.03} rot={[P / 2, 0, 0]} c="#c9d0da" m={1} r={0.15} /><Box d={[0.12, 0.2, 0.09]} p={[0.12, 0.08, 0.02]} c="#d8261c" r={0.3} coat={0.8} /></group>)}</In>
      <In t={has(5)} from={[0, -0.6, 1.2]}>{[-0.8, 0.8].map((x) => <Spring key={x} p={[x, 0.45, 0.46]} />)}</In>
      <In t={has(6)} from={[0, 0.4, 1.8]}><group position={[0.15, (has(8) > 0.5 ? 0.72 : 0.95), (has(8) > 0.5 ? 0.1 : 0.56)]}><Gear p={[0, 0, 0]} a={0.17} n={12} rot={f * 0.08} c="#e8b430" /><Gear p={[0.32, 0.02, 0]} a={0.11} n={8} rot={-f * 0.125} c="#c9d0da" /></group></In>
      <In t={has(7)}><group position={[0.46, 1.38, 0]} rotation={[0, 0, 0.42]}><Box d={[0.03, 0.55, 0.95]} c="#bfe4ff" o={0.32} r={0.03} m={0.5} />{[-0.49, 0.49].map((z) => <Box key={z} d={[0.05, 0.62, 0.05]} p={[0, 0, z]} c="#14161a" />)}<Box d={[0.05, 0.05, 1.0]} p={[0, 0.3, 0]} c="#14161a" /></group></In>
      <In t={has(8)} from={[0, 2, 0]}><Box d={[1.25, 0.09, 1.08]} e={0.04} p={[-0.32, 2.0, 0]} c="#9a1420" r={0.22} m={0.6} coat={1} />{[-0.9, 0.26].map((x) => [-0.5, 0.5].map((z) => <Box key={x + '' + z} d={[0.07, 1.28, 0.07]} p={[x, 1.36, z]} c="#9a1420" m={0.6} r={0.22} coat={1} />))}<Box d={[1.15, 0.5, 0.05]} p={[-0.32, 0.98, 0.53]} c="#9a1420" r={0.22} m={0.6} coat={1} /><Box d={[0.16, 0.035, 0.03]} p={[-0.05, 1.1, 0.57]} c="#d8dde6" m={1} r={0.2} /></In>
      <In t={has(9)} from={[1.6, 0, 0]}>{[-0.32, 0.32].map((z) => <group key={z} position={[1.1, 0.68, z]}><Ball a={0.09} basic c="#fff6d0" ei={3} /><mesh position={[0.9, -0.1, 0]} rotation={[0, 0, P / 2 - 0.11]} material={M({basic: true, add: true, c: '#ffe9a0', o: 0.13, side: THREE.DoubleSide})}><coneGeometry args={[0.45, 1.8, 24, 1, true]} /></mesh></group>)}</In>
    </group>
  </group>; };

export const PlaneBuild: React.FC<{has: Has; f: number; solo?: boolean}> = ({has, f, solo = true}) => { const curve = has(2) > 0, jet = has(10) > 0;
  return <group position={[0, 1.15, 0]} rotation={[Math.sin(f * 0.05) * 0.06, 0, Math.sin(f * 0.07) * 0.04]}>
    {!jet && (curve ? <In t={has(2)} from={[0, 0, 0]}><group><Ext k="airfoil" t={2.6} bev={0.01} pts={[[-0.45, 0], [-0.2, -0.02], [0.1, -0.03], [0.4, -0.06], [0.45, -0.1], [0.36, -0.14], [0.05, -0.12], [-0.45, 0]]} c="#e8c050" r={0.35} coat={0.5} /></group></In> : woodBox([0, 0.05, 0], [0.9, 0.07, 2.4]))}
    <In t={has(3)} from={[-1.6, 0, 0]}>{!jet && <><Box d={[1.3, 0.1, 0.12]} p={[-1.0, 0.02, 0]} c="#a8703c" r={0.7} /><Box d={[0.32, 0.05, 1.0]} p={[-1.65, 0.05, 0]} c="#e8c050" r={0.35} /><Ext k="bfin" t={0.05} pts={[[-1.45, 0.05], [-1.7, 0.6], [-1.85, 0.6], [-1.8, 0.05]]} c="#c0271f" /></>}</In>
    <In t={has(4)} from={[1.6, 0, 0]}>{!jet && <group position={[0.72, 0.05, 0]}><Cyl a={0.09} h={0.2} rot={[0, 0, P / 2]} c="#c9d0da" m={1} r={0.2} /><group rotation={[f * (has(5) > 0 ? 0.9 : 0.12), 0, 0]} position={[0.14, 0, 0]}>{[0, 1].map((i) => <Box key={i} d={[0.04, 1.1, 0.13]} rot={[i * P / 2, 0, 0]} e={0.02} c="#5a3a20" r={0.5} />)}</group></group>}</In>
    <In t={has(5)} from={[0, -1.2, 0]}>{!jet && <group position={[0.45, 0.02, 0]}><Box d={[0.38, 0.3, 0.38]} e={0.06} c="#4a515e" m={1} r={0.35} />{[-0.12, 0.12].map((z) => <Cyl key={z} a={0.06} h={0.16} p={[0, 0.2, z]} c="#c9d0da" m={1} r={0.2} />)}</group>}</In>
    <In t={has(6)} from={[-1, 0, 0]}>{!jet && [-0.9, 0.9].map((z, i) => <group key={z} position={[-0.47, -0.01, z]} rotation={[0, 0, Math.sin(f * 0.14 + i * P) * 0.5]}><Box d={[0.2, 0.035, 0.7]} p={[-0.1, 0, 0]} c="#c0271f" r={0.3} coat={0.6} /></group>)}</In>
    <In t={has(7)} from={[0, -1, 0]}>{!jet && [[0.25, -0.5], [0.25, 0.5], [-1.55, 0]].map(([x, z]) => <group key={x + '' + z} position={[x, -0.52, z]}><Cyl a={0.022} h={0.5} p={[0, 0.25, 0]} c="#9aa2b0" m={1} /><group scale={x < 0 ? 0.35 : 0.55}><Wheel p={[0, 0, 0]} spin={-f * 0.1} /></group></group>)}</In>
    <In t={has(8)} from={[0, 1.4, 0]}>{!jet && <><Lathe k="cab" pr={[[-0.9, 0.08], [-0.4, 0.28], [0.3, 0.3], [0.55, 0.18]]} c="#c0271f" r={0.25} coat={0.8} p={[0, 0.1, 0]} /><Ball a={0.22} s={[1.5, 0.8, 0.95]} p={[0.05, 0.34, 0]} c="#9fd0f4" o={0.55} r={0.03} m={0.6} /></>}</In>
    <In t={has(9)} from={[-2, 0, 0]}>{!jet && <><Lathe k="long" pr={[[-1.75, 0.04], [-1.2, 0.2], [-0.5, 0.28], [0.45, 0.28], [0.6, 0.17]]} c="#eef1f5" r={0.24} coat={0.8} p={[0, 0.08, 0]} />{[-1, -0.75, -0.5, -0.25, 0, 0.25].map((x) => <Box key={x} d={[0.11, 0.1, 0.02]} e={0.03} p={[x, 0.17, 0.285]} c="#14304a" m={0.9} r={0.05} />)}</>}</In>
    <In t={has(10)} from={[-4, 0.4, 0]}>{jet && <group><Lathe k="jetf" pr={[[-1.55, 0.02], [-1.1, 0.14], [-0.6, 0.23], [0.9, 0.24], [1.3, 0.15], [1.5, 0.001]]} c="#eef1f5" r={0.22} m={0.2} coat={0.9} />{[...Array(24)].map((_, i) => <Box key={i} d={[0.035, 0.05, 0.01]} p={[-0.75 + i * 0.075, 0.06, 0.238]} c="#10202f" m={0.8} r={0.06} />)}{[-1, 1].map((q) => <group key={q}><group rotation={[q * (P / 2 - 0.1), 0, 0]} position={[0, -0.08, q * 0.18]}><Ext k="jwing" t={0.035} pts={[[0.5, 0], [-0.35, 1.6], [-0.6, 1.6], [-0.35, 0]]} c="#cfd5df" m={0.6} r={0.28} /></group><Cyl a={0.13} h={0.5} p={[0.2, -0.3, q * 0.66]} rot={[0, 0, P / 2]} c="#eef1f5" r={0.2} coat={0.8} /><Tor a={0.11} t={0.02} p={[0.46, -0.3, q * 0.66]} rot={[0, P / 2, 0]} c="#d5dbe6" m={1} r={0.15} /></group>)}<Ext k="jfin" t={0.035} pts={[[-0.75, 0.15], [-1.35, 0.85], [-1.6, 0.85], [-1.45, 0.1]]} c="#c0271f" coat={0.8} /></group>}</In>
    {!jet && solo && <group>{has(8) <= 0 && <group position={[0.05, 0.12, 0]}><Ball a={0.14} p={[0, 0.55, 0]} c="#ffd3a6" r={0.6} /><Ball a={0.155} p={[0, 0.62, 0]} s={[1, 0.75, 1]} c="#ffd21f" r={0.5} /><Cyl a={0.14} b={0.12} h={0.36} p={[0, 0.24, 0]} c="#ff8a2a" r={0.7} />{[-0.05, 0.05].map((z) => <Ball key={z} a={0.02} p={[0.13, 0.57, z]} basic c="#14161c" />)}</group>}</group>}
  </group>; };

const Person: React.FC<{p: V3}> = ({p}) => <group position={p}><Ball a={0.17} p={[0, 1.02, 0]} c="#ffd3a6" r={0.6} /><Ball a={0.188} p={[0, 1.1, 0]} s={[1, 0.75, 1]} c="#ffd21f" r={0.5} />{[-0.06, 0.06].map((x) => <Ball key={x} a={0.023} p={[x, 1.02, 0.163]} basic c="#14161c" />)}<Cyl a={0.17} b={0.14} h={0.5} p={[0, 0.6, 0]} c="#ff8a2a" r={0.7} />{[-0.08, 0.08].map((x) => <Cyl key={x} a={0.06} h={0.34} p={[x, 0.17, 0]} c="#3a4a78" r={0.8} />)}</group>;
export const HouseBuild: React.FC<{has: Has; f: number; solo?: boolean; front?: number; drop?: number}> = ({has, f, solo = true, front = 1, drop = 0}) => { const tilt = has(6) > 0, fire = has(8) > 0;
  return <group>
    {solo && has(2) <= 0 && <Person p={[0, 0, 0]} />}
    {!tilt && <group position={[0, 1.55 - drop, 0]} rotation={[0, 0, has(2) > 0 ? 0 : Math.sin(f * 0.11) * 0.05]}><Box d={[1.7, 0.07, 1.5]} e={0.03} c="#c0433a" r={0.95} />{[-0.6, -0.2, 0.2, 0.6].map((x) => <Box key={x} d={[0.12, 0.075, 1.5]} p={[x, 0, 0]} c="#e8d8b0" r={0.95} />)}{solo && has(2) <= 0 && [-0.6, 0.6].map((x) => <Cyl key={x} a={0.05} h={0.5} p={[x * 0.55, -0.3, 0]} rot={[0, 0, -x * 1.5]} c="#ff8a2a" />)}</group>}
    <In t={has(2)}>{[-0.8, 0.8].map((x) => [-0.7, 0.7].map((z) => <Cyl key={x + '' + z} a={0.055} h={1.55} p={[x, 0.78, z]} c="#8a5a30" r={0.75} />))}</In>
    <In t={has(3)} from={[0, 2.2, 0]}>{[-0.8, 0.8].map((x) => <Box key={x} d={[0.08, 1.5, 1.46]} p={[x, 0.76, 0]} c="#e8dcc0" r={0.85} />)}<Box d={[1.55, 1.5, 0.08]} p={[0, 0.76, -0.7]} c="#e8dcc0" r={0.85} />{has(4) <= 0 && <Box d={[1.55, 1.5, 0.08]} p={[0, 0.76, 0.7]} c="#e8dcc0" r={0.85} o={front} />}</In>
    {has(4) > 0 && <><Box d={[0.55, 1.5, 0.08]} p={[-0.52, 0.76, 0.7]} c="#e8dcc0" r={0.85} /><Box d={[0.55, 1.5, 0.08]} p={[0.52, 0.76, 0.7]} c="#e8dcc0" r={0.85} /><Box d={[0.5, 0.4, 0.08]} p={[0, 1.31, 0.7]} c="#e8dcc0" r={0.85} /></>}
    <In t={has(4)} from={[0, 0, 1.5]}><group position={[-0.23, 0, 0.72]} rotation={[0, -Math.min(1, Math.max(0, (has(4) - 26) / 20)) * 0.9, 0]}><Box d={[0.46, 1.08, 0.06]} p={[0.23, 0.55, 0]} c="#7a3a1a" r={0.5} coat={0.5} /><Ball a={0.035} p={[0.38, 0.55, 0.05]} c="#e8b430" m={1} r={0.2} /></group></In>
    <In t={has(5)} from={[0, 0, 1.8]}>{[-0.54, 0.54].map((x) => <group key={x} position={[x, 0.95, 0.75]}><Box d={[0.34, 0.4, 0.04]} c="#f4f6fb" /><Box d={[0.27, 0.33, 0.02]} p={[0, 0, 0.02]} basic c={fire ? '#ffc860' : '#8fc8ff'} ei={fire ? 1.6 : 0.8} /><Box d={[0.02, 0.33, 0.02]} p={[0, 0, 0.035]} c="#f4f6fb" /><Box d={[0.27, 0.02, 0.02]} p={[0, 0, 0.035]} c="#f4f6fb" /></group>)}</In>
    <In t={has(6)} from={[0, 2, 0]}>{[-1, 1].map((q) => <group key={q} position={[q * 0.47, 1.87, 0]} rotation={[0, 0, -q * 0.62]}><Box d={[1.18, 0.09, 1.7]} c="#9a3a2a" r={0.7} />{[-0.4, -0.13, 0.14, 0.41].map((x) => <Box key={x} d={[0.025, 0.1, 1.71]} p={[x, 0.008, 0]} c="#6a2418" r={0.7} />)}</group>)}{[0.68, -0.68].map((z) => <Ext key={z} k="gable" t={0.07} pts={[[-0.82, 1.5], [0.82, 1.5], [0, 2.1]]} p={[0, 0, z]} c="#e8dcc0" r={0.85} />)}</In>
    <In t={has(7)} from={[0, -0.8, 0]}><Box d={[2.0, 0.16, 1.8]} p={[0, 0.02, 0]} c="#8d929c" r={0.9} /></In>
    <In t={has(8)} from={[0, 0, 2]}><group position={[0.56, 0.1, 0.95]}><Box d={[0.55, 0.5, 0.25]} p={[0, 0.22, 0]} c="#8a4a3a" r={0.9} /><Box d={[0.36, 0.3, 0.02]} p={[0, 0.18, 0.13]} c="#14100e" />{[0, 1, 2, 3, 4].map((i) => { const q = (f * 0.07 + i / 5) % 1; return <Puff key={i} p={[(hash(i, 2) - 0.5) * 0.2, 0.08 + q * 0.3, 0.18]} w={0.2 * (1 - q) + 0.05} c={i % 2 ? '#ff6a10' : '#ffd23f'} o={0.9 * (1 - q)} add />; })}</group></In>
    <In t={has(9)} from={[0, 1.6, 0]}><Box d={[0.26, 0.75, 0.26]} p={[0.52, 2.2, -0.2]} c="#8a4a3a" r={0.9} />{[0, 1, 2, 3, 4].map((i) => { const q = (f * 0.025 + i / 5) % 1; return <Puff key={i} p={[0.52 + q * 0.35, 2.62 + q * 0.9, -0.2]} w={0.16 + q * 0.45} c="#c8ccd4" o={0.6 * (1 - q)} />; })}</In>
    <In t={has(10)} from={[0, 0, 2.5]}><Box d={[0.55, 0.03, 0.9]} p={[0, 0.02, 1.35]} c="#c9b89a" r={0.9} />{[-1.35, 1.35].map((x) => <group key={x} position={[x, 0, 0.45]}><Cyl a={0.05} h={0.4} p={[0, 0.2, 0]} c="#6a4028" /><Ball a={0.26} p={[0, 0.58, 0]} c="#3f8a3a" r={0.9} /></group>)}<Path k="wire" pts={[[-2.4, 2.4, -0.5], [-1.5, 1.95, -0.4], [-0.82, 1.5, -0.3]]} a={0.012} c="#14161a" /></In>
    {solo && has(10) > 0 && <Person p={[-0.6, 0, 1.45]} />}
  </group>; };

export const Cup: React.FC<{p: V3; q: number}> = ({p, q}) => <group position={p} rotation={[0, 0, q * P / 2]}><Cyl a={0.19} b={0.27} h={0.45} c="#e8e4da" r={0.6} open side={THREE.DoubleSide} /><Cyl a={0.19} h={0.02} p={[0, -0.22, 0]} c="#d8d2c4" />{[-0.05, 0.1].map((y) => <Tor key={y} a={0.215 + y * 0.18} t={0.012} p={[0, y, 0]} rot={[P / 2, 0, 0]} c="#c0433a" />)}</group>;
export const Tower: React.FC<{p: V3; s?: number; f: number}> = ({p, s = 1, f}) => <group position={p} scale={s}>{[-1, 1].map((q) => <Cyl key={q} a={0.025} h={1.8} p={[q * 0.13, 0.9, 0]} rot={[0, 0, q * 0.085]} c="#aab2c0" m={1} />)}{[0.3, 0.6, 0.9, 1.2, 1.5].map((y) => <Box key={y} d={[0.34 - y * 0.12, 0.022, 0.022]} p={[0, y, 0]} c="#aab2c0" m={1} />)}<Ball a={0.06} p={[0, 1.86, 0]} basic c="#ff4a4a" ei={2} />{[0, 1].map((k) => { const q = (f * 0.025 + k * 0.5) % 1; return <Tor key={k} a={0.1 + q * 0.6} t={0.008 * (1 - q) + 0.001} p={[0, 1.8, 0]} basic c="#6affe0" ei={2.4} />; })}</group>;
export const touchUI = (touch: boolean) => (g: CanvasRenderingContext2D) => { rr(g, 0, 0, 540, 1140, 64, '#1a2350'); txt(g, '9:41', 270, 150, 90, '#fff'); for (let i = 0; i < 16; i++) rr(g, 45 + (i % 4) * 118, 270 + Math.floor(i / 4) * 130, 92, 92, 26, ['#ff8a4a', '#4a9aff', '#3fc86a', '#b46aff', '#ffcc3a', '#ff5a7a', '#2ac8c8', '#8d97a8'][i % 8]); if (!touch) { rr(g, 40, 830, 460, 280, 24, '#0c1020'); for (let i = 0; i < 12; i++) rr(g, 70 + (i % 3) * 145, 850 + Math.floor(i / 3) * 64, 110, 50, 12, '#3a4466'); } else { g.strokeStyle = '#fff'; g.lineWidth = 8; g.beginPath(); g.arc(270, 700, 60, 0, 7); g.stroke(); g.beginPath(); g.arc(270, 700, 95, 0, 7); g.globalAlpha = 0.4; g.stroke(); g.globalAlpha = 1; } };
const PhoneBuild: React.FC<{i: number; u: number; f: number}> = ({i, u, f}) => {
  const k = i + 1, inT = Math.max(0.01, u);
  if (k <= 3) return <group position={[0, 1.25, 0]}><Cup p={[-0.95, 0, 0]} q={1} /><Cup p={[0.95, 0, 0]} q={-1} />{k === 1 ? <Path k="str" pts={[[-0.75, 0, 0], [0, -0.06, 0], [0.75, 0, 0]]} a={0.008} c="#f4f0e0" /> : <Path k="wir" pts={[[-0.75, 0, 0], [-0.3, -0.3, 0], [0.3, -0.3, 0], [0.75, 0, 0]]} a={0.028} c="#c87a3a" m={1} r={0.3} />}{[0, 1, 2].map((j) => { const q = (f * 0.02 + j / 3) % 1, x = -0.75 + q * 1.5, y = k === 1 ? 0 : -Math.sin(q * P) * 0.3; return <group key={j} position={[x, y, 0]}><Ball a={k === 3 ? 0.055 : 0.035} basic c={k === 3 ? '#7affe8' : '#ffd23f'} ei={3} />{k === 3 && <Puff p={[0, 0, 0.05]} w={0.35} c="#2affd8" o={0.6} add />}</group>; })}</group>;
  if (k === 4) return <In t={inT}><group position={[0, 1.2, 0]}><Box d={[1.9, 1.4, 0.3]} c="#5a3a24" r={0.6} />{[...Array(30)].map((_, j) => <group key={j} position={[-0.75 + (j % 6) * 0.3, 0.5 - Math.floor(j / 6) * 0.24, 0.16]}><Cyl a={0.05} h={0.04} rot={[P / 2, 0, 0]} c="#c9a24a" m={1} r={0.2} /><Ball a={0.022} p={[0.09, 0.07, 0.01]} basic c="#ffd23f" ei={(Math.floor(f / 10) + j) % 5 ? 0.2 : 3} /></group>)}{[[0, 14], [3, 22], [8, 29]].map(([a, b], n) => <Path key={a} k={'sw' + n} pts={[[-0.75 + (a % 6) * 0.3, 0.5 - Math.floor(a / 6) * 0.24, 0.2], [0, -0.75, 0.55], [-0.75 + (b % 6) * 0.3, 0.5 - Math.floor(b / 6) * 0.24, 0.2]]} a={0.02} c={['#d8261c', '#2a6aff', '#2aa84a'][n]} />)}</group></In>;
  if (k === 5) return <In t={inT}><Tower p={[-0.7, 0, 0]} f={f} /><group position={[0.7, 0.85, 0.2]}><Box d={[0.4, 0.9, 0.24]} e={0.08} c="#2a3040" r={0.4} /><Cyl a={0.025} h={0.55} p={[0.12, 0.7, 0]} c="#14161a" /><Box d={[0.28, 0.2, 0.02]} p={[0, 0.2, 0.13]} basic c="#8affc0" /></group></In>;
  if (k === 6) return <In t={inT}>{[...Array(7)].map((_, j) => { const x = j ? Math.cos((j - 1) * P / 3) * 1.15 : 0, z = j ? Math.sin((j - 1) * P / 3) * 1.15 : 0; return <group key={j}><mesh position={[x, 0.03, z]} material={M({c: ['#2a6aff', '#2aa88a', '#8a4ad0'][j % 3], o: 0.55, r: 0.5})}><cylinderGeometry args={[0.64, 0.64, 0.02, 6]} /></mesh><Tower p={[x, 0, z]} s={0.55} f={f + j * 7} /></group>; })}</In>;
  return <In t={inT}><group position={[0, 1.02, 0]}><Phone k={'b' + (k >= 8)} draw={touchUI(k >= 8)} p={[0, 0, 0]} s={1.15} r={[0, Math.sin(f * 0.04) * 0.45, 0]} />{k === 9 && <><Tor a={1.05} t={0.008} rot={[1.25, 0.3, 0]} basic c="#4affe0" ei={3} /><Tor a={1.2} t={0.006} rot={[1.5, -0.6, 0]} basic c="#6aa8ff" ei={3} /></>}{k >= 10 && [0, 1, 2, 3, 4].map((j) => { const q = (f * 0.018 + j / 5) % 1; return <group key={j} position={[0.55 + Math.sin(j * 4) * 0.15, -0.9 + q * 1.9, 0.35]}><Ball a={0.09 * (1 - q * 0.5)} basic c="#ff4a72" ei={1.8} /></group>; })}</group></In>;
};

export const PARTS: Record<string, string[]> = {
  car: ['BOX + WHEELS', '+ SEAT', '+ STEERING', '+ ENGINE', '+ BRAKES', '+ SUSPENSION', '+ GEARS', '+ WINDSHIELD', '+ ROOF AND DOORS', '+ HEADLIGHTS', 'A CAR'],
  plane: ['A BOARD', '+ WING SHAPE', '+ TAIL', '+ PROPELLER', '+ ENGINE', '+ AILERONS', '+ WHEELS', '+ CABIN', '+ SEATS', 'A JET'],
  house: ['A BLANKET', '+ POSTS', '+ WALLS', '+ DOOR', '+ WINDOWS', '+ ROOF', '+ FOUNDATION', '+ FIREPLACE', '+ CHIMNEY', '= HOME'],
  phone: ['CUPS + STRING', '+ WIRE', '+ ELECTRICITY', '+ SWITCHBOARD', '+ RADIO', '+ CELL TOWERS', '+ SCREEN', '+ TOUCH', '+ CAMERA, INTERNET', '= YOUR PHONE'],
};
export const Label: React.FC<{t: string; u: number; n: number; of: number}> = ({t, u, n, of}) => <div style={{position: 'absolute', top: 330, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, color: '#fff', WebkitTextStroke: '13px #14161c', paintOrder: 'stroke fill'}}><div style={{fontSize: t.length > 14 ? 76 : 96, color: '#ffd23f', transform: `scale(${Math.min(1, 0.6 + u * 0.05)})`}}>{t}</div><div style={{display: 'flex', justifyContent: 'center', gap: 12, marginTop: 22}}>{[...Array(of)].map((_, k) => <span key={k} style={{width: 56, height: 18, borderRadius: 9, background: k < n ? '#5ce06a' : 'rgba(255,255,255,.28)'}} />)}</div></div>;
/** which: per sentence, how long each part has been in */
const build = (tl: any, kind: 'car' | 'plane' | 'house' | 'phone') => { const lines = tl.lines as {at: number}[];
  return mk(tl, 'what would you BUILD?', (i, u, d, f): Shot => {
    const has: Has = (k) => Math.max(0, f - (lines[Math.min(k - 1, lines.length - 1)].at - 3) + (k === 1 ? 20 : 0)), orbit = 0.55 + Math.sin(f * 0.012) * 0.45;
    const R = kind === 'house' ? 8.0 : kind === 'plane' ? 6.6 : 6.2, pushIn = interpolate(u, [0, d], [1.06, 0.94], {extrapolateRight: 'clamp'});
    const cam: V3 = [Math.sin(orbit) * R * pushIn, kind === 'plane' ? 2.6 : 2.7, Math.cos(orbit) * R * pushIn], look: V3 = [0, kind === 'house' ? 1.45 : 1.25, 0];
    const night = (kind === 'car' && has(9) > 0) || (kind === 'house' && has(8) > 0 && has(10) <= 0);
    const sky: [number, string][] = night ? [[0, '#0a1434'], [0.6, '#2a3a6a'], [1, '#101828']] : [[0, '#2a68c0'], [0.6, '#a8d0f4'], [1, '#e8eef4']];
    const label = PARTS[kind][kind === 'car' ? Math.min(i === 0 ? 0 : i + 1, 10) : i] ?? '';
    const nPart = i + 1, parts: Has = (k) => (kind === 'car' && k >= 1 ? (k === 1 ? has(2) : has(k)) : has(k));
    const body = <>
      <mesh><sphereGeometry args={[24, 32, 24]} /><meshBasicMaterial map={skyTex(night ? 'night' : 'noon', sky)} side={THREE.BackSide} fog={false} /></mesh>
      {!night && [...Array(5)].map((_, k) => <Cloud key={k} seed={k} s={1.3} p={[-6 + k * 3 + Math.sin(f * 0.004 + k), 3.6 + hash(k, 2) * 1.6, -8]} o={0.4} />)}
      {kind === 'plane' ? <group position={[0, -1.4, 0]}><Ground map={fieldTex()} /></group> : <Ground map={kind === 'car' ? asphaltTex() : fieldTex()} />}
      {kind === 'car' && <CarBuild has={parts} f={f} />}
      {kind === 'plane' && <PlaneBuild has={has} f={f} />}
      {kind === 'house' && <HouseBuild has={has} f={f} />}
      {kind === 'phone' && <PhoneBuild i={i} u={u} f={f} />}
    </>;
    return {cam, look, env: night ? 0.3 : 0.7, key: night ? 70 : 210, kc: night ? '#a8c0ff' : '#fff0d8', bg: night ? '#0a1434' : '#8fc0ee', bloom: night ? 0.5 : 0.22, dof: 0.35, body, over: <Label t={label} u={u} n={nPart} of={lines.length} />};
  }); };
export const BUILDS = {ExBcar: build(carT, 'car'), ExBplane: build(planeT, 'plane'), ExBhouse: build(houseT, 'house'), ExBphone: build(phoneT, 'phone')};
