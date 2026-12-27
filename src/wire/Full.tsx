/** why power lines sag: two linemen, one winter */
import React from 'react';
import {Audio, staticFile, useCurrentFrame} from 'remotion';
import type {V3} from '../kit';
import {Badge, Words} from '../real/kit';
import {Bx, Cy, Sp, Glow} from '../cine/kit';
import {Stage, Sign, Floor} from '../scaf/kit';
import {Top} from '../real/x';
import {P, INK, Wall, Clouds} from '../gag/kit';
import {sm, mix} from '../stick/kit';
import {V, go, Dude, Puff, type TLV} from '../vk';
import tl from './timeline.json';
const T = tl as unknown as TLV, N = T.total, v = V(T);
const Pole: React.FC<{x: number; z: number; h: number}> = ({x, z, h}) => <group position={[x, 0, z]}><Cy a={0.07} h={h} p={[0, h / 2, 0]} k="wood" c="#8a5a3a" /><Bx s={[0.42, 0.07, 0.09]} p={[0, h - 0.08, 0]} k="wood" c="#6a4028" /><Sp a={0.055} p={[0, h + 0.02, 0]} k="gloss" c="#7fd8ff" /></group>;
/** a hanging wire drawn as beads; snap>0 drops the two halves */
const Line: React.FC<{y: number; z: number; sag: number; c?: string; shake?: number; snap?: number; f: number}> = ({y, z, sag, c = INK, shake = 0, snap = 0, f}) => <group>{[...Array(91)].map((_, i) => { const u = i / 90; let x = mix(-1.15, 1.15, u), h = y - sag * 4 * u * (1 - u) + Math.sin(f * 2.1) * shake * Math.sin(u * P); if (snap > 0) { const s = u < 0.5 ? u : 1 - u, side = u < 0.5 ? -1 : 1, a = snap * 1.05, l = s * 1.9; x = side * (1.15 - l * Math.cos(a)); h = y - l * Math.sin(a); } return <Sp key={i} a={0.024} p={[x, h, z]} k="gloss" c={c} cast={false} />; })}</group>;
const Snow: React.FC<{f: number}> = ({f}) => <>{[...Array(70)].map((_, i) => <Sp key={i} a={0.02 + (i % 3) * 0.006} p={[((i * 0.619) % 4.4) - 2.2 + Math.sin(f * 0.05 + i) * 0.08, 3.6 - ((f * (0.012 + (i % 4) * 0.003) + i * 0.273) % 3.7), ((i * 0.37) % 2.4) - 1.4]} k="gloss" c="#fff" glow={0.6} gc="#fff" cast={false} />)}</>;
const Sparks: React.FC<{f: number; a: number; p: V3}> = ({f, a, p}) => { const u = f - a; if (u < 0 || u > 45) return null; return <group position={p}>{[...Array(30)].map((_, i) => { const q = i * 2.4, s = 0.012 + (i % 5) * 0.005; return <Sp key={i} a={0.028 * (1 - u / 45)} p={[Math.cos(q) * u * s, Math.sin(q) * u * s - u * u * 0.0007, Math.sin(i) * 0.2]} k="gloss" c="#ffe25a" glow={3} gc="#ffd23f" cast={false} />; })}</group>; };
const Home: React.FC<{x: number; c: string; lit: boolean}> = ({x, c, lit}) => <group position={[x, 0, -2.6]}><Bx s={[1.1, 1.0, 0.8]} p={[0, 0.5, 0]} e={0.05} k="gloss" c={c} /><mesh position={[0, 1.3, 0]} rotation={[0, P / 4, 0]} castShadow><coneGeometry args={[0.9, 0.6, 4]} /><meshStandardMaterial color="#7a4ab0" /></mesh>{[-0.26, 0.26].map((q) => <Glow key={q} s={[0.3, 0.3, 0.02]} p={[q, 0.55, 0.42]} c={lit ? '#ffd98a' : '#20243a'} i={lit ? 1.4 : 0.1} />)}</group>;
export const Wire_: React.FC = () => {
  const f = useCurrentFrame(), {a, e, w} = v;
  const lm = v.m('YOU', f), nm = v.m('NICK', f);
  const hook = f < a('n1') + 30, winter = hook || (f >= a('n3') && f < a('n8')), night = hook || (f >= w('n6', 'snap') - 4 && f < a('n7'));
  const snapAt = w('n6', 'snap') - 3;
  const snap = hook ? Math.min(1, (f + 7) / 16) : f >= snapAt && f < a('n8') ? sm(snapAt, snapAt + 16, f) : 0;
  const cold = sm(w('n3', 'shrink') - 20, e('n4'), f);
  const summer = sm(a('n8'), a('n8') + 40, f);
  const leoSag = f < a('n3') ? 0.42 : f < a('n8') ? mix(0.42, 0.22, cold) : mix(0.34, 0.5, summer);
  const pull = sm(a('n2'), w('n2', 'straight') + 6, f);
  const nickSag = f < a('n2') && !hook ? 0.3 : mix(0.3, 0.02, hook ? 1 : pull);
  const stress = f >= a('n5') && f < snapAt ? sm(a('n5'), a('n5') + 30, f) : 0;
  const nickHead: V3 = [0.72, 1.5, 0.55], leoHead: V3 = [-0.72, 1.5, 0.55];
  let cam: V3 = [0, 1.9, 6.4], look: V3 = [0, 1.6, 0], sh = 0;
  const wide = (p: number, q: number) => go(f, p, q, [0, 1.95, 6.6], [0, 1.85, 5.9]);
  const close = (h: V3, p: number, q: number): V3 => go(f, p, q, [h[0] * 0.55, 1.65, 3.7], [h[0] * 0.75, 1.6, 3.1]);
  const at = (h: V3) => { look = [h[0] * 0.85, 1.55, 0.3]; };
  if (hook) { cam = go(f, 0, a('n1') + 30, [0.2, 2.0, 5.2], [0, 1.95, 6.2]); sh = f < 16 ? 2 : 0; }
  else if (f < a('k1')) cam = wide(a('n1'), a('k1'));
  else if (f < a('y1')) { cam = close(nickHead, a('k1'), a('y1')); at(nickHead); }
  else if (f < a('n2')) { cam = close(leoHead, a('y1'), a('n2')); at(leoHead); }
  else if (f < a('k2')) cam = wide(a('n2'), a('k2'));
  else if (f < a('n3')) { cam = close(nickHead, a('k2'), a('n3')); at(nickHead); }
  else if (f < a('k3')) { cam = go(f, a('n3'), a('k3'), [0, 2.1, 6.4], [0, 2.3, 4.8]); look = [0, 2.1, 0]; sh = stress * 0.6; }
  else if (f < a('n6')) { cam = close(nickHead, a('k3'), a('n6')); at(nickHead); sh = 0.8; }
  else if (f < a('k4')) { cam = wide(a('n6'), a('k4')); sh = f > snapAt && f < snapAt + 14 ? 2.2 : 0; }
  else if (f < a('n7')) { cam = close(nickHead, a('k4'), a('n7')); at(nickHead); }
  else if (f < a('y2')) cam = wide(a('n7'), a('y2'));
  else cam = go(f, a('y2'), N, [-0.1, 1.85, 5.9], [-0.15, 1.75, 5.1]);
  const broken = snap > 0.2, smug = f >= a('k2') && f < a('n5');
  const body = <>
    <Wall c={night ? '#1e2458' : winter ? '#9fc4e8' : '#8fd8ff'} />{!night && <Clouds f={f} v={0.01} z={-8} y={3.8} />}
    <Floor c={winter ? '#e8f2fb' : '#79c35c'} />
    {summer > 0 && <Sp a={0.34} p={[0.85, 3.35, -2]} k="gloss" c="#ffe25a" glow={1.8} gc="#ffd23f" cast={false} />}
    <Home x={-1.15} c="#ffcf5a" lit /><Home x={1.15} c="#8fd0ff" lit={!broken} />
    {[-1.15, 1.15].map((x) => <React.Fragment key={x}><Pole x={x} z={-0.75} h={2.85} /><Pole x={x} z={0} h={2.25} /></React.Fragment>)}
    <Line f={f} y={2.87} z={-0.75} sag={nickSag} c={stress > 0.3 && Math.floor(f / 4) % 2 ? '#ff3a3a' : INK} shake={stress * 0.035} snap={snap} />
    <Line f={f} y={2.27} z={0} sag={leoSag} />
    <Sparks f={f} a={hook ? -5 : snapAt + 2} p={[0, 2.8, -0.6]} />
    <Dude p={[-0.72, 0, 0.55]} ry={0.25} top="#ff8a2a" hair="beanie" mouth={lm} brow={f >= a('y1') && f < a('n2') ? -0.3 : 0.2} smile={1} look={[0.4, 0]} hr={f >= a('y2') ? [-0.34, 1.35, 0.3] : undefined} />
    <Dude p={[0.72, 0, 0.55]} ry={-0.25} top="#3fae6a" hair="short" hc="#2a2230" mouth={nm} brow={smug ? -0.6 : broken || stress > 0 ? 1.6 : -0.2} lid={smug ? 0.35 : 0} smile={smug ? 1 : -1} look={broken || stress > 0 ? [0, 0.7] : [-0.4, 0]} hl={f >= a('k3') && f < a('n7') ? [0.26, 1.42, 0.22] : undefined} hr={f >= a('k3') && f < a('n7') ? [-0.26, 1.42, 0.22] : undefined} />
    {winter && <Snow f={f} />}
    {f >= w('n7', 'room') - 3 && f < a('n8') && <Sign p={[-0.1, 1.0, 1.15]} w={0.95} h={0.4} t="SAG =|ROOM TO SHRINK" c="#ffd21f" />}
    {f >= a('n8') + 20 && f < a('y2') && <Sign p={[0, 1.0, 1.15]} w={0.95} h={0.4} t="SUMMER:|EVEN SAGGIER" c="#ffd21f" />}
    <Puff p={[0.72, 1.9, 0.6]} f={f} a={a('k3')} c="#cfe8ff" s={0.6} />
  </>;
  return <Stage f={f} cam={cam} look={look} sh={sh} bg="#8fd8ff" body={body}><Top t="why do wires SAG?" b={a('k1')} s={92} /><Words lines={T.lines} y={1430} /><Badge a={N - 44} y={1640} /></Stage>;
};
export {Wire_ as Wire};
export const WireSound: React.FC = () => <Audio src={staticFile('wire.wav')} />;
export const WIRE_N = N;
