/** the group project: one person does everything */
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

const Desk: React.FC = () => <><Bx s={[3.6, 0.1, 0.9]} p={[0, 0.88, 0.55]} e={0.04} k="wood" c="#b8774a" />{[-1.6, 1.6].map((x) => <Bx key={x} s={[0.12, 0.85, 0.7]} p={[x, 0.43, 0.55]} k="wood" c="#8a5230" />)}</>;
const Laptop: React.FC<{p?: V3; on?: string}> = ({p = [0, 0.94, 0.72], on = '#8adcff'}) => <group position={p}><Bx s={[0.62, 0.03, 0.4]} k="gloss" c="#c8ced8" /><group position={[0, 0.02, 0.2]} rotation={[0.35, 0, 0]}><Bx s={[0.62, 0.4, 0.03]} p={[0, 0.2, 0]} k="gloss" c="#c8ced8" /><Sp a={0.045} p={[0, 0.2, 0.02]} s={[1, 1, 0.3]} k="gloss" c={on} glow={1.4} gc={on} cast={false} /></group></group>;
const Class: React.FC<{red?: boolean; board: string; door?: number}> = ({red, board, door = 0}) => <><Bx s={[16, 7, 0.2]} p={[0, 3.5, -2.6]} k="gloss" c={red ? '#5a1420' : '#f0c878'} cast={false} /><Floor c={red ? '#3a0c14' : '#c98a55'} /><Bx s={[3.0, 1.5, 0.1]} p={[-0.1, 2.35, -2.4]} e={0.04} k="wood" c="#8a5230" /><Bx s={[2.8, 1.3, 0.04]} p={[-0.1, 2.35, -2.34]} k="gloss" rough={0.9} c={red ? '#4a1018' : '#2f7a5a'} />{board && <Sign p={[-0.1, 2.35, -2.28]} w={2.3} h={0.75} t={board} c={red ? '#4a1018' : '#2f7a5a'} k="#fff" />}
  <group position={[2.35, 0, -2.42]}><Bx s={[1.1, 2.3, 0.06]} p={[0, 1.15, 0]} k="gloss" c="#5a3a24" /><group position={[-0.48, 0, 0.05]} rotation={[0, -door * 1.4, 0]}><Bx s={[0.96, 2.15, 0.06]} p={[0.48, 1.1, 0]} k="gloss" c="#4a90d0" /><Sp a={0.05} p={[0.84, 1.05, 0.06]} k="gloss" c="#ffd23f" /></group></group></>;
const Slide: React.FC<{p: V3; r: V3; i: number}> = ({p, r, i}) => <group position={p} rotation={r}><Bx s={[0.5, 0.34, 0.02]} e={0.01} k="gloss" c="#fff" /><Bx s={[0.4, 0.05, 0.02]} p={[0, 0.1, 0.012]} k="gloss" c={['#ff5a6a', '#3fa8ff', '#5ac86a', '#ffb020'][i % 4]} />{[0, 1, 2].map((k) => <Bx key={k} s={[0.36 - k * 0.06, 0.02, 0.02]} p={[0, 0.02 - k * 0.05, 0.012]} k="gloss" c="#aab2c2" />)}</group>;
const Prof: React.FC<{p: V3; m: number; f: number}> = ({p, m, f}) => <Dude p={p} top="#4a5a8a" low="#2a3048" hair="bun" hc="#8a8f9a" mouth={m} smile={1} brow={0.2} hl={[0.34, 1.3 + Math.sin(f * 0.2) * 0.04, 0.25]} hr={[-0.25, 0.8, 0.15]} />;
export const Group_: React.FC = () => { const f = useCurrentFrame(), {a, e, w} = v, ym = v.m('YOU', f), fm = v.m('FRIEND', f), tm = v.m('T', f), nm = v.m('N', f);
  let cam: V3, look: V3 = [0, 1.45, 0], sh = 0, leo: any = {}, fr: any = {}, th: any = null, board = 'DUE IN|1 HOUR', red = false, door = 0, extra: React.ReactNode = null;
  const typing = {hl: [0.14, 1.0 + Math.sin(f * 1.9) * 0.03, 0.6] as V3, hr: [-0.14, 1.0 + Math.cos(f * 1.9) * 0.03, 0.6] as V3}, L: V3 = [0, 0, 0], F: V3 = [-0.95, 0, -0.05], G: V3 = [0.95, 0, -0.05];
  const on = (p: V3, s: number, q: number): V3 => go(f, s, q, [p[0] * 0.8, 1.62, 3.4], [p[0] * 0.95, 1.55, 2.7]), at = (p: V3) => { look = [p[0], 1.42, 0]; };
  const clock = Math.max(0, 60 - Math.floor(f / 24));
  if (f < a('y1')) { cam = go(f, 0, a('y1'), [-0.45, 1.9, 5.8], [-0.4, 1.85, 5.2]); look = [-0.42, 1.5, 0]; board = 'DUE IN|1 HOUR'; leo = {brow: 1.4, smile: -1, ...typing}; fr = {lid: 0.8, smile: 0, hl: [0.1, 0.98, 0.45], hr: [-0.1, 0.98, 0.45]}; sh = 0.3; }
  else if (f < a('f1')) { cam = on(L, a('y1'), a('f1')); at(L); leo = {brow: 0.3, smile: 0.4, hl: [0.42, 1.15, 0.3], hr: [-0.42, 1.15, 0.3]}; }
  else if (f < a('y2')) { cam = go(f, a('f1'), a('y2'), [-0.75, 1.8, 4.4], [-0.9, 1.75, 3.9]); look = [-0.95, 1.6, 0]; fr = {smile: 1, brow: 0.3, hl: [0.3, 1.5, 0.4], hr: [-0.3, 1.5, 0.4]}; extra = <Sign p={[-0.95, 2.04, 0.3]} w={0.95} h={0.34} t="THE OCEAN" c="#3fa8ff" k="#fff" />; }
  else if (f < a('f2')) { cam = on(L, a('y2'), a('f2')); at(L); sh = 0.5; leo = {brow: -0.9, smile: -1, look: [-0.8, 0], hl: [0.3, 1.2, 0.3], hr: [-0.45, 1.2, 0.35]}; }
  else if (f < a('n2')) { cam = go(f, a('f2'), a('n2'), [-0.85, 1.8, 4.1], [-0.95, 1.8, 3.4]); look = [-0.95, 1.65, 0]; fr = {smile: 1, lid: 0.35, hl: [0.3, 1.5, 0.4], hr: [-0.3, 1.5, 0.4]}; extra = <><Sign p={[-0.95, 2.04, 0.3]} w={0.95} h={0.34} t="THE OCEAN" c="#3fa8ff" k="#fff" />{[...Array(7)].map((_, i) => <Sp key={i} a={0.035 * Math.abs(Math.sin(f * 0.2 + i))} p={[-1.6 + i * 0.22, 1.72 + ((i * 7) % 5) * 0.12, 0.55]} k="gloss" c="#fff6c0" glow={2.4} gc="#ffe060" cast={false} />)}</>; }
  else if (f < a('n3')) { door = sm(a('n2') + 40, a('n2') + 52, f); const cut = f >= a('n2') + 26; cam = cut ? go(f, a('n2') + 26, a('n3'), [1.75, 1.8, 3.4], [1.9, 1.75, 1.9]) : go(f, a('n2'), a('n2') + 26, [0, 1.75, 4.2], [0, 1.7, 3.6]); look = cut ? [2.05, 1.5, -1.6] : [0, 1.5, 0]; leo = {brow: 0.8, smile: -0.5, look: [0.9, 0], ...typing}; fr = {look: [0.9, 0], smile: 0.2}; board = 'DUE IN|' + clock + ' MINUTES'; if (door > 0.2) th = {p: [2.2, 0, -1.7], smile: 1, brow: 0.5, lid: 0.3, hl: [0.42, 1.55 + Math.sin(f * 0.35) * 0.1, 0.2]}; }
  else if (f < a('y3')) { const u = f - a('n3'); cam = go(f, a('n3'), a('y3'), [0.2, 1.8, 4.6], [0, 1.6, 2.9]); look = [0, 1.45, 0]; sh = 0.8; board = Math.min(10, Math.floor(u / 13)) + ' OF 10|SLIDES'; leo = {brow: -0.8, smile: -1, eyes: 1.25, ...typing};
    extra = <>{[...Array(6)].map((_, i) => { const q = f * 0.7 + i * 1.05, x = (i % 2 ? 1 : -1) * (0.22 + (i >> 1) * 0.14); return <group key={i}><Sp a={0.085} p={[x + Math.sin(q) * 0.08, 1.05 + Math.abs(Math.cos(q)) * 0.22, 0.72]} k="gloss" c="#ffd3a6" /></group>; })}{[...Array(9)].map((_, i) => { const q = ((u * 0.022 + i / 9) % 1), an = i * 2.3; return <Slide key={i} i={i} p={[Math.sign(Math.cos(an)) * (0.48 + Math.abs(Math.cos(an)) * 0.5 + q * 0.9), 1.1 + q * 1.6, 0.45 - q * 1.2]} r={[q * 2, q * 3 + i, q]} />; })}</>; fr = {lid: 1, smile: 0.2, hl: [0.1, 0.98, 0.45], hr: [-0.1, 0.98, 0.45]}; th = {p: G, lid: 0.2, smile: 0.6, look: [0, -0.8], hl: [0.05, 1.12, 0.32], hr: [-0.08, 1.05, 0.32]}; }
  else if (f < a('f3')) { cam = on(L, a('y3'), a('f3')); at(L); board = '10 OF 10|SLIDES'; leo = {brow: 1.2, lid: 0.55, smile: 0.3, hl: [0.2, 0.98, 0.5], hr: [-0.2, 0.98, 0.5]}; extra = <Puff p={[0, 1.95, 0]} f={f} a={a('y3')} c="#d8dce4" d={34} />; }
  else if (f < a('n4')) { cam = go(f, a('f3'), a('n4'), [0, 1.7, 4.2], [0, 1.6, 3.5]); board = '10 OF 10|SLIDES'; const F2: V3 = [mix(-1.1, -0.5, sm(a('f3') - 4, a('f3') + 8, f)), 0, 0.02], G2: V3 = [mix(1.3, 0.5, sm(a('t1b') - 6, a('t1b') + 5, f)), 0, 0.02]; leo = {brow: -0.5, lid: 0.45, smile: -0.8}; fr = {p: F2, smile: 1, hl: [0.45, 1.25, 0.22], look: [0.6, 0]}; th = {p: G2, smile: 1, hr: [-0.45, 1.25, 0.22], look: [-0.6, 0]}; }
  else if (f < a('t2')) { const g = f >= w('n4', 'same') - 4; cam = g ? go(f, w('n4', 'same') - 4, a('t2'), [0, 2.0, 5.2], [0, 2.0, 4.4]) : go(f, a('n4'), w('n4', 'same') - 4, [0.7, 1.75, 4.0], [0.9, 1.7, 3.3]); look = g ? [0, 1.75, 0] : [0.9, 1.5, 0]; board = g ? 'EVERYONE: A' : ''; leo = {brow: g ? 1.5 : 0.4, smile: g ? -1 : 0.6}; fr = {smile: 1, look: [0.5, 0.3]}; th = g ? {p: [0.95, 0, -0.05], smile: 1, look: [0, 0.4]} : {hide: true}; if (!g) extra = <Prof p={[1.0, 0, 0.2]} m={nm} f={f} />; }
  else if (f < a('n5')) { cam = on(G, a('t2'), a('n5')); at(G); board = 'EVERYONE: A'; th = {smile: 1, brow: 1.2, hl: [0.4, 1.6, 0.15], hr: [-0.4, 1.6, 0.15], cry: true}; leo = {brow: -0.4, lid: 0.5, smile: -1, look: [0.9, 0]}; fr = {smile: 1}; extra = <Confetti f={f} a={a('t2')} n={50} />; }
  else { red = true; board = ''; cam = go(f, a('n5'), N, [0.2, 1.25, 3.6], [0, 1.3, 2.2]); look = [0, 1.45, 0]; leo = {brow: -1.6, lid: 0.35, smile: f > w('n5', 'made') - 4 ? 1 : -0.3, hl: [0.07, 1.12, 0.36], hr: [-0.07, 1.12, 0.36]}; fr = {hide: true}; th = {hide: true}; }
  const body = <><Class red={red} board={board} door={door} />{!red && <Desk />}{!red && <Laptop />}
    <Dude p={[0, 0, -0.05]} {...LEO} {...(red ? {} : {})} mouth={ym} {...leo} />{!fr.hide && <Dude p={F} top="#3fa8ff" hair="cap" hc="#d5262e" mouth={fm} {...fr} />}
    {th && !th.hide && <Dude p={G} top="#a86ae0" hair="long" hc="#5a3420" mouth={tm} {...th} on={th.cry ? <>{[-1, 1].map((q) => <Sp key={q} a={0.03} s={[0.8, 1.5, 0.7]} p={[q * 0.1, -((f * 0.05 + (q > 0 ? 0.5 : 0)) % 1) * 0.24, 0.225]} k="gloss" c="#6ad0ff" glow={0.5} gc="#6ad0ff" cast={false} />)}</> : undefined} />}{extra}</>;
  return <Stage f={f} cam={cam} look={look} sh={sh} bg={red ? '#5a1420' : '#f0c878'} ki={red ? 90 : 190} body={body}><Top t="the GROUP PROJECT" b={a('y1')} s={84} /><Words lines={T.lines} y={1430} /><Badge a={N - 44} y={1640} /></Stage>; };
export {Group_ as Group};
export const GroupSound: React.FC = () => <Audio src={staticFile('group.wav')} />;
export const GROUP_N = N;
