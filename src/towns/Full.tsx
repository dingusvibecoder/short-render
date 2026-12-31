/** in my town, your shadow has a mind of its own */
import React from 'react';
import {Audio, staticFile, useCurrentFrame} from 'remotion';
import type {V3} from '../kit';
import {V, go, type TLV} from '../vk';
import {Avatar, Leo, Kevin, House, Lamp, Street, Tree, Part, walk, sm, mix, P, U} from '../rbx/kit';
import {Shell, type Mood} from '../rbx/shell';
import {Box} from '../explain/real';
import tl from './timeline.json';
const T = tl as unknown as TLV, N = T.total, v = V(T);
type Pose = {al?: number; ar?: number; ll?: number; lr?: number};
/** the shadow: the same six blocks, solid black. Standing up it can have eyes */
const Sil: React.FC<Pose & {p?: V3; ry?: number; eyes?: boolean; c?: string}> = ({p = [0, 0, 0], ry = 0, eyes, al = 0, ar = 0, ll = 0, lr = 0, c = '#07080c'}) => { const L = U * 2, B = ({q, s}: {q: V3; s: V3}) => <mesh position={q}><boxGeometry args={s} /><meshBasicMaterial color={c} toneMapped={false} /></mesh>;
  return <group position={p} rotation={[0, ry, 0]}>{([[-1, lr], [1, ll]] as const).map(([q, a]) => <group key={q} position={[q * U * 0.5, L, 0]} rotation={[-a, 0, 0]}><B q={[0, -L / 2, 0]} s={[U * 0.95, L, U * 0.95]} /></group>)}<B q={[0, L + U, 0]} s={[U * 2, U * 2, U]} />
    {([[-1, ar], [1, al]] as const).map(([q, a]) => <group key={q} position={[q * U * 1.5, L + U * 1.82, 0]} rotation={[-a, 0, 0]}><B q={[0, -L / 2 + 0.06, 0]} s={[U * 0.95, L, U * 0.95]} /></group>)}
    <mesh position={[0, L + U * 2 + 0.21, 0]}><cylinderGeometry args={[0.23, 0.23, 0.42, 32]} /><meshBasicMaterial color={c} toneMapped={false} /></mesh><mesh position={[0, L + U * 2 + 0.44, 0]}><sphereGeometry args={[0.25, 24, 14, 0, P * 2, 0, P / 2]} /><meshBasicMaterial color={c} toneMapped={false} /></mesh>
    {eyes && [-0.085, 0.085].map((x) => <mesh key={x} position={[x, L + U * 2 + 0.23, 0.235]}><circleGeometry args={[0.045, 20]} /><meshBasicMaterial color={[3, 3, 3] as any} toneMapped={false} /></mesh>)}</group>; };
/** the same silhouette lying on the ground, stretching from the feet towards yaw */
const Flat: React.FC<Pose & {p: V3; yaw?: number; len?: number}> = ({p, yaw = 0, len = 0.8, ...q}) => <group position={[p[0], p[1] + 0.05, p[2]]} rotation={[0, yaw, 0]}><group rotation={[P / 2, 0, 0]} scale={[1, len, 0.02]}><Sil {...q} /></group></group>;
const Rich: React.FC<React.ComponentProps<typeof Avatar>> = (q) => <Avatar name="RichKid" top="#f0c020" low="#20242c" skin="#ffcf9a" hat="hair" hc="#e8c050" {...q} />;
const Day: React.FC = () => <Street day />;
const Swing: React.FC<{a: number}> = ({a}) => <group>{[-1.1, 1.1].map((x) => <Part flat key={x} p={[x, 1.4, 0]} s={[0.16, 2.8, 0.16]} c="#c8303a" />)}<Part flat p={[0, 2.8, 0]} s={[2.4, 0.16, 0.16]} c="#c8303a" /><group position={[0, 2.75, 0]} rotation={[a, 0, 0]}>{[-0.45, 0.45].map((x) => <Part flat key={x} p={[x, -1.0, 0]} s={[0.04, 2.0, 0.04]} c="#8a909e" />)}<Part p={[0, -2.0, 0.05]} s={[1.0, 0.1, 0.45]} c="#5a3a24" /></group></group>;
const Bedroom: React.FC<{children?: React.ReactNode}> = ({children}) => <><Part p={[0, -0.09, 0]} s={[9, 0.18, 8]} c="#8a5a36" /><Part flat p={[0, 2, -1.9]} s={[9, 4.2, 0.2]} c="#8ab0d8" />
  <Part flat p={[1.2, 1.35, -1.76]} s={[1.35, 2.7, 0.08]} c="#f4f2ea" /><Box d={[1.1, 2.5, 0.02]} p={[1.2, 1.27, -1.71]} basic c="#ffe6a8" ei={1.6} /><pointLight position={[1.2, 2.2, -0.6]} intensity={9} distance={5} color="#ffd890" />
  <Part flat p={[-1.7, 0.35, -0.9]} s={[1.4, 0.5, 1.9]} c="#3a6ae0" /><Part flat p={[-1.7, 0.68, -1.5]} s={[1.1, 0.2, 0.5]} c="#ffffff" />{children}</>;
const TownS: React.FC = () => { const f = useCurrentFrame(), {a, w} = v; let cam: V3 = [0, 2, 6], look: V3 = [0, 1.2, 0], mood: Mood = 'dusk', body: React.ReactNode, time = '6:00 PM', sh = 0, flash = 0;
  const wk = (on: boolean) => (on ? walk(f, 0.34, 0.6) : {al: 0, ar: 0, ll: 0, lr: 0});
  if (f < a('n2')) { const o = w('n1', 'mind') - 3, wave = f >= o ? sm(o, o + 14, f) : 0; mood = 'day'; time = '12:00 PM'; cam = go(f, 0, a('n2'), [2.6, 5.0, 6.8], [1.6, 4.2, 5.6]); look = [0.2, 0.6, 0.5];
    body = <><Day /><Leo p={[0, 0, 0]} face={f > o + 6 ? 'shock' : 'smile'} nod={f > o + 6 ? 0.25 : 0} /><Flat p={[0, 0, 0]} yaw={0.7} ar={wave * (2.6 + Math.sin(f * 0.4) * 0.35)} /></>; }
  else if (f < a('n3')) { const s = w('n2', 'stop') - 4, walking = f < s, x = mix(-1.8, 0.5, Math.min(1, (f - a('n2')) / Math.max(1, s - a('n2')))), sx = walking ? x : x + (f - s) * 0.035; mood = 'day'; time = '12:01 PM'; cam = [x + 1.6 + (walking ? 0 : (f - s) * 0.012), 4.4, 6.6]; look = [x + (walking ? 0 : (f - s) * 0.018), 0.7, 0.5];
    body = <><Day /><Leo p={[x, 0, 0]} ry={walking ? P / 2 : 0.3} face={walking ? 'smile' : 'shock'} {...wk(walking)} /><Flat p={[sx, 0, walking ? 0 : 0.25]} yaw={0.7} {...walk(f, 0.34, 0.6)} /></>; }
  else if (f < a('n4')) { const b = w('n3', 'sometimes') && w('n3', 'behind') - 14, early = f < b, m = w('n3', 'mess') - 3, t = f - a('n3'); mood = 'day'; time = '12:05 PM';
    const x = early ? -1.6 + t * 0.012 : -1.0 + (f - b) * 0.022, sx = early ? x + sm(4, 40, t) * 3.2 : -1.0; cam = early ? [0.6, 5.0, 8.2] : [0.4, 4.4, 7.0]; look = [early ? 0.3 : -0.1, 0.6, 0.5];
    body = <><Day /><Leo p={[x, 0, 0]} ry={P / 2} face={early ? 'worry' : 'flat'} {...wk(true)} /><Flat p={[sx, 0, 0.3]} yaw={0.7} {...(early ? walk(f, 0.8, 0.9) : {al: 0, ll: 0, lr: 0, ar: f >= m ? 2.6 + Math.sin(f * 0.5) * 0.5 : 0})} /></>; }
  else if (f < a('n6')) { const rich = f >= a('n5'), t0 = rich ? a('n5') : a('n4'), touch = rich ? w('n5', 'touched') - 3 : w('n4', 'touches') - 3, sw = w('n4', 'swap') - 3, swapped = !rich && f >= sw, k = sm(t0, touch + 8, f); mood = 'day'; time = rich ? '4:30 PM' : '12:10 PM';
    const O: any = rich ? Rich : Kevin; cam = go(f, t0, t0 + 110, [0.4, 6.4, 9.0], [0.2, 5.6, 7.8]); look = [0, 0.55, 0.6]; flash = 0; sh = f >= touch && f < touch + 10 ? 1.2 : 0;
    body = <><Day /><Leo p={[swapped ? 0.95 : -0.95, 0, 0]} ry={swapped ? -0.5 : 0.5} face={swapped ? 'shock' : 'smile'} /><O p={[swapped ? -0.95 : 0.95, 0, 0]} ry={swapped ? 0.5 : -0.5} face={swapped || f >= touch ? 'shock' : 'flat'} /><Flat p={[-0.95, 0, 0]} yaw={mix(-0.2, 0.9, k)} len={0.95} /><Flat p={[0.95, 0, 0]} yaw={mix(0.2, -0.9, k)} len={0.95} />{f >= touch && <pointLight position={[0, 0.6, 1.2]} intensity={14} distance={4} color="#c060ff" />}</>; }
  else if (f < a('n7')) { mood = 'day'; time = '7:00 AM'; const c = go(f, a('n6'), a('n7'), [2.6, 1.6, 11.0], [0.8, 2.2, 9.0]); cam = c; look = [0, 2.0, -1]; const up = sm(a('n6') + 6, a('n6') + 20, f) * 2.9;
    body = <><Day /><group position={[0, 0, -3.2]} scale={1.9}><House p={[0, 0, 0]} c="#e8e4da" roof="#3a4a8a" win={0.6} porch={0.8} /></group>{[-2.5, -1.3, 1.3, 2.5].map((x) => <Part flat key={x} p={[x, 1.7, -0.6]} s={[0.3, 3.4, 0.3]} c="#ffffff" />)}<Part flat p={[0, 3.5, -0.6]} s={[5.6, 0.24, 0.5]} c="#f0c020" /><Leo p={[0, 0, 0.8]} face="grin" al={up} ar={up} /></>; }
  else if (f < a('n8')) { mood = 'day'; time = '7:00 AM'; const c = w('n7', 'cried') - 3; cam = f < c ? go(f, a('n7'), c, [2.6, 2.4, 7.2], [2.0, 2.1, 6.0]) : go(f, c, a('n8'), [0.6, 1.75, 4.2], [0.45, 1.7, 3.4]); look = f < c ? [0, 1.1, -0.4] : [0.2, 1.45, 0.2];
    body = <><Day /><group position={[-0.9, 0, -1.2]} scale={0.6}><House p={[0, 0, 0]} c="#d08a8a" roof="#5a3a2a" /></group><Rich p={[0.4, 0, 0.3]} face="worry" al={1.9} ar={1.9} nod={0.25} />{f >= c && [...Array(10)].map((_, i) => { const u = (f * 0.05 + i * 0.1) % 1; return <Part flat key={i} p={[0.4 + (i % 2 ? 0.13 : -0.13) * (1 + u), 1.62 - u * 1.4, 0.58]} s={[0.06, 0.12, 0.05]} c="#4ab0ff" />; })}</>; }
  else if (f < a('n10')) { const late = f >= w('n8', 'stayed') - 3, sit = f >= a('n9'), eyes = f >= w('n9', 'watching') - 3, sw = Math.sin(f * 0.09) * 0.22; mood = late || sit ? 'night' : 'dusk'; time = late || sit ? '3:00 AM' : '8:00 PM';
    if (!sit) { const x = mix(0.6, -3.4, sm(a('n8') + 8, a('n9'), f)); cam = go(f, a('n8'), a('n9'), [0.3, 3.0, 7.0], [0.6, 2.6, 6.0]); look = [0.2, 1.0, -0.4];
      body = <><Street day={!late} /><group position={[1.5, 0, -0.9]}><Swing a={sw * 0.4} /></group><Leo p={[x, 0, 0.5]} ry={-P / 2} face="worry" {...walk(f, 0.34, 0.6)} />{!late ? <Flat p={[1.0, 0, 0.6]} yaw={0.2} /> : <Sil p={[1.5, 0.3, -0.9]} eyes={false} ll={1.45} lr={1.45} al={0.6} ar={0.6} />}<House p={[1.0, 0, -5]} c="#d8c08a" win={1} porch={1} /><Lamp p={[3.0, 0, -0.6]} q={-1} /></>; }
    else { cam = eyes ? go(f, w('n9', 'watching') - 3, a('n10'), [0.15, 1.7, 3.0], [0.05, 1.68, 2.2]) : go(f, a('n9'), w('n9', 'watching'), [2.2, 2.2, 6.0], [0.9, 1.9, 4.6]); look = [0, eyes ? 1.6 : 1.35, 0]; sh = eyes ? 0.3 : 0;
      body = <><Street /><group rotation={[0, 0, 0]}><Swing a={sw} /><group position={[0, 2.75, 0]} rotation={[sw, 0, 0]}><Sil p={[0, -2.63, 0]} eyes={eyes} ll={1.45} lr={1.45} al={0.7} ar={0.7} /></group></group><Lamp p={[-2.0, 0, -0.8]} q={1} /><pointLight position={[0.8, 3.0, -1.2]} intensity={22} distance={7} color="#9ab8ff" /><House p={[0.2, 0, -5.5]} c="#d8c08a" win={1.2} porch={1} /><pointLight position={[0, 3, -3]} intensity={40} distance={8} color="#ffd890" /><Tree p={[-2.6, 0, -3]} /><Tree p={[2.8, 0, -3.4]} s={1.2} /></>; } }
  else if (f < a('n13')) { mood = 'in'; time = '7:00 AM'; const out = w('n10', 'pointing') - 3, leoS = f >= a('n12'), me = f >= a('y1'), pt = sm(out, out + 10, f) * 1.5;
    if (f < a('n11')) { cam = go(f, a('n10'), a('n11'), [-0.2, 2.3, 6.2], [0.1, 2.0, 5.2]); look = [0.2, 1.25, -0.6]; }
    else if (!leoS) { cam = go(f, a('n11'), a('n12'), [1.0, 1.75, 2.6], [1.0, 1.75, 1.8]); look = [1.2, 1.6, -0.9]; }
    else { cam = go(f, a('n12'), a('n13'), [-0.2, 1.75, 3.2], [-0.45, 1.7, 2.5]); look = [-0.7, 1.45, 0]; }
    body = <Bedroom><Leo p={[-0.75, 0, 0.1]} ry={leoS ? 0.15 : 0.7} face={me ? 'flat' : 'worry'} ar={me ? 1.5 : 0} /><Sil p={[1.1, 0, -1.0]} ry={-0.25} eyes al={f < a('n11') ? pt : 1.5} /><pointLight position={[-0.6, 2.4, 1.8]} intensity={8} distance={6} color="#ffe2c0" /></Bedroom>; }
  else if (f < a('n14')) { mood = 'in'; time = '7:01 AM'; const up = sm(a('n13') + 8, w('n13', 'waved'), f), wv = f >= w('n13', 'waved') - 3 ? Math.sin(f * 0.45) * 0.35 : 0; cam = go(f, a('n13'), a('n14'), [0.5, 1.9, 3.8], [0.8, 1.85, 3.0]); look = [1.0, 1.55, -0.9];
    body = <Bedroom><Sil p={[1.1, 0, -0.9]} eyes al={up * (2.75 + wv)} /></Bedroom>; }
  else if (f < a('n15')) { mood = 'dusk'; time = '7:02 AM'; const k = sm(a('n14'), a('n15'), f), z = mix(1.4, -16, k); cam = go(f, a('n14'), a('n15'), [0.5, 2.4, 5.8], [0.2, 2.0, 5.0]); look = [0, 1.1, -3];
    body = <><Street /><Sil p={[0, 0, z]} ry={P} {...walk(f, 0.34, 0.6)} />{[0, 1, 2, 3].map((i) => <React.Fragment key={i}><House p={[-5.6, 0, -2 - i * 5.5]} ry={P / 2} c={['#e0a870', '#8ab0d0', '#d8c08a', '#a8c890'][i]} win={0.6} /><Lamp p={[2.0, 0, -1 - i * 5]} q={-1} /></React.Fragment>)}<Leo p={[-1.0, 0, 2.2]} ry={P - 0.4} face="none" /></>; }
  else { mood = 'day'; time = '12:00 PM'; const end = w('n15', 'all') - 6, close = f >= end; cam = close ? go(f, end, N - 20, [0.1, 1.75, 3.2], [0.0, 1.75, 2.3]) : go(f, a('n15'), end, [2.4, 5.4, 5.4], [1.4, 4.0, 4.2]); look = close ? [0, 1.6, 0] : [0, 0.6, 0.3]; sh = close ? 0.3 : 0;
    body = <><Day /><Leo p={[0, 0, 0]} face={close ? 'shock' : 'worry'} nod={close ? 0 : 0.35} /><Kevin p={[-2.2, 0, -1.2]} ry={0.6} face="shock" /><Flat p={[-2.2, 0, -1.2]} yaw={0.4} /></>; }
  return <Shell {...{f, N, cam, look, sh, mood, time, flash}} noCast chat={[['n2', 'Leo', '#ffb040', 'why is my shadow still walking'], ['n4', 'Kevin', '#5ab4ff', 'DONT touch mine'], ['n7', 'RichKid', '#ffe060', 'WHERE IS MY BED'], ['n9', 'Leo', '#ffb040', 'found you'], ['n12', 'SERVER', '#ffe060', 'Shadow wants you to leave'], ['n14', 'SERVER', '#ffe060', 'Shadow left the game']]} lines={T.lines}>{body}</Shell>; };
export {TownS};
export const TownSSound: React.FC = () => <Audio src={staticFile('towns.wav')} />;
export const TOWNS_N = N;
