/** data-driven town stories: every shot is described in cuts.json */
import React from 'react';
import * as THREE from 'three';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import type {V3} from '../kit';
import {FONT} from '../kit';
import {Badge} from '../real/kit';
import {Arm, Bell, blinkAt, Bx, Cy, Dog, Folk, Gran, Guy, hash, Kevin, Leo, Mayor, mix, Mom, P, paint, Shot, sm, Sp, step, Town, Bird} from '../rbx2/kit';
import {hot} from '../rbx2/giant';
import * as T2 from '../toon/kit';
import {Fx} from '../common/fx';

export type Who = {c: string; x?: number; y?: number; z?: number; ry?: number; act?: string; mood?: any; s?: number; hat?: any; hatR?: number; to?: [number, number]; py?: number; px?: number; nod?: number; says?: string};
export type Prop = {k: string; p?: V3; ry?: number; s?: number; t?: string; c?: string; n?: number; to?: V3};
export type Cut = {at: string; w?: string; set: string; cam?: string; on?: V3; who?: Who[]; crowd?: number; props?: Prop[]; fx?: string; wall?: string; top?: string; pop?: string};
type Line = {id: string; who: string; at: number; dur: number; words: [string, number][]; m: number[]};
type TL = {total: number; lines: Line[]};

const CAST: Record<string, React.FC<any>> = {leo: Leo, mom: Mom, kevin: Kevin, gran: Gran, mayor: Mayor, bell: Bell,
  twin: (q) => <Guy hair="beanie" fit="hoodie" top="#d8dde2" low="#c2c8d0" skin="#e9eef2" shoe="#aab2bc" {...q} />,
  shade: (q) => <Guy hair="bald" fit="hoodie" skin="#0b0b10" top="#0b0b10" low="#0b0b10" shoe="#0b0b10" {...q} />};
const TCAST: Record<string, React.FC<any>> = {...CAST, leo: T2.Leo, mom: T2.Mom, kevin: T2.Kevin, gran: T2.Gran, mayor: T2.Mayor, bell: T2.Bell};
const acts = (a: string, f: number): any => {
  const s = Math.sin(f * 0.3), up: Arm = [2.75, 0.3, 0.35];
  switch (a) {
    case 'walk': return step(f, 0.3, 0.45);
    case 'run': return {...step(f, 0.75, 0.9), lean: 0.25};
    case 'up': return {L: up, R: up};
    case 'panic': return {...step(f, 0.9, 0.5), L: [2.6 + s * 0.5, 0.5, 0.4], R: [2.6 - s * 0.5, 0.5, 0.4]};
    case 'point': return {R: [1.55, 0.25, 0.05]};
    case 'shrug': return {L: [0.5, 0.7, 1.5], R: [0.5, 0.7, 1.5], tilt: 0.12};
    case 'cover': return {L: [1.6, 0.05, 2.1], R: [1.6, 0.05, 2.1], lean: 0.1};
    case 'head': return {L: [2.5, 0.5, 1.5], R: [2.5, 0.5, 1.5]};
    case 'wave': return {R: [2.6, 0.5 + s * 0.3, 0.6]};
    case 'sit': return {legL: [1.5, 1.45], legR: [1.5, 1.45]};
    case 'dance': return {L: [1.8 + s, 0.6, 1], R: [1.8 - s, 0.6, 1], legL: [s * 0.3, 0.3], legR: [-s * 0.3, 0.3], tilt: s * 0.12};
    case 'sneak': return {...step(f, 0.18, 0.55), lean: 0.4, L: [1.0, 0.2, 1.6], R: [1.0, 0.2, 1.6]};
    case 'sleep': return {r: [-P / 2, 0, 0]};
    default: return {L: [Math.sin(f * 0.07) * 0.05, 0.08, 0.15], R: [-Math.sin(f * 0.07) * 0.05, 0.08, 0.15]};
  }
};

const label = (t: string, bg: string, fg: string, w = 512, h = 256) => paint('lb' + t + bg + w + h, w, h, (g) => {
  g.fillStyle = bg; g.fillRect(0, 0, w, h); g.strokeStyle = fg; g.lineWidth = 10; g.strokeRect(10, 10, w - 20, h - 20);
  const rows = (t ?? '!').split('|'), s = Math.min(h / (rows.length + 0.6), (w * 1.55) / Math.max(...rows.map((r) => r.length), 3));
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `bold ${s}px Arial`;
  rows.forEach((r, i) => g.fillText(r, w / 2, h / 2 + (i - (rows.length - 1) / 2) * s * 1.05));
});
const Sign: React.FC<{t: string; w: number; h: number; bg?: string; fg?: string; lit?: number}> = ({t, w, h, bg = '#f4ead0', fg = '#3a1c14', lit = 0}) => <mesh><planeGeometry args={[w, h]} />{lit ? <meshBasicMaterial map={label(t, bg, fg, Math.round(w * 300), Math.round(h * 300))} color={hot('#ffffff', lit)} /> : <meshStandardMaterial map={label(t, bg, fg, Math.round(w * 300), Math.round(h * 300))} roughness={0.7} />}</mesh>;
const Ball: React.FC<{p: V3; a: number; c: string; i?: number; s?: V3}> = ({p, a, c, i, s}) => <mesh position={p} scale={s} castShadow><sphereGeometry args={[a, 24, 18]} />{i ? <meshBasicMaterial color={hot(c, i)} /> : <meshStandardMaterial color={c} roughness={0.45} />}</mesh>;

const PropV: React.FC<{q: Prop; f: number; t: number; toon?: boolean}> = ({q, f, t, toon}) => {
  const p = q.p ?? [0, 0, 0], e = q.to ? sm(0, 0.8, t) : 0, pos: V3 = q.to ? [mix(p[0], q.to[0], e), mix(p[1], q.to[1], e), mix(p[2], q.to[2], e)] : p, c = q.c;
  const inner = () => { switch (q.k) {
    case 'sign': return <group><Cy k="gloss" c="#4a3020" a={0.05} h={1.5} p={[0, 0.75, 0]} /><group position={[0, 1.8, 0]}><Sign t={q.t!} w={1.7} h={0.9} /></group></group>;
    case 'poster': return <Sign t={q.t!} w={1.6} h={1.1} bg={c ?? '#fff4d8'} />;
    case 'board': return <group><Bx k="wood" c="#8a5a34" s={[3.3, 1.75, 0.06]} p={[0, 0, -0.04]} /><Sign t={q.t!} w={3.1} h={1.55} bg="#22443a" fg="#e8f4ea" /></group>;
    case 'screen': return <group><Bx k="gloss" c="#17171c" s={[1.9, 1.25, 0.1]} p={[0, 0, -0.07]} /><Sign t={q.t!} w={1.75} h={1.1} bg={c ?? '#101a30'} fg="#dff6ff" lit={2.6} /></group>;
    case 'clock': return <group><mesh rotation={[P / 2, 0, 0]}><cylinderGeometry args={[0.62, 0.62, 0.12, 48]} /><meshStandardMaterial color="#5a3018" roughness={0.4} /></mesh><group position={[0, 0, 0.08]}><Sign t={q.t!} w={0.82} h={0.5} /></group></group>;
    case 'table': return <group><Bx k="wood" c={c ?? '#8a5a34'} p={[0, 0.82, 0]} s={[1.9, 0.09, 1]} />{[-0.85, 0.85].map((x) => [-0.4, 0.4].map((z) => <Bx key={x + ':' + z} k="wood" c="#6a4024" p={[x, 0.4, z]} s={[0.09, 0.8, 0.09]} />))}</group>;
    case 'desk': return <group><Bx k="wood" c="#b88a58" p={[0, 0.8, 0]} s={[1, 0.07, 0.65]} /><Bx k="steel" c="#8a9098" p={[0, 0.4, 0]} s={[0.08, 0.8, 0.08]} /></group>;
    case 'bed': return <group><Bx k="wood" c="#6a4024" p={[0, 0.25, 0]} s={[1.5, 0.4, 2.5]} /><Bx k="cloth" c="#f0ece0" p={[0, 0.52, -0.9]} s={[1.1, 0.18, 0.5]} /><Bx k="cloth" c={c ?? '#3a62a8'} p={[0, 0.55, 0.35]} s={[1.52, 0.22, 1.7]} rep={[3, 3]} /><Bx k="wood" c="#6a4024" p={[0, 0.75, -1.3]} s={[1.6, 1.1, 0.12]} /></group>;
    case 'window': return <group><Bx k="wood" c="#f2ead8" s={[1.7, 1.9, 0.08]} /><mesh position={[0, 0, 0.05]}><planeGeometry args={[1.5, 1.7]} /><meshBasicMaterial color={hot(c ?? '#9ccdf0', 2.6)} /></mesh><Bx k="wood" c="#f2ead8" p={[0, 0, 0.07]} s={[0.07, 1.7, 0.04]} /><Bx k="wood" c="#f2ead8" p={[0, 0, 0.07]} s={[1.5, 0.07, 0.04]} /></group>;
    case 'curtains': { const shut = sm(0.05, 0.45, t) * (q.n ?? 1); return <group>{[-1, 1].map((d) => [...Array(7)].map((_, i) => <Cy key={d + ':' + i} k="cloth" c={c ?? '#b8343a'} a={0.09} h={2.1} p={[d * mix(0.95 + i * 0.055, 0.06 + i * 0.125, shut), 0, 0.18 + (i % 2) * 0.05]} />))}<Bx k="steel" c="#c8a050" p={[0, 1.1, 0.2]} s={[2.6, 0.06, 0.06]} /></group>; }
    case 'door': return <group><Bx k="wood" c="#4a2c18" p={[0, 1.35, -0.05]} s={[1.45, 2.8, 0.1]} /><group position={[-0.62, 0, 0]} rotation={[0, -(q.n ?? 0) * sm(0.15, 0.7, t) * 1.5, 0]}><Bx k="wood" c={c ?? '#8a4a2a'} p={[0.62, 1.32, 0.04]} s={[1.24, 2.64, 0.09]} /><Ball p={[1.05, 1.25, 0.13]} a={0.07} c="#e8c050" /></group></group>;
    case 'fridge': return <group><Bx k="steel" c="#dfe4e8" p={[0, 1.25, 0]} s={[1.15, 2.5, 0.8]} /><Bx k="steel" c="#8a9098" p={[0.42, 1.55, 0.43]} s={[0.06, 0.7, 0.06]} /><Bx k="gloss" c="#2a2e36" p={[0, 0.9, 0.41]} s={[1.13, 0.025, 0.02]} /></group>;
    case 'counter': return <group><Bx k="wood" c="#4a7a70" p={[0, 0.5, 0]} s={[2.6, 1, 0.8]} /><Bx k="gloss" c="#ece6da" p={[0, 1.04, 0]} s={[2.75, 0.08, 0.9]} /></group>;
    case 'ride': { const L = q.n ?? 1, has = (x: string) => (q.t ?? '').includes(x), col = c ?? '#b98a54', w = 1.45 * L, j = Math.abs(Math.sin(f * 0.6)) * (has('wheel') || has('donut') ? 0.04 : 0); return <group position={[0, j, 0]}>
      <Bx k="cloth" c={col} p={[0, 0.22, 0]} s={[w, 0.1, 1.05]} />{[-1, 1].map((d) => <Bx key={'s' + d} k="cloth" c={col} p={[d * w / 2, 0.5, 0]} s={[0.08, 0.55, 1.05]} />)}<Bx k="cloth" c={col} p={[0, 0.5, 0.52]} s={[w, 0.55, 0.08]} /><Bx k="cloth" c={col} p={[0, 0.62, -0.52]} s={[w, 0.8, 0.08]} />
      <Bx k="cloth" c="#e0c890" p={[0, 0.5, 0.57]} s={[0.16, 0.55, 0.02]} />
      {(has('wheel') || has('donut')) && [-1, 1].map((d) => [-0.36, 0.36].map((z) => <group key={d + ':' + z} position={[d * (w / 2 + 0.1), 0.26, z]} rotation={[0, P / 2, 0]}><group rotation={[0, 0, -f * 0.25]}><mesh castShadow><torusGeometry args={[0.19, has('donut') ? 0.11 : 0.08, 14, 28]} /><meshStandardMaterial color={has('donut') ? '#e8849a' : '#17171c'} roughness={0.6} /></mesh><Bx k="gloss" c="#c8ccd4" s={[0.3, 0.05, 0.05]} /><Bx k="gloss" c="#c8ccd4" s={[0.05, 0.3, 0.05]} /></group></group>))}
      {has('steer') && <group position={[0, 0.98, 0.5]} rotation={[-0.3, 0, Math.sin(f * 0.2) * 0.5]}><mesh><torusGeometry args={[0.24, 0.045, 12, 32]} /><meshStandardMaterial color="#c8282c" roughness={0.4} /></mesh><Bx k="gloss" c="#c8282c" s={[0.46, 0.05, 0.04]} /></group>}
      {has('light') && [-0.45, 0.45].map((x) => <Ball key={x} p={[x * L, 0.55, 0.58]} a={0.11} c="#fff2a0" i={4} />)}
      {has('engine') && <group position={[w / 2 - 0.2, 0.75, -0.75]}><Cy k="gloss" c="#e87820" a={0.2} h={0.45} p={[0, 0, 0]} /><Cy k="steel" c="#8a9098" a={0.09} h={0.8} p={[0, -0.35, -0.2]} />{[0, 1, 2, 3, 4].map((i) => { const u = (f * 0.06 + i / 5) % 1; return <Ball key={i} p={[0, -0.7 - u * 0.2, -0.3 - u * 1.2]} a={0.08 + u * 0.2} c="#dfe4ea" />; })}</group>}
      {has('fire') && [-1, 1].map((d) => [0, 1, 2, 3].map((i) => <Ball key={d + ':' + i} p={[d * w * 0.3, 0.35 + Math.sin(f * 0.9 + i) * 0.05, -0.7 - i * 0.22]} a={0.17 - i * 0.03} c={i < 2 ? '#ffb020' : '#ff4a18'} i={5} />))}
      {has('sail') && <group position={[w / 2 - 0.15, 0.8, -0.65]}><Cy k="wood" c="#5a3a20" a={0.05} h={2.1} p={[0, 0.8, 0]} /><group position={[0, 1.35, 0.06]}><Sign t={'\u2620'} w={0.95} h={0.8} bg="#f4f0e4" fg="#16161a" /></group></group>}
      {has('cone') && <group position={[w / 2 - 0.2, 1.55, -0.65]}><mesh rotation={[Math.PI, 0, 0]} castShadow><coneGeometry args={[0.34, 0.9, 24]} /><meshStandardMaterial color="#d89a50" roughness={0.8} /></mesh><Ball p={[0, 0.55, 0]} a={0.36} c="#ff8ac0" /><Ball p={[0, 0.95, 0]} a={0.28} c="#fff0c8" /><Ball p={[0, 1.25, 0]} a={0.11} c="#e0202c" /><Cy k="steel" c="#8a9098" a={0.03} h={1.2} p={[0, -0.9, 0]} /></group>}
      {(has('bus') || has('limo')) && <group>{[-0.38, -0.19, 0.19, 0.38].map((x) => <Bx key={x} k="gloss" c="#9fdcff" p={[x * w, 0.6, 0.57]} s={[w * 0.15, 0.22, 0.02]} />)}<group position={[0, 0.34, 0.58]}><Sign t={has('bus') ? 'SCHOOL BUS' : 'LIMO'} w={w * 0.55} h={0.2} bg={has('bus') ? '#16161a' : '#f4d060'} fg={has('bus') ? '#f4c020' : '#16161a'} /></group></group>}
      {has('flag') && <group position={[-w / 2, 0.8, -0.45]}><Cy k="steel" c="#8a9098" a={0.025} h={1.3} p={[0, 0.55, 0]} /><Bx k="cloth" c="#e8323c" p={[0.25, 1.05 + Math.sin(f * 0.3) * 0.03, 0]} s={[0.5, 0.32, 0.02]} /></group>}
    </group>; }
    case 'chair': return <group><Bx k="wood" c={c ?? '#9a6234'} p={[0, 0.5, 0]} s={[0.7, 0.08, 0.7]} /><Bx k="wood" c={c ?? '#9a6234'} p={[0, 0.95, -0.32]} s={[0.7, 0.85, 0.07]} />{[-0.3, 0.3].map((x) => [-0.3, 0.3].map((z) => <Bx key={x + ':' + z} k="wood" c="#6a4024" p={[x, 0.25, z]} s={[0.08, 0.5, 0.08]} />))}{[-0.14, 0.14].map((x) => <group key={x} position={[x, 1.05, -0.26]}><Ball p={[0, 0, 0]} a={0.09} c="#ffffff" /><Ball p={[0, 0, 0.08]} a={0.04} c="#101014" /></group>)}</group>;
    case 'banana': return <group rotation={[0, 0, 0.5]}><mesh castShadow rotation={[0, 0, 3.6]}><torusGeometry args={[0.5, 0.13, 14, 30, 2.2]} /><meshStandardMaterial color="#f4d030" roughness={0.5} /></mesh></group>;
    case 'box': return <group><Bx k="cloth" c={c ?? '#b08050'} p={[0, 0.3, 0]} s={[0.7, 0.6, 0.6]} /><Bx k="cloth" c="#e0c890" p={[0, 0.61, 0]} s={[0.14, 0.02, 0.61]} /></group>;
    case 'phone': return <group rotation={[-0.15, 0, 0]}><Bx k="gloss" c="#14141a" s={[0.42, 0.78, 0.05]} p={[0, 0, -0.03]} /><Sign t={q.t ?? ' '} w={0.38} h={0.72} bg="#123" fg="#cff" lit={2.4} /></group>;
    case 'cake': return <group><Cy k="gloss" c="#f4c8d0" a={0.42} h={0.28} p={[0, 0.14, 0]} /><Cy k="gloss" c="#fff4ee" a={0.3} h={0.2} p={[0, 0.38, 0]} />{[-0.15, 0, 0.15].map((x) => <group key={x}><Cy k="gloss" c="#5aa0e0" a={0.018} h={0.18} p={[x, 0.57, 0]} /><Ball p={[x, 0.7, 0]} a={0.035} c="#ffc040" i={5} /></group>)}</group>;
    case 'balloons': return <group>{[...Array(Math.round(q.n ?? 9))].map((_, i) => <group key={i} position={[(hash(i, 1) - 0.5) * 3, 2.2 + hash(i, 2) * 1.4 + Math.sin(f * 0.05 + i) * 0.12, (hash(i, 3) - 0.5) * 1.5]}><Ball p={[0, 0, 0]} a={0.26} s={[1, 1.2, 1]} c={['#e8434a', '#3a8ae8', '#f0c030', '#46b060'][i % 4]} /><Cy k="cloth" c="#ddd" a={0.006} h={0.9} p={[0, -0.75, 0]} /></group>)}</group>;
    case 'eyes': return <group>{[-0.2, 0.2].map((x) => <Ball key={x} p={[x, 0, 0]} a={0.09} s={[1.3, (f % 70 < 4 ? 0.1 : 1), 0.6]} c={c ?? '#fff2a0'} i={3} />)}</group>;
    case 'pile': return <group>{[...Array(Math.round(q.n ?? 60))].map((_, i) => <Bx key={i} k="cloth" c={[c ?? '#f0ead8', '#e4d8b8', '#fff8e8'][i % 3]} p={[(hash(i, 1) - 0.5) * 2 * (1 - hash(i, 2)), hash(i, 2) * 1.1, (hash(i, 3) - 0.5) * 1.2]} r={[hash(i, 4) - 0.5, hash(i, 5) * 6, hash(i, 6) - 0.5]} s={[0.36, 0.03, 0.26]} />)}</group>;
    case 'bees': return <group>{[...Array(Math.round(q.n ?? 45))].map((_, i) => { const a = f * (0.09 + hash(i, 1) * 0.1) + hash(i, 2) * 6.28, r = 0.3 + hash(i, 3) * 1.1; return <group key={i} position={[Math.cos(a) * r, 0.5 + hash(i, 4) * 2.1 + Math.sin(f * 0.5 + i) * 0.1, 0.9 + Math.sin(a) * r * 0.5]} rotation={[0, -a, 0]} scale={1.5}>
      <mesh scale={[0.6, 0.6, 1]}><sphereGeometry args={[0.09, 10, 8]} /><meshBasicMaterial color="#ffd21f" /></mesh>
      <mesh rotation={[Math.PI / 2, 0, 0]} scale={[0.6, 1, 0.6]}><torusGeometry args={[0.088, 0.02, 6, 14]} /><meshBasicMaterial color="#14100c" /></mesh>
      <mesh position={[0, 0.07, 0]} scale={[1, 0.25, 0.6]} rotation={[0, 0, Math.sin(f * 2.5 + i) * 0.7]}><sphereGeometry args={[0.08, 8, 6]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.8} /></mesh>
    </group>; })}</group>;
    case 'rain': if (toon) return <group>{[...Array(Math.round(q.n ?? 90))].map((_, i) => { const u = (f * (0.03 + hash(i, 4) * 0.012) + hash(i, 1)) % 1; return <mesh key={i} position={[(hash(i, 2) - 0.5) * 7, 6 - u * 6.5, (hash(i, 3) - 0.5) * 5 - 0.5]}><capsuleGeometry args={[0.012, 0.22, 3, 8]} /><meshBasicMaterial color="#8fd8ff" /></mesh>; })}</group>; return <group>{[...Array(Math.round(q.n ?? 90))].map((_, i) => { const u = (f * (0.018 + hash(i, 4) * 0.008) + hash(i, 1)) % 1; return <group key={i} position={[(hash(i, 2) - 0.5) * 8, 6 - u * 6.5, (hash(i, 3) - 0.5) * 5 - 0.5]} rotation={[u * 9 + i, u * 6, i]}>{c === 'money' ? <Bx k="cloth" c="#5aa860" s={[0.34, 0.015, 0.17]} /> : <Sp k="gloss" c={c ?? '#ffffff'} a={0.09} p={[0, 0, 0]} />}</group>; })}</group>;
    case 'geese': return <>{[...Array(Math.round(q.n ?? 1))].map((_, i) => { const n = q.n ?? 1, w = Math.sin(f * 0.5 + i * 2); return <group key={i} position={[n > 1 ? (hash(i, 1) - 0.5) * 3.6 : 0, Math.abs(w) * 0.05, n > 1 ? (hash(i, 2) - 0.5) * 2.4 : 0]} rotation={[0, n > 1 ? (hash(i, 3) - 0.5) * 2.4 : 0, w * 0.09]}><Ball p={[0, 0.34, 0]} a={0.24} s={[1, 0.85, 1.35]} c="#f6f4ee" /><Cy k="gloss" c="#f6f4ee" a={0.065} b={0.095} h={0.42} p={[0, 0.65, 0.24]} /><Ball p={[0, 0.88, 0.28]} a={0.11} c="#f6f4ee" /><Bx k="gloss" c="#f08a1c" p={[0, 0.85, 0.43]} s={[0.09, 0.055, 0.17]} />{[-0.06, 0.06].map((x) => <Ball key={x} p={[x, 0.92, 0.36]} a={0.022} c="#101014" />)}{[-0.09, 0.09].map((x) => <Cy key={'l' + x} k="gloss" c="#f08a1c" a={0.022} h={0.2} p={[x, 0.09, 0]} />)}</group>; })}</>;
    case 'ring': return <>{[0, 0.18, 0.36].map((d) => { const u = Math.max(0.001, (t * 2 + 1 - d) % 1); return <mesh key={d} rotation={[P / 2, 0, 0]} scale={u * (q.n ?? 6)}><torusGeometry args={[1, 0.035 * (1 - u) + 0.004, 8, 72]} /><meshBasicMaterial color={hot(c ?? '#ffffff', 2.4)} transparent opacity={1 - u} /></mesh>; })}</>;
    case 'crater': return <group><mesh rotation={[-P / 2, 0, 0]} position={[0, 0.03, 0]}><circleGeometry args={[1.3, 40]} /><meshStandardMaterial color="#17120e" /></mesh>{[...Array(46)].map((_, i) => { const a = i * 0.7, r = 1.15 + hash(i, 1) * 0.6; return <Bx key={i} k="plaster" c="#6a625a" p={[Math.cos(a) * r, 0.1 + hash(i, 2) * 0.16, Math.sin(a) * r]} r={[hash(i, 3) * 2, a, hash(i, 4)]} s={[0.16 + hash(i, 5) * 0.3, 0.14, 0.24]} />; })}</group>;
    case 'debris': return <group>{[...Array(Math.round(q.n ?? 60))].map((_, i) => { const e = Math.min(1, t * 1.8), a = hash(i, 1) * 6.28, r = e * (1 + hash(i, 2) * 4); return <Bx key={i} k="wood" c={['#a85040', '#d8c8a0', '#587898', '#8a6a48'][i % 4]} p={[Math.cos(a) * r, 0.4 + Math.sin(e * 2.6) * (1 + hash(i, 3) * 3), Math.sin(a) * r * 0.5]} r={[e * 6 + i, e * 4, i]} s={[0.12 + hash(i, 4) * 0.22, 0.1, 0.18]} />; })}</group>;
    case 'dog': return <Dog p={[0, 0, 0]} f={f} lamp={q.t !== 'bare'} />;
    case 'birds': return <>{[...Array(Math.round(q.n ?? 6))].map((_, i) => <Bird key={i} f={f + i * 6} p={[((hash(i, 1) - 0.5) * 3), 0, -i * 0.45 + t * 0.6]} />)}</>;
    case 'moon': return <Ball p={[0, 0, 0]} a={1} c="#e8ecff" i={3} />;
    case 'megaphone': return <group rotation={[P / 2 - 0.15, 0, 0]}><mesh><cylinderGeometry args={[0.3, 0.09, 0.6, 24, 1, true]} /><meshStandardMaterial color="#e8432a" side={THREE.DoubleSide} /></mesh></group>;
    case 'tape': return <Bx k="cloth" c="#f0c820" s={[3.4, 0.14, 0.03]} p={[0, 0, 0]} />;
    case 'num': return <Sign t={q.t!} w={0.72} h={0.46} bg={c ?? '#ffd52e'} fg="#16100c" lit={1.1} />;
    case 'speaker': return <group><Cy k="steel" c="#6a707c" a={0.09} h={3.2} p={[0, 1.6, 0]} />{[-1, 1].map((d) => <mesh key={d} position={[d * 0.5, 3.15, 0.1]} rotation={[P / 2, 0, -d * 0.45]} castShadow><cylinderGeometry args={[0.46, 0.13, 0.55, 28]} /><meshStandardMaterial color="#c8ccd6" roughness={0.45} /></mesh>)}<group position={[0, 2.2, 0.16]}><Bx k="gloss" c="#17171c" s={[1.2, 0.82, 0.14]} p={[0, 0, -0.08]} /><Sign t={q.t!} w={1.08} h={0.7} bg={c ?? '#ffd52e'} fg="#16100c" lit={1.1} /></group></group>;
    case 'fence': return <group>{[...Array(13)].map((_, i) => <Cy key={i} k="steel" c="#9aa2b0" a={0.035} h={3.4} p={[-2.4 + i * 0.4, 1.7, 0]} />)}{[0.6, 2.9].map((y) => <Bx key={y} k="steel" c="#9aa2b0" p={[0, y, 0]} s={[5, 0.09, 0.09]} />)}</group>;
    case 'light': return <pointLight intensity={(q.n ?? 14) * (c === '#ff0000' ? 0.6 + 0.4 * Math.sin(f * 0.5) : 1)} color={c ?? '#ffd0a0'} />;
    default: return null;
  } };
  return <group position={pos} rotation={[0, q.ry ?? 0, 0]} scale={q.k === 'eyes' ? Math.min(1, q.s ?? 1) : q.s ?? 1}>{inner()}</group>;
};

const Room: React.FC<{k: string; wall?: string}> = ({k, wall}) => {
  const w = wall ?? ({room: '#c9a878', kitchen: '#bcd2c4', class: '#d8d0b0', hall: '#8a5a48', shop: '#c88a5a', dark: '#2a3048'} as any)[k];
  return <group><Bx k="plaster" c={w} p={[0, 3, -2.7]} s={[11, 6.4, 0.2]} /><Bx k="plaster" c={w} p={[-4.2, 3, 0]} s={[0.2, 6.4, 9]} /><Bx k="plaster" c={w} p={[4.2, 3, 0]} s={[0.2, 6.4, 9]} /><Bx k="wood" c={k === 'kitchen' ? '#c8b898' : '#7a5030'} p={[0, -0.1, 0]} s={[9, 0.2, 9]} rep={[4, 4]} /><Bx k="wood" c="#f0e8d8" p={[0, 0.12, -2.56]} s={[9, 0.24, 0.08]} />
    {k === 'hall' && [-3, -1.5, 1.5, 3].map((x) => <Cy key={x} k="gloss" c="#e8dcc0" a={0.18} h={5} p={[x, 2.5, -2.4]} />)}
    {k === 'shop' && [1.6, 2.7].map((y) => <group key={y}><Bx k="wood" c="#6a4024" p={[0, y - 0.3, -2.45]} s={[5, 0.08, 0.4]} />{[...Array(12)].map((_, i) => <Bx key={i} k="gloss" c={['#e85040', '#f0c040', '#4890d8', '#58a868'][(i + y * 2) % 4 | 0]} p={[-2.3 + i * 0.42, y - 0.08, -2.42]} s={[0.28, 0.36 + hash(i, y) * 0.12, 0.25]} />)}</group>)}
    <pointLight position={[2, 4.5, 3]} intensity={k === 'dark' ? 25 : 150} color={k === 'dark' ? '#8090ff' : '#ffe6c0'} castShadow /><pointLight position={[-3, 3, 1]} intensity={k === 'dark' ? 6 : 40} color="#a8c8ff" />
  </group>;
};

const CAM: Record<string, [V3, V3, number]> = {wide: [[0.6, 2.3, 8.6], [0, 1.35, 0], 46], med: [[0.4, 1.75, 6.8], [0, 1.4, 0], 42], close: [[0.2, 1.85, 3.1], [0, 1.85, 0], 37], low: [[1.3, 0.35, 4.3], [0, 1.6, 0], 52], high: [[0.5, 5.6, 6.8], [0, 0.6, -0.6], 46], far: [[1.5, 3.4, 13], [0, 1.8, -2], 50], side: [[3.2, 1.8, 4.6], [0, 1.35, 0], 40]};

export const make = (timeline: unknown, cutsIn: unknown, toon = false) => {
  const T = timeline as TL, C = cutsIn as Cut[];
  const ln = (id: string) => T.lines.find((l) => l.id === id)!;
  const start = (c: Cut) => Math.max(0, (c.w ? (ln(c.at).words.find((q) => q[0].toLowerCase().includes(c.w!)) ?? ln(c.at).words[0])[1] : ln(c.at).at) - 3);
  const AT = C.map((c, i) => (i ? start(c) : 0));
  const Scene: React.FC<{c: Cut; a: number; b: number}> = ({c, a, b}) => {
    const f = useCurrentFrame(), t = (f - a) / Math.max(1, b - a), on = c.on ?? [0, 0, 0];
    const say = T.lines.find((l) => f >= l.at && f < l.at + l.dur);
    // shots with writing: frame wide enough that no sign, poster or screen is cut off
    const text = (c.props ?? []).filter((p) => ['sign', 'poster', 'board', 'screen'].includes(p.k));
    const asked = c.cam ?? 'med', kind = text.length ? (text.some((p) => p.k === 'board' || Math.abs(p.p?.[0] ?? 0) > 0.4) ? 'wide' : asked === 'wide' || asked === 'far' ? asked : 'med') : asked, push = kind === 'push', base = CAM[push ? 'med' : kind], to = CAM[push ? 'close' : kind];
    const e = sm(0, 1, t), drift = push ? 0 : (e - 0.5) * 0.7, q = c.fx === 'quake' ? [Math.sin(f * 2.1) * 0.05, Math.sin(f * 2.7) * 0.05] : [0, 0];
    const cam: V3 = [mix(base[0][0], to[0][0], push ? e : 0) + on[0] + drift + q[0], mix(base[0][1], to[0][1], push ? e : 0) + on[1] + q[1], mix(base[0][2], to[0][2], push ? e : 0) + on[2] - (push ? 0 : e * 0.25)];
    const look: V3 = [mix(base[1][0], to[1][0], push ? e : 0) + on[0], mix(base[1][1], to[1][1], push ? e : 0) + on[1], on[2]];
    // upgrade: a long shot jumps to a tighter angle every 1.6 s
    const words = (c.props ?? []).some((p) => ['sign', 'poster', 'board', 'screen'].includes(p.k)); // never zoom past text
    if (!words && Math.floor((f - a) / 48) % 2 === 1) { const k = kind === 'close' ? 0.88 : 0.72, an = Math.floor((f - a) / 48) % 4 === 1 ? 0.22 : -0.22, vx = cam[0] - look[0], vz = cam[2] - look[2]; cam[0] = look[0] + (vx * Math.cos(an) + vz * Math.sin(an)) * k; cam[2] = look[2] + (-vx * Math.sin(an) + vz * Math.cos(an)) * k; cam[1] = look[1] + (cam[1] - look[1]) * k; }
    if (toon) { const z = 1 - 0.22 * Math.exp(-Math.max(0, f - a) / 3) - (e - 0.5) * 0.06; for (const n of [0, 1, 2]) cam[n] = look[n] + (cam[n] - look[n]) * z; }
    const hitcut = /boom|thud|thunder|scare/.test(c.sfx ?? '') || c.fx === 'quake', n = Math.round(a / 7);
    if (kind === 'close' && !words) for (const k of [0, 1, 2]) cam[k] = look[k] + (cam[k] - look[k]) * 1.36; // less face in the lens
    if (!words && kind !== 'close' && n % 3 === 1) { cam[1] = Math.max(0.35, cam[1] * 0.45); look[1] += 0.2; } // low hero angle
    if (!words && n % 3 === 2) { const an = n % 2 ? 0.42 : -0.42, vx = cam[0] - look[0], vz = cam[2] - look[2]; cam[0] = look[0] + vx * Math.cos(an) + vz * Math.sin(an); cam[2] = look[2] - vx * Math.sin(an) + vz * Math.cos(an); } // side angle
    const open = a === 0 ? Math.max(0, 1 - f / 22) : 0;
    if (open) { const z = 1 - 0.42 * open * open; for (const k of [0, 1, 2]) cam[k] = look[k] + (cam[k] - look[k]) * (words ? 1 - 0.12 * open : z); cam[0] += open * 0.9 * (words ? 0 : 1); }
    if (hitcut || open) { const sh = open ? open * 0.09 : Math.max(0, 1 - (f - a) / 16) * 0.11; cam[0] += Math.sin(f * 2.9) * sh; cam[1] += Math.sin(f * 3.7) * sh; }
    const out = ['street', 'night', 'dusk', 'day'].includes(c.set);
    const air: any = !out ? 'in' : c.set === 'night' ? 'night' : c.set === 'dusk' ? 'dusk' : c.set === 'day' ? 'blue' : 'haze';
    return <Shot air={toon && out && air === 'haze' ? 'blue' : air} roll={(toon ? Math.sin(a * 7.3) * 0.035 : 0) + open * 0.16 + (n % 3 === 1 ? 0.07 : 0)} cam={cam} look={look} fov={base[2]} fog={!out ? [25, 70] : [14, 70]} g={{dof: 0}}>
      {out ? <>{toon ? <T2.Town f={f} lit={c.set === 'night' ? 0.8 : c.set === 'dusk' ? 0.25 : 0} /> : <Town f={f} lit={c.set === 'night' ? 0.8 : c.set === 'dusk' ? 0.4 : 0} />}{c.set === 'night' && <><pointLight position={[1, 3.6, 3]} intensity={45} color="#ffd0a0" /><pointLight position={[-3, 3, -3]} intensity={30} color="#80a0ff" /></>}</> : <Room k={c.set} wall={c.wall} />}
      <directionalLight position={[-3, 3.5, -4]} intensity={1.6} color={c.set === 'night' ? '#7fa0ff' : '#ffe2b0'} />
      {(c.who ?? []).map((w, i) => {
        // characters step to the other side of a standing sign so they never hide the words
        const sg = text.find((p) => p.k !== 'board' && Math.abs(p.p?.[0] ?? 0) > 0.3), side = sg ? Math.sign(sg.p![0]) : 0;
        const edge = side ? Math.max(...(c.who ?? []).map((o) => side * (o.x ?? 0))) : 0;
        const G = toon ? TCAST[w.c] ?? T2.Folk : CAST[w.c] ?? Folk, m = w.to ? sm(0, 0.85, t) : 0, x0 = mix(w.x ?? 0, w.to?.[0] ?? 0, m), x = toon && kind !== 'wide' ? Math.max(-1.15, Math.min(1.15, x0)) : toon ? x0 * 0.8 : x0, xx = side ? side * Math.max(-1.3, -0.55 - (edge - side * x0) * 0.45) : x, z = mix(w.z ?? 0, w.to?.[1] ?? 0, m);
        const talking = say && (say.who === (w.says ?? w.c.toUpperCase()));
        const act = acts(w.act ?? 'idle', f + i * 11), lie = w.act === 'sleep';
        return <G key={i} i={i + 2} {...act} p={[xx, w.y ?? (lie ? 0.85 : w.act === 'sit' ? -0.35 : 0), z]} ry={w.ry ?? 0} s={w.s ?? 1} nod={w.nod ?? 0} {...(w.hat ? {hat: w.hat} : {})} {...(w.hatR ? {hatR: w.hatR} : {})} face={{mood: w.mood ?? 'calm', py: w.py ?? 0, px: w.px ?? 0, blink: blinkAt(f, i), ...(talking ? {mouth: say!.m?.[f - say!.at] ?? 0} : {})}} />;
      })}
      {c.crowd ? [...Array(c.crowd)].map((_, i) => { const s = i % 2 ? 1 : -1; const F2 = toon ? T2.Folk : Folk; return <F2 key={'c' + i} i={i + 1} p={[s * (1.6 + hash(i, 3) * 1.4), 0, -0.8 - Math.floor(i / 2) * 1.3]} ry={-s * 0.3} face={{mood: c.fx === 'scare' ? 'scared' : 'calm', blink: blinkAt(f, i)}} />; }) : null}
      {(c.props ?? []).map((p, i) => <PropV key={i} q={['sign', 'poster', 'board', 'screen'].includes(p.k) && p.p ? {...p, p: [Math.max(-0.85, Math.min(0.85, p.p[0])), p.p[1], p.p[2]] as V3} : p} f={f} t={t} toon={toon} />)}
    </Shot>;
  };
  const PH = T.lines.flatMap((l) => { const o: {a: number; b: number; w: [string, number][]}[] = []; let c: [string, number][] = []; const push = () => { if (c.length) o.push({a: c[0][1], b: 0, w: c}); c = []; }; l.words.forEach((w) => { c.push(w); if (/[.,?!]$/.test(w[0]) || c.length >= 4 || c.map((q) => q[0]).join(' ').length > 17) push(); }); push(); o.forEach((q, i) => (q.b = o[i + 1]?.a ?? l.at + l.dur + 6)); return o; });
  const Film: React.FC = () => {
    const f = useCurrentFrame(); let i = 0; AT.forEach((a, k) => { if (f >= a) i = k; });
    const c = C[i], a = AT[i], b = AT[i + 1] ?? T.total, q = PH.find((x) => f >= x.a - 1 && f < x.b), k = q ? 0.86 + 0.14 * sm(q.a - 1, q.a + 3, f) : 1;
    return <AbsoluteFill style={{background: '#000'}}><Scene key={i} c={c} a={a} b={b} />
      <Fx kind={c.fx === 'quake' ? 'speed' : c.fx === 'red' ? 'alarm' : c.fx === 'flash' ? 'speed' : undefined} t={f - a} />
      {(/boom|thud|thunder|scare/.test(c.sfx ?? '') || c.fx === 'quake') && f - a < 10 && <AbsoluteFill><svg viewBox="0 0 1080 1920"><circle cx="540" cy="900" r={80 + (f - a) * 130} fill="none" stroke="#fff" strokeWidth={50 - (f - a) * 5} opacity={1 - (f - a) / 10} /></svg></AbsoluteFill>}
      {f > T.total - 96 && <AbsoluteFill><svg viewBox="0 0 1080 1920">{Array.from({length: 70}, (_, n) => { const u = f - (T.total - 96), x = (n * 397) % 1080, y = -60 - ((n * 211) % 700) + u * (11 + (n % 7) * 2); return <rect key={n} x={x + Math.sin((u + n * 9) / 9) * 40} y={y} width="18" height="30" rx="4" fill={['#ffe03a', '#ff5a5a', '#5affb0', '#5ab4ff', '#ff8ae0'][n % 5]} transform={`rotate(${u * 9 + n * 40} ${x} ${y})`} />; })}</svg></AbsoluteFill>}
      {c.fx === 'flash' && <AbsoluteFill style={{background: '#fff', opacity: 1 - sm(a, a + 8, f)}} />}
      {(c.fx === 'red' || c.fx === 'scare') && <AbsoluteFill style={{background: 'radial-gradient(circle, transparent 45%, rgba(150,0,0,.32))'}} />}
      {c.fx === 'dark' && <AbsoluteFill style={{background: '#000', opacity: sm(b - 14, b - 4, f)}} />}
      {c.top && <div style={{position: 'absolute', left: 40, right: 40, top: 230, textAlign: 'center', fontFamily: FONT, fontSize: 96, color: '#ffd52e', WebkitTextStroke: '16px #15100c', paintOrder: 'stroke fill', transform: `scale(${0.7 + 0.3 * sm(a, a + 6, f)})`}}>{c.top}</div>}
      {q && <div style={{position: 'absolute', left: 50, right: 50, top: 1235, textAlign: 'center', fontFamily: FONT, fontSize: 94, lineHeight: 1.06, color: '#fff', WebkitTextStroke: '15px #15100c', paintOrder: 'stroke fill', transform: `scale(${k})`}}>{q.w.map(([w, at], j) => { const on = f >= at && (j === q.w.length - 1 || f < q.w[j + 1][1]), sc = on ? 1 + 0.16 * Math.max(0, 1 - Math.abs(f - at - 3) / 6) : 1; return <span key={j} style={{display: 'inline-block', margin: '0 14px', transform: `scale(${sc})`, color: on || w.startsWith('*') ? '#ffd52e' : '#fff', textShadow: '0 8px 14px rgba(0,0,0,.55)'}}>{w.replace(/\*/g, '')}</span>; })}</div>}
      {c.pop && f - a < 30 && <div style={{position: 'absolute', top: 430, left: 60, right: 60, textAlign: i % 2 ? 'right' : 'left', fontFamily: FONT, fontSize: 135, color: ['#ffe03a', '#ff5a5a', '#5affb0'][i % 3], WebkitTextStroke: '18px #140d12', paintOrder: 'stroke fill', transform: `rotate(${i % 2 ? 9 : -9}deg) scale(${f - a < 5 ? 0.3 + (f - a) * 0.2 : 1 + Math.sin((f - a) * 0.8) * 0.05})`}}>{c.pop}</div>}
      <Badge a={T.total - 100} y={330} />
    </AbsoluteFill>;
  };
  return Film;
};
