exec(open('common.py', encoding='utf8').read())
dirt = mat('dirt', (0.5, 0.33, 0.16), 0.95); noisy(dirt, (0.42, 0.27, 0.12), (0.62, 0.43, 0.22), 6, bump=0.3)
mud = mat('mudq', (0.2, 0.115, 0.045), 0.22, coat=0.5); red = mat('redx', (0.8, 0.02, 0.02), 0.35, emit=(0.8, 0.02, 0.02), strength=1.6)
bag = mat('bag', (0.05, 0.2, 0.12), 0.7); line = mat('lineq', (1, 0.75, 0.05), 0.4, emit=(1, 0.7, 0.05), strength=1.6); bark = mat('bark', (0.16, 0.09, 0.04), 0.9)
box('ground', (60, 60, 3.0), (0, 0, -1.5), dirt)
cyl('pit', 1.75, 0.05, (0, 0, 0.0), mud, seg=64, bevel=0.02)
for k in range(46):
    a = k/46*6.283; ball('rim', (1.8*math.cos(a), 1.8*math.sin(a), 0.0), rnd.uniform(0.07, 0.17), dirt, (1.4, 1.2, 0.5), sub=2)
for k in range(34):
    a = rnd.uniform(0.15, 2.99); d = rnd.uniform(6, 15); x, y = d*math.cos(a), d*math.sin(a); h = rnd.uniform(2.5, 5)
    cyl('trunk', 0.12, h, (x, y, h/2), bark, 10); ball('crown', (x, y, h), rnd.uniform(0.9, 1.6), leaf, (1, 1, 0.8), sub=3)
for k in range(150):
    a = rnd.uniform(0, 6.283); d = rnd.uniform(2.2, 9); h = rnd.uniform(0.12, 0.35)
    if d*math.sin(a) > -1.6: cyl('grass', 0.02, h, (d*math.cos(a), d*math.sin(a), h/2), leaf, 5, rot=(rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), 0), r2=0.002)
RING = [torus('ring', 0.5, 0.018, (0, 0, 0.03), mud, sq=(1, 1, 0.6)) for _ in range(4)]
BUB = [ball('bub', (0, 0, 0), 0.07, mud, sub=3) for _ in range(12)]
BP = [(rnd.uniform(-0.9, 0.9), rnd.uniform(-0.9, 0.5), rnd.random()) for _ in BUB]
CROSS = [box('x', (0.8, 0.03, 0.11), (0, 0, 0), red, 0.02, (0, a, 0)) for a in (math.radians(45), math.radians(-45))]
WAIST = torus('waist', 0.42, 0.022, (0, 0, 0.06), line)
PACK = box('pack', (0.36, 0.2, 0.46), (0, 0.2, 1.2), bag, 0.07, seg=4)
sky((0.1, 0.24, 0.5), (0.5, 0.64, 0.74), (0.72, 0.74, 0.68), 0.95); sun((math.radians(46), math.radians(-24), math.radians(-20)), 3.6)
def state(f):
    t, shot, u, since = shot_at(f)
    for o in CROSS + [WAIST]: o.hide_render = True
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); P = {}; rot = (0, 0, 0); root = (0, 0, 0); s = math.sin
    PACK.hide_render = False; pk = None
    if shot == 'step':
        k = 1; d = 1.0; root = (0.03*s(t*14), -0.1, -0.35 - 0.3*u); rot = (0.06*s(t*11), 0.09*s(t*9), 0)
        q = s(since*8)*(1-k); P = dict(thigh_l=[(X, -0.6*q - 0.15)], thigh_r=[(X, 0.6*q)], upperarm_l=[(Y, 0.2), (X, -1.9 + 0.5*s(t*10))], upperarm_r=[(Y, -0.2), (X, -1.9 - 0.5*s(t*10))], head=[(X, 0.1)])
        v.update(wide=d, fear=d, open=0.6*d)
        if u < 0.5: shoot((0.5, -2.7, 1.5), (0, 0, 0.95), 44, 4, 0.01, t)
        else: shoot((-1.4, -4.2, 1.5), (0, 0, 0.7), 42, 5, t=t)
    elif shot == 'panic':
        root = (0.05*s(t*17), -0.1, -0.6 - 0.4*u); rot = (0.08*s(t*13), 0.12*s(t*11), 0)
        P = dict(upperarm_l=[(Y, 0.2), (X, -1.5 + 1.0*s(t*12))], upperarm_r=[(Y, -0.2), (X, -1.5 - 1.0*s(t*12))], head=[(Z, 0.5*s(t*6))])
        v.update(wide=1.0, fear=1.0, open=0.7 + 0.3*s(t*9))
        if u < 0.55: shoot((1.0, -3.3, 1.5), (0, 0, 0.6), 46, 4, 0.01, t)
        else:
            for c in CROSS: c.hide_render = False; c.location = (0, -0.5, 1.28); c.scale = [1.2 - 0.4*smooth(0.55, 0.65, u)]*3
            shoot((-0.9, -3.0, 1.1), (0, 0, 0.7), 46, 4, 0.01, t)
    elif shot == 'stop':
        root = (0, -0.1, -1.0); P = dict(upperarm_l=[(Y, -0.1), (X, -0.3)], upperarm_r=[(Y, 0.1), (X, -0.3)], head=[(X, 0.4 - 0.4*smooth(1.5, 2.2, since)), (Z, 0.3*s(since*1.6))])
        k = smooth(1.6, 2.1, since); WAIST.hide_render = k < 0.05; WAIST.scale = [2.2 - 1.2*k]*2 + [1]; v.update(wide=0.3)
        if u < 0.5: shoot((-1.8, -3.6, 1.4), (0, 0, 0.5), 46, 4, t=t)
        else: shoot((0.7, -2.5, 1.5), (0, 0, 0.35), 45, 3, t=t)
    elif shot == 'lean':
        d = smooth(0.1, 0.7, since); k = smooth(0.8, 2.3, since); pk = (0.5 + 1.1*d, 0.3, 1.15*(1-d) + 0.25 + 0.9*s(d*math.pi)*0.5)
        rot = (-1.25*k, 0, 0); root = (0, -0.1 - 0.75*k, -1.0 + 0.72*k)
        P = dict(upperarm_l=[(Y, 0.66 - 1.1*k)], upperarm_r=[(Y, -0.66 + 1.1*k)]); v.update(squint=0.3)
        shoot((2.7 - 0.5*u, -3.4, 1.9), (0, 0.2, 0.4), 42, 5, t=t)
    elif shot == 'wiggle':
        pk = (1.6, 0.3, 0.25); k = smooth(0.2, 3.2, since); rot = (-1.25 - 0.25*k, 0, 0); root = (0, -0.85, -0.28 + 0.34*k)
        P = dict(upperarm_l=[(Y, -0.44)], upperarm_r=[(Y, 0.44)], thigh_l=[(X, -0.35*k + 0.14*s(t*5))], thigh_r=[(X, -0.3*k - 0.14*s(t*5))], calf_l=[(X, 0.35 + 0.2*s(t*5))], calf_r=[(X, 0.35 - 0.2*s(t*5))]); v.update(squint=0.2)
        if u < 0.5: shoot((1.7, -3.5, 1.7), (0, -0.4, 0.15), 44, 4, t=t)
        else: shoot((-2.3, -2.2, 2.3), (0, -0.1, 0.1), 42, 4, t=t)
    else:
        pk = (1.6, 0.3, 0.25); k = smooth(0.1, 1.7, since)
        if u < 0.55:
            a = k*2*math.pi; rot = (-1.5, 0, 0); root = (-2.9*k, -0.85, 0.16 + 0.1*abs(s(a))); ARM.rotation_mode = 'XYZ'; rot = (-1.55, a, 0)
            P = dict(upperarm_l=[(Y, 0.66)], upperarm_r=[(Y, -0.66)]); shoot((root[0]*0.8, -4.8, 2.7), (root[0]*0.95 - 0.1, 0, 0.2), 38, 5, t=t)
        else:
            root = (-2.9, -0.3, 0); P = dict(head=[(Z, -0.25)], upperarm_l=[(Y, 0.5), (X, -0.5)], lowerarm_l=[(X, -1.3)]); v.update(open=0.15)
            shoot((-2.3, -3.6, 1.6), (-2.5, 0, 1.15), 45, 3.5, t=t)
    for i, r in enumerate(RING):
        q = (t*0.5 + i/4) % 1; r.hide_render = shot in ('stop', 'out') and q > 0; r.scale = (0.6 + q*2.2, 0.6 + q*2.2, 1 - q); r.location = (root[0], root[1] + 0.05, 0.03)
    for b, (x, y, p) in zip(BUB, BP):
        q = (t*0.9 + p) % 1; b.location = (x, y, 0.0 + q*0.03); b.scale = [max(0.01, s(q*math.pi))]*3; b.hide_render = shot == 'out'
    body(t, root, rot, **P); face(**v)
    if pk: PACK.location = pk; PACK.rotation_euler = (0.3, 0, 0.4)
    else:
        PACK.location = (root[0], root[1] + 0.19, root[2] + 1.2); PACK.rotation_euler = rot
run(state)
