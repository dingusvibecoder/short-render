/** every ball that escapes becomes two */
import React from 'react';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame} from 'remotion';
import {FONT} from '../kit';
import {Badge} from '../real/kit';
import tl from './timeline.json';

const T = tl as any as {total: number; frames: number[][][]; count: number[]};
const COL = ['#ff4d6d', '#ff8a3d', '#ffd23f', '#5ce06a', '#3fd8e8', '#4f8bff', '#b46aff'], CX = 540, CY = 1010, R = 430, GAP = 1.7;
export const Multiply: React.FC = () => {
  const f = useCurrentFrame(), balls = T.frames[Math.min(f, T.total - 1)], n = T.count[Math.min(f, T.total - 1)];
  const gc = Math.PI / 2 + 1.35 * (f + 1) / 30, a = gc + GAP / 2, b = gc - GAP / 2, pt = (q: number) => `${CX + R * Math.cos(q)} ${CY + R * Math.sin(q)}`;
  return <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 52%, #1b2140 0%, #090b16 55%, #04050a 100%)'}}>
    <svg width={1080} height={1920}>
      <path d={`M ${pt(a)} A ${R} ${R} 0 1 1 ${pt(b)}`} fill="none" stroke="#ffffff" strokeWidth={30} opacity={0.14} strokeLinecap="round" />
      <path d={`M ${pt(a)} A ${R} ${R} 0 1 1 ${pt(b)}`} fill="none" stroke="#ffffff" strokeWidth={14} strokeLinecap="round" />
      {balls.map((q, i) => <circle key={i} cx={q[0]} cy={q[1]} r={15} fill={COL[q[2]]} stroke="#fff" strokeOpacity={0.55} strokeWidth={2.5} />)}
    </svg>
    <div style={{position: 'absolute', top: 170, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, color: '#fff', WebkitTextStroke: '14px #0a0c16', paintOrder: 'stroke fill'}}>
      <div style={{fontSize: 80}}>escape = <span style={{color: '#ffd23f'}}>TWO MORE</span></div>
      <div style={{fontSize: 160, color: n > 300 ? '#ff4d6d' : '#fff'}}>{n}</div>
      {f < 120 && <div style={{fontSize: 52, color: '#cfd8f0'}}>guess the final number</div>}
    </div>
    <Badge a={T.total - 70} y={1660} />
  </AbsoluteFill>;
};
export const MultiplySound: React.FC = () => <Audio src={staticFile('multiply.wav')} />;
export const MULTIPLY_N = T.total;
