import React from 'react';

// face morph weights per mood
export const MOOD: Record<string, Record<string, number>> = {
  wide: {wide: 1}, fear: {fear: 1}, squint: {squint: 0.9}, sad: {sad: 1}, pain: {squint: 1, sad: 0.6}, shout: {open: 0.65, wide: 0.5}, gasp: {wide: 1, open: 0.5}, calm: {},
};
export const faceFor = (mood: string, t: number) => {
  const k = Math.min(1, t / 7), m = MOOD[mood] ?? {};
  return Object.fromEntries(Object.entries(m).map(([n, w]) => [n, w * k]));
};

// every ~1.6 s the framing jumps, as in the channel we study
export const recut = (s: {p: number[]; t: number[]; fov: number; pov?: boolean; thought?: boolean}, local: number) => {
  const seg = Math.floor(local / 48), into = (local % 48) / 48;
  const punch = seg % 2 === 1;
  if (s.pov) { s.fov *= (punch ? 0.76 : 1) * (1 - 0.06 * into); return; }
  const v = [s.p[0] - s.t[0], s.p[1] - s.t[1], s.p[2] - s.t[2]];
  const d = Math.hypot(v[0], v[1], v[2]);
  const close = d < 2.2; // a face shot only gets a gentle jump, or it fills the frame
  const a = punch && !s.thought ? (seg % 4 === 1 ? 1 : -1) * (close ? 0.16 : 0.3) : 0;
  const k = (punch ? (close ? 0.9 : 0.7) : 1) * (1 - (close ? 0.04 : 0.07) * into);
  s.p = [s.t[0] + (v[0] * Math.cos(a) + v[2] * Math.sin(a)) * k, Math.max(0.14, s.t[1] + v[1] * k), s.t[2] + (-v[0] * Math.sin(a) + v[2] * Math.cos(a)) * k];
};

const big: React.CSSProperties = {position: 'absolute', font: 'bold 104px Verdana, "DejaVu Sans", sans-serif', color: '#fff', WebkitTextStroke: '16px #111', paintOrder: 'stroke fill'};
export const Fx: React.FC<{kind?: string; t: number}> = ({kind, t}) => {
  if (!kind) return null;
  const pop = t < 6 ? 0.5 + t / 6 * 0.62 : t < 10 ? 1.12 - (t - 6) * 0.03 : 1;
  const [name, arg] = kind.split(':');
  if (name === 'tag') return <div style={{...big, top: 250, width: '100%', textAlign: 'center', color: '#ffd21a', transform: `scale(${pop}) rotate(-3deg)`}}>{arg}</div>;
  if (name === 'x') return t < 14 ? null : (
    <svg width="1080" height="1920" style={{position: 'absolute'}}><g stroke="#e8222c" strokeWidth="46" strokeLinecap="round" transform={`translate(190 250) scale(${0.7 * Math.min(1, (t - 14) / 5)})`}><path d="M-150 -130L150 130M150 -130L-150 130" /></g></svg>
  );
  if (name === 'speed') return (
    <svg width="1080" height="1920" style={{position: 'absolute'}}>{Array.from({length: 46}, (_, i) => { const a = (i / 46) * Math.PI * 2 + (t % 2) * 0.07, r = 620 + ((i * 97 + t * 53) % 240); return <line key={i} x1={540 + Math.cos(a) * r} y1={900 + Math.sin(a) * r * 1.5} x2={540 + Math.cos(a) * (r + 420)} y2={900 + Math.sin(a) * (r + 420) * 1.5} stroke="#fff" strokeWidth={3 + (i % 4) * 2} opacity={0.55} />; })}</svg>
  );
  if (name === 'alarm') return <div style={{position: 'absolute', inset: 0, boxShadow: `inset 0 0 ${220 + 80 * Math.sin(t * 0.5)}px rgba(235,25,25,${0.55 + 0.25 * Math.sin(t * 0.5)})`}} />;
  return null;
};
