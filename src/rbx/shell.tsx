/** camera, light and game interface shared by the town stories */
import React from 'react';
import {AbsoluteFill} from 'remotion';
import type {V3} from '../kit';
import {FONT} from '../kit';
import {Badge} from '../real/kit';
import {Cine} from '../cine/kit';
import {Bubble, Hud, Sky, Vig} from './kit';
export type Mood = 'day' | 'dusk' | 'night' | 'in';
const LK = {day: ['#7cc0f4', 0.75, 1.0, 2.6, '#fff4e0'], dusk: ['#f0a878', 0.6, 0.75, 2.0, '#ffc890'], night: ['#0a1130', 0.24, 0.36, 0.62, '#9ab0ff'], in: ['#1a1622', 0.4, 0.55, 0.8, '#ffe2b8']} as const;
export const Shell: React.FC<{f: number; N: number; cam: V3; look: V3; sh?: number; mood: Mood; time?: string; hp?: number; fov?: number; lines: any[]; over?: React.ReactNode; children: React.ReactNode; flash?: number; chat?: [string, string, string, string][]; noCast?: boolean}> = ({noCast, f, N, cam, look, sh = 0, mood, time, hp, fov = 42, lines, over, children, flash = 0, chat = []}) => { const said = chat.filter(([id]) => f >= (lines.find((q) => q.id === id)?.at ?? 1e9)).map(([, n, c, m]) => [n, c, m] as [string, string, string]), mom = lines.find((q) => q.who === 'MOM' && f >= q.at && f < q.at + q.dur + 8); const [bg, env, amb, sun, sc] = LK[mood], j = (q: number) => Math.sin(f * q) * 0.018 * sh, l = lines.find((q) => f >= q.at - 1 && f < q.at + q.dur + 4), wi = l ? Math.max(0, l.words.filter((w: any) => w[1] <= f).length - 1) : 0, wd = l?.words[wi], raw = wd ? String(wd[0]) : '', hot = raw.startsWith('*'), t = raw.replace(/[*.,]/g, ''), k = wd ? Math.min(1, (f - wd[1] + 2) / 4) : 0;
  return <AbsoluteFill><Cine cam={[cam[0] + j(2.3), cam[1] + j(2.9), cam[2]]} look={look} fov={fov} bg={bg} env={env} g={{bloom: mood === 'night' ? 0.42 : 0.12, expo: mood === 'night' ? 1.28 : 1.12, sat: 1.15, rim: 0.15, fog: 0, dof: 0.1, vig: 0.3}}>
    <ambientLight intensity={amb} color={mood === 'night' ? '#8a9ae0' : '#ffffff'} /><directionalLight position={[5, 9, 8]} intensity={sun} color={sc} castShadow={!noCast} shadow-mapSize={[2048, 2048]} shadow-camera-left={-9} shadow-camera-right={9} shadow-camera-top={9} shadow-camera-bottom={-9} shadow-bias={-0.0006} />{mood !== 'in' && <Sky mood={mood} />}{children}</Cine>
    {(mood === 'night' || mood === 'in') && <Vig o={mood === 'night' ? 0.6 : 0.4} />}<Hud time={time} hp={hp} chat={said} />{mom && <Bubble x={540} y={640} s={0.85} t={mom.words.map((w: any) => w[0].replace(/\*/g, '')).join(' ')} />}{over}
    {wd && <div style={{position: 'absolute', left: 40, right: 40, top: 1270, textAlign: 'center', fontFamily: FONT, fontSize: 118, color: hot ? '#ffe21f' : '#ffffff', WebkitTextStroke: '22px #0a0c12', paintOrder: 'stroke fill', transform: `scale(${0.82 + 0.18 * k})`}}>{t}</div>}
    {flash > 0 && <AbsoluteFill style={{background: '#000', opacity: flash}} />}<Badge a={N - 40} y={1600} /></AbsoluteFill>; };
