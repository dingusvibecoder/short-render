exec(open('common.py', encoding='utf8').read())
fur = noisy(mat('fur', (0.1, 0.045, 0.018), 0.85, sheen=0.6), (0.055, 0.025, 0.01), (0.17, 0.085, 0.032), 38, 9, 0.4, bump=1.0)
snout = noisy(mat('snout', (0.2, 0.12, 0.06), 0.7), (0.16, 0.09, 0.045), (0.27, 0.17, 0.09), 60, 6, bump=0.5)
soil = noisy(mat('soil', (0.08, 0.06, 0.03), 0.95), (0.04, 0.03, 0.015), (0.14, 0.11, 0.05), 3, 12, 1.0, bump=0.5)
grass = mat('grass', (0.07, 0.17, 0.03), 0.6); rock = noisy(mat('rock', (0.2, 0.2, 0.19), 0.8), (0.11, 0.11, 0.1), (0.28, 0.27, 0.25), 5, 10, bump=0.6)
red = mat('redx', (0.8, 0.02, 0.02), 0.35, emit=(0.8, 0.02, 0.02), strength=1.5); orange = mat('spray', (1.0, 0.35, 0.02), 0.6, emit=(1.0, 0.3, 0.02), strength=0.45, trans=0.7)
lumps = bpy.data.textures.new('fl', 'CLOUDS'); lumps.noise_scale = 0.07
def blob(name, parts, m, voxel=0.035, rough=0.035):
    """parts: (x, y, z, rx, ry, rz) ellipsoids melted into one furry shape"""
    bm = bmesh.new()
    for x, y, z, a, b_, c_ in parts:
        g = bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0)
        for v in g['verts']: v.co = Vector((v.co.x*a + x, v.co.y*b_ + y, v.co.z*c_ + z))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = link(bpy.data.objects.new(name, me))
    r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel; r.use_smooth_shade = True
    if rough:
        d = o.modifiers.new('d', 'DISPLACE'); d.texture = lumps; d.strength = rough; d.mid_level = 0.5
    return o
BEAR = empty('bear')
def b(o): return child(o, BEAR)
b(blob('torso', [(-0.35, 0, 0.82, 0.55, 0.4, 0.45), (0.15, 0, 0.9, 0.5, 0.42, 0.48), (0.32, 0, 1.16, 0.28, 0.3, 0.25), (-0.75, 0, 0.84, 0.3, 0.33, 0.36), (0.55, 0, 0.93, 0.3, 0.28, 0.3), (-1.0, 0, 0.98, 0.1, 0.09, 0.09)], fur))
HEAD = b(empty('bhead', (0.82, 0, 1.0)))
def h(o): return child(o, HEAD)
h(blob('skull', [(0.1, 0, 0.02, 0.26, 0.26, 0.25), (-0.08, 0, -0.02, 0.22, 0.24, 0.25)], fur, 0.025, 0.02))
h(blob('muzzle', [(0.3, 0, -0.06, 0.16, 0.12, 0.1), (0.4, 0, -0.06, 0.09, 0.085, 0.075)], snout, 0.014, 0.008))
for y in (-0.19, 0.19):
    h(blob('ear', [(0.02, y, 0.25, 0.045, 0.085, 0.085)], fur, 0.015, 0.012))
    h(ball('eye', (0.31, y*0.55, 0.05), 0.03, lens, sub=3))
h(ball('nose', (0.485, 0, -0.035), 0.045, black, (0.8, 1.1, 0.8), 3))
JAW = h(empty('jaw', (0.12, 0, -0.13)))
child(blob('jawm', [(0.14, 0, -0.03, 0.17, 0.09, 0.045)], snout, 0.012, 0.005), JAW)
for y in (-0.055, 0.055):
    h(cyl('fang', 0.014, 0.07, (0.39, y, -0.15), white, 8, r2=0.001, rot=(math.pi, 0, 0)))
LEGS = []
for x, y, ph in ((0.42, -0.27, 0.0), (0.42, 0.27, 2.6), (-0.66, -0.27, 3.4), (-0.66, 0.27, 0.8)):
    e = b(empty('hip', (x, y, 0.82)))
    child(blob('leg', [(0, 0, -0.1, 0.19, 0.16, 0.3), (0.0, 0, -0.42, 0.13, 0.12, 0.26), (0.03, 0, -0.62, 0.12, 0.12, 0.16), (0.1, 0, -0.74, 0.18, 0.13, 0.08)], fur, 0.028, 0.025), e)
    for k in (-1, 0, 1): child(cyl('claw', 0.016, 0.09, (0.28, k*0.06, -0.77), black, 8, r2=0.001, rot=(0, math.radians(100), 0)), e)
    LEGS.append((e, ph))
# forest
box('ground', (60, 60, 0.2), (0, 10, -0.1), soil)
def pine(x, y, h_):
    cyl('trunk', 0.04*h_, h_*0.4, (x, y, h_*0.2), darkwood, 10)
    for k in range(4):
        cyl('crown', h_*(0.23 - k*0.04), h_*0.3, (x, y, h_*(0.34 + k*0.18)), leaf, 14, r2=0.01)
for k in range(110):
    x = rnd.uniform(-22, 22); y = rnd.uniform(5, 24) if k % 4 else rnd.uniform(3.5, 8)
    pine(x, y, rnd.uniform(2.5, 6.5))
for x in (-7.5, 7.0, -10, 9.5): pine(x, rnd.uniform(3, 4.5), rnd.uniform(4, 6))
for k in range(30):
    ball('rock', (rnd.uniform(-7, 7), rnd.uniform(-1.5, 4), 0), rnd.uniform(0.06, 0.28), rock, (1.3, 1, 0.6), 2)
tuft = bmesh.new()
for k in range(11):
    a = rnd.random()*6.28; g = bmesh.ops.create_cone(tuft, cap_ends=False, segments=3, radius1=0.012, radius2=0, depth=0.18)
    for v in g['verts']: v.co = Vector((v.co.x + math.cos(a)*(0.02 + (v.co.z+0.09)*0.5), v.co.y + math.sin(a)*(0.02 + (v.co.z+0.09)*0.5), v.co.z + 0.09))
tm = bpy.data.meshes.new('tuft'); tuft.to_mesh(tm); tuft.free(); tm.materials.append(grass)
for k in range(520):
    o = link(bpy.data.objects.new('g', tm)); o.location = (rnd.uniform(-9, 9), rnd.uniform(-3, 9), 0); s_ = rnd.uniform(0.6, 1.5); o.scale = (s_, s_, s_); o.rotation_euler.z = rnd.random()*6.28
CAN = [cyl('can', 0.045, 0.2, (0, 0, 0), red, 20, bevel=0.01), cyl('cap', 0.025, 0.05, (0, 0, 0), black, 12)]
SPRAY = [ball('puff', (0, 0, 0), 1.0, orange, sub=2) for _ in range(520)]
SPV = [(rnd.random(), rnd.uniform(-1, 1), rnd.uniform(-1, 1)) for _ in SPRAY]
CROSS = [box('x', (0.9, 0.03, 0.11), (0, 0, 0), red, 0.02, (0, a, 0)) for a in (math.radians(45), math.radians(-45))]
sky((0.1, 0.25, 0.55), (0.55, 0.68, 0.75), (0.45, 0.5, 0.42), 0.85)
sun((math.radians(50), math.radians(-28), math.radians(-20)), 3.6, (1.0, 0.9, 0.75))
area('face', (-0.5, -3.0, 2.2), 55, (1, 0.93, 0.85), 1.5, (0, 0, 1.0))
def gait(t, amp, speed, lift=0.0):
    for e, ph in LEGS: e.rotation_euler = (0, amp*math.sin(t*speed + ph), 0)
    BEAR.location.z = abs(math.sin(t*speed))*lift
R = math.pi/2
def hand(side):
    bpy.context.view_layer.update(); pb = ARM.pose.bones['hand_' + side]; return ARM.matrix_world @ pb.head
def state(f):
    t, shot, u, since = shot_at(f)
    for o in CAN + SPRAY + CROSS: o.hide_render = True
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); P = {}; root = Vector((1.3, 0, 0)); rot = [0, 0, -R]
    BEAR.rotation_euler = (0, 0, 0); HEAD.rotation_euler = (0, 0.08*math.sin(t*2), 0); JAW.rotation_euler = (0, 0.05, 0); gait(t, 0.0, 0)
    BEAR.location = (-1.6, 0, 0)
    if shot == 'meet':
        x = -7.0 + 5.6*u; BEAR.location.x = x; gait(t, 0.55, 14, 0.14); JAW.rotation_euler = (0, 0.45, 0)
        v.update(wide=1.0, fear=1.0, open=0.5); P = dict(upperarm_l=[(Y, 0.3), (X, -0.5)], upperarm_r=[(Y, -0.3), (X, -0.5)], lowerarm_l=[(X, -1.2)], lowerarm_r=[(X, -1.2)])
        BEAR.location.z = abs(math.sin(t*14))*0.14
        if u < 0.5: shoot((3.4, -2.6, 1.9), (-1.5, 0, 0.9), 45, 4, 0.02, t)
        else: shoot((x + 3.0, -1.6, 0.75), (x + 0.6, 0, 1.0), 50, 3, 0.03, t)
    elif shot == 'run':
        k = since*1.5; root = Vector((1.3 + k, 0, abs(math.sin(since*11))*0.07)); rot = [0, 0, R]
        sw = math.sin(since*11)*0.8
        P = dict(upperarm_l=[(Y, 0.66), (X, sw)], upperarm_r=[(Y, -0.66), (X, -sw)], lowerarm_l=[(X, -1.3)], lowerarm_r=[(X, -1.3)], thigh_l=[(X, -sw)], thigh_r=[(X, sw)], calf_l=[(X, max(0, sw)*1.4)], calf_r=[(X, max(0, -sw)*1.4)])
        BEAR.location.x = -2.6 + since*2.3; gait(t, 0.65, 15, 0.16); JAW.rotation_euler = (0, 0.4, 0); v.update(fear=1.0, wide=0.8, open=0.4)
        cx = root.x - 0.8
        shoot((cx + 0.3, -6.2, 1.7), (cx, 0, 1.0), 45, 5, 0.01, t)
        if u > 0.45:
            for c_ in CROSS: c_.hide_render = False; c_.location = (cx, -1.2, 1.7); c_.scale = (1, 1, 1)
    elif shot == 'stand':
        x = -4.6 + 3.0*smooth(0, 1.4, since); BEAR.location.x = x; walk = 1 - smooth(1.0, 1.4, since); gait(t, 0.35*walk, 9, 0.03*walk)
        P = dict(upperarm_l=[(Y, 0.1), (X, -0.25)], upperarm_r=[(Y, -0.1), (X, -0.25)], lowerarm_l=[(X, -0.5)], lowerarm_r=[(X, -0.5)])
        v.update(angry=0.3, open=0.12 + 0.1*abs(math.sin(t*9))); HEAD.rotation_euler = (0, 0.1*math.sin(t*1.7), 0.15*math.sin(t*2.3))
        if u < 0.55: shoot((-0.2, -6.0 + u, 1.5), (-0.1, 0, 1.05), 45, 5, t=t)
        else: shoot((-0.3, -1.7, 1.7), (1.25, 0, 1.5), 55, 3, t=t)
    elif shot == 'spray':
        x = -3.2 + 1.3*smooth(0, 1.2, since)
        BEAR.location.x = x - 1.4*smooth(0.75, 1.0, u); gait(t, 0.4, 11, 0.05); HEAD.rotation_euler = (0, 0.2*smooth(0.6, 0.7, u), 0.35*math.sin(t*15)*smooth(0.65, 0.75, u))
        P = dict(upperarm_l=[(Y, 0.6), (X, -1.15)], upperarm_r=[(Y, -0.6), (X, -1.15)], lowerarm_l=[(X, -0.5)], lowerarm_r=[(X, -0.5)])
        v.update(angry=0.6, squint=0.4)
    elif shot == 'down':
        k = smooth(0.5, 1.3, since); root = Vector((1.3 + 0.2*k, 0, 0.2*k)); rot = [R*k, 0, -R]
        BEAR.location.x = -4.0 + 3.4*smooth(0.0, 0.75, since); run_ = 1 - smooth(0.6, 0.9, since); gait(t, 0.6*run_, 14, 0.12*run_); JAW.rotation_euler = (0, 0.45, 0)
        P = dict(upperarm_l=[(Y, 0.4), (X, -2.3*k)], upperarm_r=[(Y, -0.4), (X, -2.3*k)], lowerarm_l=[(X, -0.9)], lowerarm_r=[(X, -0.9)]); v.update(fear=1.0, squint=0.7)
        if u < 0.5: shoot((0.2, -5.6, 2.2), (-0.3, 0, 0.75), 45, 5, 0.04 if 0.7 < since < 1.2 else 0, t)
        else: shoot((-1.0, -2.6, 2.6), (0.2, 0, 0.25), 45, 4, t=t)
    elif shot == 'neck':
        root = Vector((1.5, 0, 0.2)); rot = [R, 0, -R]; sp = smooth(0.55, 0.75, u)
        P = dict(upperarm_l=[(Y, -2.26), (X, -0.15), (Z, -1.12)], upperarm_r=[(Y, 2.26), (X, -0.15), (Z, 1.12)], lowerarm_l=[(X, -2.31), (Y, -0.92), (Z, 1.98)], lowerarm_r=[(X, -2.31), (Y, 0.92), (Z, -1.98)],
                 thigh_l=[(Y, -0.33*sp)], thigh_r=[(Y, 0.33*sp)], head=[(X, 0)])
        v.update(blink=1.0); BEAR.location = (-0.35, 1.05, 0); HEAD.rotation_euler = (0, 0.55 + 0.12*math.sin(t*5), -0.3); BEAR.rotation_euler = (0, 0, -0.25)
        if u < 0.55: shoot((0.3, -1.1, 2.7), (0.1, 0.0, 0.2), 52, 4, t=t)
        else: shoot((-1.4 - 0.3*u, -2.5, 2.8), (0.45, 0.1, 0.2), 48, 5, t=t)
    else:
        root = Vector((1.5, 0, 0.2)); rot = [R, 0, -R]
        P = dict(upperarm_l=[(Y, -2.26), (X, -0.15), (Z, -1.12)], upperarm_r=[(Y, 2.26), (X, -0.15), (Z, 1.12)], lowerarm_l=[(X, -2.31), (Y, -0.92), (Z, 1.98)], lowerarm_r=[(X, -2.31), (Y, 0.92), (Z, -1.98)], thigh_l=[(Y, -0.33)], thigh_r=[(Y, 0.33)], head=[(X, 0)])
        v.update(blink=1.0 if u < 0.6 else 0.0)
        BEAR.location = (-0.6 - 4.2*smooth(0.05, 0.75, u), 0.9 + 1.5*u, 0); BEAR.rotation_euler = (0, 0, math.radians(165)); gait(t, 0.35, 8, 0.03)
        shoot((1.4 - 0.5*u, -3.8, 2.3), (-0.1, 0.2, 0.4), 40, 5, t=t)
    body(t, root, tuple(rot), **P); face(**v)
    if shot == 'spray':
        p = (hand('l') + hand('r'))/2 + Vector((-0.1, 0, 0.02))
        for o, dz in zip(CAN, (0, 0.12)): o.hide_render = False; o.location = p + Vector((0, 0, dz))
        if u > 0.4:
            start = p + Vector((-0.05, 0, 0.14))
            for o, (ph, a, b_) in zip(SPRAY, SPV):
                q = (t*2.2 + ph) % 1.0; L = 2.4*smooth(0.4, 0.55, u)
                o.hide_render = False; o.location = start + Vector((-q*L, a*q*0.45, b_*q*0.3 - q*0.55)); s_ = 0.004 + 0.022*q; o.scale = (s_, s_, s_)
        if u < 0.55: shoot((-0.3, -5.8, 1.6), (-0.4, 0, 1.05), 45, 5, t=t)
        else: shoot((1.9, -1.9, 1.85), (-1.2, 0, 1.0), 45, 3, 0.012, t)
run(state)
