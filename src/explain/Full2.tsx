/** second batch: sinking car choice, round airplane windows, loose tape measure hook */
import React from 'react';
import * as THREE from 'three';
import type {V3} from '../kit';
import {FONT} from '../kit';
import {sm, mix} from '../stick/kit';
import {go} from '../vk';
import {mk, push, Tag, type Shot} from './Full';
import {Box, Cyl, Ball, Tor, Ext, Path, Puff, Backdrop, Mesh, M, hash, paint, rr, txt, skyTex, asphaltTex} from './real';
import {Phone} from './models';
import {Airliner, Sky, Car} from './models2';
import sinkT from '../ex-sink/timeline.json';
import winT from '../ex-window/timeline.json';
import tapeT from '../ex-tape/timeline.json';

const P = Math.PI;
const paintCone = new THREE.ConeGeometry(0.1, 0.16, 16);
const square = new THREE.PlaneGeometry(240, 330), oval = new THREE.CircleGeometry(1, 64).scale(120, 165, 1);
/* ---------- sinking car ---------- */
const Lake: React.FC<{f: number; y: number}> = ({f, y}) => <><mesh position={[0, y - 1.5, 0.2]} material={M({c: '#0d5a7a', o: 0.5, r: 0.05, m: 0.3})}><boxGeometry args={[12, 3, 5]} /></mesh>{[...Array(120)].map((_, i) => <Box key={i} d={[0.1 + hash(i, 4) * 0.3, 0.008, 0.02]} p={[(hash(i, 1) - 0.5) * 6 + Math.sin(f * 0.05 + i) * 0.06, y + 0.012, 2.6 - hash(i, 2) * 7]} c="#d8f4ff" r={0.1} o={0.5} />)}</>;
const Bubbles: React.FC<{f: number; top: number; n?: number; w?: number}> = ({f, top, n = 60, w = 2.6}) => <>{[...Array(n)].map((_, i) => { const q = (f * 0.012 * (1 + hash(i, 2)) + hash(i, 3)) % 1; return <Ball key={i} n={8} a={0.008 + hash(i, 4) * 0.022} p={[(hash(i, 1) - 0.5) * w, q * top, 0.6 + hash(i, 5) * 0.5]} basic c="#d8f6ff" ei={1.1} />; })}</>;
const Dusk: React.FC = () => <Backdrop map={skyTex('lake', [[0, '#16244a'], [0.5, '#5a6a9a'], [0.68, '#e8a070'], [0.75, '#1c3a4a'], [1, '#06121c']])} z={-9} w={18} h={17} />;
/** close view of a car door; glass slides down by `open`, water stands at `water` */
const Door: React.FC<{f: number; open?: number; water: number; crack?: number; screen?: boolean}> = ({f, open = 0, water, crack = 0, screen}) => <group>
  <Ext k="doorlow" t={0.22} bev={0.04} pts={[[-1.15, 0.2], [1.15, 0.2], [1.15, 1.55], [-1.15, 1.55]]} c="#9a1420" r={0.22} m={0.6} coat={1} />
  <Box d={[0.34, 0.08, 0.07]} p={[0.62, 1.28, 0.17]} c="#d8dde6" m={1} r={0.18} />
  <Box d={[2.36, 0.07, 0.27]} p={[0, 1.57, 0]} c="#14161c" r={0.5} />
  {[-1.12, 1.12].map((x) => <Box key={x} d={[0.12, 1.25, 0.24]} p={[x, 2.2, 0]} rot={[0, 0, x > 0 ? 0.06 : -0.06]} c="#9a1420" m={0.6} r={0.22} coat={1} />)}
  <Box d={[2.35, 0.14, 0.24]} p={[0, 2.86, 0]} c="#9a1420" m={0.6} r={0.22} coat={1} />
  <Box d={[2.2, 1.3, 0.05]} p={[0, 2.2, -0.45]} c="#0c1018" r={0.6} />
  <group position={[0, -open * 1.1, 0]}>{open < 0.98 && <Box d={[2.12, Math.max(0.05, 1.22 * (1 - open)), 0.03]} p={[0, 2.19 + open * 0.55, 0]} c="#8fc8e8" o={0.3} r={0.03} m={0.6} />}<Box d={[2.12, 0.025, 0.04]} p={[0, 2.8, 0]} c="#cfeaff" r={0.1} m={0.8} /></group>
  {crack > 0 && [...Array(18)].map((_, i) => { const a = i * 2.4, l = (0.25 + hash(i, 6) * 0.6) * crack; return <Box key={i} d={[l, 0.008, 0.006]} p={[0.1 + Math.cos(a) * l / 2, 2.2 + Math.sin(a) * l / 2, 0.03]} rot={[0, 0, a]} basic c="#ffffff" ei={1.6} />; })}
  <Lake f={f} y={water} /><Bubbles f={f} top={water} />
</group>;
const Choices: React.FC<{pick?: number; u: number; count?: string}> = ({pick = -1, u, count}) => <div style={{position: 'absolute', top: 330, left: 90, right: 90, fontFamily: FONT, color: '#fff'}}>{['OPEN THE DOOR', 'CALL FOR HELP', 'OPEN THE WINDOW'].map((t, k) => u < k * 9 ? null : <div key={t} style={{display: 'flex', alignItems: 'center', gap: 28, margin: '0 0 26px', padding: '18px 30px', borderRadius: 26, background: pick === k ? 'rgba(20,150,70,.92)' : 'rgba(12,16,26,.82)', border: '4px solid rgba(255,255,255,.85)', fontSize: 56, transform: `translateX(${Math.max(0, 1 - (u - k * 9) / 8) * -90}px)`}}><span style={{width: 84, height: 84, borderRadius: 42, background: '#ffd23f', color: '#14161c', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{k + 1}</span>{t}</div>)}{count && <div style={{textAlign: 'center', fontSize: 240, WebkitTextStroke: '14px #14161c', paintOrder: 'stroke fill'}}>{count}</div>}</div>;
const phoneDial = (g: CanvasRenderingContext2D) => { txt(g, '911', 270, 300, 150, '#fff'); txt(g, 'calling...', 270, 420, 48, '#8fb6ff'); for (let i = 0; i < 12; i++) { rr(g, 80 + (i % 3) * 140, 540 + Math.floor(i / 3) * 110, 100, 90, 45, '#222a3a'); txt(g, '123456789*0#'[i], 130 + (i % 3) * 140, 585 + Math.floor(i / 3) * 110, 40, '#fff'); } rr(g, 200, 1000, 140, 90, 45, '#e04040'); };
export const sink = mk(sinkT, 'what would YOU do?', (i, u, d, f) => {
  const wet = {env: 0.55, key: 150, kc: '#ffd8b0', fill: '#7ac8ff', bg: '#0a1a2a', bloom: 0.3, dof: 0.6};
  const outside = (y: number, c: V3, extra?: React.ReactNode) => ({...wet, cam: c, look: [0, 1.3, 0] as V3, body: <><Dusk /><group position={[0, y, 0]} rotation={[0, 0.35, -0.1]}><Car p={[0, 0.7, 0]} s={0.95} /></group><Lake f={f} y={1.05} /><Bubbles f={f} top={1.05} />{extra}</>});
  if (i === 0) return {...outside(mix(1.5, 0.45, sm(0, 22, u)) - u * 0.0016, go(u, 0, d, [1.6, 2.6, 6.4], [0.5, 2.1, 5.2]), [...Array(26)].map((_, k) => { const q = Math.min(1, u / 34); return <Puff key={k} p={[(hash(k, 1) - 0.5) * 3 * (0.3 + q), 1.05 + Math.sin(q * P) * (0.3 + hash(k, 2) * 1.1), 0.8]} w={0.2 + q * 0.4} o={0.8 * (1 - q)} />; })), sh: u < 20 ? 1.6 : 0.2, over: <Tag t="ABOUT 1 MINUTE" y={420} c="rgba(170,25,25,.9)" u={u} a={Math.round(d * 0.55)} />};
  if (i === 1) return {...outside(0.3, push(u, d, 6.2, 5.6)), over: <Choices u={u} />};
  if (i === 2) return {...outside(0.22, push(u, d, 5.6, 5.0)), sh: 0.5, over: <Choices u={99} count={String(Math.max(1, 3 - Math.floor(u / Math.max(1, d / 3))))} />};
  if (i === 3) return {...wet, cam: go(u, 0, d, [4.4, 2.8, 4.4], [3.6, 2.5, 3.8]), look: [0, 1.5, 0.2], sh: u > d * 0.4 ? 0.7 : 0, body: <><Dusk /><Door f={f} water={1.5 + u * 0.002} />{[0.55, 0.95, 1.3].map((y) => [-0.6, 0, 0.6].map((x) => { const z = 1.7 - ((f * 0.03 + y) % 1) * 0.7; return <group key={x + '' + y} position={[x, y, z]} rotation={[-P / 2, 0, 0]}><Cyl a={0.04} h={0.6} p={[0, -0.3, 0]} basic c="#ffffff" /><Mesh geo={paintCone} basic c="#ffffff" p={[0, 0.07, 0]} /></group>; }))}</>, over: <Tag t="WATER PUSHES IT SHUT" y={420} u={u} a={20} />};
  if (i === 4) return {...wet, cam: push(u, d, 5.4, 4.6), body: <><Dusk /><Lake f={f} y={mix(0.6, 1.5, u / d)} /><Phone k="dial" draw={phoneDial} p={[0, 2.0, 0.3]} s={1.05} r={[0, Math.sin(f * 0.04) * 0.25, Math.sin(f * 0.05) * 0.06]} /><Bubbles f={f} top={1.4} /></>, over: <Tag t="SECONDS LOST" y={330} c="rgba(170,25,25,.9)" u={u} a={14} />};
  if (i === 5) return {...wet, cam: push(u, d, 6.4, 5.2), body: <><Dusk /><Door f={f} water={1.45} open={sm(d * 0.25, d * 0.8, u)} /></>, over: <><Choices u={99} pick={2} /></>};
  if (i === 6) { const k = Math.min(4, 1 + Math.floor(sm(0, d * 0.85, u) * 3.9)); return {...outside(0.3, push(u, d, 6.4, 5.8)), over: <div style={{position: 'absolute', top: 360, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, color: '#fff', fontSize: 104, lineHeight: 1.35, WebkitTextStroke: '14px #14161c', paintOrder: 'stroke fill'}}>{['1. SEATBELT', '2. WINDOW', '3. CHILDREN', '4. OUT'].slice(0, k).map((t) => <div key={t}>{t}</div>)}</div>}; }
  if (i === 7) return {...wet, cam: push(u, d, 6.4, 5.4), body: <><Dusk /><Door f={f} water={1.5} open={1} />{[...Array(3)].map((_, k) => { const q = ((u * 0.02) + k / 3) % 1; return <Tor key={k} a={0.1 + q * 0.5} t={0.012 * (1 - q) + 0.002} p={[0, 2.2, 0.2 + q]} basic c="#7affb0" ei={2.4} />; })}</>, over: <Tag t="KIDS FIRST, THEN YOU" y={360} c="rgba(20,130,60,.9)" u={u} a={10} />};
  return {...wet, cam: push(u, d, 6, 4.8), sh: u > d * 0.45 && u < d * 0.45 + 10 ? 1.4 : 0, body: <><Dusk /><Door f={f} water={1.45} crack={u > d * 0.45 ? 1 : 0} /></>, over: <Tag t="SIDE WINDOW, NOT WINDSHIELD" y={360} u={u} a={6} />};
});

/* ---------- round windows ---------- */
const stressTex = (round: boolean) => paint('stress' + round, 512, 640, (g) => { g.fillStyle = '#c9ced8'; g.fillRect(0, 0, 512, 640); g.strokeStyle = '#8f96a4'; g.lineWidth = 3; for (let y = 40; y < 640; y += 70) for (let x = 20; x < 512; x += 34) { g.beginPath(); g.arc(x, y, 4, 0, 7); g.stroke(); } });
const Panel: React.FC<{f: number; round?: boolean; stress?: number; crack?: number}> = ({f, round = false, stress = 0, crack = 0}) => { const base = stressTex(round); return <group position={[0, 1.85, 0]}>
  <mesh receiveShadow><planeGeometry args={[2.3, 2.9]} /><meshStandardMaterial map={base} metalness={0.6} roughness={0.5} /></mesh>
  <group position={[0, 0, 0.012]} scale={[2.3 / 512, 2.9 / 640, 1]}><Mesh geo={round ? oval : square} c="#0c1a2e" r={0.05} m={0.9} />{round ? <Tor a={1} t={0.06} s={[124, 170, 0.5]} c="#eef1f6" m={1} r={0.2} /> : [[0, 168, 260, 16], [0, -168, 260, 16], [-126, 0, 16, 340], [126, 0, 16, 340]].map(([x, y, w, h]) => <Box key={x + '' + y} d={[w, h, 0.03]} e={0.01} p={[x, y, 0]} c="#eef1f6" m={1} r={0.2} />)}</group>
  {stress > 0 && (round ? [...Array(40)].map((_, i) => { const a = (i / 40) * P * 2 + f * 0.04; return <Puff key={i} p={[Math.cos(a) * 0.72, Math.sin(a) * 0.93, 0.08]} w={0.3} c="#2affc8" o={0.3 * stress} add />; }) : [[-1, -1], [-1, 1], [1, -1], [1, 1]].map(([x, y]) => <group key={x + '' + y} position={[x * 0.57, y * 0.76, 0.08]}>{[0.95, 0.55, 0.28].map((w, k) => <Puff key={w} p={[0, 0, k * 0.01]} w={w * stress * (1 + Math.sin(f * 0.25) * 0.08)} c={['#ff2a10', '#ff6a10', '#ffd23f'][k]} o={[0.55, 0.7, 0.9][k]} />)}</group>))}
  {crack > 0 && [...Array(14)].map((_, i) => i / 14 < crack && <Box key={i} d={[0.1, 0.012, 0.008]} p={[0.6 + i * 0.04, 0.8 + i * 0.045 + (i % 2) * 0.035, 0.1]} rot={[0, 0, i % 2 ? 1.2 : 0.2]} c="#14161c" />)}
</group>; };
export const windowV = mk(winT, 'ever WONDERED?', (i, u, d, f) => {
  const day = {env: 0.75, key: 190, kc: '#fff0d8', bg: '#8fc0ee', bloom: 0.2, dof: 0.6}, shop = {env: 0.28, key: 55, bg: '#0a101c', bloom: 0.2, dof: 0.4}, wall = <Backdrop map={skyTex('shop', [[0, '#26344e'], [1, '#070a12']])} />;
  if (i === 0) return {...day, cam: go(u, 0, d, [1.8, 2.2, 5.0], [0.4, 1.9, 3.6]), body: <><Sky f={f} v={0.02} /><Airliner p={[0, 1.8 + Math.sin(f * 0.07) * 0.04, 0]} r={[0.05, -0.2, 0]} f={f} s={1.2} /></>, over: <Tag t="WHY ROUND?" y={400} u={u} a={18} />};
  if (i === 1) return {...shop, cam: push(u, d, 6.2, 5.0), body: <>{wall}<Panel f={f} /></>, over: <Tag t="EARLY DESIGN: SHARP CORNERS" y={330} u={u} a={10} />};
  if (i === 2 || i === 3) { const k = i === 2 ? sm(5, d * 0.9, u) : 1 - sm(0, d * 0.45, u) + sm(d * 0.55, d, u); return {...shop, cam: push(u, d, 6.4, 5.8), body: <>{wall}<group position={[0, 1.8, 0]} rotation={[0.15, -0.5 + Math.sin(f * 0.02) * 0.1, 0]} scale={[1, 1 + k * 0.16, 1 + k * 0.16]}><Cyl a={0.62} h={2.3} rot={[0, 0, P / 2]} c="#cfd5df" m={0.7} r={0.3} o={0.55} open side={2} />{[-1.1, -0.55, 0, 0.55, 1.1].map((x) => <Tor key={x} a={0.62} t={0.022} p={[x, 0, 0]} rot={[0, P / 2, 0]} c={k > 0.6 ? '#ff6a3a' : '#9aa4b4'} m={0.8} r={0.3} />)}{[...Array(9)].map((_, j) => <Box key={j} d={[0.13, 0.17, 0.02]} e={0.05} p={[-0.95 + j * 0.24, 0.1, 0.615]} c="#14304a" m={0.9} r={0.05} />)}</group></>, over: <Tag t={k > 0.5 ? 'PUMPED UP' : 'RELAXED'} y={420} c={k > 0.5 ? 'rgba(170,70,20,.9)' : 'rgba(12,16,26,.8)'} u={u} a={4} />}; }
  if (i === 4) return {...shop, cam: go(u, 0, d, [0, 1.9, 5.8], [0.35, 2.3, 3.8]), look: [0.15, 2.0, 0], body: <>{wall}<Panel f={f} stress={sm(5, d * 0.7, u)} /></>, over: <Tag t="STRESS PILES UP HERE" y={330} c="rgba(170,25,25,.9)" u={u} a={14} />};
  if (i === 5) return {...day, key: 120, kc: '#cfd8ff', cam: push(u, d, 6.4, 5.4), body: <><Backdrop map={skyTex('storm', [[0, '#0e1a34'], [0.6, '#3a4a6a'], [1, '#141c2c']])} z={-9} w={18} h={17} /><Airliner p={[mix(-0.4, 0.3, u / d), 2.0, 0]} r={[0.1, -0.35, -0.02]} f={f} smoke s={0.9} /></>, over: <Tag t="COMET JETS, 1954" y={420} u={u} a={8} />};
  if (i === 6) return {...shop, cam: go(u, 0, d, [0.1, 2.0, 5.2], [0.55, 2.5, 3.2]), look: [0.35, 2.3, 0], body: <>{wall}<Panel f={f} stress={0.7} crack={sm(5, d * 0.85, u)} /></>, over: <Tag t="METAL FATIGUE" y={330} c="rgba(170,25,25,.9)" u={u} a={10} />};
  if (i === 7) return {...shop, cam: push(u, d, 6.0, 4.8), body: <>{wall}<Panel f={f} round stress={sm(5, d * 0.6, u)} /></>, over: <Tag t="STRESS FLOWS AROUND" y={330} c="rgba(20,130,90,.9)" u={u} a={14} />};
  return {...day, cam: go(u, 0, d, [0.3, 1.9, 3.8], [2.0, 2.3, 5.6]), body: <><Sky f={f} v={0.025} /><Airliner p={[0, 1.8 + Math.sin(f * 0.07) * 0.04, 0]} r={[0.05, -0.3, 0]} f={f} s={1.15} /></>};
});

/* ---------- tape measure ---------- */
const bladeTex = () => paint('blade', 2048, 160, (g) => { g.fillStyle = '#f2c21a'; g.fillRect(0, 0, 2048, 160); g.fillStyle = '#14161c'; for (let i = 0; i <= 96; i++) { const x = i * 21.33, h = i % 16 === 0 ? 84 : i % 8 === 0 ? 62 : i % 4 === 0 ? 46 : 28; g.fillRect(x, 0, i % 16 === 0 ? 5 : 3, h); if (i % 16 === 0 && i) txt(g, String(i / 16), x - 30, 116, 62, '#14161c'); } });
/** blade starts at x=0 and runs to +x; the hook slides by `slide` (0 = pushed in) */
const Tape: React.FC<{slide: number; rivets?: boolean; glow?: boolean}> = ({slide, rivets = true, glow}) => <group>
  <mesh position={[2.1, 0, 0]} castShadow receiveShadow><boxGeometry args={[4.2, 0.022, 0.34]} /><meshStandardMaterial map={bladeTex()} metalness={0.45} roughness={0.32} /></mesh>
  <mesh position={[2.1, 0.0125, 0]} rotation={[-P / 2, 0, 0]}><planeGeometry args={[4.2, 0.34]} /><meshStandardMaterial map={bladeTex()} metalness={0.3} roughness={0.35} /></mesh>
  <group position={[-slide * 0.11, 0, 0]}><Box d={[0.05, 0.24, 0.4]} e={0.01} p={[-0.025, -0.11, 0]} c="#c9d0da" m={1} r={0.25} /><Box d={[0.34, 0.022, 0.38]} e={0.008} p={[0.12, 0.024, 0]} c="#c9d0da" m={1} r={0.28} />{[-0.1, 0.1].map((z) => <Box key={z} d={[0.15, 0.012, 0.05]} p={[0.16, 0.038, z]} c="#1a1d24" r={0.6} />)}</group>
  {rivets && [-0.1, 0.1].map((z) => <Ball key={z} a={0.033} s={[1, 0.6, 1]} p={[0.14, 0.048, z]} c={glow ? '#ffd23f' : '#8d97a8'} m={1} r={0.2} em={glow ? '#ffb000' : undefined} ei={1.6} />)}
</group>;
const caseBody = <group position={[4.35, 0.18, 0]}><Box d={[1.0, 0.9, 0.55]} e={0.22} c="#f2b90c" r={0.35} coat={0.6} /><Box d={[0.62, 0.55, 0.57]} e={0.16} c="#1a1d24" r={0.6} /><Cyl a={0.12} h={0.6} rot={[P / 2, 0, 0]} c="#c9d0da" m={1} r={0.25} /></group>;
const woodTex = () => paint('plank', 512, 256, (g) => { for (let y = 0; y < 256; y++) { const v = Math.sin(y * 0.22 + Math.sin(y * 0.05) * 4) * 18 + hash(y, 3) * 16; g.fillStyle = `rgb(${158 + v},${106 + v * 0.7},${58 + v * 0.4})`; g.fillRect(0, y, 512, 1); } });
const Plank: React.FC<{p: V3; d: V3}> = ({p, d}) => <mesh position={p} castShadow receiveShadow><boxGeometry args={d} /><meshStandardMaterial map={woodTex()} roughness={0.7} /></mesh>;
export const tape = mk(tapeT, 'ever WONDERED?', (i, u, d, f) => {
  const shop = {env: 0.65, key: 170, kc: '#ffe8c8', bg: '#140e0a', bloom: 0.22, dof: 0.9}, bench = <><Backdrop map={skyTex('bench', [[0, '#3a2a1e'], [1, '#0c0806']])} /></>;
  const view = (body: React.ReactNode, c: V3, l: V3 = [0, 1.6, 0], extra?: React.ReactNode): Shot => ({...shop, cam: c, look: l, body: <>{bench}{body}</>, over: extra});
  const on = (slide: number, o: {rivets?: boolean; glow?: boolean} = {}) => <group position={[0, 1.7, 0]} rotation={[0.55, -0.12, 0]} scale={1.15}><group position={[-0.45, 0, 0]}><Tape slide={slide} {...o} />{caseBody}</group></group>;
  const wig = (Math.sin(u * 0.22) + 1) / 2;
  if (i === 0) return view(on(wig), go(u, 0, d, [-0.2, 2.8, 4.8], [-0.4, 2.3, 2.9]), [-0.35, 1.7, 0], <Tag t="WHY IS IT LOOSE?" y={360} u={u} a={20} />);
  if (i === 1) return view(on((Math.sin(u * 0.45) + 1) / 2), go(u, 0, d, [-0.5, 2.6, 3.0], [-0.55, 2.3, 2.4]), [-0.45, 1.7, 0], <Tag t="NOT BROKEN" y={360} c="rgba(20,130,60,.9)" u={u} a={8} />);
  if (i === 2 || i === 3 || i === 5) { const pullOut = i === 2 ? sm(d * 0.25, d * 0.65, u) : i === 3 ? 1 - sm(d * 0.25, d * 0.65, u) : (u < d * 0.5 ? 1 : 0), hook = i === 2 || (i === 5 && u < d * 0.5);
    /* hook mode: the plank ends where the hook catches it; push mode: a wall stops the hook */
    return view(<group position={[0, 1.6, 0]} rotation={[0.42, -0.1, 0]} scale={1.3}>{hook ? <><Plank p={[0.9, -0.262, 0]} d={[1.8, 0.5, 0.9]} /><group position={[mix(0.02, -0.06, 0) , 0, 0]}><group position={[0.0 - 0.11 * 0 + (pullOut - 1) * 0.11, 0, 0]}><Tape slide={pullOut} /></group></group></> : <><Plank p={[-0.45 - 0.11, 0.05, 0]} d={[0.8, 1.0, 0.9]} /><group position={[(pullOut - 1) * 0.11 + 0.11 - 0.11, 0, 0]}><group position={[pullOut * 0 , 0, 0]}><Tape slide={pullOut} /></group></group></>}</group>, push(u, d, 4.2, 3.4), [0.15, 1.55, 0], <Tag t={i === 5 ? 'SAME TRUE ZERO' : hook ? 'HOOKED: SLIDES OUT' : 'PUSHED: SLIDES IN'} y={360} u={u} a={10} />); }
  if (i === 4) return view(<group position={[0, 1.7, 0]} rotation={[0.9, -0.05, 0]} scale={2.6}><Tape slide={wig} />{[-0.11, 0.005].map((x) => <Box key={x} d={[0.006, 0.01, 0.62]} p={[x - 0.05 + 0.0, 0.07, 0]} basic c="#ff3a3a" ei={2} />)}</group>, push(u, d, 4.2, 3.4), [0.05, 1.7, 0], <Tag t="MOVES = HOOK THICKNESS" y={360} u={u} a={8} />);
  if (i === 6) return view(on(0.5, {glow: true}), go(u, 0, d, [-0.3, 2.7, 3.4], [-0.55, 2.4, 2.3]), [-0.45, 1.7, 0], <><Tag t="LOOSE RIVETS ON PURPOSE" y={320} u={u} a={6} />{u > d * 0.55 && <Tag t="TIGHT = WRONG NUMBERS" y={1180} c="rgba(170,25,25,.9)" />}</>);
  return view(on(wig), go(u, 0, d, [-0.8, 2.4, 2.8], [0.8, 2.9, 5.6]), [0.3, 1.6, 0]);
});
export const EXPLAIN2 = {ExSink: sink, ExWindow: windowV, ExTape: tape};
