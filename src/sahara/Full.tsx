import React, {useEffect, useMemo, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, staticFile, useCurrentFrame, interpolate} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {clone as skClone} from 'three/examples/jsm/utils/SkeletonUtils.js';
import tl from './timeline.json';
import {Fx, faceFor, recut} from '../common/fx';

// what the man's face and body are doing right now; set by the episode before the scene draws
export const FEEL: {face: Record<string, number>; body: string} = {face: {}, body: ''};

export const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
export const cl = (x: number) => Math.max(0, Math.min(1, x));
export const ease = (x: number) => { x = cl(x); return x * x * (3 - 2 * x); };
export const mix = (a: number[], b: number[], k: number) => a.map((v, i) => v + (b[i] - v) * k);

// ---------- desert ----------
export const hash = (x: number, y: number) => { const s = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return s - Math.floor(s); };
export const noise = (x: number, y: number) => {
  const i = Math.floor(x), j = Math.floor(y), u = ease(x - i), v = ease(y - j);
  return (hash(i, j) * (1 - u) + hash(i + 1, j) * u) * (1 - v) + (hash(i, j + 1) * (1 - u) + hash(i + 1, j + 1) * u) * v;
};
export const ground = (x: number, z: number) => {
  const far = ease((Math.hypot(x, z) - 6) / 30);
  const flat = ease((Math.max(Math.abs(x + 2) - 9, -z - 4, z - 50, 0)) / 14);
  const d = Math.sin(x * 0.11 + noise(x * 0.04, z * 0.04) * 5 + z * 0.035);
  return far * flat * (Math.pow(1 - Math.abs(d), 2) * 4.2 + noise(x * 0.02, z * 0.02) * 5 - 2.6) + noise(x * 0.5, z * 0.5) * 0.05 - 0.025;
};
export const tex = (n: number, f: (i: number, j: number) => number[], rep: number, srgb: boolean) => {
  const d = new Uint8Array(n * n * 4);
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) d.set([...f(i, j), 255], (j * n + i) * 4);
  const t = new THREE.DataTexture(d, n, n);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep);
  t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 8;
  if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  t.needsUpdate = true; return t;
};
const Sand: React.FC = () => {
  const {geo, col, nor} = useMemo(() => {
    const geo = new THREE.PlaneGeometry(500, 500, 400, 400); geo.rotateX(-Math.PI / 2);
    const p = geo.attributes.position;
    for (let i = 0; i < p.count; i++) p.setY(i, ground(p.getX(i), p.getZ(i)));
    geo.computeVertexNormals();
    const col = tex(256, (i, j) => { const g = (hash(i, j) - 0.5) * 34 + (noise(i / 16, j / 16) - 0.5) * 22; return [208 + g, 150 + g, 92 + g]; }, 180, true);
    const H = (i: number, j: number) => Math.sin((j + noise(i / 24, j / 24) * 22 + i * 0.12) * Math.PI / 16);
    const nor = tex(256, (i, j) => { const dx = H(i + 1, j) - H(i - 1, j), dy = H(i, j + 1) - H(i, j - 1); const n = V(-dx * 1.6, -dy * 1.6, 1).normalize(); return [(n.x + 1) * 127.5, (n.y + 1) * 127.5, (n.z + 1) * 127.5]; }, 220, false);
    return {geo, col, nor};
  }, []);
  return <mesh geometry={geo} receiveShadow><meshStandardMaterial map={col} normalMap={nor} normalScale={new THREE.Vector2(0.7, 0.7)} roughness={0.95} /></mesh>;
};
const Sky: React.FC<{sun: number[]}> = ({sun}) => {
  const u = useMemo(() => ({sun: {value: V(sun[0], sun[1], sun[2]).normalize()}}), [sun]);
  return (
    <mesh scale={400}>
      <sphereGeometry args={[1, 48, 32]} />
      <shaderMaterial side={THREE.BackSide} depthWrite={false} uniforms={u}
        vertexShader="varying vec3 p; void main(){p=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}"
        fragmentShader={`uniform vec3 sun; varying vec3 p; void main(){ vec3 d=normalize(p); float h=max(d.y,0.);
          vec3 c=mix(vec3(.82,.66,.48),vec3(.36,.55,.78),smoothstep(0.,.16,h)); c=mix(c,vec3(.09,.22,.52),smoothstep(.16,.9,h));
          float s=max(dot(d,sun),0.); c+=vec3(1.,.82,.5)*(pow(s,12.)*.35+pow(s,300.)*.9)+vec3(3.)*smoothstep(.9993,.9996,s);
          gl_FragColor=vec4(c,1.); }`} />
    </mesh>
  );
};

// ---------- the person ----------
export type Pose = Record<string, number[]>;
const HEAD = new THREE.Vector3();
const CHILD: Record<string, string> = {spine_01: 'spine_02', spine_02: 'spine_03', spine_03: 'neck_01', neck_01: 'head'};
for (const s of ['l', 'r']) Object.assign(CHILD, {['upperarm_' + s]: 'lowerarm_' + s, ['lowerarm_' + s]: 'hand_' + s, ['hand_' + s]: 'middle_01_' + s, ['thigh_' + s]: 'calf_' + s, ['calf_' + s]: 'foot_' + s, ['foot_' + s]: 'ball_' + s});
const ORDER = ['spine_01', 'spine_02', 'spine_03', 'neck_01', 'upperarm_l', 'lowerarm_l', 'hand_l', 'upperarm_r', 'lowerarm_r', 'hand_r', 'thigh_l', 'calf_l', 'foot_l', 'thigh_r', 'calf_r', 'foot_r'];
// directions are in the person's own space: +y up, +z forward, +x their left
export const STAND: Pose = {upperarm_l: [0.2, -1, 0], lowerarm_l: [0.1, -1, 0.14], hand_l: [0.05, -1, 0.1], upperarm_r: [-0.2, -1, 0], lowerarm_r: [-0.1, -1, 0.14], hand_r: [-0.05, -1, 0.1], thigh_l: [0.06, -1, 0.01], calf_l: [0.02, -1, -0.02], thigh_r: [-0.06, -1, 0.01], calf_r: [-0.02, -1, -0.02]};
export const walk = (t: number): Pose => {
  const a = Math.sin(t), c = Math.cos(t);
  return {...STAND, spine_02: [0, 1, 0.12], neck_01: [0, 1, 0.15],
    thigh_l: [0.05, -1, 0.45 * a], calf_l: [0.02, -1, 0.45 * a - 0.7 * cl(c)], thigh_r: [-0.05, -1, -0.45 * a], calf_r: [-0.02, -1, -0.45 * a - 0.7 * cl(-c)],
    upperarm_l: [0.2, -1, -0.35 * a], lowerarm_l: [0.1, -1, -0.35 * a + 0.3], upperarm_r: [-0.2, -1, 0.35 * a], lowerarm_r: [-0.1, -1, 0.35 * a + 0.3]};
};
export const Person: React.FC<{gltf: THREE.Group; pose: Pose; pos: number[]; yaw?: number; tilt?: number; headless?: boolean}> = ({gltf, pose, pos, yaw = 0, tilt = 0, headless}) => {
  const rig = useMemo(() => {
    const o = skClone(gltf) as THREE.Group;
    const bones: Record<string, THREE.Object3D> = {};
    o.traverse((c: any) => {
      if (c.isBone) { bones[c.name] = c; c.userData.q = c.quaternion.clone(); }
      if (c.isMesh) {
        c.castShadow = true; c.receiveShadow = true; c.frustumCulled = false;
        if (/short0/i.test(c.name)) { const old = c.material as THREE.MeshStandardMaterial; c.material = new THREE.MeshStandardMaterial({map: old.map, color: '#b09080', alphaTest: 0.45, roughness: 0.7, side: THREE.DoubleSide}); return; }
        const m = c.material as THREE.MeshStandardMaterial;
        if (/short|eyebrow|eyelash/i.test(c.name + m.name)) { m.transparent = false; m.alphaTest = 0.3; m.side = THREE.DoubleSide; }
        else { m.transparent = false; m.depthWrite = true; if (/casualsuit/i.test(c.name)) m.side = THREE.DoubleSide; }
        m.roughness = /low-poly|eye/i.test(c.name) ? 0.2 : 0.75; m.metalness = 0;
      }
    });
    return {o, bones};
  }, [gltf]);
  const {o, bones} = rig;
  const fr = useCurrentFrame();
  o.traverse((c: any) => { if (c.morphTargetDictionary) for (const n of Object.keys(c.morphTargetDictionary)) c.morphTargetInfluences[c.morphTargetDictionary[n]] = n === 'blink' && fr % 83 < 4 ? 1 : (FEEL.face[n] ?? 0); });
  o.position.set(0, 0, 0); o.rotation.set(0, 0, 0);
  for (const b of Object.values(bones)) b.quaternion.copy(b.userData.q);
  o.updateMatrixWorld(true);
  for (const n of ORDER) {
    const d = pose[n]; const b = bones[n]; const ch = bones[CHILD[n]];
    if (!d || !b || !ch) continue;
    const a = b.getWorldPosition(V(0, 0, 0)), e = ch.getWorldPosition(V(0, 0, 0));
    const turn = new THREE.Quaternion().setFromUnitVectors(e.sub(a).normalize(), V(d[0], d[1], d[2]).normalize());
    const pq = b.parent!.getWorldQuaternion(new THREE.Quaternion());
    const wq = b.getWorldQuaternion(new THREE.Quaternion());
    b.quaternion.copy(pq.invert().multiply(turn).multiply(wq));
    b.updateMatrixWorld(true);
  }
  bones.head.scale.setScalar(headless ? 0.001 : 1);
  o.rotation.order = 'YXZ'; o.rotation.set(tilt, yaw, 0); o.position.set(pos[0], pos[1], pos[2]); o.updateMatrixWorld(true); bones.head.getWorldPosition(HEAD);
  return (
    <>
      <primitive object={o} />
      {FEEL.body === 'sweat' && !headless && [0, 1, 2, 3].map(i => { const t = (fr / 34 + i / 4) % 1; return <mesh key={i} position={[HEAD.x + (i % 2 ? 0.052 : -0.052) * (1 - i * 0.12), HEAD.y + 0.085 - t * 0.14, HEAD.z + 0.092]} scale={[1, 1.7, 0.7]}><sphereGeometry args={[0.0045, 8, 6]} /><meshStandardMaterial color="#cfeaff" roughness={0.05} metalness={0.3} /></mesh>; })}
      {FEEL.body === 'breath' && !headless && Array.from({length: 9}, (_, i) => { const t = ((fr + i * 2) % 40) / 40; return <mesh key={i} position={[HEAD.x + Math.sin(i * 7) * 0.03 * t * 3, HEAD.y - 0.02 + t * 0.05, HEAD.z + 0.15 + t * 0.3]}><sphereGeometry args={[0.012 + t * 0.05, 8, 6]} /><meshBasicMaterial color="#fff" transparent opacity={0.26 * (1 - t)} depthWrite={false} /></mesh>; })}
    </>
  );
};

export const Cam: React.FC<{p: number[]; t: number[]; fov: number; pov?: boolean}> = ({p: at, t, fov, pov}) => {
  const p = pov ? [HEAD.x + at[0], HEAD.y + at[1], HEAD.z + at[2]] : at;
  const cam = useThree(s => s.camera) as THREE.PerspectiveCamera;
  cam.position.set(p[0], p[1], p[2]); cam.up.set(0, 1, 0); cam.fov = fov; cam.near = 0.03; cam.far = 900; cam.updateProjectionMatrix(); cam.lookAt(t[0], t[1], t[2]);
  return null;
};

export const Phone: React.FC<{p: number[]; r: number[]; bat?: string}> = ({p, r, bat = '9%'}) => {
  const map = useMemo(() => {
    const c = document.createElement('canvas'); c.width = 360; c.height = 740; const x = c.getContext('2d')!;
    const g = x.createLinearGradient(0, 0, 0, 740); g.addColorStop(0, '#1b2b4a'); g.addColorStop(1, '#0a0f1c'); x.fillStyle = g; x.fillRect(0, 0, 360, 740);
    x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = 'bold 110px Arial'; x.fillText('12:47', 180, 190);
    x.font = 'bold 40px Arial'; x.fillText('No Service', 180, 300);
    x.strokeStyle = '#ff4d4d'; x.lineWidth = 10; x.strokeRect(75, 390, 190, 90); x.fillStyle = '#ff4d4d'; x.fillRect(270, 415, 16, 40); x.fillRect(86, 401, 20, 68);
    x.font = 'bold 90px Arial'; x.fillText(bat, 180, 590);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
  }, []);
  return (
    <group position={p as any} rotation={r as any}>
      <mesh castShadow><boxGeometry args={[0.085, 0.175, 0.01]} /><meshStandardMaterial color="#111" roughness={0.3} metalness={0.6} /></mesh>
      <mesh position={[0, 0, 0.0056]}><planeGeometry args={[0.078, 0.165]} /><meshBasicMaterial map={map} toneMapped={false} /></mesh>
    </group>
  );
};

// ---------- shots ----------
type Shot = {pov?: boolean; p: number[]; t: number[]; fov: number; el: React.ReactNode; sun?: number[]; lake?: boolean; rew?: boolean; thought?: boolean; heat?: number; fade?: number};
const shot = (g: THREE.Group, line: number, k: number, f: number): Shot => {
  const sec = f / 30;
  const P = (pose: Pose, pos = [0, 0, 0], yaw = 0, tilt = 0, headless = false) => <Person gltf={g} pose={pose} pos={pos} yaw={yaw} tilt={tilt} headless={headless} />;
  const breathe = Math.sin(sec * 2) * 0.015;
  const sit: Pose = {...STAND, spine_01: [0, 1, -0.45], spine_02: [0, 1, -0.3], spine_03: [0, 1, -0.1], neck_01: [0, 1, 0.3], thigh_l: [0.14, -0.06, 1], calf_l: [0.05, -0.12, 1], foot_l: [0.2, 0.7, 0.6], thigh_r: [-0.16, 0.35, 1], calf_r: [-0.04, -0.55, 0.8], foot_r: [-0.1, -0.1, 1], upperarm_l: [0.45, -1, -0.45], lowerarm_l: [0.1, -1, -0.15], upperarm_r: [-0.45, -1, -0.45], lowerarm_r: [-0.1, -1, -0.15]};
  const sitAt = [0, -0.84, 0];
  if (line === 2 && k > 0.55) return {p: [-0.5, 1.72, 0.85 - k * 0.15], t: [0.12, 1.66, 0], fov: 34, el: P({...STAND, neck_01: [Math.sin(sec * 1.6) * 0.18, 1, 0.08]}, [0.12, breathe * 0.3, 0], 0.15)};
  if (line === 4 && k > 0.55) return {p: [2.1 - k * 0.6, 0.22, 2.9], t: [0, 0.55, 0], fov: 52, el: P({...STAND, neck_01: [Math.sin(sec * 3) * 0.5, 0.9, 0.3]})};
  if (line === 6 && k > 0.5) return {p: [1.0 - k * 0.3, 1.68, 0.85], t: [0, 1.66, 0], fov: 34, sun: [0.75, 0.5, 0.1], heat: 1.6, el: P({...STAND, neck_01: [0, 1, 0.3], spine_02: [0, 1, 0.14]}, [0, breathe * 1.5, 0], 0.15)};
  if (line === 7 && k < 0.3) return {p: [0.25, 1.7, 1.15 - k], t: [0, 1.7, 0], fov: 32, heat: 1, el: P({...STAND, neck_01: [0, 1, 0.12]}, [0, breathe * 0.3, 0])};
  if (line === 9 && k < 0.45) { const a = 0.6 + k * 2; return {p: [Math.sin(a) * 4.5, 1.1, Math.cos(a) * 4.5], t: [0, 1.0, 0], fov: 46, sun: [-0.6, 0.16, -0.5], el: P({...STAND, neck_01: [Math.sin(sec * 2) * 0.35, 1, 0.1]})}; }
  if (line === 1 && k > 0.62) return {p: [-1.3, 1.5, 1.9 - (k - 0.62)], t: [0, 1.5, 0], fov: 40, el: P({...STAND, neck_01: [Math.sin(sec * 3) * 0.5, 1, 0.05]})};
  if (line === 5 && k > 0.6) return {p: [0.35, 1.72, 1.05 - (k - 0.6) * 0.5], t: [0, 1.6, 0], fov: 36, el: P({...STAND, upperarm_r: [-0.2, -0.85, 0.5], lowerarm_r: [0.42, 0.12, 1], hand_r: [0.35, 0.7, 0.45], neck_01: [0, 0.8, 0.55]}, [0, breathe, 0])};
  if (line === 8 && k > 0.3 && k < 0.55) { const z = k / 0.55 * 9; return {p: [0.35, 0.25, z + 2.6], t: [0, 0.6, z], fov: 50, el: P(walk(sec * 8), [0, ground(0, z), z])}; }
  if (line === 0) { // eyes open: the sky, then your own legs
    const a = 1 - ease((k - 0.4) / 0.35); // your own legs first, then the empty horizon
    return {pov: true, p: [0, 0.09, 0.07], t: mix([0.1, 1.5, 4], [0, -0.1, 0.75], a), fov: 74, el: P(sit, sitAt, 0, 0, true), };
  }
  if (line === 1) { // pull up: tiny person, endless dunes
    const a = ease(k);
    return {p: mix([1.6, 2.6, 3.2], [16, 34, 44], a), t: [0, 0.6, 0], fov: 55, el: P({...STAND, neck_01: [Math.sin(sec * 1.3) * 0.3, 1, 0]}, [0, 0, 0], 0.4)};
  }
  if (line === 2) return {p: [0.35 - k * 0.1, 1.66, 1.5 - k * 0.2], t: [0.1, 1.68, 0], fov: 38, thought: true, el: P({...STAND, upperarm_r: [-0.25, -0.7, 0.55], lowerarm_r: [0.45, 0.75, 0.3], hand_r: [0.3, 1, 0], neck_01: [0.08, 1, 0.1]}, [0.12, breathe * 0.3, 0], 0.15)};
  if (line === 3) { // hot feet
    const hop = Math.abs(Math.sin(sec * 7)), s = Math.floor(sec * 7 / Math.PI) % 2;
    return {p: [0.75 - k * 0.2, 0.28, 0.85], t: [0, 0.14, 0], fov: 46, heat: 1, el: P({...STAND, ...(s ? {thigh_l: [0.06, -1, 0.3 * hop], calf_l: [0.02, -1, -0.45 * hop]} : {thigh_r: [-0.06, -1, 0.3 * hop], calf_r: [-0.02, -1, -0.45 * hop]})})};
  }
  if (line === 4) { // looking for footprints
    const a = -0.9 + k * 2.2;
    return {p: [Math.sin(a) * 3.6, 3.1 - k * 0.8, Math.cos(a) * 3.6], t: [0, 0.8, 0], fov: 46, el: P({...STAND, neck_01: [Math.sin(sec * 3) * 0.55, 0.8, 0.45], spine_02: [Math.sin(sec * 3) * 0.12, 1, 0.1]})};
  }
  if (line === 5) return {pov: true, p: [0, 0.1, 0.07], t: [0, 1.22 + k * 0.02, 0.55], fov: 44 - k * 7, el: <>{P({...STAND, upperarm_r: [-0.2, -0.85, 0.5], lowerarm_r: [0.42, 0.12, 1], hand_r: [0.35, 0.7, 0.45], upperarm_l: [0.25, -1, 0.1]}, [0, 0, 0], 0, 0, true)}<Phone p={[-0.02, 1.27, 0.46]} r={[0.85, Math.PI, 0.06]} /></>};
  if (line === 6) return {p: [0.2, 0.55, 2.3 - k * 0.5], t: [0, 2.15, 0], fov: 58, sun: [0.02, 0.62, -0.78], heat: 1, el: P({...STAND, spine_02: [0, 1, 0.14], neck_01: [0, 1, -0.05], upperarm_l: [0.45, -0.2, 0.75], lowerarm_l: [-0.8, 0.6, -0.05], hand_l: [-1, 0.25, 0]}, [0, breathe, 0])};
  if (line === 7) return {p: [0.75, 2.05, -1.7], t: [-1, 0.6, 14], fov: 52 - k * 24, lake: true, heat: 1, el: P({...STAND, upperarm_r: [-0.55, -0.35, 0.55], lowerarm_r: [0.75, 0.55, 0.2], hand_r: [1, 0.15, 0]}, [0, 0, 0])};
  if (line === 8) {
    if (k < 0.55) { const z = k / 0.55 * 9; return {p: [2.4, 1.3, z + 1.2], t: [0, 0.95, z], fov: 48, lake: true, el: P(walk(sec * 8), [0, ground(0, z), z])}; }
    const a = ease((k - 0.55) / 0.2); // the water is gone and you drop
    return {p: [1.7, 0.9, 11.4], t: [0, 0.55, 9.4], fov: 50, heat: 1, rew: k > 0.86, el: P({...STAND, thigh_l: mix([0.06, -1, 0], [0.1, -0.35, 1], a), calf_l: mix([0, -1, 0], [0, -0.25, -1], a), thigh_r: mix([-0.06, -1, 0], [-0.1, -1, 0.1], a), calf_r: mix([0, -1, 0], [0, -0.05, -1], a), spine_02: [0, 1, 0.5 * a], neck_01: [0, 1 - 0.7 * a, 0.6 * a]}, [0, ground(0, 9) - 0.45 * a, 9])};
  }
  return {p: [0.15, 1.7, 1.55 - k * 0.55], t: [0, 1.66, 0], fov: 36, sun: [-0.6, 0.16, -0.5], el: P({...STAND, neck_01: [Math.sin(sec * 1.1) * 0.12, 1, 0.05]}, [0, breathe * 0.3, 0])};
};

const Mirage: React.FC<{f: number}> = ({f}) => (
  <mesh rotation-x={-Math.PI / 2} position={[-2, 0.09, 33]}>
    <planeGeometry args={[22, 30, 1, 1]} />
    <shaderMaterial transparent depthWrite={false} uniforms={{t: {value: f / 30}}} key={f}
      vertexShader="varying vec2 u; void main(){u=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}"
      fragmentShader={`uniform float t; varying vec2 u; void main(){ vec2 p=(u-.5)*2.;
        float w=sin(p.y*38.+t*5.+sin(p.x*9.+t*2.))*.5+sin(p.y*91.-t*7.)*.3+sin(p.x*23.+p.y*17.+t*3.)*.2;
        float r=length(p*vec2(1.,1.1))+.16*sin(p.x*13.+t)*sin(p.y*9.-t*1.7)+.07*w;
        float a=smoothstep(1.,.45,r)*(.62+.38*smoothstep(-.2,.6,w));
        vec3 c=mix(vec3(.30,.52,.74),vec3(.90,.95,.98),smoothstep(.1,.85,w)); c=mix(c,vec3(.55,.40,.28),smoothstep(.45,.9,-w)*.7);
        gl_FragColor=vec4(c,a*.95); }`} />
  </mesh>
);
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

const ACT = [["wide", "", ""], ["fear", "speed", ""], ["squint", "x", ""], ["pain", "alarm", "sweat"], ["squint", "", ""], ["sad", "alarm", ""], ["pain", "tag:50°C", "sweat"], ["gasp", "speed", "sweat"], ["fear", "", "sweat"], ["sad", "", "sweat"]];
export const Sahara: React.FC = () => {
  const frame = useCurrentFrame();
  const [gltf, setGltf] = useState<THREE.Group | null>(null);
  const [handle] = useState(() => delayRender('person'));
  useEffect(() => { new GLTFLoader().load(staticFile('human/man.glb'), g => { setGltf(g.scene); continueRender(handle); }); }, [handle]);
  const L = tl.lines as any[];
  let i = 0; for (let j = 0; j < L.length; j++) if (frame >= L[j].at - 3) i = j;
  const from = i === 0 ? 0 : L[i].at - 3, to = i + 1 < L.length ? L[i + 1].at - 3 : tl.total;
  const k = cl((frame - from) / (to - from));
  FEEL.face = faceFor(ACT[i][0], frame - from); FEEL.body = ACT[i][2];
  const s = gltf ? shot(gltf, i, k, frame) : null;
  if (s) recut(s, frame - from);
  if (s && !s.pov) { s.p = [s.p[0] + Math.sin(frame * 0.09) * 0.012, s.p[1] + Math.sin(frame * 0.13) * 0.008, s.p[2]]; }
  const sun = s?.sun ?? [0.5, 0.55, 0.35];
  const cap = [...CHUNKS].reverse().find(c => frame >= c.at - 1);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{filter: 'contrast(1.06) saturate(1.08)'}}>
        {s && (
          <ThreeCanvas width={1080} height={1920} shadows={{type: THREE.PCFShadowMap}} gl={{antialias: true, toneMapping: THREE.ACESFilmicToneMapping, toneMappingExposure: 1.18}}>
            <fog attach="fog" args={['#d3a878', 35, 230]} />
            <Sky sun={sun} />
            <hemisphereLight args={['#bcd4ff', '#c58a52', 0.85]} />
            <directionalLight position={[sun[0] * 20, sun[1] * 20, sun[2] * 20]} intensity={3.1} color="#ffe6c0" castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-7} shadow-camera-right={7} shadow-camera-top={16} shadow-camera-bottom={-7} shadow-bias={-0.0004} shadow-normalBias={0.02} />
            {(sun[2] < 0) && <directionalLight position={[2, 3, 6]} intensity={1.1} color="#ffd9b0" />}
            <Sand />
            {s.lake && <Mirage f={frame} />}
            {s.el}
            <Cam p={s.p} t={s.t} fov={s.fov} pov={s.pov} />
          </ThreeCanvas>
        )}
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.45) 100%)'}} />
      {s?.heat ? <AbsoluteFill style={{background: `rgba(255,140,40,${0.07 + 0.03 * Math.sin(frame * 0.3)})`}} /> : null}
      {s?.thought && (
        <svg width="1080" height="1920" style={{position: 'absolute', transform: `scale(${interpolate(frame - from, [0, 6, 9], [0.6, 1.05, 1], {extrapolateRight: 'clamp'})})`, transformOrigin: '300px 420px'}}>
          <g fill="#fff"><circle cx="480" cy="640" r="22" /><circle cx="430" cy="590" r="34" /><ellipse cx="300" cy="380" rx="240" ry="175" /><circle cx="130" cy="330" r="80" /><circle cx="460" cy="320" r="90" /><circle cx="290" cy="240" r="105" /></g>
          <rect x="140" y="300" width="320" height="170" rx="18" fill="#4a5a86" /><rect x="160" y="320" width="120" height="70" rx="26" fill="#e9edf7" /><circle cx="235" cy="350" r="34" fill="#d9a27e" /><rect x="160" y="375" width="300" height="95" rx="18" fill="#7d93c9" />
          <path d="M218 350 q10 8 20 0 M244 350 q9 8 18 0" stroke="#3a2a22" strokeWidth="5" fill="none" />
          <text x="370" y="290" fontSize="64" fontWeight="bold" fill="#33415f" fontFamily="Arial">z z</text>
        </svg>
      )}
      {s?.rew && <div style={{position: 'absolute', top: 210, left: 80, font: 'bold 110px monospace', color: '#fff', textShadow: '0 0 20px #000'}}>◀◀ REW</div>}
      {s?.rew && <AbsoluteFill style={{background: 'repeating-linear-gradient(0deg, rgba(255,255,255,.12) 0 4px, transparent 4px 14px)', transform: `translateY(${(frame * 37) % 14}px)`}} />}
      <Fx kind={ACT[i][1]} t={frame - from} />
      {cap && <div style={{position: 'absolute', top: 1395, width: '100%', textAlign: 'center', font: 'bold 58px Verdana, "DejaVu Sans", sans-serif', color: '#fff', textShadow: '0 3px 8px rgba(0,0,0,.9), 0 0 3px #000'}}>{cap.text}</div>}
      {s?.fade ? <AbsoluteFill style={{background: `rgba(0,0,0,${s.fade})`}} /> : null}
      <Audio src={staticFile('sahara.wav')} />
    </AbsoluteFill>
  );
};
