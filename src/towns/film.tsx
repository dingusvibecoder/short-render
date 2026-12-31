/** film-style block characters: big modelled faces, printed clothes, studded hair and hands, plus detailed sets */
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {useCurrentFrame} from 'remotion';
import type {V3} from '../kit';
import {Cyl, Ball, Tor, paint, hash} from '../explain/real';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
export const P = Math.PI, U = 0.36;
export type Mood = 'calm' | 'happy' | 'shock' | 'worry' | 'angry' | 'cry' | 'smug';
export type Kind = 'leo' | 'kevin' | 'rich' | 'shadow' | 'grandma' | 'mom' | 'folk';
type Pose = {al?: number; ar?: number; ll?: number; lr?: number};

const fabric = (k: string, base: string, draw: (g: CanvasRenderingContext2D) => void) => paint('fab' + k, 256, 256, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 256); draw(g); for (let i = 0; i < 1800; i++) { g.fillStyle = hash(i, 3) > 0.5 ? 'rgba(255,255,255,.08)' : 'rgba(0,0,0,.1)'; g.fillRect(hash(i, 1) * 256, hash(i, 2) * 256, 3, 3); } });
const rect = (g: CanvasRenderingContext2D, c: string, x: number, y: number, w: number, h: number) => { g.fillStyle = c; g.fillRect(x, y, w, h); };
const CLOTH: Record<string, () => THREE.Texture> = {
  leo: () => fabric('leo', '#f4741c', (g) => { rect(g, '#c8540c', 0, 222, 256, 34); rect(g, '#c8540c', 62, 150, 132, 8); rect(g, '#c8540c', 62, 150, 8, 70); rect(g, '#c8540c', 186, 150, 8, 70); for (const x of [104, 146]) { rect(g, '#fff4e0', x, 0, 8, 86); rect(g, '#ffd21f', x - 2, 82, 12, 16); } }),
  kevin: () => fabric('kevin', '#1d8a5a', (g) => { for (let y = 20; y < 256; y += 52) rect(g, '#f2ead0', 0, y, 256, 18); }),
  rich: () => fabric('rich', '#2a2a44', (g) => { g.fillStyle = '#f6f2e6'; g.beginPath(); g.moveTo(78, 0); g.lineTo(178, 0); g.lineTo(128, 130); g.fill(); g.fillStyle = '#c8202c'; g.beginPath(); g.moveTo(116, 18); g.lineTo(140, 18); g.lineTo(148, 118); g.lineTo(128, 144); g.lineTo(108, 118); g.fill(); for (const y of [164, 200]) { g.fillStyle = '#ffd23f'; g.beginPath(); g.arc(128, y, 10, 0, 7); g.fill(); } }),
  grandma: () => fabric('grandma', '#8a4ac8', (g) => { rect(g, '#f2e8ff', 110, 0, 36, 256); for (let y = 40; y < 250; y += 56) { g.fillStyle = '#ffd23f'; g.beginPath(); g.arc(128, y, 9, 0, 7); g.fill(); } for (let i = 0; i < 40; i++) { g.fillStyle = '#c89af0'; g.beginPath(); g.arc(hash(i, 8) * 100 + (i % 2) * 150, hash(i, 9) * 256, 6, 0, 7); g.fill(); } }),
  mom: () => fabric('mom', '#d8387a', (g) => { rect(g, '#fff0f6', 70, 0, 116, 30); g.fillStyle = '#fff0f6'; g.beginPath(); g.moveTo(96, 30); g.lineTo(160, 30); g.lineTo(128, 78); g.fill(); rect(g, '#a82458', 0, 196, 256, 22); }),
  jeans: () => fabric('jeans', '#2a52b8', (g) => { rect(g, '#1c3a88', 124, 0, 8, 256); rect(g, '#7a9ae0', 14, 30, 74, 5); rect(g, '#7a9ae0', 168, 30, 74, 5); }),
  slacks: () => fabric('slacks', '#20222c', () => {}),
};
const std: Record<string, THREE.MeshStandardMaterial> = {};
const M = (c: string, rough = 0.5, map?: THREE.Texture) => (std[[c, rough, map?.uuid].join()] ??= new THREE.MeshStandardMaterial({color: map ? '#ffffff' : c, map, roughness: rough}));
const InkM = new THREE.MeshBasicMaterial({color: '#05060a', toneMapped: false});
const boxG: Record<string, THREE.BufferGeometry> = {};
const rb = (w: number, h: number, d: number, e: number) => (boxG[[w, h, d, e].join()] ??= new RoundedBoxGeometry(w, h, d, 3, e)) as THREE.BufferGeometry;
const B: React.FC<{s: V3; p?: V3; r?: V3; c?: string; e?: number; map?: THREE.Texture; ink?: boolean; rough?: number; cast?: boolean}> = ({s, p, r, c = '#fff', e = 0.025, map, ink, rough, cast = true}) => <mesh position={p} rotation={r} geometry={rb(s[0], s[1], s[2], Math.min(e, Math.min(...s) * 0.45))} material={ink ? InkM : M(c, rough, map)} castShadow={cast} receiveShadow />;
/* ---------- Roblox R6 avatar: round-edged cylinder head with a flat face, plain block limbs, smooth hair ---------- */
/** the face is a drawing on the front of the head, like a Roblox face decal */
const face = (mood: Mood, o: number, px: number, blink: number, sp: 'none' | 'evil') => paint(['face', mood, o, px, blink, sp].join(), 512, 512, (g) => {
  const oval = (x: number, y: number, rx: number, ry: number, c: string, rot = 0) => { g.fillStyle = c; g.beginPath(); g.ellipse(x, y, rx, ry, rot, 0, 7); g.fill(); };
  const line = (w: number, c: string, f: () => void) => { g.strokeStyle = c; g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath(); f(); g.stroke(); };
  if (sp === 'evil') { for (const x of [170, 342]) { oval(x, 210, 58, 66, '#0a0406'); oval(x, 214, 22, 24, '#ff2a1a'); }
    g.fillStyle = '#0a0406'; g.beginPath(); g.moveTo(110, 320); g.quadraticCurveTo(256, 500, 402, 320); g.quadraticCurveTo(256, 370, 110, 320); g.fill(); for (let i = 0; i < 7; i++) rect(g, '#f4f0e0', 160 + i * 28, 340 + Math.sin((i + 0.5) / 7 * Math.PI) * 14, 20, 30); return; }
  const wide = mood === 'shock' ? 1.3 : 1, ex = 172, ey = 212;
  for (const s of [-1, 1]) { const x = 256 + s * (256 - ex);
    if (blink) line(16, '#141014', () => { g.moveTo(x - 36, ey); g.lineTo(x + 36, ey); });
    else if (mood === 'happy') line(20, '#141014', () => { g.moveTo(x - 34, ey + 18); g.quadraticCurveTo(x, ey - 46, x + 34, ey + 18); });
    else { if (mood === 'shock' || mood === 'worry' || mood === 'cry') { oval(x, ey, 46 * wide, 56 * wide, '#ffffff'); line(9, '#141014', () => g.ellipse(x, ey, 46 * wide, 56 * wide, 0, 0, 7)); oval(x + px * 16, ey + 6, mood === 'shock' ? 20 : 30, mood === 'shock' ? 24 : 38, '#141014'); oval(x + px * 16 + 9, ey - 8, 9, 11, '#ffffff'); }
      else { oval(x + px * 14, ey, 30, 50, '#141014'); oval(x + px * 14 + 10, ey - 18, 10, 14, '#ffffff'); }
      if (mood === 'smug' || mood === 'angry') { g.save(); g.globalCompositeOperation = 'destination-out'; g.beginPath(); g.moveTo(x - 60, ey - 80); g.lineTo(x + 60, ey - 80); g.lineTo(x + 60, ey - 14 - (mood === 'angry' ? s * 26 : 0)); g.lineTo(x - 60, ey - 14 + (mood === 'angry' ? s * 26 : 0)); g.fill(); g.restore(); } }
    const by = ey - (mood === 'shock' ? 108 : 84), tilt = mood === 'angry' ? -s * 30 : mood === 'worry' || mood === 'cry' ? s * 24 : mood === 'smug' && s > 0 ? -18 : 0;
    line(mood === 'angry' ? 24 : 16, '#3a2010', () => { g.moveTo(x - 40, by - tilt / 2); g.quadraticCurveTo(x, by - 16, x + 40, by + tilt / 2); }); }
  const open = mood === 'shock' ? 3 : mood === 'cry' ? 2 : o;
  if (open > 0) { const w = mood === 'shock' ? 52 : 68, h = 18 + open * 20; oval(256, 356, w + 8, h + 8, '#3a1008'); oval(256, 356, w, h, '#4a0c10'); g.save(); g.beginPath(); g.ellipse(256, 356, w, h, 0, 0, 7); g.clip(); rect(g, '#ffffff', 256 - w, 356 - h, w * 2, h * 0.42); oval(256, 356 + h, w * 0.7, h * 0.6, '#e8606a'); g.restore(); }
  else if (mood === 'happy') { g.fillStyle = '#4a0c10'; g.beginPath(); g.moveTo(166, 320); g.quadraticCurveTo(256, 450, 346, 320); g.closePath(); g.fill(); line(12, '#3a1008', () => { g.moveTo(166, 320); g.lineTo(346, 320); g.quadraticCurveTo(256, 450, 166, 320); }); rect(g, '#ffffff', 196, 326, 120, 20); }
  else if (mood === 'worry' || mood === 'angry') line(18, '#3a1008', () => { g.moveTo(196, 372); g.quadraticCurveTo(256, 322, 316, 372); });
  else if (mood === 'smug') line(18, '#3a1008', () => { g.moveTo(190, 352); g.quadraticCurveTo(270, 388, 334, 318); });
  else line(18, '#3a1008', () => { g.moveTo(178, 332); g.quadraticCurveTo(256, 402, 334, 332); });
  if (mood === 'cry') for (const x of [150, 362]) oval(x, 312, 16, 44, '#5ac8ff');
});
const HR = 0.27, HH = 0.5;
const headG = new THREE.LatheGeometry([[0, -HH / 2], [HR - 0.11, -HH / 2], [HR - 0.04, -HH / 2 + 0.03], [HR, -HH / 2 + 0.11], [HR, HH / 2 - 0.11], [HR - 0.04, HH / 2 - 0.03], [HR - 0.11, HH / 2], [0, HH / 2]].map(([x, y]) => new THREE.Vector2(x, y)), 48);
const faceG = new THREE.CylinderGeometry(HR + 0.004, HR + 0.004, 0.44, 40, 1, true, -1.05, 2.1);
const faceM: Record<string, THREE.Material> = {};
const Face: React.FC<{t: THREE.Texture; glow?: boolean}> = ({t, glow}) => <mesh geometry={faceG} material={(faceM[t.uuid + glow] ??= glow ? new THREE.MeshBasicMaterial({map: t, transparent: true, color: new THREE.Color(2.2, 2.2, 2.2)}) : new THREE.MeshStandardMaterial({map: t, transparent: true, roughness: 0.5}))} />;
/** smooth rounded hat / hair shapes */
const Dome: React.FC<{y: number; a: number; c: string; sy?: number; z?: number; cap?: number; rough?: number}> = ({y, a, c, sy = 1, z = 0, cap = 0.5, rough = 0.6}) => <mesh position={[0, y, z]} scale={[1, sy, 1]} material={M(c, rough)} castShadow><sphereGeometry args={[a, 40, 24, 0, Math.PI * 2, 0, Math.PI * cap]} /></mesh>;
const FOLK = ['#c83a3a', '#2a9aa8', '#d89a20', '#4a6ad8', '#6aa83a', '#a84ab0'], HAIRC = ['#2a1a10', '#8a5a20', '#d8b060', '#5a1a10', '#18181e'];
const folkCloth = (i: number) => fabric('folk' + (i % 6), FOLK[i % 6], (g) => { if (i % 3 === 0) for (let y = 30; y < 256; y += 60) rect(g, 'rgba(255,255,255,.75)', 0, y, 256, 14); else if (i % 3 === 1) { rect(g, '#f4f0e4', 100, 0, 56, 256); for (let y = 40; y < 250; y += 60) rect(g, '#333', 122, y, 12, 12); } else { rect(g, 'rgba(0,0,0,.25)', 0, 170, 256, 86); rect(g, '#f4f0e4', 80, 60, 96, 40); } });
/** hair that hangs down the back and sides */
const Back: React.FC<{c: string; len: number}> = ({c, len}) => <group><mesh position={[0, 0.25 - len / 2, 0]} material={M(c, 0.6)} castShadow><cylinderGeometry args={[HR + 0.035, HR + 0.05, len, 40, 1, true, 1.25, 3.78]} /></mesh></group>;
const Hair: React.FC<{kind: Kind; i?: number}> = ({kind, i: n = 0}) => {
  if (kind === 'leo') return <group><Dome y={0.12} a={HR + 0.045} sy={0.95} c="#ffc814" rough={0.95} /><mesh position={[0, 0.13, 0]} material={M('#f0a400', 0.95)} castShadow><cylinderGeometry args={[HR + 0.055, HR + 0.055, 0.09, 40]} /></mesh><Ball a={0.075} p={[0, 0.45, 0]} c="#ffe060" r={0.95} /></group>;
  if (kind === 'grandma') return <group><Dome y={0.08} a={HR + 0.035} c="#e4e4ee" /><Back c="#e4e4ee" len={0.36} /><Ball a={0.14} p={[0, 0.36, -0.14]} c="#eeeef6" r={0.8} />{[-0.11, 0.11].map((x) => <Tor key={x} a={0.085} t={0.01} p={[x, 0.02, HR + 0.03]} c="#c89838" m={0.7} r={0.3} />)}<B s={[0.06, 0.014, 0.014]} p={[0, 0.02, HR + 0.03]} c="#c89838" /></group>;
  if (kind === 'mom') return <group><Dome y={0.07} a={HR + 0.04} c="#5a2a14" /><Back c="#5a2a14" len={0.68} /><mesh position={[-0.09, 0.2, 0.2]} rotation={[0.35, 0, 0.3]} scale={[1, 0.35, 0.6]} material={M('#5a2a14', 0.6)}><sphereGeometry args={[0.2, 24, 16]} /></mesh></group>;
  const c = kind === 'rich' ? '#e8c050' : kind === 'kevin' ? '#4a2410' : HAIRC[n % 5];
  if (kind === 'folk' && n % 3 === 0) return <group><Dome y={0.09} a={HR + 0.04} c={c} /><Back c={c} len={0.46} /></group>;
  return <group><Dome y={0.1} a={HR + 0.035} c={c} /><Back c={c} len={0.3} />{[[-0.13, 0.25, 0.17, 0.5], [0.03, 0.29, 0.19, 0.15], [0.16, 0.24, 0.14, -0.45]].map(([x, y, z, r], k) => <mesh key={k} position={[x, y, z]} rotation={[0.3, 0, r]} scale={[1, 0.45, 0.7]} material={M(c, 0.6)} castShadow><sphereGeometry args={[kind === 'rich' && k === 1 ? 0.17 : 0.135, 24, 16]} /></mesh>)}</group>; };

export type ToonP = Pose & {p?: V3; ry?: number; s?: number; kind: Kind; mood?: Mood; open?: number; nod?: number; turn?: number; px?: number; py?: number; grin?: boolean; evil?: boolean; spread?: number; i?: number};
/** one character. Faces +z. arms: 0 down, PI/2 forward, PI up */
export const Toon: React.FC<ToonP> = ({p = [0, 0, 0], ry = 0, s = 1, kind, mood = 'calm', open = 0, al = 0, ar = 0, ll = 0, lr = 0, nod = 0, turn = 0, px = 0, grin, evil, spread = 0, i = 0}) => {
  const f = useCurrentFrame(), ink = kind === 'shadow', br = Math.sin(f * 0.12 + p[0] * 3), L = 0.72,
    skin = evil ? '#8a8a70' : ({leo: '#f2bd8c', kevin: '#c98d62', rich: '#f6cfa6', grandma: '#eec09a', mom: '#f2bd8c'} as any)[kind] ?? ['#f2bd8c', '#c98d62', '#f6cfa6', '#8a5a3a'][i % 4],
    top = ink || evil ? undefined : kind === 'folk' ? folkCloth(i) : CLOTH[kind](), low = ink || evil ? undefined : CLOTH[kind === 'leo' ? 'jeans' : 'slacks'](),
    sleeve = evil ? '#2a1c24' : kind === 'folk' ? FOLK[i % 6] : ({leo: '#f4741c', kevin: '#1d8a5a', grandma: '#8a4ac8', mom: '#d8387a'} as any)[kind] ?? '#2a2a44',
    blink = (f + Math.round(p[0] * 17)) % 83 < 4 ? 1 : 0, mouth = open > 0.6 ? 3 : open > 0.35 ? 2 : open > 0.12 ? 1 : 0;
  return <group position={p} rotation={[0, ry, 0]} scale={s}>
    {([[-1, lr], [1, ll]] as const).map(([q, a]) => <group key={q} position={[q * 0.181, L, 0]} rotation={[-a, 0, 0]}><B s={[0.356, 0.64, 0.36]} p={[0, -0.32, 0]} map={low} c={evil ? '#141422' : '#fff'} ink={ink} e={0.012} /><B s={[0.358, 0.085, 0.362]} p={[0, -0.677, 0]} c={kind === 'rich' || evil ? '#141418' : '#f4f2ec'} ink={ink} e={0.012} /></group>)}
    <group position={[0, L, 0]} scale={[1, 1 + br * 0.006, 1]}>
      <B s={[0.72, 0.72, 0.36]} p={[0, 0.36, 0]} map={top} c={evil ? sleeve : '#fff'} ink={ink} e={0.015} />
      {([[-1, ar], [1, al]] as const).map(([q, a]) => <group key={q} position={[q * 0.545, 0.56, 0]} rotation={[-a, 0, q * (0.02 + br * 0.012 + spread)]}><B s={[0.356, 0.5, 0.36]} p={[0, -0.09, 0]} c={sleeve} ink={ink} e={0.015} /><B s={[0.354, 0.22, 0.358]} p={[0, -0.45, 0]} c={skin} ink={ink} e={0.015} /></group>)}
      <group position={[0, 0.72, 0]} rotation={[nod, turn + br * 0.015, br * 0.015]}><group position={[0, HH / 2, 0]} scale={1.08}>
        <mesh geometry={headG} material={ink ? InkM : M(skin, 0.45)} castShadow />
        {ink ? <>{[-0.1, 0.1].map((x) => <mesh key={x} position={[x, 0.04, HR - 0.012]} scale={[1, mood === 'angry' ? 0.55 : 1.25, 0.35]} rotation={[0, 0, mood === 'angry' ? Math.sign(x) * 0.4 : 0]}><sphereGeometry args={[0.052, 20, 16]} /><meshBasicMaterial color={[5, 5, 5] as any} /></mesh>)}{grin && <group position={[0, -0.11, HR]}>{[...Array(7)].map((_, k) => <mesh key={k} position={[(k - 3) * 0.038, ((k - 3) ** 2) * 0.006, -Math.abs(k - 3) * 0.008]}><boxGeometry args={[0.028, 0.042, 0.01]} /><meshBasicMaterial color={[3, 3, 3] as any} /></mesh>)}</group>}</>
          : <><Face t={face(mood, mouth, Math.round(px), blink, evil ? 'evil' : 'none')} glow={evil} /><Hair kind={kind} i={i} /></>}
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
/** block dog with big eyes */
export const Pup: React.FC<{p?: V3; ry?: number; s?: number; evil?: boolean}> = ({p = [0, 0, 0], ry = 0, s = 1, evil}) => { const f = useCurrentFrame(), c = evil ? '#4a3418' : '#d8902c', d = evil ? '#1c1008' : '#8a4a14'; return <group position={p} rotation={[0, ry, 0]} scale={s}>
  <B s={[0.56, 0.42, 0.8]} p={[0, 0.52, -0.2]} c={c} e={0.12} />{[-0.18, 0.18].map((x) => [-0.48, 0.1].map((z) => <B key={x + ':' + z} s={[0.17, 0.34, 0.18]} p={[x, 0.17, z]} c={c} e={0.05} />))}<B s={[0.1, 0.36, 0.1]} p={[0, 0.82, -0.58]} r={[-0.5, 0, Math.sin(f * 0.6) * 0.4]} c={d} />
  <group position={[0, 0.98, 0.2]}><B s={[0.66, 0.58, 0.52]} c={c} e={0.16} /><B s={[0.36, 0.24, 0.24]} p={[0, -0.13, 0.33]} c="#f4e0b8" e={0.08} /><Ball a={0.065} p={[0, -0.05, 0.46]} c="#141010" r={0.2} />{!evil && <Ball a={0.07} p={[0, -0.29, 0.36]} s={[0.9, 1.5, 0.35]} c="#e8545c" />}{[-1, 1].map((q) => <B key={q} s={[0.16, 0.42, 0.2]} p={[q * 0.38, 0.06, -0.04]} r={[0, 0, q * 0.35]} c={d} e={0.07} />)}
    {[-0.15, 0.15].map((x) => <group key={x} position={[x, 0.09, 0.262]}><Ball a={0.095} s={[1, 1.1, 0.5]} c={evil ? '#0a0408' : '#ffffff'} r={0.2} />{evil ? <mesh position={[0, 0, 0.06]}><sphereGeometry args={[0.038, 14, 10]} /><meshBasicMaterial color={[7, 1.2, 0.8] as any} /></mesh> : <><Ball a={0.05} p={[0, -0.01, 0.05]} s={[1, 1, 0.4]} c="#140a04" r={0.1} /><mesh position={[0.02, 0.025, 0.075]}><sphereGeometry args={[0.014, 8, 6]} /><meshBasicMaterial color={[3, 3, 3] as any} /></mesh></>}</group>)}</group></group>; };
/** close view of a house window: whoever is inside, and curtains that slide shut */
export const WinFront: React.FC<{c: string; close: number; dark?: boolean; children?: React.ReactNode}> = ({c, close, dark, children}) => { const wall = paint('brk' + c, 512, 512, (g) => { rect(g, 'rgba(0,0,0,1)', 0, 0, 512, 512); rect(g, c, 0, 0, 512, 512); for (let y = 0; y < 12; y++) { rect(g, 'rgba(0,0,0,.28)', 0, y * 43, 512, 5); for (let x = 0; x < 6; x++) { rect(g, 'rgba(0,0,0,.28)', x * 90 + (y % 2) * 45, y * 43, 5, 43); rect(g, hash(x, y) > 0.5 ? 'rgba(255,255,255,.12)' : 'rgba(0,0,0,.1)', x * 90 + (y % 2) * 45 + 5, y * 43 + 5, 85, 38); } } });
  return <group>{([[-2.45, 1.6, 3.1, 4.2], [2.45, 1.6, 3.1, 4.2], [0, 0.25, 1.8, 1.0], [0, 3.25, 1.8, 0.9]] as const).map(([x, y, w, h], i) => <Plane key={i} w={w} h={h} p={[x, y, 0.08]} map={wall} />)}
    {[-0.96, 0.96].map((x) => <B key={x} s={[0.15, 2.25, 0.2]} p={[x, 1.79, 0.1]} c="#f4f0e4" />)}<B s={[2.3, 0.16, 0.42]} p={[0, 0.68, 0.18]} c="#f4f0e4" /><B s={[2.2, 0.15, 0.2]} p={[0, 2.89, 0.1]} c="#f4f0e4" />
    <Plane w={6} h={4.2} p={[0, 1.6, -3]} map={paper(dark ? '#181c30' : '#c89058', dark ? '#242a44' : '#e8b878')} /><mesh position={[0, 0, -1.5]} rotation={[-P / 2, 0, 0]}><planeGeometry args={[6, 3]} /><meshStandardMaterial color={dark ? '#10121c' : '#7a4a24'} /></mesh>
    <pointLight position={[0, 2.7, -0.5]} intensity={dark ? 2 : 8} distance={4} color={dark ? '#6080ff' : '#ffc878'} />{children}
    {[-1, 1].map((q) => [...Array(7)].map((_, i) => { const w = 0.045 + (0.133 - 0.045) * close; return <Cyl key={q + ':' + i} a={w * 0.62} h={2.12} p={[q * (0.9 - w * (i + 0.5)), 1.79, -0.12 + (i % 2) * 0.05]} c={i % 2 ? '#b82c3c' : '#8a1c2c'} r={0.85} />; }))}</group>; };
export {B};
