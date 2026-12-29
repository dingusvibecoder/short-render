import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, staticFile, useCurrentFrame, interpolate} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import * as THREE from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {cl, Cam, FEEL} from '../sahara/Full';
import {Fx, faceFor, recut} from './fx';

export type Shot = {pov?: boolean; p: number[]; t: number[]; fov: number; el: React.ReactNode; night?: boolean; thought?: boolean; roll?: number; flash?: string};
const chunks = (lines: any[]) => {
  const out: {at: number; text: string}[] = [];
  for (const l of lines) {
    let cur: any[] = [];
    const flush = () => { if (cur.length) out.push({at: cur[0][1], text: cur.map(w => w[0].replace(/\*/g, '')).join(' ')}); cur = []; };
    for (const w of l.words) { cur.push(w); if (cur.length >= 3 || /[.,?!]$/.test(w[0]) || cur.map(c => c[0]).join(' ').length > 13) flush(); }
    flush();
  }
  return out;
};
export const Episode: React.FC<{
  tl: any; act: string[][]; audio: string; thought: React.ReactNode; prepare?: (g: THREE.Group) => void;
  shot: (g: THREE.Group, line: number, k: number, f: number) => Shot; world: (s: Shot, f: number) => React.ReactNode;
}> = ({tl, act, audio, thought, prepare, shot, world}) => {
  const frame = useCurrentFrame();
  const [gltf, setGltf] = useState<THREE.Group | null>(null);
  const [handle] = useState(() => delayRender('person'));
  useEffect(() => { new GLTFLoader().load(staticFile('human/man.glb'), g => { prepare?.(g.scene); setGltf(g.scene); continueRender(handle); }); }, [handle]);
  const L = tl.lines as any[];
  let i = 0; for (let j = 0; j < L.length; j++) if (frame >= L[j].at - 3) i = j;
  const from = i === 0 ? 0 : L[i].at - 3, to = i + 1 < L.length ? L[i + 1].at - 3 : tl.total;
  FEEL.face = faceFor(act[i][0], frame - from); FEEL.body = act[i][2];
  const s = gltf ? shot(gltf, i, cl((frame - from) / (to - from)), frame) : null;
  if (s) recut(s, frame - from);
  if (s && !s.pov) s.p = [s.p[0] + Math.sin(frame * 0.09) * 0.012, s.p[1] + Math.sin(frame * 0.13) * 0.008, s.p[2]];
  const cap = [...chunks(L)].reverse().find(c => frame >= c.at - 1);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{filter: 'contrast(1.06) saturate(1.06)', transform: s?.roll ? `rotate(${s.roll}rad) scale(1.2)` : undefined}}>
        {s && (
          <ThreeCanvas width={1080} height={1920} shadows={{type: THREE.PCFShadowMap}} gl={{antialias: true, toneMapping: THREE.ACESFilmicToneMapping, toneMappingExposure: 1.18}}>
            {world(s, frame)}
            {s.el}
            <Cam p={s.p} t={s.t} fov={s.fov} pov={s.pov} />
          </ThreeCanvas>
        )}
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.45) 100%)'}} />
      {s?.flash && <AbsoluteFill style={{background: s.flash}} />}
      {s?.thought && (
        <svg width="1080" height="1920" style={{position: 'absolute', transform: `scale(${interpolate(frame - from, [0, 6, 9], [0.6, 1.05, 1], {extrapolateRight: 'clamp'})})`, transformOrigin: '300px 420px'}}>
          <g fill="#fff" stroke="#c9d3e0" strokeWidth="2"><circle cx="480" cy="640" r="22" /><circle cx="430" cy="590" r="34" /></g>
          <g fill="#fff"><ellipse cx="300" cy="380" rx="240" ry="175" /><circle cx="130" cy="330" r="80" /><circle cx="460" cy="320" r="90" /><circle cx="290" cy="240" r="105" /></g>
          {thought}
        </svg>
      )}
      <Fx kind={act[i][1]} t={frame - from} />
      {cap && <div style={{position: 'absolute', top: 1395, width: '100%', textAlign: 'center', font: 'bold 58px Verdana, "DejaVu Sans", sans-serif', color: '#fff', WebkitTextStroke: '9px #000', paintOrder: 'stroke fill', textShadow: '0 3px 8px rgba(0,0,0,.9), 0 0 3px #000'}}>{cap.text}</div>}
      <Audio src={staticFile(audio)} />
    </AbsoluteFill>
  );
};
