/** film-style block characters: big modelled faces, printed clothes, studded hair and hands, plus detailed sets */
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {useCurrentFrame} from 'remotion';
import type {V3} from '../kit';
import {Cyl, Ball, Tor, paint, hash} from '../explain/real';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
export const P = Math.PI, U = 0.36;
export type Mood = 'calm' | 'happy' | 'shock' | 'worry' | 'angry' | 'cry' | 'smug';
export type Kind = 'leo' | 'kevin' | 'rich' | 'shadow';
type Pose = {al?: number; ar?: number; ll?: number; lr?: number};

const fabric = (k: string, base: string, draw: (g: CanvasRenderingContext2D) => void) => paint('fab' + k, 256, 256, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 256); draw(g); for (let i = 0; i < 1800; i++) { g.fillStyle = hash(i, 3) > 0.5 ? 'rgba(255,255,255,.08)' : 'rgba(0,0,0,.1)'; g.fillRect(hash(i, 1) * 256, hash(i, 2) * 256, 3, 3); } });
const rect = (g: CanvasRenderingContext2D, c: string, x: number, y: number, w: number, h: number) => { g.fillStyle = c; g.fillRect(x, y, w, h); };
const CLOTH: Record<string, () => THREE.Texture> = {
  leo: () => fabric('leo', '#f4741c', (g) => { rect(g, '#c8540c', 0, 222, 256, 34); rect(g, '#c8540c', 62, 150, 132, 8); rect(g, '#c8540c', 62, 150, 8, 70); rect(g, '#c8540c', 186, 150, 8, 70); for (const x of [104, 146]) { rect(g, '#fff4e0', x, 0, 8, 86); rect(g, '#ffd21f', x - 2, 82, 12, 16); } }),
  kevin: () => fabric('kevin', '#1d8a5a', (g) => { for (let y = 20; y < 256; y += 52) rect(g, '#f2ead0', 0, y, 256, 18); }),
  rich: () => fabric('rich', '#2a2a44', (g) => { g.fillStyle = '#f6f2e6'; g.beginPath(); g.moveTo(78, 0); g.lineTo(178, 0); g.lineTo(128, 130); g.fill(); g.fillStyle = '#c8202c'; g.beginPath(); g.moveTo(116, 18); g.lineTo(140, 18); g.lineTo(148, 118); g.lineTo(128, 144); g.lineTo(108, 118); g.fill(); for (const y of [164, 200]) { g.fillStyle = '#ffd23f'; g.beginPath(); g.arc(128, y, 10, 0, 7); g.fill(); } }),
  jeans: () => fabric('jeans', '#2a52b8', (g) => { rect(g, '#1c3a88', 124, 0, 8, 256); rect(g, '#7a9ae0', 14, 30, 74, 5); rect(g, '#7a9ae0', 168, 30, 74, 5); }),
  slacks: () => fabric('slacks', '#20222c', () => {}),
};
const std: Record<string, THREE.MeshStandardMaterial> = {};
const M = (c: string, rough = 0.5, map?: THREE.Texture) => (std[[c, rough, map?.uuid].join()] ??= new THREE.MeshStandardMaterial({color: map ? '#ffffff' : c, map, roughness: rough}));
const InkM = new THREE.MeshBasicMaterial({color: '#05060a', toneMapped: false});
const boxG: Record<string, THREE.BufferGeometry> = {};
const rb = (w: number, h: number, d: number, e: number) => (boxG[[w, h, d, e].join()] ??= new RoundedBoxGeometry(w, h, d, 3, e)) as THREE.BufferGeometry;
const B: React.FC<{s: V3; p?: V3; r?: V3; c?: string; e?: number; map?: THREE.Texture; ink?: boolean; rough?: number; cast?: boolean}> = ({s, p, r, c = '#fff', e = 0.025, map, ink, rough, cast = true}) => <mesh position={p} rotation={r} geometry={rb(s[0], s[1], s[2], Math.min(e, Math.min(...s) * 0.45))} material={ink ? InkM : M(c, rough, map)} castShadow={cast} receiveShadow />;
/** round bumps on top of a block */
const Studs: React.FC<{w: number; d: number; y: number; c: string; ink?: boolean; a?: number}> = ({w, d, y, c, ink, a = 0.045}) => { const nx = Math.max(1, Math.round(w / 0.16)), nz = Math.max(1, Math.round(d / 0.16)); return <>{[...Array(nx)].map((_, i) => [...Array(nz)].map((__, j) => <mesh key={i + ':' + j} position={[(i - (nx - 1) / 2) * (w / nx), y, (j - (nz - 1) / 2) * (d / nz)]} material={ink ? InkM : M(c, 0.4)} castShadow><cylinderGeometry args={[a, a, 0.045, 16]} /></mesh>))}</>; };

const Eye: React.FC<{x: number; mood: Mood; px: number; py: number; blink: number}> = ({x, mood, px, py, blink}) => { const wide = mood === 'shock' ? 1.28 : mood === 'smug' ? 0.85 : 1, lid = mood === 'angry' ? 0.34 : mood === 'smug' ? 0.45 : mood === 'worry' || mood === 'cry' ? 0.12 : 0, s = Math.sign(x);
  return <group position={[x, 0.045, 0.268]} scale={[wide, wide * Math.max(0.08, 1 - blink), 1]}>
    <Ball a={0.098} p={[0, 0, -0.035]} s={[1, 1.12, 0.62]} c="#ffffff" r={0.18} />
    <Ball a={0.052} p={[px * 0.035, py * 0.035, 0.018]} s={[1, 1.05, 0.45]} c={mood === 'shock' ? '#2a7a4a' : '#6a3a18'} r={0.12} />
    <Ball a={mood === 'shock' ? 0.018 : 0.028} p={[px * 0.038, py * 0.038, 0.04]} s={[1, 1, 0.4]} c="#0a0604" r={0.1} />
    <mesh position={[0.02 + px * 0.035, 0.028 + py * 0.035, 0.052]}><sphereGeometry args={[0.014, 10, 8]} /><meshBasicMaterial color={[3, 3, 3] as any} /></mesh>
    {lid > 0 && <B s={[0.21, 0.11, 0.05]} p={[0, 0.118 - lid * 0.11, 0.028]} r={[0, 0, mood === 'angry' ? s * 0.38 : mood === 'worry' || mood === 'cry' ? -s * 0.3 : 0]} c="#ffc62c" />}
  </group>; };
const Mouth: React.FC<{mood: Mood; open: number}> = ({mood, open}) => { const o = mood === 'shock' ? 1 : mood === 'cry' ? 0.75 : Math.max(open, mood === 'happy' ? 0.45 : 0);
  if (o > 0.12) { const w = mood === 'happy' ? 0.135 : 0.1, h = 0.035 + o * 0.095; return <group position={[0, -0.135 - h * 0.25, 0.272]}>
    <Ball a={1} s={[w * 1.14, h * 1.14, 0.016]} c="#8a2a14" /><Ball a={1} p={[0, 0, 0.004]} s={[w, h, 0.02]} c="#2a0508" r={0.9} />
    {[-1.5, -0.5, 0.5, 1.5].map((i) => <B key={i} s={[w * 0.32, Math.min(0.045, h * 0.5), 0.02]} p={[i * w * 0.34, h * 0.7 - Math.abs(i) * 0.008, 0.02]} c="#fffaf0" e={0.008} cast={false} />)}
    {o > 0.6 && [-0.5, 0.5].map((i) => <B key={i} s={[w * 0.34, 0.028, 0.02]} p={[i * w * 0.38, -h * 0.76, 0.02]} c="#fffaf0" e={0.008} cast={false} />)}
    <Ball a={1} p={[0, -h * 0.42, 0.018]} s={[w * 0.55, h * 0.3, 0.012]} c="#e8545c" /></group>; }
  const down = mood === 'worry' || mood === 'angry';
  return <group position={[mood === 'smug' ? 0.02 : 0, down ? -0.2 : -0.12, 0.275]} rotation={[0, 0, mood === 'smug' ? 0.18 : 0]}><Tor a={0.085} t={0.014} arc={P * 0.72} p={[0, 0, 0]} rot={[0, 0, down ? P * 0.14 : P * 1.14]} c="#4a1a0a" /></group>; };

const Hair: React.FC<{kind: Kind}> = ({kind}) => {
  if (kind === 'leo') return <group position={[0, 0.25, -0.01]}><B s={[0.66, 0.17, 0.62]} p={[0, 0.07, 0]} c="#ffcc14" e={0.06} rough={0.9} /><B s={[0.69, 0.09, 0.65]} p={[0, -0.01, 0]} c="#f0a400" e={0.03} rough={0.9} /><Studs w={0.54} d={0.5} y={0.17} c="#ffcc14" /><Ball a={0.085} p={[0, 0.25, 0]} c="#ffe060" r={0.9} /></group>;
  const c = kind === 'rich' ? '#e8c050' : '#4a2410';
  return <group position={[0, 0.27, 0]}><B s={[0.64, 0.13, 0.58]} p={[0, 0.04, -0.01]} c={c} /><B s={[0.64, 0.4, 0.14]} p={[0, -0.16, -0.25]} c={c} />{[-0.31, 0.31].map((x) => <B key={x} s={[0.07, 0.24, 0.42]} p={[x, -0.1, -0.06]} c={c} />)}{[[-0.2, 0.1, 0.24, 0.24], [0.06, 0.12, 0.25, 0.3], [0.24, 0.08, 0.23, 0.18]].map(([x, y, z, w], i) => <B key={i} s={[w, 0.12, 0.16]} p={[x, y - (i === 1 ? 0 : 0.02), z]} r={[0.25, 0, (i - 1) * -0.2]} c={c} />)}<Studs w={0.54} d={0.46} y={0.125} c={c} /></group>; };

const Hand: React.FC<{skin: string; ink?: boolean}> = ({skin, ink}) => <group><B s={[0.3, 0.17, 0.3]} c={skin} ink={ink} e={0.05} />{[-0.1, -0.033, 0.033, 0.1].map((x) => <B key={x} s={[0.055, 0.13, 0.11]} p={[x, -0.13, 0.08]} r={[-0.25, 0, 0]} c={skin} ink={ink} e={0.022} />)}<B s={[0.07, 0.12, 0.1]} p={[-0.17, -0.04, 0.09]} r={[0, 0, -0.5]} c={skin} ink={ink} e={0.022} /></group>;

export type ToonP = Pose & {p?: V3; ry?: number; s?: number; kind: Kind; mood?: Mood; open?: number; nod?: number; turn?: number; px?: number; py?: number; grin?: boolean};
/** one character. Faces +z. arms: 0 down, PI/2 forward, PI up */
export const Toon: React.FC<ToonP> = ({p = [0, 0, 0], ry = 0, s = 1, kind, mood = 'calm', open = 0, al = 0, ar = 0, ll = 0, lr = 0, nod = 0, turn = 0, px = 0, py = 0, grin}) => {
  const f = useCurrentFrame(), ink = kind === 'shadow', br = Math.sin(f * 0.12 + p[0] * 3), L = 0.72, skin = '#ffc62c', top = ink ? undefined : CLOTH[kind](), low = ink ? undefined : CLOTH[kind === 'leo' ? 'jeans' : 'slacks'](), sleeve = kind === 'leo' ? '#f4741c' : kind === 'kevin' ? '#1d8a5a' : '#2a2a44', blink = (f + Math.round(p[0] * 17)) % 83 < 4 ? 1 : 0;
  return <group position={p} rotation={[0, ry, 0]} scale={s}>
    {([[-1, lr], [1, ll]] as const).map(([q, a]) => <group key={q} position={[q * 0.182, L, 0]} rotation={[-a, 0, 0]}><B s={[0.35, 0.62, 0.36]} p={[0, -0.31, 0]} map={low} ink={ink} /><B s={[0.37, 0.14, 0.46]} p={[0, -0.65, 0.04]} c={kind === 'rich' ? '#141418' : '#f4f2ec'} ink={ink} e={0.05} /></group>)}
    <group position={[0, L, 0]} scale={[1, 1 + br * 0.008, 1]}>
      <B s={[0.74, 0.74, 0.4]} p={[0, 0.37, 0]} map={top} ink={ink} e={0.05} />
      {kind === 'leo' && <B s={[0.5, 0.2, 0.16]} p={[0, 0.72, -0.22]} c="#e86410" e={0.07} />}
      {([[-1, ar], [1, al]] as const).map(([q, a]) => <group key={q} position={[q * 0.51, 0.66, 0]} rotation={[-a, 0, q * (0.07 + br * 0.015)]}><B s={[0.29, 0.56, 0.33]} p={[0, -0.22, 0]} c={sleeve} ink={ink} e={0.07} /><group position={[0, -0.57, 0]}><Hand skin={skin} ink={ink} /></group></group>)}
      <group position={[0, 0.74, 0]} rotation={[nod, turn + br * 0.015, br * 0.02]}><group position={[0, 0.3, 0]} scale={1.12}>
        <B s={[0.6, 0.55, 0.52]} c={skin} ink={ink} e={0.14} rough={0.42} />
        {ink ? <>{[-0.13, 0.13].map((x) => <mesh key={x} position={[x, 0.04, 0.265]} scale={[1, mood === 'angry' ? 0.55 : 1, 0.3]} rotation={[0, 0, mood === 'angry' ? Math.sign(x) * 0.4 : 0]}><sphereGeometry args={[0.07, 20, 16]} /><meshBasicMaterial color={[5, 5, 5] as any} /></mesh>)}{grin && <group position={[0, -0.13, 0.267]}>{[...Array(9)].map((_, i) => <mesh key={i} position={[(i - 4) * 0.043, ((i - 4) ** 2) * 0.005, 0]}><boxGeometry args={[0.032, 0.05, 0.01]} /><meshBasicMaterial color={[3, 3, 3] as any} /></mesh>)}</group>}<Studs w={0.46} d={0.4} y={0.3} c={skin} ink /></>
          : <><Eye x={-0.135} mood={mood} px={px} py={py} blink={blink} /><Eye x={0.135} mood={mood} px={px} py={py} blink={blink} />
            {[-1, 1].map((d) => <B key={d} s={[0.15, 0.038, 0.035]} p={[d * 0.14, 0.19 + (mood === 'shock' ? 0.045 : 0), 0.27]} r={[0, 0, mood === 'angry' ? d * 0.45 : mood === 'worry' || mood === 'cry' ? -d * 0.42 : mood === 'smug' ? (d > 0 ? 0.3 : 0) : d * -0.06]} c="#4a2408" e={0.015} />)}
            <Ball a={0.042} p={[0, -0.04, 0.265]} s={[1, 0.85, 0.7]} c="#f0a818" /><Mouth mood={mood} open={open} />
            {[-1, 1].map((d) => <Ball key={d} a={0.05} p={[d * 0.21, -0.08, 0.238]} s={[1, 0.6, 0.35]} c="#ff8a50" />)}
            <Hair kind={kind} /></>}
      </group></group></group>
  </group>;
};
/** the silhouette lying on the ground, stretching from the feet towards yaw */
export const Flat: React.FC<Pose & {p: V3; yaw?: number; len?: number}> = ({p, yaw = 0, len = 0.85, ...q}) => <group position={[p[0], p[1] + 0.05, p[2]]} rotation={[0, yaw, 0]}><group rotation={[P / 2, 0, 0]} scale={[1, len, 0.02]}><Toon kind="shadow" {...q} /></group></group>;

/* ---------- sets ---------- */
const paper = (base: string, ink: string) => paint('wp' + base + ink, 512, 512, (g) => { rect(g, base, 0, 0, 512, 512); g.fillStyle = ink; for (let y = 0; y < 9; y++) for (let x = 0; x < 9; x++) { const X = x * 64 + (y % 2) * 32, Y = y * 64; g.beginPath(); g.moveTo(X, Y - 17); g.lineTo(X + 11, Y); g.lineTo(X, Y + 17); g.lineTo(X - 11, Y); g.fill(); g.beginPath(); g.arc(X + 32, Y + 32, 4, 0, 7); g.fill(); } for (let x = 0; x < 512; x += 64) rect(g, 'rgba(0,0,0,.08)', x + 30, 0, 3, 512); });
const boards = (c: string) => paint('fl' + c, 512, 512, (g) => { rect(g, c, 0, 0, 512, 512); for (let y = 0; y < 8; y++) { rect(g, 'rgba(0,0,0,.45)', 0, y * 64, 512, 4); rect(g, 'rgba(0,0,0,.45)', (hash(y, 2) * 512) | 0, y * 64, 4, 64); for (let i = 0; i < 40; i++) rect(g, hash(i, y) > 0.5 ? 'rgba(255,220,170,.12)' : 'rgba(0,0,0,.14)', hash(y, i) * 512, y * 64 + 6 + hash(i, y, 1) * 52, 30 + hash(i, y, 4) * 130, 3); } });
const Plane: React.FC<{w: number; h: number; p: V3; r?: V3; map: THREE.Texture; rough?: number}> = ({w, h, p, r, map, rough = 0.75}) => { const t = useMemo(() => { const q = map.clone(); q.wrapS = q.wrapT = THREE.RepeatWrapping; q.repeat.set(w / 3, h / 3); q.needsUpdate = true; return q; }, [map, w, h]); return <mesh position={p} rotation={r} receiveShadow><planeGeometry args={[w, h]} /><meshStandardMaterial map={t} roughness={rough} /></mesh>; };
export const Frame: React.FC<{p: V3; s?: number; c?: string}> = ({p, s = 1, c = '#6a3a8a'}) => <group position={p} scale={s}><B s={[0.8, 0.95, 0.08]} c="#d8a020" rough={0.3} /><B s={[0.64, 0.79, 0.09]} c={c} /><B s={[0.26, 0.26, 0.1]} p={[0, 0.08, 0.01]} c="#ffc62c" /><B s={[0.38, 0.24, 0.1]} p={[0, -0.22, 0.01]} c="#2a2a44" /></group>;
export const Chandelier: React.FC<{p: V3}> = ({p}) => <group position={p}><Cyl a={0.02} h={1} p={[0, 0.5, 0]} c="#c89020" /><Tor a={0.62} t={0.04} rot={[P / 2, 0, 0]} c="#e0a820" m={0.7} r={0.3} />{[...Array(8)].map((_, i) => <group key={i} position={[Math.cos(i * P / 4) * 0.62, 0, Math.sin(i * P / 4) * 0.62]}><Cyl a={0.035} h={0.18} p={[0, 0.1, 0]} c="#fff4d8" /><mesh position={[0, 0.24, 0]}><sphereGeometry args={[0.05, 12, 10]} /><meshBasicMaterial color={[9, 6, 2.4] as any} /></mesh><Ball a={0.035} p={[0, -0.14, 0]} c="#cfeaff" r={0.05} m={0.4} /></group>)}<pointLight position={[0, 0.1, 0]} intensity={16} distance={7} color="#ffc868" /></group>;
export const Window: React.FC<{p: V3; s?: number}> = ({p, s = 1}) => <group position={p} scale={s}><B s={[1.35, 1.7, 0.1]} c="#e8dcc0" /><mesh position={[0, 0, 0.056]}><planeGeometry args={[1.15, 1.5]} /><meshBasicMaterial color={[0.12, 0.28, 1.1] as any} /></mesh><mesh position={[0.24, 0.38, 0.062]}><circleGeometry args={[0.2, 32]} /><meshBasicMaterial color={[4, 4.4, 5] as any} /></mesh><B s={[0.07, 1.5, 0.05]} p={[0, 0, 0.08]} c="#e8dcc0" /><B s={[1.15, 0.07, 0.05]} p={[0, 0, 0.08]} c="#e8dcc0" />{[-1, 1].map((d) => [0, 1, 2].map((i) => <Cyl key={d + ':' + i} a={0.085} h={1.95} p={[d * (0.73 + i * 0.12), -0.05, 0.14]} c={i % 2 ? '#8a1c2c' : '#a82838'} r={0.9} />))}</group>;
export const Room: React.FC<{wall: string; ink: string; floor?: string; w?: number; children?: React.ReactNode}> = ({wall, ink, floor = '#7a4420', w = 9, children}) => <group><Plane w={w} h={5} p={[0, 2.5, -2.1]} map={paper(wall, ink)} /><Plane w={9} h={5} p={[-w / 2, 2.5, 0]} r={[0, P / 2, 0]} map={paper(wall, ink)} /><Plane w={9} h={5} p={[w / 2, 2.5, 0]} r={[0, -P / 2, 0]} map={paper(wall, ink)} /><Plane w={w} h={9} p={[0, 0, 0]} r={[-P / 2, 0, 0]} map={boards(floor)} rough={0.35} /><B s={[w, 0.2, 0.1]} p={[0, 0.1, -2.04]} c="#e8dcc0" /><B s={[w, 0.09, 0.09]} p={[0, 1.05, -2.04]} c="#c89838" rough={0.3} />{children}</group>;
export const Rug: React.FC<{p: V3; a?: number; c?: string}> = ({p, a = 1.5, c = '#a82030'}) => <group position={p}>{[[a, c, 0.006], [a * 0.82, '#e8b040', 0.012], [a * 0.72, c, 0.018], [a * 0.4, '#2a3a6a', 0.024]].map(([r, q, y], i) => <mesh key={i} position={[0, y as number, 0]} rotation={[-P / 2, 0, 0]} receiveShadow><circleGeometry args={[r as number, 48]} /><meshStandardMaterial color={q as string} roughness={0.95} /></mesh>)}</group>;
export {B};
