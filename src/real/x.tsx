/** shared helpers for the narrated explainers */
import React, {useMemo} from 'react';
import * as THREE from 'three';
import type {V3} from '../kit';
import {FONT, pop} from '../kit';
import {useCurrentFrame} from 'remotion';
export type TL = {total: number; shots: {id: string; from: number; dur: number}[]; lines: any[]};
export const use = (tl: TL) => { const at = (id: string) => tl.shots.find((s) => s.id === id)!.from, end = (id: string) => { const s = tl.shots.find((q) => q.id === id)!; return s.from + s.dur; }, w = (id: string, t: string) => { const l = tl.lines.find((q) => q.id === id)!; return (l.words.find((x: any) => x[0].toLowerCase().includes(t.toLowerCase())) ?? [0, l.at])[1] as number; }; return {at, end, w, id: (f: number) => [...tl.shots].reverse().find((s) => f >= s.from)!.id}; };
export const lin = (f: number, a: number, b: number) => Math.min(1, Math.max(0, (f - a) / (b - a)));
/** canvas picture as a texture, redrawn when k changes */
export const useTex = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void, k: any) => useMemo(() => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d')!; g.textAlign = 'center'; g.textBaseline = 'middle'; draw(g); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }, [k]);
export const Pic: React.FC<{t: THREE.Texture; p: V3; r?: V3; s: [number, number]; o?: number; k?: number}> = ({t, p, r, s, o = 1, k = 1.4}) => <mesh position={p} rotation={r}><planeGeometry args={s} /><meshBasicMaterial map={t} color={[k, k, k] as unknown as string} transparent opacity={o} toneMapped={false} /></mesh>;
export const rr = (g: CanvasRenderingContext2D, x: number, y: number, w: number, h: number, r: number) => { g.beginPath(); g.roundRect(x, y, w, h, r); };
/** big short text at the very start */
export const Top: React.FC<{t: string; b?: number; y?: number; s?: number}> = ({t, b = 70, y = 190, s = 84}) => { const f = useCurrentFrame(); if (f >= b) return null; return <div style={{position: 'absolute', left: 70, right: 70, top: y, textAlign: 'center', fontFamily: FONT, fontSize: s, lineHeight: 1.05, opacity: Math.min(1, (b - f) / 6), WebkitTextStroke: '15px #14161c', paintOrder: 'stroke fill'}}>{t.split(' ').map((w, i) => <span key={i} style={{color: /^[A-Z0-9%$]{2,}/.test(w) ? '#ffd23f' : '#fff'}}>{w} </span>)}</div>; };
/** short fact card that pops in */
export const Fact: React.FC<{t: string; a: number; b: number; x?: number; y: number; c?: string; s?: number}> = ({t, a, b, x = 540, y, c = '#14161c', s = 66}) => { const f = useCurrentFrame(); if (f < a || f >= b) return null; const k = pop(f, a, 12); return <div style={{position: 'absolute', left: x - 500, width: 1000, top: y, display: 'flex', justifyContent: 'center', transform: `scale(${k})`}}><div style={{background: c, border: '6px solid #fff', borderRadius: 26, padding: '12px 36px', fontFamily: FONT, fontSize: s, color: '#fff', whiteSpace: 'nowrap'}}>{t}</div></div>; };
