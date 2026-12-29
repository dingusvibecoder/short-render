import React, {useMemo} from 'react';
import * as THREE from 'three';
import {V, ease, mix, hash, Pose, STAND, Person} from '../sahara/Full';
import {Episode, Shot} from '../common/Episode';
import tl from './timeline.json';

// ---------- sea: the same three swells move the water and whatever floats on it ----------
const W = [[0.55, 0.19, 0.6, 1.1, 0.13], [-0.31, 0.47, 1.0, 1.7, 0.07], [0.9, -0.7, 1.9, 2.6, 0.03]];
const swell = (x: number, z: number, t: number) => W.reduce((h, w) => h + Math.sin((x * w[0] + z * w[1]) * w[2] * 1.6 + t * w[3]) * w[4], 0);
const Sea: React.FC<{f: number; night?: boolean; sun: number[]}> = ({f, night, sun}) => {
  const geo = useMemo(() => { const g = new THREE.PlaneGeometry(600, 600, 500, 500); g.rotateX(-Math.PI / 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); p.setXYZ(i, x * (1 + x * x / 90000 * 1.5), 0, z * (1 + z * z / 90000 * 1.5)); } return g; }, []);
  const glsl = W.map(w => `h+=sin((q.x*(${w[0].toFixed(3)})+q.y*(${w[1].toFixed(3)}))*${(w[2] * 1.6).toFixed(3)}+t*${w[3].toFixed(3)})*${w[4].toFixed(3)};`).join('');
  return (
    <mesh geometry={geo} frustumCulled={false}>
      <shaderMaterial key={`${f}${night}`} uniforms={{t: {value: f / 30}, sun: {value: V(sun[0], sun[1], sun[2]).normalize()}, n: {value: night ? 1 : 0}}}
        vertexShader={`uniform float t; varying vec3 wp; float H(vec2 q){float h=0.; ${glsl} return h;} void main(){ vec3 p=position; p.y=H(p.xz); wp=p; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`}
        fragmentShader={`uniform float t; uniform float n; uniform vec3 sun; varying vec3 wp; float H(vec2 q){float h=0.; ${glsl}
          h+=sin(q.x*3.7+q.y*2.3+t*3.1)*.016+sin(q.x*-2.9+q.y*5.3+t*4.)*.012+sin(q.x*8.1+q.y*6.7-t*5.)*.006+sin(q.x*13.-q.y*11.+t*6.)*.003; return h;}
          void main(){ vec2 q=wp.xz; float d=length(cameraPosition-wp); float e=.04+d*.004;
          vec3 N=normalize(vec3(H(q-vec2(e,0.))-H(q+vec2(e,0.)),2.*e,H(q-vec2(0.,e))-H(q+vec2(0.,e)))); N=normalize(mix(N,vec3(0.,1.,0.),smoothstep(30.,180.,d)));
          vec3 v=normalize(cameraPosition-wp); float fr=.03+.97*pow(1.-max(dot(N,v),0.),4.);
          vec3 sky=mix(vec3(.62,.75,.86),vec3(.20,.42,.72),clamp(reflect(-v,N).y*2.,0.,1.)); vec3 deep=vec3(.008,.09,.14);
          if(n>.5){sky=vec3(.11,.2,.34);deep=vec3(.006,.03,.06);}
          vec3 c=mix(deep+max(wp.y,0.)*vec3(0.,.12,.12)*(1.-n),sky,fr); c+=vec3(1.,.93,.8)*pow(max(dot(reflect(-v,N),sun),0.),220.)*(n>.5?.5:2.5);
          c=mix(c,n>.5?vec3(.03,.06,.11):vec3(.66,.76,.85),smoothstep(60.,420.,d)); gl_FragColor=vec4(c,1.); }`} />
    </mesh>
  );
};
const Sky: React.FC<{night?: boolean; sun: number[]}> = ({night, sun}) => (
  <group>
    <mesh scale={400}>
      <sphereGeometry args={[1, 48, 32]} />
      <shaderMaterial key={`${night}${sun}`} side={THREE.BackSide} depthWrite={false} uniforms={{sun: {value: V(sun[0], sun[1], sun[2]).normalize()}, n: {value: night ? 1 : 0}}}
        vertexShader="varying vec3 p; void main(){p=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}"
        fragmentShader={`uniform vec3 sun; uniform float n; varying vec3 p; void main(){ vec3 d=normalize(p); float h=max(d.y,0.);
          vec3 c=mix(vec3(.66,.76,.85),vec3(.13,.33,.66),smoothstep(0.,.55,h)); if(n>.5) c=mix(vec3(.08,.15,.27),vec3(.012,.025,.07),smoothstep(0.,.5,h));
          float s=max(dot(d,sun),0.); c+=(n>.5?vec3(.6,.7,.9):vec3(1.,.9,.7))*(pow(s,300.)*(n>.5?.25:.8)+smoothstep(.9993,.9996,s)*(n>.5?.8:3.));
          gl_FragColor=vec4(c,1.); }`} />
    </mesh>
    {night && Array.from({length: 260}, (_, i) => { const a = hash(i, 1) * 7, e = 0.04 + hash(i, 2) * 1.3; return <mesh key={i} position={[Math.cos(a) * Math.cos(e) * 380, Math.sin(e) * 380, Math.sin(a) * Math.cos(e) * 380]}><sphereGeometry args={[0.18 + hash(i, 3) * 0.35, 6, 4]} /><meshBasicMaterial color="#dfe8ff" fog={false} /></mesh>; })}
  </group>
);
const Raft: React.FC<{children?: React.ReactNode; f: number}> = ({children, f}) => {
  const t = f / 30, y = swell(0, 0, t);
  return (
    <group position={[0, y + 0.06, 0]} rotation={[(swell(0, -0.6, t) - swell(0, 0.6, t)) * 0.5, 0, (swell(0.6, 0, t) - swell(-0.6, 0, t)) * 0.5]}>
      <mesh rotation-x={Math.PI / 2} scale={[1, 1.4, 1]} castShadow receiveShadow><torusGeometry args={[0.82, 0.19, 20, 56]} /><meshStandardMaterial color="#e8701a" roughness={0.55} /></mesh>
      <mesh rotation-x={-Math.PI / 2} position={[0, -0.03, 0]} scale={[1, 1.4, 1]} receiveShadow><circleGeometry args={[0.82, 48]} /><meshStandardMaterial color="#8a3d0e" roughness={0.8} /></mesh>
      <mesh rotation-x={Math.PI / 2} position={[0, 0.13, 0]} scale={[1, 1.4, 1]}><torusGeometry args={[0.99, 0.014, 6, 56]} /><meshStandardMaterial color="#222" /></mesh>
      {children}
    </group>
  );
};
const fin = (() => { const s = new THREE.Shape(); s.moveTo(-0.34, 0); s.bezierCurveTo(-0.16, 0.08, 0.02, 0.5, 0.3, 0.56); s.bezierCurveTo(0.2, 0.42, 0.17, 0.2, 0.3, 0); s.closePath(); return s; })();
const Fin: React.FC<{a: number; r: number; f: number}> = ({a, r, f}) => {
  const x = Math.cos(a) * r, z = Math.sin(a) * r;
  return (
    <group position={[x, swell(x, z, f / 30) - 0.02, z]} rotation-y={-a - Math.PI / 2} scale={0.72}>
      <mesh><extrudeGeometry args={[fin, {depth: 0.02, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.035, bevelSegments: 5, curveSegments: 32}]} /><meshStandardMaterial color="#1f2830" roughness={0.4} /></mesh>
      <mesh position={[0.1, -0.22, 0]} scale={[1.3, 0.24, 0.32]}><sphereGeometry args={[1, 24, 14]} /><meshStandardMaterial color="#3b454f" transparent opacity={0.75} /></mesh>
    </group>
  );
};
const hull = (() => { const s = new THREE.Shape(); s.moveTo(-14, 0); s.lineTo(14, 0); s.quadraticCurveTo(19, 2.5, 20, 4.2); s.lineTo(-17, 4.2); s.closePath(); return new THREE.ExtrudeGeometry(s, {depth: 7, bevelEnabled: false}); })();
const Ship: React.FC<{p: number[]}> = ({p}) => (
  <group position={p as any} rotation-y={0.35}>
    <mesh geometry={hull} position={[0, 0, -3.5]}><meshStandardMaterial color="#2a1c1c" roughness={0.6} metalness={0.4} /></mesh>
    <mesh position={[0, 4.2, 0]}><boxGeometry args={[30, 0.4, 7.4]} /><meshStandardMaterial color="#9aa4b4" /></mesh>
    {Array.from({length: 7}, (_, i) => <mesh key={'c' + i} position={[2 + (i % 4) * 3.1, 5.2 + Math.floor(i / 4) * 1.7, 0]}><boxGeometry args={[2.9, 1.6, 5]} /><meshStandardMaterial color={['#8a2f2a', '#2f5a8a', '#8a7a2f'][i % 3]} /></mesh>)}
    <mesh position={[-6, 6.5, 0]}><boxGeometry args={[10, 5, 6]} /><meshStandardMaterial color="#c9d2e0" /></mesh>
    <mesh position={[7, 5, 0]}><cylinderGeometry args={[0.6, 0.8, 3, 10]} /><meshBasicMaterial color="#141a24" /></mesh>
    {Array.from({length: 34}, (_, i) => <mesh key={i} position={i < 22 ? [-15 + i * 1.4, 2.6, 3.6] : [-10.5 + (i - 22) * 0.8, 7, 3.1]}><boxGeometry args={[0.35, 0.35, 0.1]} /><meshBasicMaterial color="#ffd98a" toneMapped={false} /></mesh>)}
    <mesh position={[4, 9, 0]}><sphereGeometry args={[0.3, 8, 6]} /><meshBasicMaterial color="#ff5040" toneMapped={false} /></mesh>
  </group>
);
const Flare: React.FC<{p: number[]; lit: boolean; f: number}> = ({p, lit, f}) => (
  <group position={p as any}>
    <mesh><cylinderGeometry args={[0.022, 0.022, 0.24, 12]} /><meshStandardMaterial color="#c4202a" /></mesh>
    {lit && <><pointLight position={[0, 0.2, 0]} color="#ff3a20" intensity={14} distance={9} />{Array.from({length: 24}, (_, i) => { const t = (f / 14 + i / 24) % 1; return <mesh key={i} position={[(hash(i, 1) - 0.5) * t * 0.5, 0.14 + t * 0.7, (hash(i, 2) - 0.5) * t * 0.5]}><sphereGeometry args={[0.05 * (1 - t) + 0.008, 8, 6]} /><meshBasicMaterial color={t < 0.25 ? '#fff1c0' : '#ff4a28'} toneMapped={false} /></mesh>; })}</>}
  </group>
);

// ---------- shots ----------
const shot = (g: THREE.Group, line: number, k: number, f: number): Shot => {
  const sec = f / 30, br = Math.sin(sec * 2) * 0.006;
  const P = (pose: Pose, pos = [0, 0, 0], yaw = 0, tilt = 0, headless = false) => <Person gltf={g} pose={pose} pos={pos} yaw={yaw} tilt={tilt} headless={headless} />;
  const sit: Pose = {...STAND, spine_01: [0, 1, -0.45], spine_02: [0, 1, -0.3], spine_03: [0, 1, -0.1], neck_01: [0, 1, 0.3], thigh_l: [0.14, -0.06, 1], calf_l: [0.05, -0.12, 1], foot_l: [0.2, 0.7, 0.6], thigh_r: [-0.16, 0.35, 1], calf_r: [-0.04, -0.55, 0.8], foot_r: [-0.1, -0.1, 1], upperarm_l: [0.45, -1, -0.45], lowerarm_l: [0.1, -1, -0.15], upperarm_r: [-0.45, -1, -0.45], lowerarm_r: [-0.1, -1, -0.15]};
  const up: Pose = {...sit, spine_01: [0, 1, 0.05], spine_02: [0, 1, 0.08], spine_03: [0, 1, 0.05], neck_01: [0, 1, 0.1], upperarm_l: [0.25, -0.9, 0.3], lowerarm_l: [-0.1, -0.35, 1], upperarm_r: [-0.25, -0.9, 0.3], lowerarm_r: [0.1, -0.35, 1]};
  const on = (pose: Pose, yaw = 0, headless = false) => <Raft f={f}>{P(pose, [0, -0.8, -0.35], 0, 0, headless)}</Raft>;
  if (line === 0) {
    if (k < 0.4) return {pov: true, p: [0, 0.09, 0.07], t: [0, -0.1, 0.8], fov: 74, el: on(sit, 0, true)};
    const a = ease((k - 0.4) / 0.6); return {p: mix([1.4, 1.8, 2.2], [9, 16, 20], a), t: [0, 0.2, 0], fov: 52, el: on(up)};
  }
  if (line === 1) { const a = k * 2.4; return {p: [Math.sin(a) * 6, 3.5, Math.cos(a) * 6], t: [0, 0.6, 0], fov: 50, el: on({...up, neck_01: [Math.sin(sec * 3) * 0.5, 1, 0]})}; }
  if (line === 2) return k < 0.6 ? {p: [0.35, 0.98, 1.6 - k * 0.3], t: [0, 0.92, -0.35], fov: 40, thought: true, el: on({...up, upperarm_r: [-0.25, -0.7, 0.55], lowerarm_r: [0.45, 0.75, 0.3], hand_r: [0.3, 1, 0]})} : {p: [-1.4, 1.1, 1.2], t: [0, 0.8, -0.3], fov: 40, el: on({...up, neck_01: [0.4, 1, 0]})};
  if (line === 3) return k < 0.5 ? {p: [0, 14 + k * 24, 4], t: [0, 0, 0], fov: 50, el: on(up)} : {p: [1.8, 0.45, 1.6], t: [0, 0.65, -0.3], fov: 46, el: on({...up, neck_01: [Math.sin(sec * 2.4) * 0.45, 1, 0.1]})};
  if (line === 4) {
    const cup = {...up, spine_02: [0, 1, 0.35], upperarm_r: [-0.35, -0.6, 0.7], lowerarm_r: [0.3, 0.55, 0.6], upperarm_l: [0.35, -0.6, 0.7], lowerarm_l: [-0.3, 0.55, 0.6]};
    return k < 0.45 ? {p: [-0.5, 1.0, 0.95], t: [0, 0.9, -0.3], fov: 36, el: on({...up, neck_01: [0, 1, -0.1]})} : {p: [1.0 - k * 0.3, 1.0, 1.2], t: [0, 0.8, -0.2], fov: 40, el: on(cup)};
  }
  if (line === 5) return {p: [0.15, 0.98, 1.2 - k * 0.45], t: [0, 0.95, -0.3], fov: 32, flash: `rgba(255,150,60,${0.04 + 0.1 * ease(k)})`, el: on({...up, neck_01: [Math.sin(sec * 2) * 0.25, 1 - k * 0.35, 0.3]})};
  if (line === 6) {
    const a = 2.2 + sec * 1.15, scared = {...up, spine_02: [0, 1, -0.2], neck_01: [Math.cos(a) * 0.5, 1, 0.15]};
    if (k < 0.35) return {p: [2.4, 1.1, 6.6], t: [0, 0.35, 0], fov: 46, el: <>{on(scared)}<Fin a={1.0 + k} r={3.6} f={f} /></>};
    if (k < 0.7) return {p: [0, 9 - k * 3, 3.5], t: [0, 0, 0], fov: 50, el: <>{on(scared)}<Fin a={a} r={3} f={f} /></>};
    return {p: [0.6, 1.3, -1.9], t: [0, 0.3, 2.5], fov: 50, el: <>{on(scared)}<Fin a={Math.PI / 2 + 0.5 - (k - 0.7) * 3} r={2.6} f={f} /></>};
  }
  if (line === 7) {
    const wave = {...up, upperarm_l: [0.5, 1, 0.2], lowerarm_l: [Math.sin(sec * 9) * 0.5, 1, 0.1], upperarm_r: [-0.5, 1, 0.2], lowerarm_r: [-Math.sin(sec * 9) * 0.5, 1, 0.1]};
    if (k < 0.55) return {night: true, p: [1.2, 1.6, 3.4 - k], t: [-1.5, 1.3, -8], fov: 52, el: <>{on(wave)}<Ship p={[-14, -0.5, -70]} /></>};
    return {night: true, p: [-6, 2.5, -30], t: [-14, 4, -70], fov: 48 - (k - 0.55) * 30, el: <><Ship p={[-14 + k * 4, -0.5, -70]} /></>};
  }
  const hold = {...up, upperarm_r: [-0.2, -0.85, 0.5], lowerarm_r: [0.42, 0.12, 1], hand_r: [0.35, 0.7, 0.45]};
  if (line === 8) return k < 0.5 ? {night: true, pov: true, p: [0, 0.12, 0.05], t: [0, 0.55, 0.45], fov: 48 - k * 10, el: <>{on(hold, 0, true)}<Flare p={[-0.03, 0.62, 0.12]} lit={false} f={f} /></>} : {night: true, p: [0.5, 1.0, 1.1], t: [0, 0.85, -0.25], fov: 40, el: <>{on({...hold, neck_01: [0, 0.75, 0.5]})}<Flare p={[-0.04, 0.62, 0.12]} lit={false} f={f} /></>};
  const raise = {...up, upperarm_r: [-0.35, 0.8, 0.45], lowerarm_r: [-0.05, 1, 0.2], hand_r: [0, 1, 0]};
  if (k < 0.45) return {night: true, p: [2.4 - k * 2, 1.0, 3.2], t: [-1.5, 1.1, -6], fov: 54, el: <>{on(raise)}<Flare p={[-0.36, 1.82, 0.02]} lit f={f} /><Ship p={[-14, -0.5, -70]} /></>};
  return {night: true, p: [0.2, 1.05, 1.5 - (k - 0.45) * 0.8], t: [-0.05, 1.0, -0.35], fov: 36, el: <>{on({...hold, neck_01: [Math.sin(sec * 1.4) * 0.3, 1, 0.1]})}<Flare p={[-0.04, 0.62, 0.12]} lit={false} f={f} /></>};
};

const thought = (<g><path d="M150 420h300l-40 70H185z" fill="#c4323a" /><rect x="220" y="360" width="140" height="60" fill="#e9edf2" /><rect x="300" y="310" width="34" height="50" fill="#33415f" />{[245, 290, 335].map(x => <circle key={x} cx={x} cy="388" r="12" fill="#4a78b8" />)}<path d="M120 500q30-24 60 0t60 0t60 0t60 0t60 0t60 0" stroke="#3b82c4" strokeWidth="12" fill="none" /><path d="M430 270a60 60 0 1 1-20 -34" stroke="#2f9a4f" strokeWidth="14" fill="none" /><path d="M396 214l34 16-30 24z" fill="#2f9a4f" /></g>);

const world = (s: Shot, f: number) => {
  const sun = s.night ? [-0.5, 0.45, -0.75] : [0.45, 0.6, -0.5];
  return (
    <>
      <Sky sun={sun} night={s.night} />
      <Sea f={f} sun={sun} night={s.night} />
      <hemisphereLight args={[s.night ? '#5578b0' : '#cfe4ff', s.night ? '#0a1626' : '#3a6070', s.night ? 3.4 : 1.3]} />
      <directionalLight position={[sun[0] * 14, sun[1] * 14, sun[2] * 14]} intensity={s.night ? 2.4 : 2.8} color={s.night ? '#a8c4ff' : '#fff0d0'} castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-4} shadow-camera-right={4} shadow-camera-top={4} shadow-camera-bottom={-4} shadow-bias={-0.0004} shadow-normalBias={0.02} />
      <directionalLight position={[2, 3, 6]} intensity={s.night ? 1.6 : 1.0} color={s.night ? '#8aa6d8' : '#ffe8c8'} />
    </>
  );
};
const ACT = [["wide", "speed", ""], ["fear", "", ""], ["squint", "x", ""], ["sad", "", ""], ["sad", "", "sweat"], ["pain", "x", "sweat"], ["fear", "alarm", ""], ["shout", "", ""], ["squint", "tag:1 FLARE", ""], ["fear", "", ""]];
export const Ocean: React.FC = () => <Episode act={ACT} tl={tl} audio="ocean.wav" thought={thought} shot={shot} world={world} />;
