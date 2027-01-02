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

/** the user's own track; 'music.wav' is the original score made by make_sound.py */
const MUSIC = 'bed.mp3';
/** quieter for the discovery and the fall through the rock, full again when the hidden city appears */
const mood = (t: number) => interpolate(t, [start('s4a') - 0.3, start('s4a') + 0.5, start('s5b') - 0.5, start('s5b'), start('s5c') - 0.2, start('s5c') + 0.3, start('s6b') - 0.3, start('s6b') + 0.2, start('end') - 0.1, start('end')], [1, 0.55, 0.55, 1.12, 1.12, 0.78, 0.78, 0.66, 0.66, 1.12], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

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

/** the dive under the sea floor: how deep the camera is right now */
const Depth: React.FC<{length: number}> = ({length}) => {
  const f = useCurrentFrame();
  const u = f / length;
  const o = interpolate(f, [2, 8, length - 7, length - 1], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const m = Math.round(10000 + 2400 * u * u * (1.6 - 0.6 * u));
  return (
    <div style={{position: 'absolute', top: 300, width: '100%', textAlign: 'center', opacity: o, fontFamily: font, color: 'white', textShadow: '0 4px 18px rgba(0,0,0,.8)'}}>
      <div style={{fontSize: 36, fontWeight: 700, letterSpacing: 10, marginRight: -10, color: '#ffb36b'}}>BENEATH THE SEABED</div>
      <div style={{fontSize: 92, fontWeight: 900, fontVariantNumeric: 'tabular-nums'}}>{m.toLocaleString('en-US')} m</div>
    </div>
  );
};

export const Episode: React.FC = () => {
  const {fps} = useVideoConfig();
  const frame = useCurrentFrame();
  const at = (s: number) => Math.round(s * fps);
  const flash = Math.max(...['s5a', 's5c', 'end'].map((s) => interpolate(frame - at(start(s)), [-1, 0, 7], [0, 0.55, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})));
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <OffthreadVideo src={staticFile('picture.mp4')} muted />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 58%, rgba(0,6,16,.42) 100%)'}} />
      <AbsoluteFill style={{background: '#fff', opacity: flash}} />
      <Sequence from={at(start('s5a'))} durationInFrames={at(start('s5b')) - at(start('s5a'))}><Depth length={at(start('s5b')) - at(start('s5a'))} /></Sequence>
      <Subtitles data={tl} until={start('end')} cool={[start('s5a'), start('s6a')]} />
      <Sequence from={at(start('end'))}><Title /></Sequence>
      <Html5Audio src={staticFile(MUSIC)} loop volume={(f) => 0.68 * mood(f / fps) * duck(f, fps, 0.42)} />
      <Html5Audio src={staticFile('ambience.wav')} volume={(f) => 0.5 * duck(f, fps, 0.45)} />
      <Html5Audio src={staticFile('sfx.wav')} volume={(f) => 0.62 * duck(f, fps, 0.28)} />
      {lines.map((l) => (
        <Sequence key={l.id} from={at(l.start)}><Html5Audio src={staticFile(l.file.replace('audio/', ''))} volume={1} /></Sequence>
      ))}
    </AbsoluteFill>
  );
};
