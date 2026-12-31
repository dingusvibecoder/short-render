exec(open('common.py', encoding='utf8').read())
ice = noisy(mat('ice', (0.55, 0.72, 0.82), 0.09, coat=0.6), (0.36, 0.56, 0.7), (0.78, 0.86, 0.9), 0.9, 10, 1.6, bump=0.04)
snow = noisy(mat('snow', (0.85, 0.87, 0.9), 0.7), (0.72, 0.76, 0.82), (0.9, 0.91, 0.93), 4, 8, bump=0.3)
deep = mat('deep', (0.004, 0.03, 0.045), 0.03, coat=0.5); crk = mat('crack', (0.02, 0.07, 0.1), 0.3)
red = mat('redx', (0.8, 0.02, 0.02), 0.35, emit=(0.8, 0.02, 0.02), strength=1.5); green = mat('go', (0.02, 0.6, 0.12), 0.35, emit=(0.02, 0.6, 0.12), strength=1.4)
blanket = noisy(mat('blanket', (0.6, 0.12, 0.02), 0.95, sheen=0.8), (0.45, 0.08, 0.01), (0.7, 0.18, 0.03), 30, 5, bump=0.4)
# the lake: a sheet of ice with a ragged hole in the middle
def radius(a): return 0.62 + 0.09*math.sin(a*3 + 1) + 0.06*math.sin(a*7) + 0.03*math.sin(a*13)
v_, f_ = [], []; SEG = 96
RINGS = [1.0, 1.12, 1.4, 1.9, 2.8, 4.5, 8, 14, 45]
for k, m_ in enumerate(RINGS):
    for i in range(SEG):
        a = i/SEG*math.tau; r = radius(a)*m_ if k < 3 else m_
        v_.append((r*math.cos(a), r*math.sin(a), 0))
for k in range(len(RINGS)-1):
    for i in range(SEG):
        a = k*SEG+i; b_ = k*SEG+(i+1) % SEG; f_.append((a, a+SEG, b_+SEG, b_))
sheet = mesh('ice', v_, f_, ice); sd = sheet.modifiers.new('t', 'SOLIDIFY'); sd.thickness = 0.14; sd.offset = -1
LAKE = water('w', 2.2, -0.09, (0.004, 0.035, 0.05), 0.016, 90)
LAKE.data.materials[0] = deep
box('under', (50, 50, 0.1), (0, 0, -2.5), deep)
COVER = cyl('cover', 0.74, 0.1, (0, 0, -0.053), ice, 64)   # the unbroken ice before he falls
def crack(path, w=0.012):
    obs = []
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        dx, dy = x1-x0, y1-y0; L = math.hypot(dx, dy)
        obs.append(box('cr', (L+w, w, 0.004), ((x0+x1)/2, (y0+y1)/2, 0.004), crk, rot=(0, 0, math.atan2(dy, dx))))
    return obs
CRACKS = []
for i in range(9):
    a = i/9*math.tau + rnd.uniform(-0.2, 0.2); p = [(0.1*math.cos(a), 0.1*math.sin(a))]
    for k in range(1, 6):
        a += rnd.uniform(-0.35, 0.35); p.append((p[-1][0] + 0.26*math.cos(a), p[-1][1] + 0.26*math.sin(a)))
    CRACKS.append(crack(p, 0.014))
CHUNKS = [box('chunk', (rnd.uniform(0.1, 0.3), rnd.uniform(0.1, 0.26), 0.07), (0, 0, 0), ice, 0.02, (0, 0, rnd.random()*3)) for _ in range(11)]
CPOS = [(rnd.uniform(0.3, 0.55), i/11*math.tau) for i in range(11)]
DROPS = [ball('drop', (0, 0, 0), rnd.uniform(0.01, 0.035), glass, sub=2) for _ in range(80)]
DIRS = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(1.0, 2.8)) for _ in DROPS]
FLAKES = [ball('flake', (0, 0, 0), rnd.uniform(0.006, 0.016), snow, sub=1) for _ in range(380)]
FP = [(rnd.uniform(-5, 5), rnd.uniform(-4.5, 6), rnd.random()*4) for _ in FLAKES]
for k in range(130):
    x = rnd.uniform(-30, 30); y = rnd.uniform(15, 27); h_ = rnd.uniform(2, 5.5)
    cyl('pine', h_*0.26, h_, (x, y, h_/2), leaf, 10, r2=0.01); cyl('cap', h_*0.11, h_*0.42, (x, y, h_*0.8), snow, 10, r2=0.01)
for k in range(26):
    ball('bank', (rnd.uniform(-22, 22), rnd.uniform(12.5, 15), -0.2), rnd.uniform(0.8, 2.0), snow, (1.6, 1, 0.45), 3)
for k in range(70):
    a = rnd.random()*math.tau; r = rnd.uniform(2.2, 10)
    ball('drift', (r*math.cos(a), r*math.sin(a) + 1, -0.02), rnd.uniform(0.08, 0.35), snow, (1.5, 1, 0.22), 2)
def arrow(name, m):
    e = empty(name)
    child(box('shaft', (0.9, 0.16, 0.03), (-0.2, 0, 0), m, 0.01), e)
    child(mesh('tip', [(0.2, -0.25, 0), (0.62, 0, 0), (0.2, 0.25, 0)], [(0, 1, 2)], m), e)
    return e
GO = arrow('go', green)
CROSS = [box('x', (0.75, 0.03, 0.09), (0, 0, 0), red, 0.02, (0, a, 0)) for a in (math.radians(45), math.radians(-45))]
flame = mat('flame', (1.0, 0.35, 0.02), 0.5, emit=(1.0, 0.3, 0.02), strength=1.5); hot = mat('flame2', (1.0, 0.8, 0.15), 0.5, emit=(1.0, 0.6, 0.05), strength=2.2)
wood = noisy(mat('log', (0.12, 0.05, 0.02), 0.9), (0.06, 0.025, 0.01), (0.18, 0.08, 0.03), 14, 5, bump=0.5)
FIREAT = (0.85, 1.25)
FIRE = [cyl('log', 0.07, 0.62, (FIREAT[0], FIREAT[1], 0.07 + 0.02*(k % 2)), wood, 12, rot=(math.pi/2, 0, k*math.pi/3)) for k in range(3)]
FLAMES = [cyl('fl', r_, h_, (FIREAT[0] + dx, FIREAT[1] + dy, 0.1 + h_/2), m_, 9, r2=0.004) for r_, h_, dx, dy, m_ in
          [(0.14, 0.55, 0, 0, flame), (0.09, 0.38, 0.14, 0.03, flame), (0.09, 0.34, -0.13, -0.04, flame), (0.07, 0.36, 0.02, -0.12, hot)]]
glow = area('glow', (FIREAT[0], FIREAT[1] - 0.25, 0.55), 0.0, (1.0, 0.45, 0.12), 0.5, (1.4, 1.5, 0.9))
sky((0.16, 0.3, 0.55), (0.62, 0.72, 0.82), (0.7, 0.76, 0.82), 0.8)
sun((math.radians(55), math.radians(25), math.radians(20)), 2.4, (1.0, 0.93, 0.85))
area('face', (-0.6, -2.8, 1.8), 40, (1, 0.93, 0.85), 1.4, (0, 0, 0.6))
R = math.pi/2
def splash(a, z=-0.05, n=1.0):
    for o, (dx, dy, vz) in zip(DROPS, DIRS):
        q = a - abs(dy)*0.08
        if 0 < q < 0.9:
            p = (dx*(0.35 + q*0.8*n), dy*(0.3 + q*0.6*n), z + vz*q*n - 3.6*q*q)
            if p[2] > z - 0.05: o.hide_render = False; o.location = p
def state(f):
    t, shot, u, since = shot_at(f)
    for o in DROPS + CHUNKS + CROSS + FIRE + FLAMES + [x for c_ in CRACKS for x in c_]: o.hide_render = True
    for c_ in GO.children: c_.hide_render = True
    COVER.hide_render = True; wave_(LAKE, t)
    for o, (x, y, p) in zip(FLAKES, FP):
        z = 3.6 - ((t*0.55 + p) % 3.6); o.location = (x + math.sin(t + p*3)*0.12, y, z)
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); P = {}; root = Vector((0, 0, 0)); rot = [0, 0, 0]
    broken = shot != 'crack' or since > 1.55
    if broken:
        for k, (o, (r, a)) in enumerate(zip(CHUNKS, CPOS)):
            o.hide_render = shot in ('slide', 'arms') and math.sin(a) < 0.2
            o.location = (r*math.cos(a), r*math.sin(a), -0.085 + math.sin(t*2 + k)*0.012)
    if shot == 'crack':
        walk = 1 - smooth(0.5, 0.75, since); root = Vector((0, 0.9*walk, 0)); sw = math.sin(since*9)*0.35*walk
        P = dict(thigh_l=[(X, -sw)], thigh_r=[(X, sw)], upperarm_l=[(Y, 0.66), (X, sw)], upperarm_r=[(Y, -0.66), (X, -sw)])
        for k, c_ in enumerate(CRACKS):
            for j, o in enumerate(c_): o.hide_render = not (since > 0.7 + j*0.16 + (k % 3)*0.07) or broken
        COVER.hide_render = broken
        if since > 0.8: P = dict(upperarm_l=[(Y, -0.2), (X, -0.3)], upperarm_r=[(Y, 0.2), (X, -0.3)], head=[(X, 0.45)]); v.update(wide=1.0, fear=1.0, open=0.4)
        if since > 1.55:
            d = smooth(1.55, 1.9, since); root = Vector((0, 0, -1.3*d)); P = dict(upperarm_l=[(Y, -0.9)], upperarm_r=[(Y, 0.9)], head=[(X, -0.25)]); v.update(open=0.7)
            splash(since - 1.62, n=1.25)
        cp, tg, mm = (1.9 - 0.5*u, -5.2 + 0.6*u, 2.4), (0, 0, 0.85), 45
        shk = 0.03 if 1.55 < since < 2.0 else 0
    elif shot == 'shock':
        root = Vector((0, 0, -1.34 + math.sin(t*5)*0.05)); calm = smooth(0.55, 0.8, u)
        P = dict(upperarm_l=[(Y, -0.1), (X, -1.2 + 0.4*math.sin(t*9)*(1-calm))], upperarm_r=[(Y, 0.1), (X, -1.2 - 0.4*math.sin(t*9)*(1-calm))], lowerarm_l=[(X, -0.5)], lowerarm_r=[(X, -0.5)], head=[(X, -0.2)])
        v.update(wide=0.55*(1 - calm), fear=1.0 - calm*0.7, open=(0.16 + 0.12*math.sin(t*11))*(1-calm) + 0.04)
        if calm < 0.5: splash((since*1.0) % 0.55, n=0.55)
        if u < 0.55: cp, tg, mm = (0.1, -2.1 + 0.3*u, 0.95), (0, 0, 0.22), 55
        else: cp, tg, mm = (1.3, -2.0, 0.75), (0, 0, 0.2), 60
        shk = 0.012*(1-calm)
    elif shot == 'turn':
        k = smooth(0.4, 1.8, since); root = Vector((0, 0, -1.34 + math.sin(t*4)*0.03)); rot = [0, 0, math.pi*k]
        P = dict(upperarm_l=[(Y, 0.0), (X, -1.2)], upperarm_r=[(Y, 0.0), (X, -1.2)], lowerarm_l=[(X, -0.4)], lowerarm_r=[(X, -0.4)])
        v.update(fear=0.4)
        for c_ in GO.children: c_.hide_render = False
        GO.location = (0, 1.55 + 0.08*math.sin(t*6), 0.03); GO.rotation_euler = (0, 0, R)
        cp, tg, mm, shk = (2.2 - 0.6*u, -3.6, 2.9), (0, 0.55, 0.0), 45, 0
    elif shot == 'arms':
        root = Vector((0, 0.2, -1.22 + 0.55*smooth(0.3, 1.0, u))); rot = [math.radians(14 + 34*smooth(0.3, 1.0, u)), 0, math.pi]
        P = dict(upperarm_l=[(Y, 0.2), (X, -1.55)], upperarm_r=[(Y, -0.2), (X, -1.55)], lowerarm_l=[(X, -0.2)], lowerarm_r=[(X, -0.2)], head=[(X, -0.4)],
                 thigh_l=[(X, 0.45*math.sin(t*10))], thigh_r=[(X, -0.45*math.sin(t*10))], calf_l=[(X, 0.3)], calf_r=[(X, 0.3)])
        v.update(angry=0.6, squint=0.4, open=0.2); splash((since*1.3) % 0.5, n=0.45)
        if u < 0.55: cp, tg, mm = (-3.0, -0.4, 1.25), (0, 0.45, 0.12), 50
        else: cp, tg, mm = (-2.4, 2.8, 1.7), (0, 0.95, 0.2), 42
        shk = 0
    elif shot == 'slide':
        k = smooth(0.2, 1.0, u); root = Vector((0, -0.25 + 1.9*k, -0.55*(1 - smooth(0.0, 0.3, u)) + 0.14)); rot = [-R, 0, 0]
        root = Vector((0, -0.55 + 2.4*k, 0.16 - 0.18*(1 - smooth(0.0, 0.25, u)))); rot = [R, 0, math.pi]
        P = dict(upperarm_l=[(Y, 0.25), (X, -2.6)], upperarm_r=[(Y, -0.25), (X, -2.6)], lowerarm_l=[(X, -0.3)], lowerarm_r=[(X, -0.3)], head=[(X, -0.5)],
                 thigh_l=[(X, 0.2*math.sin(t*9))], thigh_r=[(X, -0.2*math.sin(t*9))])
        v.update(squint=0.5, open=0.15)
        cp, tg, mm, shk = (-4.0, 0.4 + 2.4*k, 2.0), (0, 0.4 + 2.4*k, 0.15), 45, 0
    elif shot == 'roll':
        q = smooth(0.35, 1.0, u); spin = q*math.tau*2
        root = Vector((q*2.3, 2.3, 0.2)); rot = [R, 0, 0]
        P = dict(upperarm_l=[(Y, 0.72)], upperarm_r=[(Y, -0.72)])
        if u < 0.35:
            root = Vector((0, 1.6, 0)); rot = [0, 0, 0]; P = dict(upperarm_l=[(Y, 0.95)], upperarm_r=[(Y, -0.95)]); v.update(wide=0.6)
            for c_ in CROSS: c_.hide_render = False; c_.location = (0, 1.2, 2.25)
            cp, tg, mm = (0.3, -3.4, 2.2), (0, 1.6, 1.35), 45
        else:
            ARM.rotation_mode = 'XYZ'; cp, tg, mm = (1.2 + q, -2.6, 2.9), (0.4 + q*1.4, 1.6, 0.15), 45
        shk = 0
    else:
        root = Vector((1.45, 1.6, 0)); rot = [0, 0, -1.0]
        # hands held out to the fire, shivering a little
        sh = 0.05*math.sin(t*23)*(1 - smooth(1.0, 2.5, since))
        P = dict(upperarm_l=[(Y, 0.82), (X, -0.75 + sh)], upperarm_r=[(Y, -0.82), (X, -0.75 - sh)], lowerarm_l=[(X, -0.2)], lowerarm_r=[(X, -0.2)], head=[(X, 0.12)], spine_01=[(X, 0.12)])
        v.update(open=0.08 + 0.1*abs(math.sin(t*9)))
        for o in FIRE + FLAMES: o.hide_render = False
        for k, o in enumerate(FLAMES): o.scale = (1, 1, 1 + 0.18*math.sin(t*13 + k*2) + 0.1*math.sin(t*29 + k))
        cp, tg, mm, shk = (0.0 - 0.3*u, -3.3 + 0.6*u, 1.7), (1.15, 1.45, 0.85), 50, 0
    body(t, root, tuple(rot), **P)
    if shot == 'roll' and u >= 0.35:
        # roll around his own long axis (it points along -y while he lies)
        ARM.rotation_mode = 'QUATERNION'
        ARM.rotation_quaternion = Quaternion(Y, spin) @ Quaternion(X, R)
        axis = Vector((q*2.3, 2.3, 0.2)); ARM.location = axis
    else:
        ARM.rotation_mode = 'XYZ'
    glow.data.energy = 28 + 8*math.sin(t*17) if shot not in ('crack', 'shock', 'turn', 'arms', 'slide', 'roll') else 0.0
    face(**v)
    shoot(cp, tg, mm, 4.5, shk, t)
run(state)
