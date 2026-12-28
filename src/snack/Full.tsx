/** 3 AM, a fridge with opinions, and a cake that is not yours */
import React from 'react';
import {Audio, staticFile, useCurrentFrame} from 'remotion';
import type {V3} from '../kit';
import {FONT} from '../kit';
import {Badge, Words} from '../real/kit';
import {Bx, Cy, Sp, Glow} from '../cine/kit';
import {Stage, Sign, Floor, Confetti} from '../scaf/kit';
import {Room} from '../can/Full';
import {sm, mix} from '../stick/kit';
import {Top} from '../real/x';
import {P, INK} from '../gag/kit';
import {V, go, pip, Dude, Mug, Rings, Puff, Heart, sit, type TLV} from '../vk';
import tl from './timeline.json';
void [React, FONT, Glow, Sign, Floor, Confetti, Room, sm, mix, P, INK, pip, Mug, Rings, Puff, Heart, sit, Cy, Sp];
const T = tl as unknown as TLV, N = T.total, v = V(T);
const LEO = {top: '#ff8a2a', hair: 'beanie'} as const;


/** big fridge, hinge on the left; open 0..1. The face sits on the freezer door so it can talk with the big door open */
const Fridge: React.FC<{f: number; open: number; m?: number; brow?: number; lid?: number; smile?: number; look?: [number, number]; box?: boolean; cake?: number}> = ({f, open, m = 0, brow, lid, smile, look, box = true, cake = 0}) => { const lit = open > 0.05; return <group position={[0.75, 0, -1.0]}>
  <Bx s={[1.5, 3.05, 0.12]} p={[0, 1.6, -0.55]} k="gloss" c="#c8d0dc" />{[-0.72, 0.72].map((x) => <Bx key={x} s={[0.08, 3.05, 1.1]} p={[x, 1.6, 0]} k="gloss" c="#c8d0dc" />)}{[0.1, 3.12].map((y) => <Bx key={y} s={[1.5, 0.08, 1.1]} p={[0, y, 0]} k="gloss" c="#c8d0dc" />)}<Bx s={[1.42, 0.08, 1.0]} p={[0, 2.12, 0]} k="gloss" c="#c8d0dc" />
  <Bx s={[1.38, 1.96, 0.04]} p={[0, 1.12, -0.46]} k="gloss" c="#eef6ff" glow={lit ? 1.1 : 0.02} gc="#dff0ff" cast={false} />{[0.72, 1.32].map((y) => <Bx key={y} s={[1.36, 0.035, 0.85]} p={[0, y, -0.05]} k="gloss" c="#bfe0f4" />)}
  {/* mustard, half a lemon, the box */}<group position={[-0.42, 1.34, 0.1]}><Cy a={0.09} h={0.3} p={[0, 0.17, 0]} k="gloss" c="#ffc21a" /><Cy a={0.03} b={0.012} h={0.12} p={[0, 0.38, 0]} k="gloss" c="#e0a010" /></group><group position={[0.0, 1.34, 0.12]}><Sp a={0.12} s={[1.15, 1, 0.7]} p={[0, 0.12, 0]} k="gloss" c="#ffe23a" /><Sp a={0.1} s={[1.1, 0.95, 0.1]} p={[0, 0.12, 0.085]} k="gloss" c="#fff6b0" cast={false} /></group>
  {box && <group position={[0.1, 0.92, 0.1]}><Bx s={[0.72, 0.34, 0.5]} e={0.03} k="gloss" c="#ff8ab0" /><Sign p={[0, 0.0, 0.27]} w={0.6} h={0.2} t="DAD'S" c="#fff" k="#d5262e" /></group>}{cake > 0 && <group position={[0.1, 0.76, 0.1]}><Cy a={0.28} h={0.2} p={[0, 0.1, 0]} k="gloss" c="#6a3a22" /><Cy a={0.29} h={0.06} p={[0, 0.22, 0]} k="gloss" c="#ff9ac0" /></group>}
  <group position={[-0.74, 1.12, 0.56]} rotation={[0, -open * 1.75, 0]}><Bx s={[1.46, 1.94, 0.12]} e={0.06} p={[0.73, 0, 0]} k="gloss" rough={0.3} c="#5ac8c0" /><Bx s={[0.06, 0.7, 0.1]} p={[1.32, 0.3, 0.1]} e={0.03} k="gloss" c="#eef1f6" />{[0.45, -0.1, -0.6].map((y) => <Bx key={y} s={[1.2, 0.16, 0.14]} p={[0.73, y, -0.12]} k="gloss" c="#dcecf6" />)}</group>
  <group position={[0, 2.62, 0.56]}><Bx s={[1.46, 0.94, 0.12]} e={0.06} k="gloss" rough={0.3} c="#5ac8c0" /><Mug p={[0, 0.0, 0.08]} s={1.12} m={m} brow={brow} lid={lid} smile={smile} look={look} /></group>
</group>; };
const Kitchen: React.FC<{day?: boolean}> = ({day}) => { const c = (a: string, b: string) => (day ? a : b); return <><Bx s={[16, 7, 0.2]} p={[0, 3.5, -2.0]} k="gloss" c={c('#ffd9a0', '#2a3270')} cast={false} /><Floor c={c('#d8b890', '#3a3a6a')} />{[...Array(7)].map((_, i) => [...Array(5)].map((__, j) => (i + j) % 2 ? <Bx key={i + '-' + j} s={[0.8, 0.012, 0.8]} p={[-2.4 + i * 0.8, 0.004, -1.5 + j * 0.8]} k="gloss" c={c('#f4e4c8', '#4a4a80')} cast={false} /> : null))}
  <group position={[-1.55, 0, -1.35]}><Bx s={[1.9, 1.0, 0.8]} p={[0, 0.5, 0]} e={0.03} k="wood" c={c('#c98a55', '#5a4a7a')} /><Bx s={[2.0, 0.08, 0.9]} p={[0, 1.04, 0]} k="gloss" c={c('#f4f6fb', '#8a90c0')} />{[-0.47, 0.47].map((x) => <Sp key={x} a={0.04} p={[x + (x < 0 ? 0.35 : -0.35), 0.62, 0.42]} k="gloss" c="#ffd23f" />)}</group><group position={[-1.5, 2.45, -1.85]}><Bx s={[1.2, 1.1, 0.08]} k="gloss" c={c('#fff', '#9aa0d0')} /><Glow s={[1.05, 0.95, 0.02]} p={[0, 0, 0.05]} c={day ? '#8adcff' : '#101640'} i={1.2} />{!day && <Sp a={0.17} p={[0.25, 0.18, 0.08]} s={[1, 1, 0.2]} k="gloss" c="#fff6d0" glow={1.8} gc="#fff0b0" cast={false} />}</group></>; };
const Pj = {top: '#6aa8ff', low: '#6aa8ff', hair: 'beanie', shoe: '#ff9ac0'} as const;
export const Snack_: React.FC = () => { const f = useCurrentFrame(), {a, e, w} = v, gm = v.m('BALD', f), ym = v.m('YOU', f), dm = v.m('FRIEND', f);
  let cam: V3, look: V3 = [0.2, 1.5, 0], sh = 0, open = 0, leo: any = {}, fr: any = {}, day = false, dad: any = null, box = true, extra: React.ReactNode = null; const L: V3 = [-0.55, 0, 0.35];
  const face = (p: number, q: number): V3 => go(f, p, q, [0.6, 2.35, 3.0], [0.72, 2.5, 2.2]), two = (p: number, q: number): V3 => go(f, p, q, [0.15, 1.9, 5.6], [0.15, 1.85, 5.0]), me = (p: number, q: number): V3 => go(f, p, q, [-0.6, 1.62, 3.6], [-0.58, 1.55, 3.0]);
  const swing = (t: number) => sm(t, t + 9, f);
  if (f < a('g1')) { open = swing(14); cam = go(f, 0, a('g1'), [0.2, 1.8, 6.2], [0.15, 1.85, 5.2]); leo = {lid: 0.55, brow: 0.3, smile: -0.2, look: [0.6, 0], hl: [0.42, 1.1, 0.1]}; fr = {lid: 0.95}; }
  else if (f < a('y1')) { open = 1; cam = face(a('g1'), a('y1')); look = [0.75, 2.45, -0.4]; fr = {lid: 0.5, brow: -0.2, look: [-0.5, -0.4]}; }
  else if (f < a('g2')) { open = 1; cam = me(a('y1'), a('g2')); look = [-0.55, 1.45, 0.3]; leo = {brow: 0.6, smile: 0.4, look: [0.5, 0.4]}; }
  else if (f < a('y2')) { open = 1; cam = two(a('g2'), a('y2')); look = [0.2, 1.7, 0]; fr = {brow: -0.5, lid: 0.3, look: [-0.6, -0.5], smile: -0.4}; leo = {smile: -0.3, look: [0.4, 0.6]}; if (f > w('g2', 'pizza') - 5) extra = <group position={[-0.45, 2.55, 0.4]} rotation={[0.3, 0, Math.sin(f * 0.1) * 0.15]} scale={pip(f, w('g2', 'pizza') - 5)}><Cy a={0.34} h={0.05} r={[P / 2, 0, 0]} k="gloss" c="#e8a03a" /><Cy a={0.29} h={0.06} r={[P / 2, 0, 0]} k="gloss" c="#ffd860" />{[0, 1, 2, 3, 4].map((i) => <Cy key={i} a={0.055} h={0.07} p={[Math.cos(i * 1.26) * 0.17, Math.sin(i * 1.26) * 0.17, 0]} r={[P / 2, 0, 0]} k="gloss" c="#d5362e" />)}<Bx s={[0.95, 0.09, 0.05]} p={[0, 0, 0.1]} r={[0, 0, 0.75]} k="gloss" c="#ff2a3a" /></group>; }
  else if (f < a('g3')) { open = 1; cam = me(a('y2'), a('g3')); look = [-0.55, 1.45, 0.3]; leo = {brow: 0.9, smile: 0.7, look: [0.7, 0], hl: [0.4, 1.35, 0.1]}; }
  else if (f < a('n2')) { open = 1; const k = f > w('g3', 'dreams') - 5; cam = k ? face(w('g3', 'dreams') - 5, a('n2')) : go(f, a('g3'), w('g3', 'dreams') - 5, [0.55, 1.75, 2.9], [0.55, 1.65, 2.2]); look = k ? [0.75, 2.45, -0.4] : [0.55, 1.5, -0.8]; fr = {lid: 0.3, brow: 0.5, smile: 0.5, look: [-0.4, -0.4]}; }
  else if (f < a('g4')) { const q = w('n2', 'open') - 4; open = f < q ? 1 - swing(a('n2') + 4) : swing(q); cam = two(a('n2'), a('g4')); look = [0.2, 1.6, 0]; leo = {brow: f > q ? 1.2 : -0.2, smile: f > q ? 0.8 : -0.3, look: [0.6, 0.1], hl: [0.45, 1.2, 0.05]}; fr = {lid: 0.6, brow: -0.6, look: [-0.5, -0.3]}; sh = f > a('n2') + 11 && f < a('n2') + 16 ? 1.2 : 0; }
  else if (f < a('y3')) { open = 1; cam = face(a('g4'), a('y3')); look = [0.75, 2.45, -0.4]; fr = {lid: 0.62, brow: -0.4, smile: -0.6, look: [0, 0]}; }
  else if (f < a('g5')) { open = 1; cam = two(a('y3'), a('g5')); look = [0.25, 1.45, 0]; leo = {brow: 1.0, smile: 0.5, look: [0.8, -0.4], hl: [0.6, 1.0, 0.15]}; fr = {brow: 1.5, look: [-0.5, -0.7], smile: -1}; }
  else if (f < a('n3')) { open = 1; cam = face(a('g5'), a('n3')); look = [0.75, 2.45, -0.4]; sh = 0.6; fr = {brow: -1.1, look: [-0.4, -0.3], smile: -1}; }
  else if (f < a('d1')) { open = 1; const t = f > w('n3', 'box') - 2; cam = go(f, a('n3'), a('d1'), [0.0, 1.75, 5.9], [-0.1, 1.65, 5.0]); look = [-0.02, 1.35, 0]; box = !t; leo = {brow: 1.1, smile: 1, look: [0.6, -0.4], hl: t ? [0.25, 1.12, 0.38] : [mix(0.4, 0.95, sm(a('n3'), w('n3', 'box'), f)), 1.0, mix(0.2, -0.35, sm(a('n3'), w('n3', 'box'), f))], hr: t ? [-0.05, 1.12, 0.38] : undefined}; fr = {brow: 1.8, smile: -1, look: [-0.5, -0.8]}; if (t) extra = <group position={[-0.42, 1.18, 0.86]}><Cy a={0.24} h={0.16} k="gloss" c="#6a3a22" /><Cy a={0.25} h={0.05} p={[0, 0.1, 0]} k="gloss" c="#ff9ac0" /><Sp a={0.045} p={[0, 0.16, 0]} k="gloss" c="#ff2a3a" /></group>; }
  else if (f < a('y4')) { day = true; open = 0; box = false; cam = go(f, a('d1'), a('y4'), [-0.35, 1.8, 4.2], [-0.5, 1.75, 3.1]); look = [-0.55, 1.6, 0.2]; sh = 1.1; dad = {brow: -1.5, smile: -1, hl: [0.42, 1.2, 0.2], hr: [-0.42, 1.2, 0.2]}; fr = {brow: 1, look: [-0.6, -0.2], smile: 0}; }
  else if (f < a('g6')) { day = true; box = false; cam = go(f, a('y4'), a('g6'), [-0.2, 1.9, 7.2], [-0.15, 1.85, 6.6]); look = [-0.15, 1.6, 0]; leo = {brow: 1.3, smile: 0.5, look: [-0.5, 0], hl: [0.75, 1.45, 0.05], crumbs: true}; dad = {p: [-1.35, 0, 0.1], brow: -0.9, smile: -1, look: [0.8, 0]}; fr = {brow: 1.7, smile: -1, look: [-0.7, -0.3], m: 0.2}; }
  else { day = true; box = false; cam = face(a('g6'), N); look = [0.75, 2.45, -0.4]; fr = {brow: 1.5, smile: -1, look: [-0.3, -0.5], lid: 0.15}; extra = <>{[-1, 1].map((q) => { const u = (f * 0.03 + (q > 0 ? 0.5 : 0)) % 1; return <Sp key={q} a={0.05} s={[0.8, 1.4, 0.6]} p={[0.75 + q * 0.2, 2.62 - u * 0.75, -0.2]} k="gloss" c="#6ad0ff" glow={0.5} gc="#6ad0ff" cast={false} />; })}</>; }
  const showLeo = !dad || dad.p, body = <><Kitchen day={day} /><Fridge f={f} open={open} m={gm} box={box} {...fr} />{open > 0.2 && !day && <pointLight position={[0.7, 1.2, 0.2]} intensity={7 * open} distance={5} color="#dff0ff" />}
    {showLeo && <Dude p={L} ry={0.25} {...Pj} mouth={ym} {...leo} on={leo.crumbs ? <>{[...Array(9)].map((_, i) => <Sp key={i} a={0.018 + (i % 3) * 0.008} p={[-0.12 + (i % 5) * 0.06, -0.13 + ((i * 7) % 4) * 0.03, 0.215]} k="gloss" c={i % 2 ? '#ff9ac0' : '#6a3a22'} cast={false} />)}</> : undefined} />}
    {dad && <Dude p={L} top="#d8404a" low="#5a4a3a" hair="bald" mouth={dm} s={1.06} {...dad} on={<Bx s={[0.17, 0.045, 0.04]} p={[0, -0.045, 0.22]} e={0.02} k="gloss" c="#5a3420" />} />}{extra}</>;
  return <Stage f={f} cam={cam} look={look} sh={sh} bg={day ? '#ffd9a0' : '#1c2258'} ki={day ? 190 : 85} env={day ? 0.52 : 0.34} warm={day ? '#fff1e0' : '#b8c8ff'} body={body}><Top t="your FRIDGE at 3 AM" b={a('g1')} s={88} /><Words lines={T.lines} y={1430} /><Badge a={N - 44} y={1640} /></Stage>; };
export {Snack_ as Snack};
export const SnackSound: React.FC = () => <Audio src={staticFile('snack.wav')} />;
export const SNACK_N = N;
