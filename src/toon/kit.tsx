/** chunky inked cartoon people and a bright town; same props as the rbx2 kit so the story engine can swap */
import React from 'react';
import * as THREE from 'three';
import {useCurrentFrame} from 'remotion';
import type {V3} from '../kit';
import type {AP, Arm} from '../rbx2/kit';
import {hash} from '../rbx2/kit';
const P = Math.PI;
const cache = new Map<string, any>();
const once = <T,>(k: string, f: () => T): T => { if (!cache.has(k)) cache.set(k, f()); return cache.get(k); };
const mat = (c: string, r = 0.55) => once('m' + c + r, () => new THREE.MeshStandardMaterial({color: c, roughness: r, emissive: c, emissiveIntensity: 0.06}));
const INK = once('ink', () => new THREE.MeshBasicMaterial({color: '#140d12', side: THREE.BackSide}));
const sphere = (a: number) => once('s' + a, () => new THREE.SphereGeometry(a, 36, 26));
const caps = (a: number, h: number) => once('c' + a + h, () => new THREE.CapsuleGeometry(a, h, 8, 24));
type M = {p?: V3; r?: V3; s?: V3; c: string; rough?: number; ink?: number};
const Inked: React.FC<M & {geo: THREE.BufferGeometry; children?: React.ReactNode}> = ({p, r, s, c, geo, rough, ink = 1.07, children}) => <group position={p} rotation={r} scale={s}><mesh geometry={geo} material={mat(c, rough)} castShadow />{ink > 1 && <mesh geometry={geo} material={INK} scale={ink} />}{children}</group>;
const Ball: React.FC<M & {a: number}> = ({a, ...m}) => <Inked geo={sphere(a)} {...m} />;
const Cap: React.FC<M & {a: number; h: number}> = ({a, h, ...m}) => <Inked geo={caps(a, h)} {...m} />;
const Flat: React.FC<{a: number; c: string; p?: V3; s?: V3; r?: V3}> = ({a, c, p, s, r}) => <mesh position={p} scale={s} rotation={r} geometry={sphere(a)} material={once('f' + c, () => new THREE.MeshBasicMaterial({color: c}))} />;

const Face: React.FC<{q: NonNullable<AP['face']>; f: number}> = ({q: {mood = 'calm', mouth = 0, px = 0, py = 0, blink = 0, lash, stache}, f}) => {
  const big = mood === 'scared' ? 1.22 : 1, lid = Math.max(0.08, 1 - blink), open = Math.max(mouth, mood === 'scared' ? 0.75 + Math.abs(Math.sin(f * 0.7)) * 0.25 : 0);
  const brow = {calm: [0, 0], sad: [0.02, -0.35], scared: [0.09, -0.28], happy: [0.05, 0.08], angry: [-0.05, 0.48], odd: [0, 0.15]}[mood] ?? [0, 0];
  return <group position={[0, 0, 0.43]}>
    {[-1, 1].map((d) => <group key={d} position={[d * 0.175, 0.07, 0]}>
      <group scale={[big, big * 1.18 * lid, 0.55]}><Ball a={0.14} c="#ffffff" rough={0.2} ink={1.13} /></group>
      <group position={[px * 0.05, py * 0.05, 0.085]} scale={[1, lid, 0.5]}><Flat a={0.072} c="#160f14" /><Flat a={0.024} c="#ffffff" p={[0.025, 0.03, 0.07]} /></group>
      <group position={[0, 0.215 + brow[0] + (mood === 'odd' && d > 0 ? 0.07 : 0), 0.06]} rotation={[0, 0, d * brow[1]]}><Cap a={0.028} h={0.17} r={[0, 0, P / 2]} c="#4a2a14" ink={1} /></group>
      {lash && <Flat a={0.05} c="#160f14" p={[d * 0.13, 0.12, 0.05]} s={[1.3, 0.3, 0.3]} r={[0, 0, d * 0.6]} />}
      <Flat a={0.07} c="#ff8a8a" p={[d * 0.1, -0.17, -0.01]} s={[1, 0.55, 0.3]} />
    </group>)}
    <Ball a={0.062} p={[0, -0.075, 0.07]} c="#f2ad80" ink={1.1} />
    {open > 0.12 ? <group position={[0, -0.22, 0.035]} scale={[mood === 'happy' ? 1.35 : 1, 0.35 + open * 0.95, 0.4]}><Flat a={0.115} c="#3a0a12" /><Flat a={0.06} c="#ff6a78" p={[0, -0.06, 0.08]} s={[1, 0.6, 0.5]} />{mood !== 'scared' && <mesh position={[0, 0.075, 0.1]} material={mat('#ffffff', 0.3)}><boxGeometry args={[0.13, 0.035, 0.02]} /></mesh>}</group>
      : <mesh position={[0, mood === 'sad' || mood === 'angry' ? -0.26 : -0.19, 0.045]} rotation={[0, 0, mood === 'sad' || mood === 'angry' ? 0 : P]} material={INK}><torusGeometry args={[mood === 'happy' ? 0.12 : 0.09, 0.017, 8, 24, P]} /></mesh>}
    {stache && [-1, 1].map((d) => <group key={d} position={[d * 0.1, -0.15, 0.09]} rotation={[0, 0, d * 1.9]}><Cap a={0.05} h={0.13} c="#f4f1ea" ink={1.12} /></group>)}
  </group>;
};

const Limb: React.FC<{d: number; a: Arm; c: string; skin: string}> = ({d, a, c, skin}) => <group position={[d * 0.36, 1.2, 0]} rotation={[-a[0], 0, d * (a[1] + 0.12)]}><Cap a={0.11} h={0.2} p={[0, -0.16, 0]} c={c} /><group position={[0, -0.33, 0]} rotation={[-a[2], 0, 0]}><Cap a={0.095} h={0.16} p={[0, -0.11, 0]} c={c} /><Ball a={0.125} p={[0, -0.31, 0]} c={skin} /></group></group>;
type TP = AP & {girl?: boolean; topHat?: boolean; bun?: boolean};
export const Guy: React.FC<TP> = ({p = [0, 0, 0], r, ry = 0, s = 1, face = {}, skin = '#ffc59a', top = '#ff4a3a', low = '#2a5ad0', shoe = '#ffffff', hc = '#5a2e14', L = [0, 0.06, 0.12], R = [0, 0.06, 0.12], legL = [0, 0], legR = [0, 0], nod = 0, turn = 0, tilt = 0, lean = 0, hair = 'short', girl, topHat, bun}) => {
  const f = useCurrentFrame(), br = Math.sin(f * 0.13 + p[0] * 3), talk = face.mouth ?? 0, sq = 1 + br * 0.012 + talk * 0.045;
  return <group position={p} rotation={r ?? [0, ry, 0]} scale={s}>
    {([[-1, legR], [1, legL]] as const).map(([d, l]) => <group key={d} position={[d * 0.17, 0.66, 0]} rotation={[-l[0], 0, 0]}><Cap a={0.13} h={0.14} p={[0, -0.14, 0]} c={girl ? skin : low} /><group position={[0, -0.3, 0]} rotation={[l[1], 0, 0]}><Cap a={0.115} h={0.1} p={[0, -0.12, 0]} c={girl ? skin : low} /><Ball a={0.15} p={[0, -0.27, 0.06]} s={[1, 0.62, 1.4]} c={shoe} /></group></group>)}
    <group position={[0, 0.66, 0]} rotation={[lean, 0, 0]}><group position={[0, -0.66, 0]} scale={[1 / Math.sqrt(sq), sq, 1 / Math.sqrt(sq)]}>
      {girl ? <Inked geo={once('skirt', () => new THREE.CylinderGeometry(0.24, 0.55, 0.72, 32))} p={[0, 0.96, 0]} c={top} /> : <><Cap a={0.34} h={0.26} p={[0, 0.98, 0]} s={[1, 1, 0.82]} c={top} /><Cap a={0.345} h={0.02} p={[0, 0.74, 0]} s={[1, 0.5, 0.83]} c={low} /></>}
      {hair === 'beanie' && !girl && <>{[-0.07, 0.07].map((x) => <Cap key={x} a={0.016} h={0.2} p={[x, 1.08, 0.29]} c="#fff6e0" ink={1.3} />)}<Cap a={0.14} h={0.14} p={[0, 0.82, 0.2]} r={[0, 0, P / 2]} s={[0.55, 1, 0.6]} c="#e85a14" ink={1.08} /></>}
      <Limb d={-1} a={R} c={top} skin={skin} /><Limb d={1} a={L} c={top} skin={skin} />
      <group position={[0, 1.4, 0]} rotation={[nod - talk * 0.08, turn + br * 0.03, tilt + Math.sin(f * 0.09 + p[0]) * 0.04]}><group position={[0, 0.4, 0]}>
        <Ball a={0.5} s={[1.06, 0.98, 0.95]} c={skin} rough={0.5} ink={1.045} />
        {[-1, 1].map((d) => <Ball key={d} a={0.1} p={[d * 0.53, -0.02, 0]} s={[0.6, 1, 0.8]} c={skin} ink={1.15} />)}
        <Face q={face} f={f} />
        {hair === 'beanie' && <group position={[0, 0.24, -0.02]} rotation={[-0.12, 0, 0]}><Inked geo={once('dome', () => new THREE.SphereGeometry(0.545, 40, 24, 0, P * 2, 0, P * 0.5))} s={[1.06, 0.92, 1]} c="#ffcc10" rough={0.9} ink={1.05} /><Inked geo={once('band', () => new THREE.TorusGeometry(0.53, 0.085, 16, 48))} r={[P / 2, 0, 0]} s={[1.06, 1, 1.6]} c="#f4a800" rough={0.9} ink={1.02} /><Ball a={0.11} p={[0, 0.52, 0]} c="#ffdf50" ink={1.12} /></group>}
        {(hair === 'bob' || hair === 'bun' || hair === 'short' || bun) && <><Inked geo={once('hairdome', () => new THREE.SphereGeometry(0.535, 40, 24, 0, P * 2, 0, P * 0.38))} p={[0, 0.03, -0.03]} r={[-0.35, 0, 0]} s={[1.08, 1, 1]} c={hc} ink={1.03} />{hair === 'bob' && [-1, 1].map((d) => <Ball key={d} a={0.2} p={[d * 0.47, -0.08, -0.12]} s={[0.8, 1.5, 1]} c={hc} />)}{(hair === 'bun' || bun) && <Ball a={0.22} p={[0, 0.6, -0.12]} c={hc} />}</>}
        {hair === 'curly' && [...Array(15)].map((_, k) => { const a = k * 2.4, y = 0.2 + (k / 15) * 0.34, q = Math.sqrt(Math.max(0.05, 0.3 - y * y)) * 1.0; return <Ball key={k} a={0.17} p={[Math.cos(a) * q, y, Math.sin(a) * q - 0.1]} c={hc} ink={1.07} />; })}
        {topHat && <group position={[0, 0.44, 0]} rotation={[0, 0, -0.08]}><Inked geo={once('brim', () => new THREE.CylinderGeometry(0.55, 0.55, 0.06, 40))} c="#1c1a26" /><Inked geo={once('crown', () => new THREE.CylinderGeometry(0.34, 0.32, 0.55, 40))} p={[0, 0.3, 0]} c="#1c1a26" /><Inked geo={once('hb', () => new THREE.CylinderGeometry(0.345, 0.345, 0.11, 40))} p={[0, 0.1, 0]} c="#e8323c" ink={1} /></group>}
      </group></group>
    </group></group>
  </group>;
};
export const Leo: React.FC<AP> = (q) => <Guy hair="beanie" top="#ff7a1a" low="#2458c8" {...q} />;
export const Mom: React.FC<AP> = (q) => <Guy hair="bob" hc="#8a3a14" girl top="#e83a78" {...q} face={{lash: true, ...q.face}} />;
export const Kevin: React.FC<AP> = (q) => <Guy hair="curly" hc="#2a140c" skin="#b8713f" top="#12b89a" low="#6a4ab0" shoe="#ff3a3a" {...q} />;
export const Gran: React.FC<AP> = (q) => <Guy hair="bun" hc="#e8e6f0" girl top="#8a4ae0" {...q} face={{lash: true, ...q.face}} />;
export const Mayor: React.FC<AP> = (q) => <Guy hair="short" hc="#d8d6e0" topHat top="#26304a" low="#20263a" shoe="#14141a" {...q} face={{stache: true, ...q.face}} />;
export const Bell: React.FC<AP> = (q) => <Guy hair="bald" top="#c8202c" low="#2a2030" {...q} />;
export const Folk: React.FC<AP & {i?: number}> = ({i = 0, ...q}) => <Guy hair={(['short', 'bob', 'curly', 'bun'] as const)[i % 4]} hc={['#3a1c0c', '#c87820', '#181014', '#a83018'][(i + 1) % 4]} skin={['#ffc59a', '#c8844f', '#ffd9b8', '#9a5c34'][i % 4]} top={['#3ac84a', '#2a8aff', '#ffb020', '#e84ac0', '#20c8d8'][i % 5]} low={['#2a3a70', '#5a3a2a', '#303440'][i % 3]} {...q} />;

/* ---------- bright town ---------- */
const sky = () => once('sky', () => { const c = document.createElement('canvas'); c.width = 8; c.height = 512; const g = c.getContext('2d')!, r = g.createLinearGradient(0, 0, 0, 512); [[0, '#0a48c8'], [0.36, '#1e86f0'], [0.5, '#9ad8ff'], [1, '#9ad8ff']].forEach(([p, col]) => r.addColorStop(p as number, col as string)); g.fillStyle = r; g.fillRect(0, 0, 8, 512); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; });
const Bx: React.FC<{p: V3; s: V3; c: string; r?: V3; ink?: number; lit?: boolean}> = ({p, s, c, r, ink = 0.05, lit}) => <group position={p} rotation={r}><mesh castShadow receiveShadow material={lit ? once('l' + c, () => new THREE.MeshBasicMaterial({color: new THREE.Color(c).multiplyScalar(2.2)})) : mat(c, 0.7)}><boxGeometry args={s} /></mesh>{ink > 0 && <mesh material={INK}><boxGeometry args={[s[0] + ink, s[1] + ink, s[2] + ink]} /></mesh>}</group>;
const HC = [['#ff6a9a', '#8a2a8a'], ['#20c8b0', '#e8503a'], ['#ffc820', '#2a7ae0'], ['#9a6aff', '#ff8a20'], ['#4ab0ff', '#d8304a'], ['#ff8a4a', '#1a9a6a']];
const House: React.FC<{i: number; p: V3; ry: number; lit: number}> = ({i, p, ry, lit}) => { const [w, roof] = HC[i % HC.length], h = 3 + hash(i, 2) * 1.6; return <group position={p} rotation={[0, ry, 0]}>
  <Bx p={[0, h / 2, 0]} s={[4, h, 3]} c={w} ink={0.09} />
  <group position={[0, h + 0.85, 0]} rotation={[0, P / 4, 0]} scale={[1.12, 1, 0.88]}><Inked geo={once('roof', () => new THREE.ConeGeometry(3.05, 1.7, 4))} c={roof} ink={1.035} /></group>
  <Bx p={[0, 0.75, 1.52]} s={[0.85, 1.5, 0.08]} c="#6a2a14" /><Ball a={0.07} p={[0.24, 0.75, 1.6]} c="#ffd84a" />
  {[-1.25, 1.25].map((x) => [1.2, h - 0.75].map((y) => <group key={x + ':' + y}><Bx p={[x, y, 1.52]} s={[0.85, 0.85, 0.07]} c="#ffffff" /><Bx p={[x, y, 1.57]} s={[0.68, 0.68, 0.04]} c={lit > 0.3 ? '#ffd860' : '#5ac8ff'} lit={lit > 0.3} ink={0} /><Bx p={[x, y, 1.61]} s={[0.05, 0.7, 0.02]} c="#ffffff" ink={0} /><Bx p={[x, y, 1.61]} s={[0.7, 0.05, 0.02]} c="#ffffff" ink={0} /></group>))}
</group>; };
const Tree: React.FC<{p: V3; s?: number}> = ({p, s = 1}) => <group position={p} scale={s}><Cap a={0.16} h={1} p={[0, 0.6, 0]} c="#8a4a20" ink={1.12} />{[[0, 1.9, 0, 0.75], [-0.45, 1.55, 0.2, 0.5], [0.48, 1.6, 0.1, 0.52]].map(([x, y, z, a], k) => <Ball key={k} a={a} p={[x, y, z]} c={k ? '#2aa83a' : '#48d048'} ink={1.05} />)}</group>;
export const Town: React.FC<{lit?: number; f?: number}> = ({lit = 0, f = 0}) => { const night = lit > 0.3; return <group>
  <mesh renderOrder={-10}><sphereGeometry args={[150, 32, 24]} /><meshBasicMaterial map={sky()} color={new THREE.Color(night ? '#3a3a78' : lit > 0 ? '#ffb090' : '#ffffff').multiplyScalar(night ? 1 : 2.4)} side={THREE.BackSide} fog={false} toneMapped /></mesh>
  <Bx p={[0, -0.11, -24]} s={[60, 0.2, 80]} c="#48c038" ink={0} />
  <Bx p={[0, 0, -24]} s={[5.6, 0.03, 80]} c="#4a4a60" ink={0} />{[...Array(26)].map((_, i) => <Bx key={i} p={[0, 0.025, 8 - i * 2.4]} s={[0.16, 0.01, 1.2]} c="#ffd420" ink={0} />)}
  {[-1, 1].map((d) => <React.Fragment key={d}><Bx p={[d * 3.45, 0.06, -24]} s={[1.3, 0.12, 80]} c="#d8d0e0" ink={0} />{[...Array(8)].map((_, i) => <React.Fragment key={i}><House i={i * 2 + (d > 0 ? 1 : 0)} p={[d * 7, 0, -1 - i * 5]} ry={-d * P / 2.6} lit={lit} /><Tree p={[d * 4.5, 0, -3.4 - i * 5]} s={0.9 + hash(i, d + 3) * 0.35} /></React.Fragment>)}</React.Fragment>)}
  {[...Array(9)].map((_, i) => <Ball key={'h' + i} a={7 + hash(i, 5) * 5} p={[-44 + i * 11, -3, -52 - hash(i, 2) * 8]} c={i % 2 ? '#2fa848' : '#58cc50'} ink={1.012} />)}
  {!night && [...Array(6)].map((_, i) => <group key={'cl' + i} position={[((i * 13 + f * 0.015) % 60) - 30, 11 + hash(i, 7) * 7, -40]}>{[[0, 0, 1.8], [1.7, -0.2, 1.3], [-1.7, -0.3, 1.2], [0.6, 0.8, 1.2]].map(([x, y, a], k) => <Flat key={k} a={a} c="#ffffff" p={[x, y, 0]} />)}</group>)}
  {!night && <group position={[9, 15, -45]}><Flat a={2.6} c="#fff27a" /></group>}
</group>; };
