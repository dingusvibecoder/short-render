import React from 'react';
import {AbsoluteFill, Html5Audio, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import tl from '../timeline.json';
import {Subtitles} from './Subtitles';
import {font} from './font';

type Line = {id: string; who: string; start: number; dur: number; file: string};
const lines = tl.lines as Line[];
const start = (s: string) => tl.shots.find((x) => x.shot === s)!.start;

/** 1 when nobody talks, down to `low` while somebody does, with soft edges */
const duck = (frame: number, fps: number, low: number) => {
  const t = frame / fps;
  let v = 1;
  for (const l of lines) {
    const a = interpolate(t, [l.start - 0.25, l.start, l.start + l.dur, l.start + l.dur + 0.45], [1, low, low, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    v = Math.min(v, a);
  }
  return v;
};

const Title: React.FC = () => {
  const f = useCurrentFrame();
  const o = interpolate(f, [3, 9], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const dark = interpolate(f, [0, 5], [0, 0.72], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', background: `rgba(3,8,16,${dark})`}}>
      <div style={{opacity: o, transform: `scale(${interpolate(f, [3, 40], [1.12, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})})`, textAlign: 'center', fontFamily: font, color: 'white'}}>
        <div style={{fontSize: 46, fontWeight: 700, letterSpacing: 22, marginRight: -22, color: '#7fdcff'}}>PELAGIA</div>
        <div style={{height: 4, width: 620, margin: '26px auto', background: '#7fdcff'}} />
        <div style={{fontSize: 104, fontWeight: 900, lineHeight: 1.08, letterSpacing: 4}}>TO BE<br />CONTINUED</div>
      </div>
    </AbsoluteFill>
  );
};

export const Episode: React.FC = () => {
  const {fps} = useVideoConfig();
  const frame = useCurrentFrame();
  const at = (s: number) => Math.round(s * fps);
  const flash = Math.max(...['s5c', 'end'].map((s) => interpolate(frame - at(start(s)), [-1, 0, 7], [0, 0.55, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})));
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <OffthreadVideo src={staticFile('picture.mp4')} muted />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 58%, rgba(0,6,16,.42) 100%)'}} />
      <AbsoluteFill style={{background: '#fff', opacity: flash}} />
      <Subtitles until={start('end')} />
      <Sequence from={at(start('end'))}><Title /></Sequence>
      <Html5Audio src={staticFile('music.wav')} volume={(f) => 0.42 * duck(f, fps, 0.36)} />
      <Html5Audio src={staticFile('ambience.wav')} volume={0.5} />
      <Html5Audio src={staticFile('sfx.wav')} volume={(f) => 0.62 * duck(f, fps, 0.5)} />
      {lines.map((l) => (
        <Sequence key={l.id} from={at(l.start)}><Html5Audio src={staticFile(l.file.replace('audio/', ''))} volume={1} /></Sequence>
      ))}
    </AbsoluteFill>
  );
};
