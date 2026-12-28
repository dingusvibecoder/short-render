/** the marble machine: whoever gets out of the hoop sends two more in, until the glass tank gives up. Physics in make-tank.py */
import React, {useLayoutEffect, useMemo, useRef} from 'react';
import * as THREE from 'three';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame} from 'remotion';
import type {V3} from '../kit';
import {FONT} from '../kit';
import {Cine} from '../cine/kit';
import {Key, Fill} from '../cafn1/Full';
import {Badge} from '../real/kit';
import {Box, Cyl, Ball, Tor, Rock, Backdrop, Puff, paint, hash, skyTex} from '../explain/real';
import tl from './timeline.json';
const T = tl as any as {total: number; burst: number; frames: number[][]; count: number[]; full: number[]; hr: number; hy: number; r: number; tw: number; th: number}, P = Math.PI;
const COL = ['#ff2f48', '#ff8a1a', '#ffd21f', '#25c455', '#18c8e0', '#2f6bff', '#a03cff'].map((c) => new THREE.Color(c));
const wood = () => paint('tkwood', 512, 512, (g) => { for (let x = 0; x < 512; x++) { const b = Math.floor(x / 128), v = hash(b, 7) * 24 + Math.sin(x * 0.3 + Math.sin(x * 0.05) * 4) * 7; g.fillStyle = `rgb(${120 + v},${74 + v * 0.75},${42 + v * 0.5})`; g.fillRect(x, 0, 1, 512); } g.fillStyle = 'rgba(30,14,6,.7)'; for (let b = 0; b < 5; b++) g.fillRect(b * 128, 0, 3, 512); for (let i = 0; i < 300; i++) { g.fillStyle = `rgba(50,24,10,${hash(i, 3) * 0.22})`; g.fillRect(hash(i, 1) * 512, hash(i, 2) * 512, 1.5, 30 + hash(i, 4) * 90); } });
const MAX = Math.max(...T.frames.map((q) => q.length / 4));
/** every marble in one draw call */
const Marbles: React.FC<{f: number}> = ({f}) => { const ref = useRef<THREE.InstancedMesh>(null), geo = useMemo(() => new THREE.SphereGeometry(T.r, 28, 20), []), q = T.frames[f], n = q.length / 4;
  useLayoutEffect(() => { const m = ref.current!, o = new THREE.Matrix4(); for (let i = 0; i < n; i++) { o.setPosition(q[i * 4], q[i * 4 + 1], q[i * 4 + 2]); m.setMatrixAt(i, o); m.setColorAt(i, COL[q[i * 4 + 3]]); } m.count = n; m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; m.computeBoundingSphere(); });
  return <instancedMesh ref={ref} args={[geo, undefined as any, MAX]} castShadow receiveShadow frustumCulled={false}><meshPhysicalMaterial roughness={0.1} clearcoat={1} clearcoatRoughness={0.05} /></instancedMesh>; };
const hoop = (() => { const g = new THREE.TorusGeometry(T.hr + 0.07, 0.07, 20, 160, P * 2 - 1.35); return g; })();
const Glass: React.FC<{p: V3; d: V3; o?: number}> = ({p, d, o = 0.16}) => <mesh position={p} renderOrder={5}><boxGeometry args={d} /><meshPhysicalMaterial color="#cfeaff" roughness={0.04} transparent opacity={o} depthWrite={false} clearcoat={1} /></mesh>;
const CRACK = [...Array(26)].map((_, i) => { const b = Math.floor(i / 5) * 1.25 + 0.4, k = i % 5; return [Math.cos(b) * k * 0.24 + (hash(i, 1) - 0.5) * 0.12, Math.sin(b) * k * 0.2 + (hash(i, 2) - 0.5) * 0.1, b + (hash(i, 3) - 0.5) * 0.9]; });
export const Tank: React.FC = () => {
  const f = Math.min(useCurrentFrame(), T.total - 1), t = (f + 1) / 30, n = T.count[f], B = T.burst, u = f - B, W = T.tw, H = T.th, lv = Math.min(1, Math.max(0, (B - f < 0 ? 1 : T.full[f] / (H - 0.2)))), late = Math.max(0, 1 - (B - f) / 150), sh = u >= 0 ? Math.max(0, 1 - u / 26) * 0.22 : late * late * 0.035;
  const pull = u > 0 ? Math.min(1, u / 60) : 0, cam: V3 = [Math.sin(f * 0.012) * 0.5 + Math.sin(f * 2.3) * sh, 3.7 - 1.3 * pull + Math.cos(f * 2.9) * sh, 11.2 - Math.sin(Math.min(1, f / 500) * P / 2) * 0.7 + pull * 1.2], look: V3 = [0, 3.35 - 1.2 * pull, 0], danger = u < 0 && late > 0.25;
  return <AbsoluteFill><Cine cam={cam} look={look} fov={40} bg="#1a1020" env={0.5} g={{bloom: 0.3, expo: 1.18, sat: 1.14, rim: 0.3, fog: 0, dof: 0.5, vig: 0.4}}>
    <Backdrop map={skyTex('tkwall', [[0, '#3a2a5e'], [0.55, '#7a3a5e'], [1, '#2a1624']])} z={-5} w={26} h={18} /><Key p={[-4, 9, 7]} at={[0, 2.5, 0]} i={760} c="#fff0dc" a={0.9} /><Fill p={[5, 4, 5]} c="#8ac0ff" i={46} /><Fill p={[-5, 2, 3]} c="#ff9a70" i={30} /><Fill p={[0, 4.7, -2.4]} c="#ffb0e0" i={26} />
    <mesh rotation={[-P / 2, 0, 0]} position={[0, 0, 2]} receiveShadow><planeGeometry args={[24, 16]} /><meshStandardMaterial map={wood()} roughness={0.35} /></mesh>
    {[1.1, 3.0, 4.9].map((y) => <Box key={y} d={[11, 0.12, 0.8]} p={[0, y, -4]} c="#5a3420" r={0.6} />)}{[...Array(18)].map((_, i) => { const y = [1.16, 3.06, 4.96][i % 3], x = -4.6 + i * 0.55, h = 0.5 + hash(i, 1) * 0.6; return i % 4 === 3 ? <group key={i} position={[x, y, -3.9]}><Cyl a={0.2} b={0.15} h={0.32} p={[0, 0.16, 0]} c="#c8643a" r={0.8} /><Rock seed={i} a={0.28} p={[0, 0.55, 0]} c="#3a9a4a" r={0.8} /></group> : <Box key={i} d={[0.28, h, 0.4]} p={[x, y + h / 2, -3.9]} c={['#d84a4a', '#e8b03a', '#3a9ab8', '#7a5ad8'][(i * 5) % 4]} r={0.7} />; })}
    {/* the hoop */}<group position={[0, T.hy, 0]}><group rotation={[0, 0, -P / 2 + 1.5 * t + 0.675]}><mesh geometry={hoop} castShadow><meshPhysicalMaterial color="#ffc93a" metalness={1} roughness={0.18} clearcoat={1} /></mesh>{[0, P * 2 - 1.35].map((a) => <Ball key={a} a={0.13} p={[Math.cos(a) * (T.hr + 0.07), Math.sin(a) * (T.hr + 0.07), 0]} basic c="#ff3a4a" ei={2} />)}</group><mesh position={[0, 0, -0.35]}><circleGeometry args={[T.hr, 64]} /><meshPhysicalMaterial color="#1a1438" roughness={0.25} transparent opacity={0.72} clearcoat={1} /></mesh></group>
    {[-1, 1].map((q) => <group key={q}><Cyl a={0.09} h={6.9} p={[q * 2.05, 3.45, -0.75]} c="#c8d0dc" m={1} r={0.2} /><Ball a={0.17} p={[q * 2.05, 6.95, -0.75]} c="#ffc93a" m={1} r={0.2} /></group>)}<Box d={[4.3, 0.12, 0.12]} p={[0, T.hy + T.hr + 0.3, -0.75]} c="#c8d0dc" m={1} r={0.2} />
    <Marbles f={f} />
    {u < 0 ? <group><Glass p={[0, H / 2, 0.64]} d={[W * 2 + 0.1, H, 0.04]} o={0.1} /><Glass p={[0, H / 2, -0.64]} d={[W * 2 + 0.1, H, 0.04]} />{[-1, 1].map((q) => <Glass key={q} p={[q * (W + 0.03), H / 2, 0]} d={[0.05, H, 1.3]} o={0.24} />)}{[-1, 1].map((z) => <Box key={z} d={[W * 2 + 0.2, 0.05, 0.05]} p={[0, H, z * 0.64]} c="#e4f4ff" r={0.1} em="#a8dcff" ei={danger ? 0.2 : 0.5} />)}<Box d={[W * 2 + 0.3, 0.12, 1.5]} p={[0, 0.05, 0]} c="#2a2f3c" m={0.6} r={0.35} />
      <Box d={[W * 2, 0.03, 0.02]} p={[0, H - 0.2, 0.68]} basic c={danger && f % 10 < 5 ? '#ffffff' : '#ff3a4a'} ei={2} />
      {late > 0 && [[-0.6, 1.1], [0.8, 0.8], [0.1, 1.7]].map(([x, y], c) => <group key={c} position={[x, y, 0.68]}>{CRACK.map(([a, b, r], i) => i / 26 < late * 1.5 - c * 0.35 && <Box key={i} d={[0.27, 0.014, 0.01]} p={[a, b, 0]} rot={[0, 0, r]} basic c="#ffffff" ei={1.6} />)}</group>)}</group>
      : <>{[...Array(90)].map((_, i) => { const a = hash(i, 1) * P * 2, v = 0.03 + hash(i, 2) * 0.09, x = (hash(i, 3) - 0.5) * W * 2 + Math.cos(a) * v * u, y = hash(i, 4) * H + (0.05 + hash(i, 5) * 0.06) * u - u * u * 0.0045; return y > 0.02 && <mesh key={i} position={[x, y, 0.7 + hash(i, 6) * 0.13 * u]} rotation={[u * 0.2 + i, i, u * 0.15]}><coneGeometry args={[0.06 + hash(i, 7) * 0.13, 0.03 + hash(i, 8) * 0.3, 3]} /><meshPhysicalMaterial color="#e0f4ff" roughness={0.05} transparent opacity={0.6} clearcoat={1} /></mesh>; })}{u < 22 && [...Array(12)].map((_, i) => <Puff key={i} p={[(i - 6) * 0.35, 0.6 + (i % 3) * 0.5, 0.9 + u * 0.05]} w={0.9 + u * 0.09} c="#ffffff" o={0.45 * (1 - u / 22)} />)}</>}
  </Cine>
    <div style={{position: 'absolute', top: 110, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, color: '#fff', WebkitTextStroke: '14px #0a0c16', paintOrder: 'stroke fill', lineHeight: 1.05}}><div style={{fontSize: 74}}>{u >= 0 ? <span style={{color: '#ff4d5e'}}>IT BROKE</span> : danger ? <span style={{color: '#ff4d5e'}}>IT'S CRACKING</span> : <>1 falls = <span style={{color: '#ffd23f'}}>2 MORE</span></>}</div><div style={{fontSize: 130 + (f > 0 && T.count[f - 1] !== n ? 10 : 0)}}>{n}</div>{f < 130 && <div style={{fontSize: 48, color: '#ffe9b0'}}>how many until the glass BREAKS?</div>}</div>
    <Badge a={T.total - 74} y={1640} /></AbsoluteFill>;
};
void [Tor]; export const TankSound: React.FC = () => <Audio src={staticFile('tank.wav')} />; export const TANK_N = T.total;
