import React from 'react';
import {AbsoluteFill, Html5Audio, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import tl from '../timeline2.json';
import {Subtitles} from './Subtitles';
import {font} from './font';

type Line = {id: string; start: number; dur: number; file: string};
const lines = tl.lines as Line[];
const start = (s: string) => tl.shots.find((x) => x.shot === s)!.start;
const at = (s: number) => Math.round(s * tl.fps);
const C = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const BLUE = '#7fdcff';
const WARN = '#ffab5c';

/** 1 when nobody talks, down to `low` while somebody does, with soft edges */
const duck = (t: number, low: number) =>
  Math.min(1, ...lines.map((l) => interpolate(t, [l.start - 0.25, l.start, l.start + l.dur, l.start + l.dur + 0.45], [1, low, low, 1], C)));

/** the user's own track through the six stages: city, quiet question, down, silence and the big room, connected, something answers */
const track = (t: number) => interpolate(t, [0, 6.8, 7.3, 16.8, 17.4, 27.6, 28, 29.3, 29.9, 38.8, 39.6, 49.6, 50, 53.9, 54.3, 58.0, 58.1], [1, 1, 0.6, 0.6, 0.78, 0.78, 0.06, 0.06, 1.05, 1.05, 0.85, 0.85, 0.7, 0.7, 0.5, 0.5, 1.1], C);

/** brings every line to the same loudness */
const LEVEL: Record<string, number> = {a1: 1.08, j1: 1.5, j2: 1.2, a3: 1.12, m2: 1.14, j3: 1.4, m3: 1.32, m5: 1.34};

/** opening line on screen, readable with the sound off */
const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 3, 50, 58], [0.6, 1, 1, 0], C);
  const s = interpolate(f, [0, 6, 58], [1.1, 1, 1.03], C);
  return (
    <div style={{position: 'absolute', top: 300, left: 60, right: 60, textAlign: 'center', opacity: o, transform: `scale(${s})`, fontFamily: font, color: 'white', fontWeight: 900, fontSize: 92, lineHeight: 1.08, WebkitTextStroke: '12px rgba(4,12,24,.9)', paintOrder: 'stroke fill', textShadow: '0 8px 26px rgba(0,0,0,.6)'}}>
      NOBODY HAS<br />EVER REACHED<br /><span style={{color: '#ffd34d', fontSize: 128}}>LEVEL 100</span>
    </div>
  );
};

type Row = {at: number; label?: string; text: string; warn?: boolean; big?: boolean};
/** a holographic read-out: each row types itself in at its own time (seconds from the start of the panel) */
const Panel: React.FC<{rows: Row[]; length: number; top?: number; warnFrom?: number}> = ({rows, length, top = 250, warnFrom = 1e9}) => {
  const f = useCurrentFrame();
  const t = f / tl.fps;
  const open = interpolate(f, [0, 8], [0, 1], C);
  const out = interpolate(f, [length * tl.fps - 6, length * tl.fps - 1], [1, 0], C);
  const c = t >= warnFrom ? WARN : BLUE;
  return (
    <div style={{position: 'absolute', top, left: 110, right: 110, opacity: out, transform: `scaleY(${open})`, transformOrigin: 'top', fontFamily: font, background: 'linear-gradient(180deg, rgba(4,20,40,.95), rgba(4,20,40,.92))', borderTop: `5px solid ${c}`, borderBottom: `2px solid ${c}66`, padding: '30px 38px 32px', boxShadow: `0 0 60px ${c}33`}}>
      {rows.map((r, i) => {
        const n = Math.floor((t - r.at) * 42);
        const col = r.warn ? WARN : 'white';
        const pulse = r.warn ? 0.86 + 0.14 * Math.sin(t * 7) : 1;
        return (
          <div key={i} style={{opacity: n > 0 ? pulse : 0, marginTop: i ? 16 : 0, lineHeight: 1.12}}>
            {r.label ? <div style={{fontSize: 34, fontWeight: 700, letterSpacing: 5, color: r.warn ? WARN : BLUE}}>{r.label}</div> : null}
            <div style={{fontSize: r.big ? 62 : 52, fontWeight: 900, letterSpacing: 1.5, color: col}}>
              {r.text.slice(0, Math.max(0, n))}
              <span style={{opacity: 0}}>{r.text.slice(Math.max(0, n))}</span>
            </div>
          </div>
        );
      })}
    </div>
  );
};

export const Show: React.FC<{from: number; to: number; rows: Row[]; top?: number; warnFrom?: number}> = ({from, to, ...p}) => (
  <Sequence from={at(from)} durationInFrames={at(to) - at(from)}><Panel length={to - from} {...p} /></Sequence>
);

export const Title: React.FC = () => {
  const f = useCurrentFrame();
  const o = interpolate(f, [5, 13], [0, 1], C);
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', background: 'black'}}>
      <div style={{opacity: o, transform: `scale(${interpolate(f, [5, 50], [1.1, 1], C)})`, textAlign: 'center', fontFamily: font, color: 'white'}}>
        <div style={{fontSize: 46, fontWeight: 700, letterSpacing: 22, marginRight: -22, color: BLUE}}>PELAGIA</div>
        <div style={{height: 4, width: 620, margin: '26px auto', background: BLUE}} />
        <div style={{fontSize: 104, fontWeight: 900, lineHeight: 1.08, letterSpacing: 4}}>TO BE<br />CONTINUED...</div>
      </div>
    </AbsoluteFill>
  );
};

export const Episode2: React.FC = () => {
  const {fps} = useVideoConfig();
  const t = useCurrentFrame() / fps;
  const flash = Math.max(...[start('c4b') - 2.15, start('c5a') + 0.85].map((s) => interpolate(t - s, [-0.05, 0, 0.3], [0, 0.22, 0], C)));
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <OffthreadVideo src={staticFile('picture.mp4')} muted />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 58%, rgba(0,6,16,.42) 100%)'}} />
      <AbsoluteFill style={{background: '#cfefff', opacity: flash}} />
      <Sequence durationInFrames={59}><Hook /></Sequence>
      <Show from={start('c2a') + 0.45} to={13.5} rows={[{at: 0.1, text: 'PUBLIC CITY MAP', big: true}, {at: 1.1, label: 'LEVELS AVAILABLE', text: '001–099'}, {at: 3.55, label: 'LEVEL 100', text: 'NOT FOUND', warn: true}]} />
      <Show from={start('c5b') + 0.1} to={start('c5c')} rows={[{at: 0.1, text: 'CENTRAL CONTROL SYSTEM'}, {at: 1.3, label: 'CITY STATUS', text: 'ACTIVE', big: true}]} />
      <Show from={48.3} to={start('c6a')} warnFrom={0} rows={[{at: 0.1, label: 'EXTERNAL SIGNAL', text: 'DETECTED', warn: true, big: true}]} />
      <Show from={start('c6b') + 0.15} to={start('c6c')} top={250} warnFrom={0} rows={[{at: 0.05, text: 'EXTERNAL SIGNAL DETECTED', warn: true}, {at: 0.75, label: 'SOURCE', text: 'BELOW THE SEABED'}]} />
      <Show from={start('c6c')} to={start('c6c') + 1.9} warnFrom={0} rows={[{at: 0, text: 'CONNECTION ESTABLISHED.', warn: true}]} />
      <Subtitles data={tl} until={start('end')} />
      <Sequence from={at(start('end'))}><Title /></Sequence>
      <Html5Audio src={staticFile('bed.mp3')} loop volume={(f) => 0.6 * track(f / fps) * duck(f / fps, 0.36)} />
      <Html5Audio src={staticFile('score2.wav')} volume={(f) => 0.42 * duck(f / fps, 0.36)} />
      <Html5Audio src={staticFile('ambience2.wav')} volume={(f) => 0.5 * duck(f / fps, 0.36)} />
      <Html5Audio src={staticFile('sfx2.wav')} volume={(f) => 0.62 * duck(f / fps, 0.24)} />
      {lines.map((l) => (
        <Sequence key={l.id} from={at(l.start)}><Html5Audio src={staticFile(l.file.replace('audio/', ''))} volume={LEVEL[l.id] ?? 1} /></Sequence>
      ))}
    </AbsoluteFill>
  );
};
