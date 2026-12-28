/** six marbles, one long obstacle board. Every position comes from the physics in make-marbles.py */
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame} from 'remotion';
import type {V3} from '../kit';
import {FONT} from '../kit';
import {Cine} from '../cine/kit';
import {Key, Fill} from '../cafn1/Full';
import {Badge} from '../real/kit';
import {Box, Cyl, Ball, Tor, Puff, paint, hash, fbm, M} from '../explain/real';
import tl from './timeline.json';

const T = tl as any as {total: number; win: number; fin: number[]; finish: number; W: number; R: number; seg: number[][]; peg: number[][]; spin: number[][]; path: number[][][]};
const NM = ['RED', 'BLUE', 'GREEN', 'GOLD', 'PURPLE', 'PINK'], COL = ['#e8202f', '#1f6fff', '#18b04a', '#ffc414', '#8a2cf0', '#ff5cb8'], P = Math.PI;
/** swirled glass */
const glass = (i: number) => paint('mrb' + i, 256, 128, (g) => { const c = new THREE.Color(COL[i]), d = g.createImageData(256, 128); for (let y = 0; y < 128; y++) for (let x = 0; x < 256; x++) { const a = (x / 256) * P * 2, b = (y / 128) * P, X = Math.cos(a) * Math.sin(b), Y = Math.cos(b), Z = Math.sin(a) * Math.sin(b), s = Math.sin(6 * X + 5 * Y + fbm(X * 2 + 9, Y * 2, Z * 2, 3) * 9), k = s > 0.45 ? 1 : 0, n = 0.75 + fbm(X * 6, Y * 6, Z * 6, 2) * 0.5, o = (y * 256 + x) * 4; d.data[o] = Math.min(255, k ? 250 : c.r * 255 * n * 1.1); d.data[o + 1] = Math.min(255, k ? 248 : c.g * 255 * n * 1.1); d.data[o + 2] = Math.min(255, k ? 240 : c.b * 255 * n * 1.1); d.data[o + 3] = 255; } g.putImageData(d, 0, 0); });
const plank = () => paint('mplank', 512, 512, (g) => { for (let x = 0; x < 512; x++) { const b = Math.floor(x / 85), v = hash(b, 7) * 26 + Math.sin(x * 0.4 + Math.sin(x * 0.07) * 3) * 6; g.fillStyle = `rgb(${88 + v},${56 + v * 0.75},${36 + v * 0.5})`; g.fillRect(x, 0, 1, 512); } g.fillStyle = 'rgba(20,10,5,.7)'; for (let b = 0; b < 7; b++) g.fillRect(b * 85, 0, 3, 512); for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(30,15,8,${hash(i, 3) * 0.25})`; g.fillRect(hash(i, 1) * 512, hash(i, 2) * 512, 1.5, 30 + hash(i, 4) * 90); } });
const check = () => paint('mcheck', 512, 128, (g) => { for (let x = 0; x < 16; x++) for (let y = 0; y < 4; y++) { g.fillStyle = (x + y) % 2 ? '#111318' : '#f4f4f0'; g.fillRect(x * 32, y * 32, 32, 32); } });
/** rolling: spin each marble by the ground it covered */
const useRoll = () => useMemo(() => NM.map((_, i) => { const q = new THREE.Quaternion(), d = new THREE.Quaternion(), ax = new THREE.Vector3(), out: THREE.Quaternion[] = []; for (let f = 0; f < T.total; f++) { const a = T.path[Math.max(0, f - 1)][i], b = T.path[f][i], dx = b[0] - a[0], dz = b[1] - a[1], L = Math.hypot(dx, dz); if (L > 1e-4) { ax.set(dz / L, 0, -dx / L); d.setFromAxisAngle(ax, L / T.R); q.premultiply(d); } out.push(q.clone()); } return out; }), []);
const Rail: React.FC<{a: number[]; c: string; h?: number}> = ({a: [x1, y1, x2, y2], c, h = 0.42}) => { const L = Math.hypot(x2 - x1, y2 - y1); return <group position={[(x1 + x2) / 2, h / 2, (y1 + y2) / 2]} rotation={[0, -Math.atan2(y2 - y1, x2 - x1), 0]}><Box d={[L, h, 0.14]} e={0.05} c={c} r={0.3} coat={0.8} /><Box d={[L, 0.03, 0.05]} p={[0, h / 2 + 0.01, 0]} c="#fff4d8" r={0.3} /></group>; };
const lead = (f: number) => T.path[f].reduce((b, p, i) => { const k = T.fin[i] <= f ? 1e4 - T.fin[i] : p[1]; return k > b[1] ? [i, k] : b; }, [0, -1e9])[0];
const LEADY = T.path.map((_, f) => Math.min(T.finish + 1.2, T.path[f][lead(f)][1]));
const camY = (f: number) => { let s = 0, w = 0; for (let k = -16; k <= 16; k++) { const g = Math.min(T.total - 1, Math.max(0, f + k)), q = Math.exp(-((k / 9) ** 2)); s += LEADY[g] * q; w += q; } return s / w; };
export const Marbles: React.FC = () => {
  const f = Math.min(useCurrentFrame(), T.total - 1), t = f / 30, roll = useRoll(), y0 = camY(f), won = f >= T.fin[T.win], wu = f - T.fin[T.win], near = (y: number, r = 9) => Math.abs(y - y0) < r;
  const kIn = Math.min(1, f / 34), e = kIn * kIn * (3 - 2 * kIn), cam: V3 = [Math.sin(f * 0.011) * 0.3, 11.4 + 2.2 * e, y0 + 5.6 + 2.6 * e], look: V3 = [0, 0, y0 + 0.2 - 0.5 * e], pal = ['#d8323a', '#2a7ae0', '#e8a020', '#1fa060', '#8a48d8'];
  const rank = NM.map((_, i) => i).sort((a, b) => (T.fin[a] <= f ? T.fin[a] - 1e5 : -T.path[f][a][1]) - (T.fin[b] <= f ? T.fin[b] - 1e5 : -T.path[f][b][1])), go = f < 40 ? 3 - Math.floor(f / 13.4) : 0;
  return <AbsoluteFill><Cine cam={cam} look={look} fov={42} bg="#0a0d18" env={0.5} g={{bloom: 0.28, expo: 1.2, sat: 1.12, rim: 0.3, fog: 0, dof: 0.35, vig: 0.42}}>
    <Key p={[-3.4, 9, y0 + 3.6]} at={[0, 0, y0 - 1]} i={620} c="#ffeeda" a={0.95} /><Fill p={[4, 4, y0 + 4]} c="#a8c8ff" i={26} /><Fill p={[-4, 3, y0 - 5]} c="#ffb880" i={18} />
    {[...Array(12)].map((_, k) => near(k * 6 - 6, 16) && <mesh key={k} position={[0, -0.02, k * 6 - 6]} rotation={[-P / 2, 0, 0]} receiveShadow><planeGeometry args={[6, 6]} /><meshStandardMaterial map={plank()} roughness={0.42} metalness={0.05} /></mesh>)}
    {[-1, 1].map((q) => <group key={q}>{[...Array(12)].map((_, k) => near(k * 6 - 6, 16) && <Box key={k} d={[0.2, 0.62, 5.98]} e={0.05} p={[q * (T.W + 0.1), 0.24, k * 6 - 6]} c={pal[k % 5]} r={0.28} coat={0.9} />)}</group>)}
    <mesh position={[0, -3.2, y0]} rotation={[-P / 2, 0, 0]}><planeGeometry args={[60, 60]} /><meshStandardMaterial color="#1a2238" roughness={0.9} /></mesh>
    {T.seg.map((a, i) => near(a[1]) && <Rail key={i} a={a} c={pal[(i + 1) % 5]} />)}
    {T.peg.map(([x, y, r], i) => near(y) && <group key={i} position={[x, 0, y]}><Cyl a={r} h={0.5} p={[0, 0.25, 0]} c={r > 0.25 ? '#e8a020' : '#d5dbe6'} m={r > 0.25 ? 0.2 : 1} r={0.18} /><Ball a={r} s={[1, 0.55, 1]} p={[0, 0.5, 0]} c={r > 0.25 ? '#ffd23f' : '#f4f7fc'} m={r > 0.25 ? 0.2 : 1} r={0.15} /></group>)}
    {T.spin.map(([x, y, L, om, ph], i) => near(y) && <group key={i} position={[x, 0, y]} rotation={[0, -(ph + om * t), 0]}>{[0, P / 2].map((a) => <group key={a} rotation={[0, a, 0]}>{[...Array(8)].map((_, k) => <Box key={k} d={[L / 4 - 0.005, 0.34, 0.15]} e={0.03} p={[-L + L / 8 + (k * L) / 4, 0.27, 0]} c={k % 2 ? '#ffffff' : '#e8202f'} r={0.25} coat={0.8} />)}</group>)}<Cyl a={0.17} h={0.56} p={[0, 0.28, 0]} c="#ffc414" m={0.9} r={0.22} /></group>)}
    <mesh position={[0, 0.005, T.finish]} rotation={[-P / 2, 0, 0]}><planeGeometry args={[6, 1.1]} /><meshStandardMaterial map={check()} roughness={0.4} /></mesh>{near(T.finish, 14) && <><Cyl a={0.09} h={2.2} p={[-T.W - 0.1, 1.1, T.finish]} c="#d5dbe6" m={1} r={0.2} /><Cyl a={0.09} h={2.2} p={[T.W + 0.1, 1.1, T.finish]} c="#d5dbe6" m={1} r={0.2} /></>}
    {f < 44 && <Box d={[6, 0.5, 0.12]} p={[0, 0.25 - Math.max(0, f - 38) * 0.12, 1.1 + T.R + 0.08]} c="#ffc414" r={0.3} coat={0.8} />}
    {T.path[f].map(([x, y], i) => near(y, 12) && <group key={i} position={[x, T.R, y]}><mesh quaternion={roll[i][f]} castShadow><sphereGeometry args={[T.R, 48, 32]} /><meshPhysicalMaterial map={glass(i)} roughness={0.08} clearcoat={1} clearcoatRoughness={0.04} /></mesh>{i === rank[0] && f > 44 && <Tor a={T.R + 0.11} t={0.022} rot={[P / 2, 0, 0]} p={[0, -T.R + 0.03, 0]} basic c="#fff2a0" ei={2.6} />}</group>)}
    {won && [...Array(80)].map((_, i) => { const a = hash(i, 1) * P * 2, v = 0.05 + hash(i, 2) * 0.09, X = Math.cos(a) * v * wu, Z = Math.sin(a) * v * wu * 0.7; return <Box key={i} d={[0.13, 0.015, 0.08]} e={0.002} p={[T.path[T.fin[T.win]][T.win][0] + X, Math.max(0.03, 0.4 + (0.12 + hash(i, 3) * 0.1) * wu - 0.0035 * wu * wu), T.finish + Z]} rot={[wu * 0.2 + i, i, wu * 0.13]} c={COL[i % 6]} r={0.4} />; })}
  </Cine>
    <div style={{position: 'absolute', top: 118, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, color: '#fff', WebkitTextStroke: '15px #0a0c16', paintOrder: 'stroke fill'}}>
      <div style={{fontSize: won ? 128 : 88, color: won ? COL[T.win] : '#fff'}}>{won ? `${NM[T.win]} WINS!` : <>pick a <span style={{color: '#ffd23f'}}>MARBLE</span></>}</div>
      {go > 0 && <div style={{fontSize: 330, lineHeight: 1.1, marginTop: 260}}>{go}</div>}{f >= 40 && f < 58 && <div style={{fontSize: 260, marginTop: 280, color: '#5ce06a'}}>GO!</div>}</div>
    <div style={{position: 'absolute', left: 40, top: 300, fontFamily: FONT, fontSize: 44, color: '#fff'}}>{rank.map((i, k) => <div key={i} style={{display: 'flex', alignItems: 'center', gap: 14, marginBottom: 10, padding: '6px 22px 6px 10px', borderRadius: 30, background: k ? 'rgba(10,12,22,.62)' : 'rgba(10,12,22,.92)', border: `4px solid ${k ? 'transparent' : '#ffd23f'}`, transform: `scale(${k ? 0.86 : 1})`, transformOrigin: 'left'}}><span style={{width: 26, textAlign: 'center'}}>{k + 1}</span><span style={{width: 40, height: 40, borderRadius: 20, background: COL[i], border: '3px solid #fff'}} />{NM[i]}</div>)}</div>
    <div style={{position: 'absolute', right: 42, top: 420, width: 20, height: 1050, borderRadius: 10, background: 'rgba(255,255,255,.22)'}}>{T.path[f].map((p, i) => <div key={i} style={{position: 'absolute', left: -9, top: Math.min(1, p[1] / T.finish) * 1020, width: 38, height: 38, borderRadius: 19, background: COL[i], border: '3px solid #fff', zIndex: i === rank[0] ? 5 : 1}} />)}</div>
    <Badge a={T.fin[T.win] + 40} y={1640} />
  </AbsoluteFill>;
};
void [Puff, M];
export const MarblesSound: React.FC = () => <Audio src={staticFile('marbles.wav')} />;
export const MARBLES_N = T.total;
