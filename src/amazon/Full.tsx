import React, {useEffect, useLayoutEffect, useMemo, useRef, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, staticFile, useCurrentFrame, interpolate} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import * as THREE from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {V, cl, ease, mix, hash, noise, tex, Pose, STAND, walk, Person, Cam, Phone} from '../sahara/Full';
import tl from './timeline.json';
import {FEEL} from '../sahara/Full';
import {Fx, faceFor, recut} from '../common/fx';

// ---------- jungle ----------
const Inst: React.FC<{geo: THREE.BufferGeometry; n: number; color: string; place: (i: number, o: THREE.Object3D) => void; cast?: boolean; vary?: number}> = ({geo, n, color, place, cast, vary = 0.25}) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  useLayoutEffect(() => {
    const o = new THREE.Object3D(), c = new THREE.Color(), m = ref.current!;
    for (let i = 0; i < n; i++) { o.position.set(0, 0, 0); o.rotation.set(0, 0, 0); o.scale.set(1, 1, 1); place(i, o); o.updateMatrix(); m.setMatrixAt(i, o.matrix); m.setColorAt(i, c.set(color).multiplyScalar(1 - vary + hash(i, 9) * vary * 2)); }
    m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true;
  }, []);
  return <instancedMesh ref={ref} args={[geo, undefined, n]} castShadow={cast} receiveShadow frustumCulled={false}><meshStandardMaterial roughness={0.8} side={THREE.DoubleSide} /></instancedMesh>;
};
// a pointed, folded, drooping leaf
const leafGeo = () => {
  const g = new THREE.PlaneGeometry(1, 1, 4, 8); const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), t = p.getY(i) + 0.5, w = Math.sin(Math.PI * Math.min(0.98, t * 0.9 + 0.05)) * 0.36;
    p.setXYZ(i, x * 2 * w, Math.abs(x) * 0.18 - t * t * 0.45 + t * 0.25, t);
  }
  g.computeVertexNormals(); return g;
};
// keep a clearing round the wreck and a path for the stream
const spot = (i: number, s: number, near: number, far: number) => {
  for (let t = 0; t < 8; t++) {
    const a = hash(i, s + t) * Math.PI * 2, r = near + Math.pow(hash(i, s + 20 + t), 0.8) * (far - near);
    const x = Math.cos(a) * r, z = Math.sin(a) * r;
    if (!(x > 2 && x < 9) && !(Math.abs(x) < 3 && z > 0 && z < 12)) return [x, z];
  }
  return [-far, -far];
};
const Jungle: React.FC = () => {
  const g = useMemo(() => {
    const leaf = leafGeo();
    const trunk = new THREE.CylinderGeometry(0.55, 1, 1, 9, 1); trunk.translate(0, 0.5, 0);
    const vine = new THREE.CylinderGeometry(0.025, 0.025, 1, 5); vine.translate(0, -0.5, 0);
    const soil = tex(256, (i, j) => { const n = noise(i / 9, j / 9) * 50 + hash(i, j) * 30; return [38 + n * 0.8, 32 + n * 0.75, 16 + n * 0.3]; }, 60, true);
    return {leaf, trunk, vine, soil};
  }, []);
  return (
    <group>
      <mesh rotation-x={-Math.PI / 2} receiveShadow><planeGeometry args={[240, 240]} /><meshStandardMaterial map={g.soil} roughness={1} /></mesh>
      <Inst geo={g.trunk} n={230} color="#4a3a2a" cast place={(i, o) => { const [x, z] = spot(i, 1, 7, 65); o.position.set(x, -0.2, z); const r = 0.14 + hash(i, 4) ** 3 * 0.6; o.scale.set(r, 14 + hash(i, 5) * 10, r); o.rotation.z = (hash(i, 6) - 0.5) * 0.1; }} />
      {/* leaf litter, ferns, big broad leaves, canopy */}
      <Inst geo={g.leaf} n={2600} color="#5a4a22" vary={0.4} place={(i, o) => { o.position.set((hash(i, 11) - 0.5) * 30, 0.02 + hash(i, 12) * 0.03, (hash(i, 13) - 0.5) * 30); o.rotation.y = hash(i, 14) * 7; o.scale.set(0.22, 0.04, 0.22); }} />
      <Inst geo={g.leaf} n={4200} color="#2f7a2c" vary={0.35} place={(i, o) => { const c = Math.floor(i / 14), [x, z] = spot(c, 31, 2.6, 34); const a = (i % 14) / 14 * Math.PI * 2 + hash(c, 2); o.position.set(x, 0.12 + hash(c, 3) * 0.25, z); o.rotation.set(-0.5 - hash(i, 4) * 0.5, a, 0, 'YXZ'); const s = 0.6 + hash(c, 5) * 0.9; o.scale.set(s * 0.55, s, s); }} />
      <Inst geo={g.leaf} n={700} color="#3f9a34" cast place={(i, o) => { const c = Math.floor(i / 5), [x, z] = spot(c, 53, 4, 26); o.position.set(x, 1 + hash(c, 1) * 2.6, z); o.rotation.set(-0.2 - hash(i, 2) * 0.7, hash(i, 3) * 7, 0, 'YXZ'); const s = 0.9 + hash(i, 4); o.scale.set(s, s, s); }} />
      <Inst geo={g.leaf} n={7000} color="#4fa83a" vary={0.45} place={(i, o) => { const c = Math.floor(i / 45), a = hash(c, 71) * 7, r = 3.5 + hash(c, 72) * 58; o.position.set(Math.cos(a) * r + (hash(i, 73) - 0.5) * 6, 13 + hash(c, 74) * 8 + (hash(i, 75) - 0.5) * 2.5, Math.sin(a) * r + (hash(i, 76) - 0.5) * 6); o.rotation.set((hash(i, 77) - 0.5) * 1.6, hash(i, 78) * 7, 0); o.scale.setScalar(1.4 + hash(i, 79) * 1.4); }} />
      <Inst geo={g.vine} n={90} color="#3c4a1e" place={(i, o) => { const [x, z] = spot(i, 91, 4, 24); o.position.set(x, 15, z); o.scale.set(1, 7 + hash(i, 2) * 7, 1); }} />
    </group>
  );
};

// ---------- wreck ----------
const Wreck: React.FC = () => {
  const skin = useMemo(() => {
    const c = document.createElement('canvas'); c.width = 1024; c.height = 512; const x = c.getContext('2d')!;
    x.fillStyle = '#dfe3e6'; x.fillRect(0, 0, 1024, 512);
    for (const u of [150, 370]) { x.fillStyle = '#b8232a'; x.fillRect(u + 44, 0, 22, 512); for (let y = 20; y < 500; y += 52) { x.fillStyle = '#1b2430'; x.beginPath(); x.roundRect(u - 18, y, 44, 30, 12); x.fill(); } }
    for (let i = 0; i < 260; i++) { x.fillStyle = `rgba(${50 + hash(i, 1) * 40},40,25,${0.1 + hash(i, 2) * 0.35})`; x.beginPath(); x.ellipse(hash(i, 3) * 1024, hash(i, 4) * 512, 4 + hash(i, 5) * 40, 3 + hash(i, 6) * 14, 0, 0, 7); x.fill(); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
  }, []);
  const tube = useMemo(() => {
    const g = new THREE.CylinderGeometry(1.5, 1.5, 5, 40, 14, true); const p = g.attributes.position;
    for (let i = 0; i < p.count; i++) if (Math.abs(p.getY(i)) > 2.4) p.setY(i, p.getY(i) * (1 - hash(Math.round(p.getX(i) * 30), Math.round(p.getZ(i) * 30)) * 0.3)); // torn ends
    g.computeVertexNormals(); return g;
  }, []);
  return (
    <group>
      <mesh geometry={tube} position={[-3.6, 1.0, -2.6]} rotation={[0, 0.5, Math.PI / 2 - 0.08]} castShadow receiveShadow><meshStandardMaterial map={skin} metalness={0.45} roughness={0.45} side={THREE.DoubleSide} /></mesh>
      <mesh position={[2.6, 0.45, -4.6]} rotation={[0.1, -0.7, -0.14]} castShadow><boxGeometry args={[7, 0.16, 1.7]} /><meshStandardMaterial color="#c9ced2" metalness={0.6} roughness={0.4} /></mesh>
      <mesh position={[-1.2, 2.0, -7]} rotation={[0.3, 0.4, -0.5]} castShadow><boxGeometry args={[0.18, 3.4, 1.6]} /><meshStandardMaterial color="#b8232a" metalness={0.4} roughness={0.45} /></mesh>
      {Array.from({length: 26}, (_, i) => <mesh key={i} position={[(hash(i, 1) - 0.6) * 9, 0.07, -1.5 - hash(i, 2) * 4]} rotation={[hash(i, 3) * 6, hash(i, 4) * 6, hash(i, 5) * 6]} castShadow><boxGeometry args={[0.1 + hash(i, 6) * 0.5, 0.03, 0.1 + hash(i, 7) * 0.35]} /><meshStandardMaterial color={i % 4 ? '#c7ccd0' : '#8c3b2a'} metalness={0.5} roughness={0.5} /></mesh>)}
    </group>
  );
};
const Smoke: React.FC<{f: number}> = ({f}) => <group>{Array.from({length: 16}, (_, i) => { const t = (f / 90 + i / 16) % 1; return <mesh key={i} position={[-4.6 + t * 1.5 + Math.sin(i * 3) * 0.4, 1.6 + t * 8, -3 + Math.cos(i * 5) * 0.4]}><sphereGeometry args={[0.25 + t * 1.3, 12, 10]} /><meshBasicMaterial color="#8a8f8c" transparent opacity={0.22 * (1 - t)} depthWrite={false} /></mesh>; })}</group>;
const Seat: React.FC<{p: number[]; flip?: boolean}> = ({p, flip}) => (
  <group position={p as any} rotation-z={flip ? Math.PI : 0}>
    {[[0, 0.3, -0.27, 0.56, 0.95, 0.12], [0, -0.16, 0.05, 0.56, 0.12, 0.55], [0, 0.82, -0.3, 0.4, 0.24, 0.12]].map((b, i) => <mesh key={i} position={[b[0], b[1], b[2]]} castShadow><boxGeometry args={[b[3], b[4], b[5]]} /><meshStandardMaterial color="#22406e" roughness={0.8} /></mesh>)}
    {[-0.31, 0.31].map(x => <mesh key={x} position={[x, 0.05, -0.02]}><boxGeometry args={[0.06, 0.08, 0.5]} /><meshStandardMaterial color="#8a9096" metalness={0.6} roughness={0.4} /></mesh>)}
    <mesh position={[0, 0.02, 0.17]}><boxGeometry args={[0.5, 0.055, 0.025]} /><meshStandardMaterial color="#111" /></mesh>
  </group>
);
const Monkey: React.FC<{p: number[]; f: number; s: number}> = ({p, f, s}) => {
  const bob = Math.abs(Math.sin(f * 0.3 + s)) * 0.09;
  const fur = <meshStandardMaterial color="#4a2f1c" roughness={1} />;
  return (
    <group position={[p[0], p[1] + bob, p[2]]} rotation-y={Math.sin(s) * 0.4}>
      <mesh scale={[0.2, 0.27, 0.18]}><sphereGeometry args={[1, 16, 12]} />{fur}</mesh>
      <mesh position={[0, 0.34, 0.05]}><sphereGeometry args={[0.15, 16, 12]} />{fur}</mesh>
      <mesh position={[0, 0.32, 0.165]} scale={[0.1, 0.09, 0.06]}><sphereGeometry args={[1, 12, 10]} /><meshStandardMaterial color="#c99a72" /></mesh>
      <mesh position={[0, 0.27, 0.215]} scale={[0.04, 0.02 + bob * 0.3, 0.02]}><sphereGeometry args={[1, 8, 8]} /><meshBasicMaterial color="#1a0a06" /></mesh>
      {[-1, 1].map(d => <React.Fragment key={d}><mesh position={[d * 0.045, 0.37, 0.19]}><sphereGeometry args={[0.022, 8, 8]} /><meshBasicMaterial color="#0d0705" /></mesh><mesh position={[d * 0.16, 0.37, 0.02]}><sphereGeometry args={[0.055, 10, 8]} />{fur}</mesh><mesh position={[d * 0.22, 0.05, 0.06]} rotation-z={d * 0.6}><capsuleGeometry args={[0.04, 0.3, 4, 8]} />{fur}</mesh></React.Fragment>)}
      <mesh position={[0.12, -0.35, -0.1]} rotation-z={0.5}><torusGeometry args={[0.2, 0.028, 8, 24, 4.4]} />{fur}</mesh>
      <mesh position={[0, -0.29, 0]} rotation-z={Math.PI / 2}><cylinderGeometry args={[0.07, 0.09, 2.6, 8]} /><meshStandardMaterial color="#3a2c1c" /></mesh>
    </group>
  );
};
const Stream: React.FC<{f: number}> = ({f}) => (
  <mesh rotation-x={-Math.PI / 2} position={[5.5, 0.05, 6]}>
    <planeGeometry args={[6, 90, 1, 1]} />
    <shaderMaterial transparent key={f} uniforms={{t: {value: f / 30}}}
      vertexShader="varying vec2 u; void main(){u=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}"
      fragmentShader={`uniform float t; varying vec2 u; void main(){ vec2 p=vec2(u.x*6.,u.y*90.);
        vec2 q=p+vec2(sin(p.y*.7+t)*.8,sin(p.x*1.9-t*1.3)*.6);
        float w=sin(q.y*1.7+t*2.+sin(q.x*3.1))*.6+sin(q.y*4.3-q.x*2.2+t*3.)*.3+sin(q.x*7.+q.y*.9-t*2.)*.2;
        vec3 c=mix(vec3(.12,.13,.06),vec3(.24,.27,.13),smoothstep(-.5,.9,w)); c+=vec3(.16,.22,.2)*smoothstep(.75,1.05,w);
        float e=smoothstep(0.,.14,u.x)*smoothstep(1.,.86,u.x); gl_FragColor=vec4(c,e); }`} />
  </mesh>
);
const Caiman: React.FC<{p: number[]; f: number; rise?: number}> = ({p, f, rise = 0}) => {
  const hide = <meshStandardMaterial color="#2c3a1e" roughness={0.75} />;
  return (
    <group position={[p[0], p[1] - 0.11 + rise + Math.sin(f * 0.06) * 0.015, p[2]]}>
      <mesh scale={[0.3, 0.16, 0.7]}><sphereGeometry args={[1, 24, 16]} />{hide}</mesh>
      <mesh position={[0, 0.0, 0.85]} scale={[0.17, 0.11, 0.45]}><sphereGeometry args={[1, 20, 14]} />{hide}</mesh>
      <mesh position={[0, 0.04, 1.24]} scale={[0.09, 0.07, 0.1]}><sphereGeometry args={[1, 12, 10]} />{hide}</mesh>
      {[-1, 1].map(d => <group key={d} position={[d * 0.11, 0.15, 0.62]}><mesh><sphereGeometry args={[0.07, 14, 10]} />{hide}</mesh><mesh position={[d * 0.015, 0.025, 0.05]}><sphereGeometry args={[0.032, 10, 8]} /><meshBasicMaterial color="#e8c21a" /></mesh><mesh position={[d * 0.02, 0.027, 0.079]} scale={[0.25, 1, 0.3]}><sphereGeometry args={[0.022, 8, 8]} /><meshBasicMaterial color="#000" /></mesh></group>)}
      {Array.from({length: 26}, (_, i) => <mesh key={i} position={[(i % 2 ? 1 : -1) * 0.07, 0.15 - Math.abs(i - 12) * 0.003, 0.4 - Math.floor(i / 2) * 0.13]} rotation-x={-0.4}><coneGeometry args={[0.035, 0.09, 4]} />{hide}</mesh>)}
    </group>
  );
};
const Eyes: React.FC<{p: number[]; f: number; o: number}> = ({p, f, o}) => (
  <group position={p as any} visible={(f + o * 17) % 75 > 5}>
    {[-0.09, 0.09].map(x => <group key={x} position={[x, 0, 0]}><mesh scale={[1, 0.6, 0.5]}><sphereGeometry args={[0.04, 12, 8]} /><meshBasicMaterial color="#ffd21a" toneMapped={false} fog={false} /></mesh><mesh><sphereGeometry args={[0.095, 12, 8]} /><meshBasicMaterial color="#ffa800" transparent opacity={0.16} depthWrite={false} fog={false} /></mesh></group>)}
  </group>
);
const Rain: React.FC<{f: number}> = ({f}) => <group>{Array.from({length: 320}, (_, i) => <mesh key={i} position={[(hash(i, 1) - 0.5) * 9, 6 - ((f * 0.32 + hash(i, 2) * 6) % 6), (hash(i, 3) - 0.5) * 9]}><boxGeometry args={[0.005, 0.22, 0.005]} /><meshBasicMaterial color="#9fc4d8" transparent opacity={0.45} /></mesh>)}</group>;
const Rays: React.FC = () => <group>{Array.from({length: 11}, (_, i) => <mesh key={i} position={[(hash(i, 1) - 0.5) * 16, 7, -3 - hash(i, 2) * 9]} rotation={[0, (hash(i, 4) - 0.5) * 0.6, 0.45]}><planeGeometry args={[0.25 + hash(i, 3) * 0.9, 16]} /><meshBasicMaterial color="#fff2b8" transparent opacity={0.055} depthWrite={false} blending={THREE.AdditiveBlending} side={THREE.DoubleSide} /></mesh>)}</group>;

// ---------- shots ----------
type Shot = {pov?: boolean; p: number[]; t: number[]; fov: number; el: React.ReactNode; night?: boolean; thought?: boolean; rew?: boolean; roll?: number};
const shot = (g: THREE.Group, line: number, k: number, f: number): Shot => {
  const sec = f / 30;
  const P = (pose: Pose, pos = [0, 0, 0], yaw = 0, tilt = 0, headless = false) => <Person gltf={g} pose={pose} pos={pos} yaw={yaw} tilt={tilt} headless={headless} />;
  const br = Math.sin(sec * 2) * 0.006;
  const sit: Pose = {...STAND, spine_02: [0, 1, -0.08], thigh_l: [0.14, -0.1, 1], calf_l: [0.03, -1, 0.12], thigh_r: [-0.14, -0.1, 1], calf_r: [-0.03, -1, 0.12], upperarm_l: [0.3, -1, 0.1], lowerarm_l: [-0.05, -0.4, 1], upperarm_r: [-0.3, -1, 0.1], lowerarm_r: [0.05, -0.4, 1]};
  const dangle: Pose = {...sit, upperarm_l: [0.45, 1, 0.2], lowerarm_l: [0.2, 1, 0.1], hand_l: [0.1, 1, 0], upperarm_r: [-0.4, 1, 0.25], lowerarm_r: [-0.15, 1, 0.15], hand_r: [-0.1, 1, 0], neck_01: [Math.sin(sec * 2) * 0.12, 1, 0.1]};
  const shout: Pose = {...STAND, spine_02: [0, 1, 0.18], neck_01: [0, 1, -0.1], upperarm_l: [0.6, -0.45, 0.65], lowerarm_l: [-0.7, 0.75, 0.05], upperarm_r: [-0.6, -0.45, 0.65], lowerarm_r: [0.7, 0.75, 0.05]};
  const hold: Pose = {...STAND, upperarm_r: [-0.2, -0.85, 0.5], lowerarm_r: [0.42, 0.12, 1], hand_r: [0.35, 0.7, 0.45], upperarm_l: [0.25, -1, 0.1]};
  const wreck = <><Wreck /><Smoke f={f} /></>;
  if (line === 0) { // hanging upside down in the seat
    const swing = Math.sin(sec * 2.4) * 0.05;
    const el = <>{wreck}<Seat p={[0, 1.75, 0]} flip />{P(dangle, [swing, 2.72, 0], Math.PI, Math.PI)}<Rays /></>;
    if (k < 0.55) return {p: [1.5 - k, 1.5, 2.9 - k], t: [0, 1.45, 0], fov: 46, el};
    return {p: [0.25, 1.2, 1.15 - (k - 0.55) * 0.6], t: [0, 1.22, 0], fov: 40, roll: 0.12, el};
  }
  if (line === 1) {
    if (k < 0.55) { const a = ease(k / 0.55); return {p: mix([1.5, 1.8, 4], [3.5, 8, 9], a), t: [-1.5, 0.8, -2], fov: 56, el: <>{wreck}<Rays />{P({...STAND, neck_01: [Math.sin(sec * 2) * 0.5, 1, 0]}, [0, 0, 0], -0.4)}</>}; }
    const a = ease((k - 0.55) / 0.45); return {p: [4, 30 + a * 24, 16 + a * 10], t: [0, 14, 0], fov: 60, el: <>{wreck}<Smoke f={f + 40} /></>};
  }
  if (line === 2) {
    const el = <>{wreck}<Rays />{P({...STAND, upperarm_r: [-0.25, -0.7, 0.55], lowerarm_r: [0.45, 0.75, 0.3], hand_r: [0.3, 1, 0], neck_01: [0.08, 1, 0.1]}, [0.12, br, 0], 0.15)}</>;
    return k < 0.6 ? {p: [0.35, 1.66, 1.5 - k * 0.2], t: [0.1, 1.68, 0], fov: 38, thought: true, el} : {p: [2.6, 1.4, 3.2], t: [-1.2, 1.1, -1], fov: 50, el};
  }
  if (line === 3) {
    if (k < 0.5) return {p: [0.5, 0.5, 1.4], t: [0, 9 + k * 3, -1.6], fov: 62, el: <><Rays />{P({...STAND, neck_01: [0, 1, -0.55]})}</>};
    return {p: [0, 1.7, 0.3], t: [Math.sin(k * 3) * 1.5, 14, -2], fov: 66, el: <><Rays />{P(STAND, [0, 0, 0], 0, 0, true)}</>};
  }
  if (line === 4) {
    if (k < 0.55) return {p: [1.6 - k, 1.55, 2.2 - k], t: [0, 1.45, 0], fov: 42, el: <>{wreck}{P(shout, [0, br * 3, 0], 0.35)}</>};
    return {p: [-0.3, 2.6, 4.4 - (k - 0.55) * 1.6], t: [-0.6, 3.2, 0], fov: 40, el: <><Rays /><Monkey p={[-1.1, 3.1, 0]} f={f} s={1} /><Monkey p={[0, 3.25, 0.2]} f={f} s={4} /></>};
  }
  if (line === 5) {
    if (k < 0.6) return {pov: true, p: [0, 0.1, 0.07], t: [0, 1.22, 0.55], fov: 44 - k * 6, el: <>{wreck}{P(hold, [0, 0, 0], 0, 0, true)}<Phone p={[-0.02, 1.27, 0.46]} r={[0.85, Math.PI, 0.06]} bat="6%" /></>};
    return {p: [0.35, 1.72, 1.05], t: [0, 1.6, 0], fov: 36, el: <>{wreck}{P({...hold, neck_01: [0, 0.8, 0.55]}, [0, br, 0])}</>};
  }
  if (line === 6) {
    const eyes = <><Eyes p={[-1.1, 0.95, -2.1]} f={f} o={0} /><Eyes p={[0.95, 1.35, -2.4]} f={f} o={1} /><Eyes p={[1.35, 0.55, -1.5]} f={f} o={2} /></>;
    const scared = P({...STAND, spine_02: [0, 1, -0.06], upperarm_l: [0.3, -1, 0.3], lowerarm_l: [-0.5, 0.2, 0.8], upperarm_r: [-0.3, -1, 0.3], lowerarm_r: [0.5, 0.2, 0.8], neck_01: [Math.sin(sec * 3.2) * 0.3, 1, 0.1]}, [0, br * 4, 0]);
    if (k < 0.3) return {night: true, p: [0.3, 1.65, 1.5 - k], t: [0, 1.66, 0], fov: 36, el: <><Rain f={f} />{scared}</>};
    if (k < 0.7) return {night: true, p: [0.3, 1.5, 2.4], t: [-0.2, 0.85, -3], fov: 52 - (k - 0.3) * 30, el: <><Rain f={f} />{scared}{eyes}</>};
    return {night: true, p: [0, 1.0, 0.1], t: [-0.8, 0.95, -2.1], fov: 38 - (k - 0.7) * 40, el: <><Rain f={f} />{eyes}</>};
  }
  if (line === 7) {
    const z = -2 + k * 6, man = P(walk(sec * 5.5), [2.3, 0, z], 0.12);
    if (k < 0.45) return {p: [0.2, 1.5, z + 3.4], t: [3.4, 0.6, z], fov: 52, el: <><Stream f={f} /><Rays />{man}</>};
    return {p: [3.2, 5 + k * 5, z - 6], t: [5, 0, z + 9], fov: 55, el: <><Stream f={f} /><Rays />{man}</>};
  }
  if (line === 8) {
    const water = <><Stream f={f} /><Caiman p={[4.6, 0.09, 4]} f={f} rise={k > 0.55 ? ease((k - 0.55) / 0.2) * 0.1 : -0.04} /></>;
    if (k < 0.3) return {p: [1.7, 0.6, 7], t: [4.8, 0.2, 3.5], fov: 44, el: <>{water}{P({...STAND, neck_01: [0, 0.8, 0.5]}, [2.4, 0, 4], 1.57)}</>};
    return {p: [4.7, 0.42 - (k - 0.3) * 0.12, 7.6 - (k - 0.3) * 2.4], t: [4.6, 0.14, 4.4], fov: 34, el: <>{water}</>};
  }
  const el = <>{wreck}<Stream f={f} /><Rays />{P({...STAND, neck_01: [Math.sin(sec * 1.6) * 0.4, 1, 0.05]}, [0.6, br, 0])}</>;
  if (k < 0.45) return {p: [0.6 - k * 3, 2.6, 6.5], t: [1, 1, -0.5], fov: 54, el};
  return {p: [0.75, 1.7, 1.55 - (k - 0.45) * 0.9], t: [0.6, 1.66, 0], fov: 36, el};
};

// ---------- video ----------
const CHUNKS = (() => {
  const out: {at: number; text: string}[] = [];
  for (const l of tl.lines as any[]) {
    let cur: any[] = [];
    const flush = () => { if (cur.length) out.push({at: cur[0][1], text: cur.map(w => w[0].replace(/\*/g, '')).join(' ')}); cur = []; };
    for (const w of l.words) { cur.push(w); if (cur.length >= 3 || /[.,?!]$/.test(w[0]) || cur.map(c => c[0]).join(' ').length > 13) flush(); }
    flush();
  }
  return out;
})();

const ACT = [["gasp", "speed", ""], ["wide", "", ""], ["sad", "x", ""], ["wide", "tag:NO SIGNAL", ""], ["shout", "", ""], ["sad", "alarm", "sweat"], ["fear", "alarm", ""], ["squint", "", ""], ["fear", "alarm", ""], ["sad", "", ""]];
export const Amazon: React.FC = () => {
  const frame = useCurrentFrame();
  const [gltf, setGltf] = useState<THREE.Group | null>(null);
  const [handle] = useState(() => delayRender('person'));
  useEffect(() => { new GLTFLoader().load(staticFile('human/man.glb'), g => { setGltf(g.scene); continueRender(handle); }); }, [handle]);
  const L = tl.lines as any[];
  let i = 0; for (let j = 0; j < L.length; j++) if (frame >= L[j].at - 3) i = j;
  const from = i === 0 ? 0 : L[i].at - 3, to = i + 1 < L.length ? L[i + 1].at - 3 : tl.total;
  FEEL.face = faceFor(ACT[i][0], frame - from); FEEL.body = ACT[i][2];
  const s = gltf ? shot(gltf, i, cl((frame - from) / (to - from)), frame) : null;
  if (s) recut(s, frame - from);
  if (s && !s.pov) s.p = [s.p[0] + Math.sin(frame * 0.09) * 0.012, s.p[1] + Math.sin(frame * 0.13) * 0.008, s.p[2]];
  const n = !!s?.night;
  const cap = [...CHUNKS].reverse().find(c => frame >= c.at - 1);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{filter: 'contrast(1.07) saturate(1.06)', transform: s?.roll ? `rotate(${s.roll}rad) scale(1.2)` : undefined}}>
        {s && (
          <ThreeCanvas width={1080} height={1920} shadows={{type: THREE.PCFShadowMap}} gl={{antialias: true, toneMapping: THREE.ACESFilmicToneMapping, toneMappingExposure: 1.18}}>
            <color attach="background" args={[n ? '#050b12' : '#a9c7a0']} />
            <fog attach="fog" args={[n ? '#08131c' : '#7fa184', n ? 5 : 14, n ? 34 : 85]} />
            <hemisphereLight args={[n ? '#41627f' : '#e4f4d8', n ? '#0b1210' : '#8a9a4a', n ? 4 : 1.9]} />
            <directionalLight position={[6, 18, 9]} intensity={n ? 1.7 : 2.6} color={n ? '#9fc0ee' : '#fff0c8'} castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-9} shadow-camera-right={9} shadow-camera-top={9} shadow-camera-bottom={-9} shadow-bias={-0.0004} shadow-normalBias={0.02} />
            <directionalLight position={[-3, 3, 6]} intensity={n ? 1.3 : 0.8} color={n ? '#7fa0d0' : '#dce8ff'} />
            <Jungle />
            {s.el}
            <Cam p={s.p} t={s.t} fov={s.fov} pov={s.pov} />
          </ThreeCanvas>
        )}
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 52%, rgba(0,0,0,.55) 100%)'}} />
      {s?.thought && (
        <svg width="1080" height="1920" style={{position: 'absolute', transform: `scale(${interpolate(frame - from, [0, 6, 9], [0.6, 1.05, 1], {extrapolateRight: 'clamp'})})`, transformOrigin: '300px 420px'}}>
          <g fill="#fff"><circle cx="480" cy="640" r="22" /><circle cx="430" cy="590" r="34" /><ellipse cx="300" cy="380" rx="240" ry="175" /><circle cx="130" cy="330" r="80" /><circle cx="460" cy="320" r="90" /><circle cx="290" cy="240" r="105" /></g>
          <g fill="#d5343a"><ellipse cx="285" cy="385" rx="100" ry="58" /><rect x="330" y="368" width="150" height="20" rx="8" /><rect x="462" y="335" width="16" height="72" rx="6" /></g>
          <rect x="150" y="300" width="270" height="12" rx="6" fill="#333" /><rect x="279" y="305" width="12" height="32" fill="#333" /><circle cx="250" cy="375" r="28" fill="#bfe2ff" />
          <path d="M215 470 h160 M240 440 v30 M350 440 v30" stroke="#333" strokeWidth="10" fill="none" />
        </svg>
      )}
      <Fx kind={ACT[i][1]} t={frame - from} />
      {cap && <div style={{position: 'absolute', top: 1395, width: '100%', textAlign: 'center', font: 'bold 58px Verdana, "DejaVu Sans", sans-serif', color: '#fff', textShadow: '0 3px 8px rgba(0,0,0,.9), 0 0 3px #000'}}>{cap.text}</div>}
      <Audio src={staticFile('amazon.wav')} />
    </AbsoluteFill>
  );
};
