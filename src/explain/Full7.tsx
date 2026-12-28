/** inside your body: brain freeze, stomach growl, sleeping foot, goosebumps, wrinkly fingers */
import React from 'react';
import type {V3} from '../kit';
import {sm, mix} from '../stick/kit';
import {go} from '../vk';
import {Tag, type S, type Shot} from './Full';
import {Box, Cyl, Ball, Tor, Path, Puff, Backdrop, hash, skyTex} from './real';
import {chaos, type Face} from './chaos';
const P = Math.PI, red = 'rgba(170,25,25,.92)', grn = 'rgba(20,130,60,.92)', blu = 'rgba(25,80,170,.92)';
const A = (n: number) => [...Array(n)].map((_, i) => i);
const room = (k: string, top: string, bot: string) => <Backdrop map={skyTex(k, [[0, top], [1, bot]])} z={-9} w={28} h={22} y={2} />;
const sh = (u: number, d: number, a: V3, b: V3, look: V3, body: React.ReactNode, over?: React.ReactNode, x: Partial<Shot> = {}): Shot => ({cam: go(u, 0, d, a, b), look, body, over, env: 0.6, key: 200, bloom: 0.2, dof: 0.3, ...x});
const cam = (i: number, u: number, d: number, body: React.ReactNode, over?: React.ReactNode, x: Partial<Shot> = {}) => sh(u, d, [i % 2 ? 0.5 : -0.5, 2.0, 6.4], [i % 2 ? -0.2 : 0.2, 1.9, 5.4], [0, 1.65, 0], body, over, x);
const tg = (t: string, u: number, c?: string) => <Tag t={t} y={400} u={u} a={14} c={c} />;

const Brain: React.FC<{p: V3; a?: number; c?: string}> = ({p, a = 1, c = '#f0909c'}) => <group position={p} scale={a}><Ball a={0.85} s={[1.15, 0.9, 0.95]} c={c} r={0.6} />{A(46).map((k) => { const y = 1 - (k + 0.5) / 23, r = Math.sqrt(1 - y * y), t = k * 2.4; return <Ball key={k} a={0.2} n={16} p={[Math.cos(t) * r * 0.86, y * 0.7, Math.sin(t) * r * 0.7 - 0.08]} c={c} r={0.6} />; })}</group>;
const Cone: React.FC<{p: V3; a?: number}> = ({p, a = 1}) => <group position={p} scale={a}><Cyl a={0.42} b={0.02} h={1.1} p={[0, -0.55, 0]} c="#d89a4a" r={0.8} /><Ball a={0.45} p={[0, 0.15, 0]} c="#ff9ac0" r={0.5} /><Ball a={0.34} p={[0, 0.65, 0]} c="#fff2c8" r={0.5} /><Ball a={0.1} p={[0, 1.02, 0]} c="#d8202c" r={0.2} /></group>;
const Vessel: React.FC<{w: number}> = ({w}) => <group position={[0, 1.6, 0]}><Cyl a={w} h={5} rot={[0, 0, P / 2]} c="#d8343c" r={0.35} />{A(5).map((k) => <Tor key={k} a={w + 0.02} t={0.04} p={[-2 + k, 0, 0]} rot={[0, P / 2, 0]} c="#a81c28" />)}</group>;
const xbrain: S = (i, u, d, f) => {
  const bg = room('brain', '#24306a', '#80b8e8'), cold = room('brain2', '#103a6a', '#d0f0ff'), shake = Math.sin(f * 1.4) * 0.05;
  if (i === 0) return cam(i, u, d, <>{cold}<Cone p={[mix(2.4, 0.55, sm(0, 25, u)), 1.3, 0.6]} a={0.8} /><Brain p={[-0.25, 2.0, -0.4]} /></>, tg('BRAIN FREEZE', u, blu));
  if (i === 1) return cam(i, u, d, <>{cold}<Cone p={[0, 1.7, 0]} a={1.25} />{A(14).map((k) => <Ball key={k} a={0.04} n={8} basic c="#ffffff" p={[(hash(k, 1) - 0.5) * 3, 3.6 - ((f * 0.02 + hash(k, 2) * 3) % 3), 0.4]} />)}</>, tg('TOO FAST', u, red));
  if (i === 2) return cam(i, u, d, <>{bg}<Path k="roof" a={0.28} c="#e87888" r={0.5} pts={[[-1.8, 0.9, 0], [-0.9, 2.3, 0], [0, 2.6, 0], [0.9, 2.3, 0], [1.8, 0.9, 0]]} />{A(8).map((k) => <Box key={k} d={[0.2, 0.34, 0.3]} e={0.06} p={[-1.55 + k * 0.44, 0.75, 0.3]} c="#f8f4ea" />)}<Puff p={[0, 2.1, 0.4]} w={1.6} c="#6ad0ff" o={0.6} add /></>, tg('ROOF OF YOUR MOUTH', u, blu));
  if (i === 3) return cam(i, u, d, <>{bg}<Vessel w={mix(0.3, 0.75, sm(5, d * 0.7, u))} /></>, tg('VESSELS OPEN WIDE', u, red));
  if (i === 4) return cam(i, u, d, <>{bg}<Path k="nerve" a={0.09} c="#ffd23f" em="#c89000" pts={[[0, 0.3, 0.5], [-0.8, 1.1, 0.4], [0.3, 1.8, 0.4], [0, 2.6, 0]]} /><Brain p={[0, 2.9, -0.3]} a={0.75} />{A(3).map((k) => <Ball key={k} a={0.13} basic c="#fff6a0" ei={3} p={[Math.sin((f * 0.02 + k / 3) % 1 * 5) * 0.5, 0.3 + ((f * 0.02 + k / 3) % 1) * 2.2, 0.55]} />)}</>, tg('WRONG ADDRESS', u));
  if (i === 5) return cam(i, u, d, <>{bg}<Brain p={[shake, 1.8, 0]} c="#e8606a" /></>, tg('YOUR FOREHEAD PAYS', u, red), {sh: 1.2});
  if (i === 6) return cam(i, u, d, <>{bg}<Path k="tongue" a={0.34} c="#e86878" r={0.5} pts={[[0, 0.3, 0.6], [0, 0.9, 0.2], [0, 1.6, 0], [0, 2.1, -0.2]]} /><Ball a={0.45} p={[0, 2.25, -0.2]} c="#e86878" /><Puff p={[0, 2.6, 0.2]} w={1.4} c="#ff7a30" o={0.5} add /></>, tg('TONGUE UP', u, grn));
  return cam(i, u, d, <>{room('brain3', '#3a2a6a', '#ffc890')}<Brain p={[-0.55, 2.1, -0.3]} a={0.85} /><Cone p={[0.9, 1.4, 0.4]} a={0.8} /></>, tg('SLOW DOWN', u, grn));
};

const Stomach: React.FC<{p: V3; a?: number; q?: number}> = ({p, a = 1, q = 0}) => <group position={p} scale={[a * (1 + q), a * (1 - q), a]}><Path k="stom" a={0.55} c="#f08a90" r={0.45} pts={[[-0.35, 1.0, 0], [-0.55, 0.2, 0], [-0.3, -0.45, 0], [0.45, -0.55, 0], [0.9, -0.15, 0]]} /><Ball a={0.55} p={[-0.35, 1.0, 0]} c="#f08a90" r={0.45} /><Ball a={0.55} p={[0.9, -0.15, 0]} c="#f08a90" r={0.45} /><Cyl a={0.14} h={0.9} p={[-0.35, 1.8, 0]} c="#e87880" /></group>;
const Gut: React.FC = () => <Path k="gut" a={0.2} c="#f0a0a8" r={0.5} pts={A(22).map((k) => [(k % 4 < 2 ? -1.1 : 1.1) + Math.sin(k) * 0.15, 2.8 - k * 0.1, Math.cos(k * 1.7) * 0.25] as V3)} />;
const xgut: S = (i, u, d, f) => {
  const bg = room('gut', '#4a1830', '#d86a70'), q = Math.sin(f * 0.45) * 0.07, st = <Stomach p={[0, 1.4, 0]} a={1.05} q={q} />;
  if (i === 0) return cam(i, u, d, <>{bg}{st}</>, tg('GRRRRRR', u, red), {sh: 1.0});
  if (i === 1) return cam(i, u, d, <>{room('gut1', '#203050', '#90a8c8')}{st}{A(9).map((k) => <Box key={k} d={[0.32, 0.42, 0.2]} e={0.08} p={[-1.7 + k * 0.42, 0.25 + (hash(k, 1) > 0.5 ? 0.12 : 0), 0.4]} c={['#e85a4a', '#4a8ae8', '#e8c040', '#5ab868'][k % 4]} />)}</>, tg('DURING A TEST. OF COURSE.', u));
  if (i === 2) return cam(i, u, d, <>{bg}<Gut />{A(12).map((k) => <Ball key={k} a={0.09} n={10} c="#a86a30" p={[((f * 0.015 + k / 12) % 1) * 2.4 - 1.2, 2.6 - ((f * 0.004 + k / 12) % 1) * 1.8, 0.45]} />)}</>, tg('CLEANUP CREW', u, grn));
  if (i === 3) return cam(i, u, d, <>{bg}{st}{A(16).map((k) => <Ball key={k} a={0.07 + hash(k, 4) * 0.1} n={16} c="#d8f0ff" o={0.55} p={[(hash(k, 1) - 0.5) * 2.2, ((f * 0.02 + hash(k, 2) * 3) % 3) + 0.2, 0.75]} />)}</>, tg('AIR + JUICE SLOSHING', u, blu));
  if (i === 4) return cam(i, u, d, <>{bg}{st}{A(3).map((k) => <Tor key={k} a={1.0 + ((f * 0.03 + k / 3) % 1) * 1.3} t={0.04} p={[0, 1.5, -0.4]} basic c="#ffe060" ei={2} />)}</>, tg('EMPTY = EXTRA LOUD', u, red), {sh: 1.1});
  if (i === 5) return cam(i, u, d, <>{bg}{st}<Cyl a={0.5} h={0.12} p={[1.35, 3.0, -0.3]} rot={[P / 2, 0, 0]} c="#f4f4f0" /><Box d={[0.06, 0.34, 0.04]} p={[1.35, 3.14, -0.2]} c="#222222" /><Box d={[0.24, 0.06, 0.04]} p={[1.45, 3.0, -0.2]} c="#222222" /></>, tg('ABOUT EVERY 2 HOURS', u, blu));
  if (i === 6) return cam(i, u, d, <>{bg}{st}<group position={[mix(-2.4, -0.9, sm(0, d * 0.6, u)), 3.0, 0.3]}><Cyl a={0.36} h={0.16} c="#d89040" /><Cyl a={0.4} h={0.12} p={[0, -0.14, 0]} c="#7a3c1c" /><Ball a={0.38} s={[1, 0.6, 1]} p={[0, 0.14, 0]} c="#e0a050" /></group></>, tg('SNACK = QUIET', u, grn));
  return cam(i, u, d, <>{room('gut2', '#2a2a6a', '#e8a0a8')}{st}</>, tg('JUST HOUSEKEEPING', u, grn));
};

const Foot: React.FC<{p: V3; c?: string; a?: number}> = ({p, c = '#e8ac88', a = 1}) => <group position={p} scale={a}><Cyl a={0.34} b={0.28} h={2.0} p={[-0.5, 1.2, 0]} c={c} r={0.65} /><Box d={[1.6, 0.55, 0.9]} e={0.27} p={[0, 0.1, 0]} c={c} r={0.65} />{A(5).map((k) => <Ball key={k} a={0.18 - k * 0.018} p={[0.82, 0.04, 0.34 - k * 0.17]} c={c} r={0.65} />)}</group>;
const Pins: React.FC<{f: number; n?: number}> = ({f, n = 16}) => <>{A(n).map((k) => { const a = k / n * P * 2, r = 1.5 - Math.abs(Math.sin(f * 0.2 + k)) * 0.3; return <group key={k} position={[Math.cos(a) * r, 1.4 + Math.sin(a) * r, 0.3]} rotation={[0, 0, a + P / 2]}><Cyl a={0.05} b={0} h={0.5} basic c="#ffe060" ei={2} /></group>; })}</>;
const Nerve: React.FC<{f: number; on: boolean}> = ({f, on}) => <><Path k={'nv'} a={0.14} c="#ffd23f" r={0.5} pts={[[-2.2, 1.0, 0], [-1, 2.0, 0], [0, 1.4, 0], [1, 2.2, 0], [2.2, 1.6, 0]]} />{on && A(4).map((k) => { const t = (f * 0.02 + k / 4) % 1; return <Ball key={k} a={0.15} basic c="#ffffff" ei={3} p={[-2.2 + t * 4.4, 1.6 + Math.sin(t * 11) * 0.5, 0.2]} />; })}</>;
const xfoot: S = (i, u, d, f) => {
  const bg = room('foot', '#1c2440', '#6a5a90'), floor = <Box d={[9, 0.3, 5]} p={[0, 0.1, -1]} c="#6b4a32" />;
  if (i === 0) return cam(i, u, d, <>{bg}{floor}<Foot p={[0, 0.8, 0]} c="#b0a0c8" /></>, tg('FOOT: OFFLINE', u, red));
  if (i === 1) return cam(i, u, d, <>{bg}{floor}<Foot p={[0, 0.7, 0]} c="#c0a0b0" /><Box d={[1.9, 0.75, 1.3]} e={0.3} p={[0, mix(3.4, 1.55, sm(4, 22, u)), 0]} c="#3a6ad8" r={0.9} /></>, tg('YOU SAT ON IT', u, blu));
  if (i === 2) return cam(i, u, d, <>{bg}<Nerve f={f} on={u < d * 0.35} /><Box d={[0.6, 1.0, 0.9]} e={0.2} p={[0, mix(3.6, 1.95, sm(5, d * 0.4, u)), 0]} c="#3a6ad8" /></>, tg('NERVE SQUISHED', u, red));
  if (i === 3) return cam(i, u, d, <>{bg}<Vessel w={0.55} /><Tor a={mix(1.0, 0.55, sm(0, d * 0.5, u))} t={0.18} p={[0, 1.6, 0]} rot={[0, P / 2, 0]} c="#3a6ad8" /></>, tg('BLOOD SUPPLY PINCHED', u, red));
  if (i === 4) return cam(i, u, d, <>{bg}<Nerve f={f * 2.5} on /></>, tg('NERVES REBOOTING', u, grn), {sh: 1.0});
  if (i === 5) return cam(i, u, d, <>{bg}{floor}<Foot p={[0, 0.8, 0]} /><Pins f={f} /></>, tg('PINS AND NEEDLES', u), {sh: 1.3});
  if (i === 6) return cam(i, u, d, <>{bg}{floor}<group position={[Math.sin(u * 0.2) * 0.5, 0, 0]} rotation={[0, 0, Math.sin(u * 0.2) * 0.14]}><Foot p={[0, 0.8, 0]} /></group></>, tg('THE WALK OF SHAME', u));
  return cam(i, u, d, <>{room('foot2', '#1a4a3a', '#90d0a0')}{floor}<Foot p={[0, 0.8 + Math.abs(Math.sin(u * 0.18)) * 0.5, 0]} /></>, tg('BACK ONLINE', u, grn));
};

const Skin: React.FC<{up: number; bumps?: number; cut?: boolean; f?: number}> = ({up, bumps = 0, cut, f = 0}) => <group><Box d={[6, 1.0, 2.4]} e={0.1} p={[0, 0.3, -0.3]} c="#e8ac88" r={0.7} />{A(11).map((k) => { const x = -2.0 + k * 0.4, z = (k % 3) * 0.3 - 0.2, tilt = mix(1.25, 0.05, up); return <group key={k} position={[x, 0.8, z]}><Ball a={0.17} n={20} s={[1, bumps * 1.2 + 0.05, 1]} c="#e09a78" r={0.7} /><group rotation={[0, 0, tilt + Math.sin(f * 0.1 + k) * 0.03]}><Cyl a={0.008} b={0.03} h={1.3} p={[0, 0.65, 0]} c="#3a2418" /></group>{cut && <group position={[-0.14, -0.3, 1.0 - z]}><Cyl a={0.06} h={0.5 - up * 0.2} rot={[0, 0, -0.7]} c="#d8343c" /></group>}</group>; })}</group>;
const Cat: React.FC<{p: V3; puff: number}> = ({p, puff}) => <group position={p}><Ball a={0.75} s={[1.25 + puff * 0.25, 0.9 + puff * 0.35, 0.9]} c="#e8902c" r={0.9} />{A(40).map((k) => { const a = k / 40 * P * 2; return <group key={k} position={[Math.cos(a) * 0.9 * (1 + puff * 0.2), Math.sin(a) * 0.65 * (1 + puff * 0.35), 0]} rotation={[0, 0, a - P / 2]}><Cyl a={0} b={0.09} h={0.15 + puff * 0.35} c="#e8902c" /></group>; })}<Ball a={0.45} p={[0.9, 0.75, 0.3]} c="#f0a040" />{[-0.25, 0.25].map((x) => <Cyl key={x} a={0} b={0.17} h={0.35} p={[0.9 + x, 1.2, 0.3]} c="#f0a040" />)}</group>;
const xskin: S = (i, u, d, f) => {
  const bg = room('skin', '#203a6a', '#a8d0f0'), up = sm(5, d * 0.6, u);
  if (i === 0) return cam(i, u, d, <>{bg}<Skin up={up} bumps={up} f={f} /></>, tg('GOOSEBUMPS', u, blu));
  if (i === 1) return cam(i, u, d, <>{bg}<Skin up={1} bumps={1} cut f={f} /></>, tg('TINY MUSCLES', u, red));
  if (i === 2) return cam(i, u, d, <>{bg}<Skin up={up} bumps={up} cut f={f} /></>, tg('PULL! = HAIR UP', u, red));
  if (i === 3) return cam(i, u, d, <>{room('skin3', '#102a50', '#d0ecff')}<Cat p={[0, 1.7, 0]} puff={up} />{A(30).map((k) => <Ball key={k} a={0.035} n={8} basic c="#ffffff" p={[(hash(k, 1) - 0.5) * 4, 3.8 - ((f * 0.025 + hash(k, 2) * 4) % 4), 0.9]} />)}</>, tg('FUR TRAPS WARM AIR', u, blu));
  if (i === 4) return cam(i, u, d, <>{room('skin4', '#3a1020', '#c85a40')}<Cat p={[0, 1.7, 0]} puff={up} /></>, tg('SCARED = LOOK HUGE', u, red), {sh: 0.8});
  if (i === 5) return cam(i, u, d, <>{bg}<Skin up={up} bumps={up} f={f} /></>, tg('YOU HAVE NO FUR', u));
  if (i === 6) return cam(i, u, d, <>{room('skin6', '#2a1050', '#a050c8')}<Skin up={up} bumps={up} f={f} />{A(8).map((k) => <group key={k} position={[(hash(k, 1) - 0.5) * 3.4, 2.2 + ((f * 0.012 + hash(k, 2)) % 1) * 1.4, 0.5]}><Ball a={0.13} s={[1.2, 0.9, 1]} c="#ffe060" em="#a08000" /><Box d={[0.04, 0.5, 0.04]} p={[0.13, 0.25, 0]} c="#ffe060" em="#a08000" /></group>)}</>, tg('EVEN FROM A SONG', u));
  return cam(i, u, d, <>{bg}<Skin up={1} bumps={1} f={f} /><Cat p={[0, 2.6, -1.2]} puff={0.2} /></>, tg('OLD SOFTWARE', u, grn));
};

const Finger: React.FC<{p: V3; w: number; a?: number; c?: string}> = ({p, w, a = 1, c = '#e8ac88'}) => <group position={p} scale={a}><Cyl a={0.55} b={0.62} h={2.2} c={c} r={0.6} /><Ball a={0.55} p={[0, 1.1, 0]} c={c} r={0.6} /><Box d={[0.62, 0.7, 0.16]} e={0.07} p={[0, 0.95, -0.52]} c="#f4c8c0" r={0.2} />{w > 0.05 && A(9).map((k) => <Path key={k} k={'wr' + k} a={0.028} c="#a8684c" s={[1, 1, w]} pts={A(5).map((j) => { const t = (j - 2) * 0.22 + (k - 4) * 0.1, y = 1.55 - k * 0.2 + Math.sin(j * 2 + k) * 0.06, rr = y > 1.1 ? Math.sqrt(Math.max(0.02, 0.31 - (y - 1.1) ** 2)) : 0.57; return [Math.sin(t) * rr * 1.02, y, Math.cos(t) * rr * 1.02] as V3; })} />)}</group>;
const Water: React.FC<{y: number; f: number}> = ({y, f}) => <><Box d={[6, 2.0, 2.0]} p={[0, y - 1, 0.2]} c="#4ab0f0" o={0.28} r={0.05} />{A(8).map((k) => <Ball key={k} a={0.05 + hash(k, 3) * 0.05} n={10} c="#ffffff" o={0.6} p={[(hash(k, 1) - 0.5) * 3, ((f * 0.012 + hash(k, 2)) % 1) * y, 1.3]} />)}</>;
const xwrink: S = (i, u, d, f) => {
  const bg = room('wr', '#0e3a4a', '#70c8d0'), w = sm(5, d * 0.7, u);
  if (i === 0) return cam(i, u, d, <>{bg}<Finger p={[0, 1.3, 0]} w={1} /><Water y={1.0} f={f} /></>, tg('RAISIN FINGERS', u));
  if (i === 1) return cam(i, u, d, <>{bg}<Finger p={[0, 1.4, 0]} w={0} />{A(10).map((k) => <Ball key={k} a={0.09} n={12} c="#4ab0f0" o={0.7} p={[(hash(k, 1) - 0.5) * 1.6, 2.9 - ((f * 0.018 + hash(k, 2)) % 1) * 1.9, 0.75]} />)}</>, tg('NOT JUST SOAKING UP WATER', u, red));
  if (i === 2) return cam(i, u, d, <>{bg}<Nerve f={f} on /></>, tg('YOUR NERVES DO IT', u, blu));
  if (i === 3) return cam(i, u, d, <>{bg}<Vessel w={mix(0.7, 0.28, w)} /></>, tg('VESSELS SHRINK', u, red));
  if (i === 4) return cam(i, u, d, <>{bg}<Finger p={[0, 1.4, 0]} w={w} /></>, tg('SKIN FOLDS UP', u, blu));
  if (i === 5) return cam(i, u, d, <>{room('wr5', '#303848', '#9aa8b8')}<group position={[0, 1.6, 0]} rotation={[0, 0.5, f * 0.12]}><Tor a={1.0} t={0.36} c="#1c1c20" r={0.9} /><Cyl a={0.6} h={0.4} rot={[P / 2, 0, 0]} c="#c8ccd4" m={1} />{A(18).map((k) => { const a = k / 18 * P * 2; return <Box key={k} d={[0.1, 0.14, 0.78]} p={[Math.cos(a) * 1.34, Math.sin(a) * 1.34, 0]} rot={[0, 0, a]} c="#0c0c10" />; })}</group></>, tg('LIKE TIRE TREADS', u, grn));
  if (i === 6) return cam(i, u, d, <>{bg}<Finger p={[-0.65, 1.3, 0]} w={1} a={0.85} /><Finger p={[0.65, 1.3, 0]} w={1} a={0.85} /><Ball a={0.42} p={[0, 2.35 + Math.sin(u * 0.15) * 0.05, 0.35]} c="#c8ccd4" m={1} r={0.15} /><Water y={1.0} f={f} /></>, tg('BETTER WET GRIP', u, grn));
  return cam(i, u, d, <>{room('wr7', '#1a4a6a', '#c8f0f0')}<Finger p={[0, 1.4, 0]} w={1 - w} /></>, tg('BUILT IN UPGRADE', u, grn));
};

type M = 'happy' | 'angry' | 'scream';
const f1 = (x: number, y: number, z: number, s: number, m: M): Face[] => [[x, y, z, s, m]];
const lift = (sc: S, k: number): S => (i, u, d, f) => { const s = sc(i, u, d, f), l = s.look ?? [0, 1.65, 0]; return {...s, look: [l[0], l[1] - k, l[2]], cam: [s.cam[0], s.cam[1] - k, s.cam[2]]}; };
export const SC: Record<string, S> = {
  xbrain: chaos(xbrain, ['AAAAA', 'CHUG CHUG', 'WOAH', 'BALLOON!', 'WRONG NUMBER', 'MY HEAD', 'WARM ME', 'CHILL'], (i) => [f1(-0.25, 2.0, 0.55, 1.2, 'scream'), f1(0, 1.8, 0.65, 1.0, 'happy'), f1(0, 2.55, 0.32, 0.9, 'scream'), f1(0, 1.6, 0.78, 1.0, 'scream'), f1(0, 2.9, 0.4, 0.9, 'angry'), f1(0, 1.8, 0.95, 1.5, 'scream'), f1(0, 2.25, 0.3, 0.8, 'happy'), f1(-0.55, 2.1, 0.55, 1.0, 'happy')][i] ?? []),
  xgut: chaos(xgut, ['FEED ME', 'NOT NOW!!', 'SWEEP SWEEP', 'SLOSH', 'ECHOOO', 'AGAIN?!', 'YUM', 'SORRY'], (i) => [f1(0.05, 1.6, 0.62, 1.2, 'angry'), f1(0.05, 1.6, 0.62, 1.2, 'scream'), f1(0, 2.0, 0.5, 1.2, 'happy'), f1(0.05, 1.6, 0.62, 1.2, 'scream'), f1(0.05, 1.6, 0.62, 1.2, 'angry'), f1(0.05, 1.6, 0.62, 1.2, 'angry'), f1(0.05, 1.6, 0.62, 1.2, 'happy'), f1(0.05, 1.6, 0.62, 1.2, 'happy')][i] ?? []),
  xfoot: chaos(lift(xfoot, 0.4), ['DEAD FOOT', 'SQUISH', 'HELLO??', 'OCCUPIED', 'REBOOT', 'OW OW OW', 'WOBBLE', 'ALIVE!'], (i, u) => [f1(0.2, 1.0, 0.5, 0.9, 'angry'), f1(0.2, 0.85, 0.5, 0.8, 'scream'), f1(-1.0, 2.0, 0.25, 0.9, 'scream'), f1(0.9, 1.6, 0.62, 0.9, 'scream'), f1(0, 1.45, 0.25, 0.9, 'happy'), f1(0.2, 0.95, 0.5, 0.9, 'scream'), f1(0.2 + Math.sin(u * 0.2) * 0.5, 0.95, 0.55, 0.9, 'scream'), f1(0.2, 0.95 + Math.abs(Math.sin(u * 0.18)) * 0.5, 0.5, 0.9, 'happy')][i] ?? []),
  xskin: chaos(lift(xskin, 0.6), ['BRRR', 'HEAVE', 'PULL!', 'COZY', 'FEAR ME', 'WHY THO', 'CHILLS', 'UPDATE ME'], (i) => [f1(0, 0.55, 0.95, 1.0, 'scream'), f1(0, 0.6, 0.95, 0.9, 'angry'), f1(0, 0.6, 0.95, 0.9, 'angry'), f1(0.9, 2.45, 0.75, 0.7, 'happy'), f1(0.9, 2.45, 0.75, 0.7, 'angry'), f1(0, 0.55, 0.95, 1.0, 'angry'), f1(0, 0.55, 0.95, 1.0, 'happy'), f1(0, 0.55, 0.95, 1.0, 'happy')][i] ?? []),
  xwrink: chaos(xwrink, ['GRANDPA MODE', 'NOPE', 'ON PURPOSE', 'SHRINK', 'SCRUNCH', 'VROOM', 'GOTCHA', 'LEVEL UP'], (i) => [f1(0, 1.85, 0.65, 0.9, 'scream'), f1(0, 1.7, 0.65, 0.9, 'happy'), f1(0, 1.4, 0.25, 0.9, 'angry'), f1(0, 1.6, 0.75, 0.8, 'scream'), f1(0, 1.75, 0.68, 0.9, 'angry'), f1(0, 1.6, 0.6, 0.9, 'happy'), [...f1(-0.65, 1.7, 0.6, 0.65, 'angry'), ...f1(0.65, 1.7, 0.6, 0.65, 'happy')], f1(0, 1.75, 0.68, 0.9, 'happy')][i] ?? [])};
