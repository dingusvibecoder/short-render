/** the router has feelings, and picks the final boss to say so */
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

const Router: React.FC<{p: V3; r?: V3; s?: number; f: number; m?: number; brow?: number; lid?: number; smile?: number; look?: [number, number]; red?: number; off?: boolean; bars?: number}> = ({p, r, s = 1, f, m = 0, brow, lid, smile, look, red = 0, off, bars = 0}) => <group position={p} rotation={r} scale={s}>
  <Bx s={[1.1, 0.72, 0.4]} e={0.12} k="gloss" rough={0.35} c={red ? '#c8323a' : '#f4f6fb'} />{[-0.42, 0, 0.42].map((x, i) => <group key={x} position={[x, 0.34, -0.1]} rotation={[0, 0, -x * 0.5 + Math.sin(f * 0.12 + i * 2) * (brow && brow > 0.5 ? 0.02 : 0.07) + (smile === -1 ? x * 1.4 : 0)]}><Cy a={0.035} h={0.62} p={[0, 0.3, 0]} k="gloss" c={INK} /><Sp a={0.055} p={[0, 0.62, 0]} k="gloss" c={off ? '#3a3f4a' : red ? '#ff5a4a' : '#4affa0'} glow={off ? 0 : 1.2 + Math.sin(f * 0.3 + i)} gc={red ? '#ff3020' : '#2aff88'} cast={false} /></group>)}
  {!off && <Mug p={[0, 0.02, 0.2]} s={0.9} m={m} brow={brow} lid={lid} smile={smile} look={look} />}{off && [-1, 1].map((q) => <Bx key={q} s={[0.16, 0.03, 0.02]} p={[q * 0.16, 0.1, 0.21]} k="gloss" c={INK} />)}
  {[0, 1, 2, 3].map((i) => <Sp key={i} a={0.022} p={[-0.12 + i * 0.08, -0.3, 0.2]} k="gloss" c={i < bars ? '#4affa0' : '#8a92a2'} glow={i < bars ? 1.6 : 0} gc="#2aff88" cast={false} />)}
  {bars > 3 && [0, 1, 2].map((i) => { const u = (f * 0.03 + i / 3) % 1; return <mesh key={i} position={[0, 0.9 + u * 0.5, 0]} rotation={[0, 0, P / 4]}><torusGeometry args={[0.2 + u * 0.6, 0.025 * (1 - u) + 0.004, 8, 30, P / 2]} /><meshBasicMaterial color="#5affb0" /></mesh>; })}
</group>;
const Boss: React.FC<{p: V3; s?: number; f: number; m?: number; sad?: boolean; still?: boolean}> = ({p, s = 1, f, m = 0.4, sad, still}) => { const b = still ? 0 : Math.sin(f * 0.25) * 0.05; return <group position={[p[0], p[1] + b, p[2]]} scale={s}><Sp a={0.62} s={[1, 1.05, 0.55]} k="gloss" c="#7a3ad0" />{[-1, 1].map((q) => <React.Fragment key={q}><Cy a={0.1} b={0.005} h={0.42} p={[q * 0.4, 0.62, 0]} r={[0, 0, -q * 0.45]} k="gloss" c="#ffe0a0" /><Sp a={0.18} s={[1, 1.5, 0.8]} p={[q * 0.72, sad ? -0.25 : Math.sin(f * 0.3 + q) * 0.18, 0.1]} k="gloss" c="#6a2ac0" /></React.Fragment>)}<Mug p={[0, 0.05, 0.32]} s={1.15} m={m} brow={sad ? 1 : -1} smile={sad ? -1 : -0.4} red={sad ? 0 : 1} ec={sad ? '#fff' : '#ffe060'} /></group>; };
/** huge TV with the fight on it */
const Tv: React.FC<{f: number; mode: 'fight' | 'lost' | 'talk'; m?: number}> = ({f, mode, m}) => <group position={[0, 2.25, -2.1]}><Bx s={[3.3, 2.05, 0.14]} e={0.06} k="gloss" c={INK} /><Bx s={[3.1, 1.85, 0.03]} p={[0, 0, 0.07]} k="gloss" c={mode === 'lost' ? '#1a2440' : '#3a1448'} glow={0.7} gc={mode === 'lost' ? '#1a2a5a' : '#5a1a6a'} />
  {mode === 'fight' && <><Boss p={[0.35, -0.12, 0.25]} s={0.95} f={f} /><Bx s={[1.8, 0.14, 0.03]} p={[0, 0.74, 0.1]} e={0.05} k="gloss" c="#14161c" /><Bx s={[0.06, 0.1, 0.03]} p={[-0.84, 0.74, 0.12]} k="gloss" c="#ff3040" glow={2} gc="#ff2030" />{[...Array(10)].map((_, i) => { const u = (f * 0.07 + i * 0.31) % 1; return <Sp key={i} a={0.05 * (1 - u)} p={[-1.1 + u * 1.3, -0.3 + ((i * 0.37) % 0.6), 0.2]} k="gloss" c="#ffd23f" glow={2.4} gc="#ffb020" cast={false} />; })}</>}
  {mode === 'lost' && <><Sign p={[0, 0.12, 0.12]} w={2.4} h={0.5} t="NO CONNECTION" c="#ff3040" k="#fff" /><Sp a={0.07} p={[Math.cos(f * 0.2) * 0.22, -0.5 + Math.sin(f * 0.2) * 0.22, 0.12]} k="gloss" c="#fff" glow={1.5} gc="#fff" cast={false} /></>}
  {mode === 'talk' && <><Boss p={[0, -0.12, 0.25]} s={1.05} f={f} sad m={m} /><Sign p={[0.2, 0.72, 0.5]} w={1.25} h={0.36} t="can we talk?" c="#fff" /></>}</group>;
const Desk: React.FC = () => <><Bx s={[1.1, 0.07, 0.62]} p={[1.0, 0.92, -0.1]} e={0.03} k="wood" c="#a5683c" />{[-0.45, 0.45].map((x) => [-0.22, 0.22].map((z) => <Cy key={x + '' + z} a={0.035} h={0.9} p={[1.0 + x, 0.45, -0.1 + z]} k="wood" c="#8a5230" />))}</>;
export const Router_: React.FC = () => { const f = useCurrentFrame(), {a, e, w} = v, rm = v.m('BALD', f), ym = v.m('YOU', f), R: V3 = [0.86, 1.27, -0.05];
  let cam: V3, look: V3 = [0, 1.4, 0], sh = 0; const off = w('n2', 'off') - 2, on = w('n2', 'again') - 2, lost = f >= a('r1') && f < a('r6'), night = f >= a('n3') ? sm(a('n3'), a('n3') + 25, f) : 0, isOff = f >= off && f < on;
  const close = (p: number, q: number): V3 => go(f, p, q, [0.7, 1.6, 3.2], [0.78, 1.5, 2.6]), me = (p: number, q: number): V3 => go(f, p, q, [-0.35, 1.6, 3.2], [-0.42, 1.55, 2.6]);
  const pose = {hl: [0.13, 0.82, 0.36] as V3, hr: [-0.13, 0.82, 0.36] as V3}; let leo: any = {brow: -0.4, smile: 1, ...pose}, rt: any = {};
  if (f < a('y1')) { cam = go(f, 0, a('y1'), [0.25, 1.9, 5.9], [0.22, 1.95, 5.3]); look = [0.2, 1.65, 0]; sh = 0.35; leo = {brow: -0.8, smile: 1, ...pose}; }
  else if (f < a('r1')) { cam = me(a('y1'), a('r1')); look = [-0.45, 1.42, 0]; sh = 0.5; leo = {brow: -1, smile: 1, ...pose}; }
  else if (f < a('y2')) { cam = close(a('r1'), a('y2')); look = [0.86, 1.4, 0]; rt = {lid: 0.55, smile: -0.4, brow: 0.3}; }
  else if (f < a('r2')) { cam = me(a('y2'), a('r2')); look = [-0.45, 1.42, 0]; sh = 0.8; leo = {brow: 1.6, smile: -1, hl: [0.28, 1.5, 0.12], hr: [-0.28, 1.5, 0.12]}; }
  else if (f < a('y3')) { cam = close(a('r2'), a('y3')); look = [0.86, 1.4, 0]; rt = {brow: 1.2, smile: -1, look: [-0.5, -0.5], lid: 0.2}; }
  else if (f < a('r3')) { cam = go(f, a('y3'), a('r3'), [0.25, 1.8, 5.4], [0.25, 1.7, 5.0]); look = [0.22, 1.4, 0]; leo = {brow: -0.7, smile: -1, look: [0.8, 0], hl: [0.6, 1.25, 0.2], hr: [-0.25, 0.8, 0.2]}; rt = {brow: 0.8, look: [-0.8, 0], smile: -1}; }
  else if (f < a('n2')) { cam = close(a('r3'), a('n2')); look = [0.86, 1.4, 0]; rt = {brow: -0.7, lid: 0.35, smile: -1, look: [-0.7, 0.1]}; }
  else if (f < a('r4')) { cam = go(f, a('n2'), a('r4'), [0.25, 1.8, 5.4], [0.3, 1.7, 4.7]); look = [0.28, 1.4, 0]; leo = {brow: -0.5, smile: 0.6, look: [0.9, 0], hl: [f > off - 14 ? mix(0.4, 0.82, sm(off - 14, off, f)) : 0.4, 1.25, 0.32], hr: [-0.25, 0.8, 0.2]}; rt = {brow: 1.5, look: [-0.8, 0], smile: -0.5}; sh = f >= off && f < off + 6 ? 2 : 0; }
  else if (f < a('y4')) { cam = close(a('r4'), a('y4')); look = [0.86, 1.4, 0]; sh = 0.9; rt = {brow: -1.2, red: 1, smile: -1}; }
  else if (f < a('r5')) { cam = go(f, a('y4'), a('r5'), [0.25, 1.75, 5.3], [0.25, 1.68, 4.8]); look = [0.24, 1.4, 0]; leo = {brow: 0.9, smile: 0.3, look: [0.8, 0], hl: [0.12, 1.02, 0.34], hr: [-0.06, 1.02, 0.34]}; rt = {brow: 0.5, look: [-0.8, 0.1]}; }
  else if (f < a('n3')) { cam = go(f, a('r5'), a('n3'), [0.7, 1.9, 4.5], [0.75, 1.85, 4.1]); look = [0.72, 1.75, 0]; rt = {brow: 0.8, lid: 0.25, look: [-0.3, 0.3], smile: -0.5}; }
  else if (f < a('r6')) { const hc = Math.min(2, Math.floor((f - a('n3')) / 25)), s0 = a('n3') + hc * 25; cam = hc === 0 ? go(f, s0, s0 + 25, [0.25, 1.85, 5.4], [0.25, 1.8, 4.9]) : hc === 1 ? go(f, s0, s0 + 25, [-0.35, 1.6, 3.4], [-0.4, 1.55, 2.8]) : go(f, s0, s0 + 25, [0.6, 1.9, 5.2], [0.45, 1.8, 4.7]); look = [[0.24, 1.55, 0], [-0.42, 1.45, 0], [0.16, 1.5, 0]][hc] as V3; leo = [{brow: 0.6, lid: 0.1, smile: 0, look: [0.8, 0], hl: [0.12, 1.05, 0.34], hr: [-0.12, 1.05, 0.34]}, {brow: 0.2, lid: 0.85 + Math.sin(f * 0.3) * 0.12, smile: -0.4, look: [0.3, -0.4], hl: [0.2, 1.32, 0.24], hr: [-0.2, 0.8, 0.3]}, {brow: 1.5, smile: -1, look: [0.8, 0], hl: [0.6, 1.3, 0.2], hr: [-0.12, 1.2, 0.32]}][hc]; rt = {brow: 0.6, look: [-0.6, 0], m: Math.abs(Math.sin(f * 0.5)) * 0.7}; }
  else if (f < a('n4')) { cam = close(a('r6'), a('n4')); look = [0.86, 1.5, 0]; rt = {smile: 1, bars: 4, brow: 0.2}; }
  else { cam = go(f, a('n4'), N, [0.25, 2.0, 5.9], [0.2, 2.05, 5.2]); look = [0.2, 1.75, 0]; const t = f > w('n4', 'talk') - 8; leo = {brow: t ? 1.4 : -0.6, smile: t ? -1 : 1, look: t ? [0, 0.6] : [0, 0], ...(t ? {hl: [0.27, 1.5, 0.14], hr: [-0.27, 1.5, 0.14]} : pose)}; rt = {smile: 1, bars: 4}; }
  const mode = f >= w('n4', 'talk') - 10 ? 'talk' : lost ? 'lost' : 'fight', hrs = Math.floor(Math.max(0, f - a('n3')) * 0.4);
  const body = <><Room f={f} night={night} /><Tv f={f} mode={mode} m={0.3 + Math.sin(f * 0.4) * 0.3} /><Bx s={[0.95, 1.15, 0.2]} p={[-0.45, 0.8, -0.42]} e={0.09} k="cloth" c="#d8323a" /><Bx s={[0.95, 0.2, 0.75]} p={[-0.45, 0.42, -0.1]} e={0.08} k="cloth" c="#2a2e3a" />
    <Dude p={[-0.45, 0, -0.05]} {...LEO} {...sit(0.56)} mouth={ym} {...leo} /><group position={[-0.45 + 0, 0, 0]}>{leo.hl === pose.hl && <Bx s={[0.36, 0.16, 0.12]} p={[0, 0.84, 0.36]} e={0.07} k="gloss" c="#eef1f6" />}</group><Desk />
    <Router p={[R[0], R[1] + (rm > 0.1 ? Math.abs(Math.sin(f * 0.6)) * 0.02 : 0), R[2]]} r={[0, -0.18, 0]} s={0.86} f={f} m={rm} off={isOff} {...rt} />
    {f >= a('r5') && f < a('n3') && <>{f >= w('r5', 'forty') - 3 && <Sign p={[0.25, 2.35, 0.2]} w={0.95} h={0.36} t="40 DEVICES" c="#ffd23f" />}{f >= w('r5', 'dad') - 3 && <group position={[1.2, 2.38, 0.2]}><Bx s={[0.75, 0.5, 0.05]} e={0.04} k="gloss" c="#4ab8f0" /><group position={[Math.sin(f * 0.2) * 0.12, 0, 0.07]}><Sp a={0.13} s={[1.5, 0.8, 0.4]} k="gloss" c="#ff8a2a" /><Cy a={0.09} b={0.01} h={0.14} p={[-0.2, 0, 0]} r={[0, 0, -P / 2]} k="gloss" c="#ff8a2a" /><Sp a={0.022} p={[0.12, 0.03, 0.05]} k="gloss" c={INK} /></group></group>}</>}
    {f >= a('n3') && f < a('r6') && <Sign p={[Math.floor((f - a('n3')) / 25) === 1 ? -0.42 : 0.25, Math.floor((f - a('n3')) / 25) === 1 ? 2.12 : 2.5, 0.2]} w={Math.floor((f - a('n3')) / 25) === 1 ? 0.8 : 1.0} h={0.4} t={`${[7, 8, 9][Math.min(2, Math.floor((f - a('n3')) / 25))]}:${['00', '14', '02'][Math.min(2, Math.floor((f - a('n3')) / 25))]} PM`} c="#14161c" k="#5affb0" />}
    {f >= a('r6') && f < a('n4') && [0, 1, 2].map((i) => <Heart key={i} p={[0.45 + i * 0.5, 1.75 + ((f * 0.02 + i * 0.33) % 1) * 0.8, 0.3]} s={0.9} />)}<Puff p={[1, 1.35, 0.4]} f={f} a={off} s={1.1} c="#ffe9a0" /></>;
  return <Stage f={f} cam={cam} look={look} sh={sh} bg={night > 0.5 ? '#26306e' : '#4fb8c8'} body={body}><Top t="your ROUTER has feelings" b={a('y1')} s={84} /><Words lines={T.lines} y={1430} /><Badge a={N - 44} y={1640} /></Stage>; };
export {Router_ as Router};
export const RouterSound: React.FC = () => <Audio src={staticFile('router.wav')} />;
export const ROUTER_N = N;
