import React, {useMemo} from 'react';
import * as THREE from 'three';
import {V, cl, ease, mix, hash, noise, tex, Pose, STAND, walk, Person} from '../sahara/Full';
import {Episode, Shot} from '../common/Episode';
import tl from './timeline.json';

const snow = (x: number, z: number) => {
  const far = ease((Math.hypot(x, z) - 5) / 30);
  return far * (noise(x * 0.06 + noise(x * 0.02, z * 0.02) * 2, z * 0.11) * 2.2 + noise(x * 0.015, z * 0.015) * 3 - 2) + noise(x * 0.7, z * 1.4) * 0.05 - 0.025;
};
const Ground: React.FC = () => {
  const {geo, nor} = useMemo(() => {
    const geo = new THREE.PlaneGeometry(400, 400, 360, 360); geo.rotateX(-Math.PI / 2);
    const p = geo.attributes.position;
    for (let i = 0; i < p.count; i++) p.setY(i, snow(p.getX(i), p.getZ(i)));
    geo.computeVertexNormals();
    const H = (i: number, j: number) => noise(i / 9, j / 3) + noise(i / 3, j / 2) * 0.35;
    const nor = tex(256, (i, j) => { const n = V((H(i - 1, j) - H(i + 1, j)) * 1.4, (H(i, j - 1) - H(i, j + 1)) * 1.4, 1).normalize(); return [(n.x + 1) * 127.5, (n.y + 1) * 127.5, (n.z + 1) * 127.5]; }, 160, false);
    return {geo, nor};
  }, []);
  return <mesh geometry={geo} receiveShadow><meshStandardMaterial color="#d3deee" normalMap={nor} normalScale={new THREE.Vector2(0.6, 0.6)} roughness={0.75} /></mesh>;
};
const Mountains: React.FC = () => <group>{Array.from({length: 34}, (_, i) => { const a = i / 34 * Math.PI * 2 + hash(i, 1), r = 150 + hash(i, 2) * 45, h = 10 + hash(i, 3) * 24; return <mesh key={i} position={[Math.cos(a) * r, h / 2 - 3, Math.sin(a) * r]} rotation-y={hash(i, 4) * 3} scale={[h * (1 + hash(i, 5)), h, h]}><coneGeometry args={[1, 1, 7, 1]} /><meshStandardMaterial color={i % 3 ? '#aebfd6' : '#c8d6ea'} flatShading roughness={0.9} /></mesh>; })}</group>;
const Flakes: React.FC<{f: number; wind: number}> = ({f, wind}) => (
  <group>{Array.from({length: Math.round(220 + wind * 500)}, (_, i) => {
    const x = ((hash(i, 1) * 14 + f * (0.02 + wind * 0.22) * (0.6 + hash(i, 4))) % 14) - 7, y = 5 - ((f * 0.025 * (0.5 + hash(i, 5)) + hash(i, 2) * 5) % 5);
    return <mesh key={i} position={[x, y, (hash(i, 3) - 0.5) * 12]} rotation-z={-wind * 1.2} scale={[1, 1 + wind * 6 * 0.3, 1]}><sphereGeometry args={[0.012, 5, 4]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.85} /></mesh>;
  })}</group>
);
const Prints: React.FC<{n: number; from: number; gone?: number}> = ({n, from, gone = 0}) => (
  <group>{Array.from({length: n}, (_, i) => <mesh key={i} rotation-x={-Math.PI / 2} position={[i % 2 ? 0.13 : -0.13, 0.03, from + i * 0.38]} scale={[0.075, 0.15, 1]}><circleGeometry args={[1, 18]} /><meshBasicMaterial color="#8fa6c4" transparent opacity={0.85 * cl((i / n - gone) * 4 + (gone ? 0 : 1))} depthWrite={false} /></mesh>)}</group>
);
const Flag: React.FC<{p: number[]; f: number}> = ({p, f}) => (
  <group position={[p[0], snow(p[0], p[2]), p[2]]}>
    <mesh position={[0, 0.75, 0]} castShadow><cylinderGeometry args={[0.022, 0.022, 1.5, 8]} /><meshStandardMaterial color="#5a4632" /></mesh>
    {Array.from({length: 6}, (_, i) => <mesh key={i} position={[0.05 + i * 0.075, 1.35 + Math.sin(f * 0.35 - i * 0.9) * 0.02 * i, Math.sin(f * 0.3 - i) * 0.015 * i]}><boxGeometry args={[0.08, 0.26 - i * 0.012, 0.012]} /><meshStandardMaterial color="#d8221c" emissive="#60100c" /></mesh>)}
  </group>
);
const flags = (f: number) => <>{Array.from({length: 9}, (_, i) => <Flag key={i} p={[0.6 + Math.sin(i * 0.7) * 1.5, 0, 6 + i * 5.5]} f={f + i * 4} />)}</>;

// the man wears a red expedition suit here
const prepare = (g: THREE.Group) => g.traverse((c: any) => { if (c.isMesh && /casualsuit/i.test(c.name)) { c.material = c.material.clone(); const m = c.material as THREE.MeshStandardMaterial; m.normalMap = m.map; m.normalScale = new THREE.Vector2(0.001, 0.001); m.map = null; m.color.set('#e8481c'); } });

const shot = (g: THREE.Group, line: number, k: number, f: number): Shot => {
  const sec = f / 30, br = Math.sin(sec * 2) * 0.006, shiver = Math.sin(f * 2.3) * 0.006;
  const P = (pose: Pose, pos = [0, 0, 0], yaw = 0, tilt = 0, headless = false) => <Person gltf={g} pose={pose} pos={pos} yaw={yaw} tilt={tilt} headless={headless} />;
  const hug: Pose = {...STAND, spine_02: [0, 1, 0.22], neck_01: [0, 1, 0.3], upperarm_l: [0.25, -0.9, 0.35], lowerarm_l: [-1, 0.45, 0.4], upperarm_r: [-0.25, -0.9, 0.35], lowerarm_r: [1, 0.3, 0.5]};
  const lie: Pose = {...STAND, upperarm_l: [0.8, 0.5, 0], lowerarm_l: [0.1, 1, 0], upperarm_r: [-0.5, -0.8, 0], lowerarm_r: [-0.2, -1, 0], thigh_l: [0.16, -1, 0], thigh_r: [-0.05, -1, 0], neck_01: [0.1, 1, -0.2]};
  const eat: Pose = {...STAND, spine_02: [0, 1, 0.2], upperarm_r: [-0.25, -0.75, 0.6], lowerarm_r: [0.55, 0.8, 0.25], hand_r: [0.4, 0.9, 0], upperarm_l: [0.2, -1, 0.1]};
  if (line === 0) {
    if (k < 0.45) return {p: [1.7 - k, 1.5 - k, 2.4 - k * 0.6], t: [0, 0.15, 0.9], fov: 46, el: <>{P(lie, [0, 0.14, 0], 0, Math.PI / 2)}</>};
    const a = ease((k - 0.45) / 0.55); return {p: mix([0.8, 0.6, 2.6], [3, 14, 14], a), t: [0, 0.2, 0.9], fov: 52, el: <>{P(lie, [0, 0.14, 0], 0, Math.PI / 2)}</>};
  }
  if (line === 1) { if (k < 0.45) return {p: [0.4, 1.55, 2.2], t: [0, 1.4, 0], fov: 42, el: <>{P({...hug, neck_01: [Math.sin(sec * 3) * 0.5, 1, 0.1]}, [shiver, 0, 0])}</>}; const a = ease((k - 0.45) / 0.55); return {p: mix([2, 3, 4], [20, 30, 40], a), t: [0, 0.8, 0], fov: 55, el: <>{P(hug)}</>}; }
  if (line === 2) return k < 0.6 ? {p: [0.35, 1.66, 1.5 - k * 0.2], t: [0.1, 1.68, 0], fov: 38, thought: true, el: <>{P({...STAND, upperarm_r: [-0.25, -0.7, 0.55], lowerarm_r: [0.45, 0.75, 0.3], hand_r: [0.3, 1, 0], neck_01: [0.08, 1, 0.1]}, [0.12, br, 0], 0.15)}</>} : {p: [2.6, 1.3, (k - 0.6) * 3 + 1.4], t: [0, 0.95, (k - 0.6) * 3], fov: 48, el: <>{P(walk(sec * 7), [0, 0, (k - 0.6) * 3])}<Prints n={8} from={-3} /></>};
  if (line === 3) { const a = k * 6.3; return {p: [0, 1.95, -0.01], t: [Math.sin(a) * 6, 0.9, Math.cos(a) * 6], fov: 66, el: <>{P(STAND, [0, -0.02, -0.25], 0, 0, true)}</>}; }
  if (line === 4) {
    const hands: Pose = {...STAND, upperarm_l: [0.2, -0.85, 0.5], lowerarm_l: [-0.3, 0.35, 0.9], hand_l: [-0.15, 0.8, 0.5], upperarm_r: [-0.2, -0.85, 0.5], lowerarm_r: [0.3, 0.35, 0.9], hand_r: [0.15, 0.8, 0.5]};
    return k < 0.5 ? {p: [0.3, 1.65, 1.4 - k * 0.3], t: [0, 1.62, 0], fov: 36, flash: 'rgba(120,170,255,.1)', el: <>{P(hug, [shiver * 1.6, br, 0])}</>} : {pov: true, p: [0, 0.1, 0.07], t: [0, 1.28, 0.5], fov: 50, flash: 'rgba(120,170,255,.14)', el: <>{P(hands, [shiver, 0, 0], 0, 0, true)}</>};
  }
  if (line === 5) return k < 0.55 ? {p: [-0.6, 1.62, 1.5], t: [0, 1.55, 0], fov: 38, el: <>{P(eat, [shiver, 0, 0])}<mesh position={[-0.02, 1.5 + Math.min(0, k - 0.3) * 0.4, 0.2]}><icosahedronGeometry args={[0.055, 1]} /><meshStandardMaterial color="#ffffff" flatShading /></mesh></>} : {p: [0.15, 1.66, 1.1], t: [0, 1.62, 0], fov: 34, flash: 'rgba(120,170,255,.16)', el: <>{P(hug, [shiver * 2, 0, 0])}</>};
  if (line === 6) {
    const man = P({...walk(sec * 5), spine_02: [0, 1, 0.35], neck_01: [0, 1, 0.25]}, [0, 0, 1.5 + k * 2.5], 0);
    return k < 0.5 ? {p: [2.8, 2.4, -0.5], t: [0, 0.3, 0.8], fov: 52, el: <>{man}<Prints n={14} from={-3.4 + k * 2} gone={k} /></>} : {p: [0, 0.7, -4], t: [0, 0.35, 1], fov: 46, el: <>{man}<Prints n={14} from={-2.4} gone={0.4 + (k - 0.5)} /></>};
  }
  if (line === 7) {
    if (k < 0.35) return {p: [0.25, 1.7, 1.2 - k * 0.5], t: [0, 1.7, 0], fov: 32, el: <>{P({...STAND, neck_01: [0, 1, 0.15]}, [0, br, 0])}</>};
    return {p: [1.3, 1.75, -1.6], t: [0.6, 1.0, 9], fov: 44 - (k - 0.35) * 26, el: <>{P({...STAND, upperarm_r: [-0.3, -0.2, 0.9], lowerarm_r: [-0.05, 0.05, 1], hand_r: [0, 0, 1]})}{flags(f)}</>};
  }
  if (line === 8) {
    const storm = <mesh position={[0, 6, 70 - k * 34]}><sphereGeometry args={[1, 24, 16]} /><meshBasicMaterial color="#8d9bb0" transparent opacity={0} /></mesh>;
    return k < 0.5 ? {p: [0.8, 2.6 + k * 4, -4], t: [1, 0.8, 16], fov: 56, el: <>{storm}{P(hug)}{flags(f)}</>} : {p: [-0.7, 1.55, 1.9], t: [0, 1.5, 0], fov: 40, el: <>{P({...hug, neck_01: [Math.sin(sec * 2.6) * 0.45, 1, 0.1]}, [shiver, 0, 0])}{flags(f)}</>};
  }
  const stand = P({...hug, neck_01: [Math.sin(sec * 1.5) * 0.35, 1, 0.15]}, [shiver, 0, 0], 0.2);
  return k < 0.45 ? {p: [-2.6 + k * 2, 1.3, -3.4], t: [0.5, 1.2, 6], fov: 52, el: <>{stand}{flags(f)}</>} : {p: [0.15, 1.68, 1.5 - (k - 0.45) * 0.9], t: [0, 1.64, 0], fov: 36, el: <>{stand}</>};
};

const thought = (<g><path d="M170 480l100-190 55 100 35-55 90 145z" fill="#9db2d2" /><g stroke="#33415f" strokeWidth="14" fill="none" strokeLinecap="round"><circle cx="290" cy="330" r="26" /><path d="M290 356v60m0 0l-34 56m34-56l34 56m-34-88l-40 22m40-22l40 22" /></g><text x="390" y="290" fontSize="110" fontWeight="bold" fill="#c4323a" fontFamily="Arial">?</text></g>);

const world = (s: Shot, f: number) => {
  const L = (tl.lines as any[]);
  const wind = cl((f - L[6].at) / 30) * (f < L[7].at ? 1 : 0.35) + cl((f - L[8].at) / 90);
  return (
    <>
      <color attach="background" args={['#a9bedb']} />
      <fog attach="fog" args={['#a9bedb', 14 - Math.min(1, wind) * 9, 260 - Math.min(1, wind) * 225]} />
      <hemisphereLight args={['#dbe8ff', '#6f83a6', 1.15]} />
      <directionalLight position={[8, 7, 6]} intensity={1.6} color="#ffe9d4" castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-7} shadow-camera-right={7} shadow-camera-top={7} shadow-camera-bottom={-7} shadow-bias={-0.0004} shadow-normalBias={0.02} />
      <Ground />
      <Mountains />
      <Flakes f={f} wind={Math.min(1, wind)} />
    </>
  );
};
const ACT = [["pain", "speed", ""], ["fear", "", "breath"], ["sad", "x", "breath"], ["wide", "", "breath"], ["pain", "tag:-40°C", "breath"], ["squint", "x", ""], ["fear", "speed", "breath"], ["wide", "", "breath"], ["fear", "alarm", "breath"], ["sad", "", "breath"]];
export const Antarctica: React.FC = () => <Episode act={ACT} tl={tl} audio="antarctica.wav" thought={thought} prepare={prepare} shot={shot} world={world} />;
