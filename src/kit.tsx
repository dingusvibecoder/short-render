import React, {useEffect, useMemo, useState} from 'react';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {useCurrentFrame, useVideoConfig, interpolate, Easing, spring, random, delayRender, continueRender} from 'remotion';
import {loadFont} from '@remotion/google-fonts/LilitaOne';
import * as THREE from 'three';

const font = loadFont('normal', {weights: ['400'], subsets: ['latin']});
export const FONT = font.fontFamily;
export type V3 = [number, number, number];

export const C = {
  sky: '#6fd0ff', slab: '#c9c6bd', slabEdge: '#a9a69d', road: '#4b4f5a', earth: '#a4562f', earthDark: '#7c3a1f',
  wall: '#f3e2c0', floor: '#8c2f39', gold: '#ffc21a', red: '#ee2436', teal: '#00b8a9', cream: '#fff4d6',
  ink: '#22232b', skin: '#fff3df', water: '#39b8ea', green: '#43c53f', duck: '#ffd52e',
};

/* ---------- animation helpers (all driven by frame, never CSS or clocks) ---------- */
export const ease = (f: number, a: number, b: number, from: number, to: number, e = Easing.inOut(Easing.cubic)) =>
  interpolate(f, [a, b], [from, to], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e});
/** 0 -> 1 with overshoot, starting at frame `at` */
export const pop = (f: number, at = 0, damping = 10) => (f < at ? 0 : spring({frame: f - at, fps: 30, config: {damping, stiffness: 170, mass: 0.7}}));
export const lerp3 = (a: V3, b: V3, t: number): V3 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
/** decaying camera shake offset beginning at frame `at` */
export const shake = (f: number, at: number, amp = 0.12): V3 => {
  if (f < at) return [0, 0, 0];
  const k = amp * Math.exp(-(f - at) / 5);
  return [Math.sin((f - at) * 2.3) * k, Math.cos((f - at) * 2.9) * k, 0];
};

/* ---------- primitives: toon shaded with an ink outline (inverted hull) ---------- */
export const INK = '#15111c';
const T = 0.024;
/** outline thickness for a part of this size; small parts get thinner lines */
export const inkT = (size: number, k = 1) => Math.min(T, size * 0.2) * k;
export const InkMat: React.FC = () => <meshBasicMaterial color={INK} side={THREE.BackSide} />;
const ramp = (() => {
  const t = new THREE.DataTexture(new Uint8Array([95, 165, 225, 255]), 4, 1, THREE.RedFormat);
  t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true;
  return t;
})();
export const Mat: React.FC<{c: string; glow?: number; o?: number; rough?: number}> = ({c, glow = 0, o = 1}) => (
  <meshToonMaterial color={c} gradientMap={ramp} emissive={c} emissiveIntensity={glow} transparent={o < 1} opacity={o} />
);
/** ink={false} removes the outline (flat decals, seams); ink={2} doubles it */
export const Box: React.FC<{p?: V3; s: V3; c: string; r?: V3; glow?: number; o?: number; shadow?: boolean; ink?: boolean | number}> = ({p = [0, 0, 0], s, c, r = [0, 0, 0], glow, o, shadow = true, ink = shadow && (o ?? 1) === 1}) => {
  const t = inkT(Math.min(...s) < 0.03 ? 0.06 : Math.min(...s), Number(ink));
  return (
    <mesh position={p} rotation={r} castShadow={shadow && (o ?? 1) === 1} receiveShadow><boxGeometry args={s} /><Mat c={c} glow={glow} o={o} />
      {ink ? <mesh><boxGeometry args={[s[0] + t * 2, s[1] + t * 2, s[2] + t * 2]} /><InkMat /></mesh> : null}
    </mesh>
  );
};
export const Ball: React.FC<{p?: V3; r: number; c: string; s?: V3; glow?: number; ink?: boolean | number}> = ({p = [0, 0, 0], r, c, s = [1, 1, 1], glow, ink = true}) => {
  const t = inkT(r * Math.min(...s) * 1.4, Number(ink));
  return (
    <mesh position={p} scale={s} castShadow><sphereGeometry args={[r, 24, 18]} /><Mat c={c} glow={glow} />
      {ink ? <mesh scale={[1 + t / (r * s[0]), 1 + t / (r * s[1]), 1 + t / (r * s[2])]}><sphereGeometry args={[r, 20, 14]} /><InkMat /></mesh> : null}
    </mesh>
  );
};
export const Tube: React.FC<{p?: V3; r: number; h: number; c: string; rot?: V3; r2?: number; glow?: number; ink?: boolean | number}> = ({p = [0, 0, 0], r, h, c, rot = [0, 0, 0], r2, glow, ink = true}) => {
  const t = inkT(Math.min(r * 1.4, h), Number(ink));
  return (
    <mesh position={p} rotation={rot} castShadow receiveShadow><cylinderGeometry args={[r2 ?? r, r, h, 20]} /><Mat c={c} glow={glow} />
      {ink ? <mesh><cylinderGeometry args={[(r2 ?? r) + t, r + t, h + t * 2, 20]} /><InkMat /></mesh> : null}
    </mesh>
  );
};
/** rounded limb or body, vertical, centred */
export const Cap: React.FC<{p?: V3; r: number; h: number; c: string; rot?: V3; ink?: boolean | number}> = ({p = [0, 0, 0], r, h, c, rot = [0, 0, 0], ink = true}) => {
  const t = inkT(r * 1.6, Number(ink));
  return (
    <mesh position={p} rotation={rot} castShadow><capsuleGeometry args={[r, h, 8, 16]} /><Mat c={c} />
      {ink ? <mesh><capsuleGeometry args={[r + t, h, 8, 16]} /><InkMat /></mesh> : null}
    </mesh>
  );
};
/** Flat text board facing +z. Never put text in textures any other way. */
export const Sign: React.FC<{p?: V3; r?: V3; w: number; h: number; text: string; bg?: string; fg?: string; glow?: number; size?: number}> = ({p = [0, 0, 0], r = [0, 0, 0], w, h, text, bg = C.ink, fg = C.cream, glow = 0, size = 0.6}) => {
  const [ready, setReady] = useState(false);
  const [handle] = useState(() => delayRender('sign font'));
  useEffect(() => { font.waitUntilDone().then(() => { setReady(true); continueRender(handle); }); }, [handle]);
  const tex = useMemo(() => {
    const k = 512 / Math.max(w, h);
    const cv = document.createElement('canvas');
    cv.width = Math.round(w * k); cv.height = Math.round(h * k);
    const g = cv.getContext('2d')!;
    g.fillStyle = bg; g.fillRect(0, 0, cv.width, cv.height);
    g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
    const lines = text.split('\n');
    let px = (cv.height * size) / lines.length;
    g.font = `${px}px ${FONT}`;
    const widest = Math.max(...lines.map((l) => g.measureText(l).width));
    if (widest > cv.width * 0.9) { px *= (cv.width * 0.9) / widest; g.font = `${px}px ${FONT}`; }
    lines.forEach((l, i) => g.fillText(l, cv.width / 2, cv.height / 2 + (i - (lines.length - 1) / 2) * px * 1.1));
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
    return t;
  }, [w, h, text, bg, fg, size, ready]);
  return (
    <group position={p} rotation={r}>
      <Box s={[w + 0.08, h + 0.08, 0.06]} p={[0, 0, -0.035]} c={C.gold} />
      <mesh><planeGeometry args={[w, h]} /><meshStandardMaterial map={tex} emissiveMap={tex} emissive="#ffffff" emissiveIntensity={glow} /></mesh>
    </group>
  );
};

/* ---------- stage: canvas + lights + camera ---------- */
const Cam: React.FC<{cam: V3; look: V3; fov: number; roll: number}> = ({cam, look, fov, roll}) => {
  const camera = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  camera.position.set(...cam); camera.fov = fov; camera.up.set(Math.sin(roll), Math.cos(roll), 0);
  camera.lookAt(...look); camera.updateProjectionMatrix();
  return null;
};
/** mood: day = street shots; warm = lit hotel; dark = unlit underground; night = street at night */
export const Stage: React.FC<{cam: V3; look: V3; fov?: number; roll?: number; mood?: 'day' | 'warm' | 'dark' | 'night'; bg?: string; amb?: number; sun?: number; children: React.ReactNode}> = ({cam, look, fov = 38, roll = 0, mood = 'day', bg, amb, sun, children}) => {
  const {width, height} = useVideoConfig();
  const m = {day: [1.0, 2.4, C.sky], warm: [1.35, 1.7, C.sky], dark: [0.35, 0.5, '#5d7f99'], night: [0.45, 0.6, '#1d2547']}[mood] as [number, number, string];
  return (
    <ThreeCanvas width={width} height={height} shadows camera={{fov, near: 0.1, far: 120, position: cam}} gl={{antialias: true, toneMapping: THREE.NoToneMapping}}>
      <color attach="background" args={[bg ?? m[2]]} />{mood === 'day' || mood === 'night' ? <fog attach="fog" args={[bg ?? m[2], 9, 62]} /> : null}
      <hemisphereLight args={['#eaf6ff', '#a07a5a', amb ?? m[0] * 1.3]} />
      <directionalLight position={[5, 12, 11]} intensity={sun ?? m[1]} castShadow shadow-mapSize={[1536, 1536]} shadow-bias={-0.0006} shadow-normalBias={0.03}>
        <orthographicCamera attach="shadow-camera" args={[-11, 11, 11, -13, 0.5, 45]} />
      </directionalLight>
      {mood === 'warm' ? <directionalLight position={[-3, 1, 12]} intensity={0.9} color="#fff0d0" /> : null}
      <Cam cam={cam} look={look} fov={fov} roll={roll} />
      {children}
    </ThreeCanvas>
  );
};

/* ---------- characters ---------- */
export type Pose = {armL?: number; armR?: number; legL?: number; legR?: number; lean?: number; head?: number; headY?: number; headZ?: number; elbowL?: number; elbowR?: number};
export const walk = (f: number, speed = 0.35, amp = 0.6): Pose => ({legL: Math.sin(f * speed) * amp, legR: -Math.sin(f * speed) * amp, armL: -Math.sin(f * speed) * amp, armR: Math.sin(f * speed) * amp});
const Limb: React.FC<{x: number; y: number; a: number; out: number; len: number; c: string; r: number; bend?: number; end: React.ReactNode}> = ({x, y, a, out, len, c, r, bend = 0, end}) => (
  <group position={[x, y, 0]} rotation={[0, 0, out]}><group rotation={[-a, 0, 0]}>
    <Cap p={[0, -len / 4, 0]} r={r} h={len / 2} c={c} />
    <group position={[0, -len / 2, 0]} rotation={[-bend, 0, 0]}>
      <Cap p={[0, -len / 4, 0]} r={r * 0.95} h={len / 2} c={c} />
      <group position={[0, -len / 2 - 0.03, 0]}>{end}</group>
    </group>
  </group></group>
);
export type Mood = 'dead' | 'happy' | 'shock' | 'angry' | 'bored';
/** Cartoon face on a head of radius 0.25. Brows, white eyes, pupils that can look around, cheeks. */
export const Face: React.FC<{mood?: Mood; mouth?: 'smile' | 'flat' | 'open' | 'sad'; blink?: boolean; lookX?: number; lookY?: number}> = ({mood = 'dead', mouth = 'flat', blink, lookX = 0, lookY = 0}) => {
  const lid = blink ? 0.08 : {dead: 0.62, happy: 1.1, shock: 1.35, angry: 0.8, bored: 0.45}[mood];
  const brow = {dead: 0, happy: -0.15, shock: -0.3, angry: 0.45, bored: 0.1}[mood];
  const by = {dead: 0.125, happy: 0.16, shock: 0.2, angry: 0.12, bored: 0.115}[mood];
  return (
    <group>
      {[-1, 1].map((k) => (
        <group key={k}>
          <Ball r={0.066} s={[1, lid, 0.5]} p={[k * 0.088, 0.04, 0.215]} c="#ffffff" />
          {blink ? null : <Ball r={0.032} s={[1, Math.min(1.15, lid + 0.25), 0.5]} p={[k * 0.088 + lookX * 0.026, 0.035 + lookY * 0.026, 0.246]} c={INK} ink={false} />}
          <Box s={[0.13, 0.032, 0.04]} p={[k * 0.092, by, 0.238]} r={[0, k * 0.25, k * brow]} c="#3a2318" ink={0.5} />
          <Ball r={0.035} s={[1, 0.6, 0.3]} p={[k * 0.155, -0.045, 0.19]} c="#ff9d8a" ink={false} />
        </group>
      ))}
      {mouth === 'open' ? <Ball r={0.06} s={[1, 1.3, 0.4]} p={[0, -0.11, 0.215]} c="#7a1420" /> : (
        <mesh position={[0, mouth === 'smile' ? -0.075 : mouth === 'sad' ? -0.15 : -0.115, 0.232]} rotation={[0, 0, mouth === 'smile' ? Math.PI : 0]}>
          {mouth === 'flat' ? <boxGeometry args={[0.14, 0.026, 0.02]} /> : <torusGeometry args={[0.065, 0.016, 8, 16, Math.PI]} />}<meshBasicMaterial color={INK} />
        </mesh>)}
    </group>
  );
};
/** 1.75 units tall, feet at y=0, faces +z. Limb angles are radians swinging forward (+) in the side plane; armOut lifts arms sideways (0..3.1). */
export const Stickman: React.FC<{p?: V3; ry?: number; rz?: number; scale?: number; shirt?: string; pose?: Pose; armOutL?: number; armOutR?: number; role?: 'guest' | 'doorman' | 'receptionist' | 'manager'; barefoot?: boolean; mouth?: 'smile' | 'flat' | 'open' | 'sad'; blink?: boolean; holdR?: React.ReactNode; holdL?: React.ReactNode; swim?: boolean; mood?: Mood; lookX?: number; lookY?: number; headX?: React.ReactNode; backX?: React.ReactNode}> = ({p = [0, 0, 0], ry = 0, rz = 0, scale = 1, shirt = C.teal, pose = {}, armOutL = 0.15, armOutR = 0.15, role = 'guest', barefoot, mouth = 'smile', blink, holdR, holdL, swim, mood, lookX, lookY, headX, backX}) => {
  // small signs of life: breathing, a drifting head, blinks at each person's own beat
  const lf = useCurrentFrame(), ph = p[0] * 7.3 + p[2] * 3.1 + shirt.charCodeAt(2), br = Math.sin(lf * 0.14 + ph), bl = blink ?? (Math.floor(lf + Math.abs(ph) * 13) % 79 < 4);
  const body = role === 'doorman' ? C.red : role === 'receptionist' ? '#2b3a67' : role === 'manager' ? '#3a3a44' : shirt;
  const leg = swim ? C.skin : role === 'guest' ? '#3b4a6b' : C.ink;
  const shoe = barefoot || swim ? <group><Ball r={0.085} s={[0.9, 0.6, 1.7]} p={[0, 0, 0.06]} c={C.skin} />{[-0.05, 0, 0.05].map((x) => <Ball key={x} r={0.026} p={[x, 0, 0.2]} c={C.skin} />)}</group> : <Ball r={0.09} s={[0.95, 0.7, 1.7]} p={[0, 0, 0.06]} c={role === 'guest' ? '#fff' : '#111'} />;
  return (
    <group position={p} rotation={[0, ry, rz]} scale={scale}>
      <Limb x={-0.11} y={0.68} a={pose.legL ?? 0} out={0} len={0.58} c={leg} r={0.068} end={shoe} />
      <Limb x={0.11} y={0.68} a={pose.legR ?? 0} out={0} len={0.58} c={leg} r={0.068} end={shoe} />
      <group position={[0, 0.68, 0]} rotation={[(pose.lean ?? 0) + br * 0.012, 0, Math.sin(lf * 0.07 + ph) * 0.018]} scale={[1 - br * 0.008, 1 + br * 0.014, 1 - br * 0.008]}>
        <Cap p={[0, 0.27, 0]} r={0.17} h={0.3} c={swim ? C.skin : body} />
        {swim ? <mesh position={[0, 0.06, 0]}><capsuleGeometry args={[0.18, 0.06, 8, 18]} /><Mat c={shirt} /></mesh> : null}
        {backX}
        {role !== 'guest' ? [0.18, 0.28, 0.38].map((y) => <Ball key={y} r={0.022} p={[0, y, 0.17]} c={C.gold} />) : null}
        <Limb x={-0.2} y={0.45} a={pose.armL ?? 0} out={-armOutL} len={0.5} c={swim ? C.skin : body} r={0.052} bend={pose.elbowL} end={<><Ball r={0.074} s={[0.85, 1.1, 1]} c={C.skin} /><Ball r={0.032} s={[1, 1.5, 1]} p={[0.055, 0.005, 0.045]} c={C.skin} />{holdL}</>} />
        <Limb x={0.2} y={0.45} a={pose.armR ?? 0} out={armOutR} len={0.5} c={swim ? C.skin : body} r={0.052} bend={pose.elbowR} end={<><Ball r={0.074} s={[0.85, 1.1, 1]} c={C.skin} /><Ball r={0.032} s={[1, 1.5, 1]} p={[-0.055, 0.005, 0.045]} c={C.skin} />{holdR}</>} />
        <group position={[0, 0.83, 0]} rotation={[(pose.head ?? 0) + br * 0.02, pose.headY ?? 0, (pose.headZ ?? 0) + Math.sin(lf * 0.09 + ph) * 0.03]}>
          <Ball r={0.25} c={C.skin} />
          <Face mood={mood ?? (mouth === 'open' ? 'shock' : mouth === 'smile' ? 'happy' : 'dead')} mouth={mouth} blink={bl} lookX={lookX} lookY={lookY} />
          {headX}
          {role === 'manager' ? <>{[-1, 1].map((s) => <mesh key={s} position={[s * 0.075, -0.045, 0.25]} rotation={[0, 0, s * -0.35 + Math.PI / 2]}><capsuleGeometry args={[0.032, 0.1, 6, 10]} /><Mat c="#4a2c17" /></mesh>)}<Tube r={0.19} h={0.26} p={[0, 0.34, 0]} c={C.ink} /><Tube r={0.3} h={0.03} p={[0, 0.2, 0]} c={C.ink} /></> : null}
          {role === 'doorman' ? <><Tube r={0.23} h={0.15} p={[0, 0.25, 0]} c={C.red} /><Tube r={0.235} h={0.04} p={[0, 0.19, 0]} c={C.gold} /></> : null}
          {role === 'receptionist' ? <Ball r={0.06} s={[1.8, 0.8, 0.6]} p={[0, -0.27, 0.16]} c={C.red} /> : null}
        </group>
      </group>
    </group>
  );
};

/* ---------- props ---------- */
