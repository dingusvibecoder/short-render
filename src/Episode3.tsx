import React from 'react';
import {AbsoluteFill, Html5Audio, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import tl from '../timeline3.json';
import {Show, Title} from './Episode2';
import {Subtitles} from './Subtitles';
import {font} from './font';

type Line = {id: string; start: number; dur: number; file: string};
const lines = tl.lines as Line[];
const start = (s: string) => tl.shots.find((x) => x.shot === s)!.start;
const at = (s: number) => Math.round(s * tl.fps);
const C = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const KEYS = /^(ocean|off|hallway|bathroom|all|big|steve|up|cloud|wet|underwater|thousands|army|parade|normal|stop|us|tuna|sandwich|cousin|not|outer|gates|these|gus)$/i;

/** 1 when nobody talks, down to `low` while somebody does, with soft edges */
const duck = (t: number, low: number) =>
  Math.min(1, ...lines.map((l) => interpolate(t, [l.start - 0.25, l.start, l.start + l.dur, l.start + l.dur + 0.45], [1, low, low, 1], C)));

/** the user's own track: town, sudden dark, jokes, the shadow, thousands of lights, total stop, the eye, the sign, the gates */
const track = (t: number) => interpolate(t, [0, 2.7, 2.85, 4.0, 4.4, 16.6, 17.2, 26.4, 26.9, 27.6, 28.4, 37.7, 38.0, 39.4, 41, 47.7, 48.4, 51.2, 51.8, 57.0, 57.2, 58.3, 58.4], [1, 1, 0.04, 0.04, 0.72, 0.72, 0.42, 0.42, 0.05, 0.05, 1.05, 1.05, 0, 0, 0.5, 0.5, 0.85, 0.85, 0.55, 0.55, 0.15, 0.15, 1.05], C);
const LEVEL: Record<string, number> = {};

/** opening line on screen, readable with the sound off */
const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 3, 62, 70], [0.6, 1, 1, 0], C);
  const s = interpolate(f, [0, 6, 70], [1.1, 1, 1.03], C);
  return (
    <div style={{position: 'absolute', top: 290, left: 60, right: 60, textAlign: 'center', opacity: o, transform: `scale(${s})`, fontFamily: font, color: 'white', fontWeight: 900, fontSize: 92, lineHeight: 1.08, WebkitTextStroke: '12px rgba(4,12,24,.9)', paintOrder: 'stroke fill', textShadow: '0 8px 26px rgba(0,0,0,.6)'}}>
      THE DAY<br />THE OCEAN<br /><span style={{color: '#ffd34d', fontSize: 124}}>TURNED OFF</span>
    </div>
  );
};

export const Episode3: React.FC = () => {
  const {fps} = useVideoConfig();
  const t = useCurrentFrame() / fps;
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <OffthreadVideo src={staticFile('picture.mp4')} muted />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 60%, rgba(0,6,16,.38) 100%)'}} />
      <Sequence durationInFrames={71}><Hook /></Sequence>
      <Show from={start('d2c') + 0.1} to={start('d2d')} warnFrom={0.7} rows={[{at: 0, label: 'EXTERNAL LIGHT LEVEL', text: '0%', big: true}, {at: 0.65, text: 'UNKNOWN OBJECT DETECTED', warn: true}, {at: 1.25, label: 'DISTANCE', text: 'UNKNOWN'}]} />
      <Show from={start('d6b')} to={start('d6c')} warnFrom={0.55} rows={[{at: 0, text: 'UNKNOWN MESSAGE DETECTED'}, {at: 0.55, text: 'WARNING', warn: true, big: true}, {at: 0.95, text: 'DO NOT OPEN THE OUTER GATES.', warn: true}]} />
      <Subtitles data={tl} until={start('end')} keys={KEYS} />
      <AbsoluteFill style={{background: 'white', opacity: interpolate(t - start('d4a') - 1.25, [-0.1, 0, 0.35], [0, 0.14, 0], C)}} />
      <Sequence from={at(start('end'))}><Title /></Sequence>
      <Html5Audio src={staticFile('bed.mp3')} loop volume={(f) => 0.6 * track(f / fps) * duck(f / fps, 0.34)} />
      <Html5Audio src={staticFile('score3.wav')} volume={(f) => 0.42 * duck(f / fps, 0.36)} />
      <Html5Audio src={staticFile('ambience3.wav')} volume={(f) => 0.5 * duck(f / fps, 0.36)} />
      <Html5Audio src={staticFile('sfx3.wav')} volume={(f) => 0.62 * duck(f / fps, 0.26)} />
      {lines.map((l) => (
        <Sequence key={l.id} from={at(l.start)}><Html5Audio src={staticFile(l.file.replace('audio/', ''))} volume={LEVEL[l.id] ?? 1} /></Sequence>
      ))}
    </AbsoluteFill>
  );
};
