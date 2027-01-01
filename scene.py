exec(open('common.py', encoding='utf8').read())
grass = mat('grassq', (0.06, 0.13, 0.03), 0.95); noisy(grass, (0.035, 0.085, 0.02), (0.11, 0.19, 0.05), 3, bump=0.3); bark = mat('bark', (0.12, 0.07, 0.035), 0.9)
glow = mat('glow', (0.75, 0.85, 1), 0.3, emit=(0.72, 0.84, 1), strength=26); red = mat('redx', (0.8, 0.02, 0.02), 0.35, emit=(0.8, 0.02, 0.02), strength=1.6)
rain = mat('rain', (0.6, 0.7, 0.85), 0.2, emit=(0.5, 0.6, 0.75), strength=0.35); shock = mat('shock', (1, 0.85, 0.1), 0.3, emit=(1, 0.8, 0.1), strength=5)
paint = mat('paint', (0.02, 0.16, 0.5), 0.2, 0.5, coat=1.0); tyre = mat('tyre', (0.015, 0.015, 0.016), 0.7); pane = mat('pane', (0.75, 0.85, 0.9), 0.02, trans=0.95)
box('ground', (90, 90, 1), (0, 0, -0.5), grass)
for k in range(420):
    x, y, h = rnd.uniform(-7, 7), rnd.uniform(-2.5, 11), rnd.uniform(0.08, 0.26)
    cyl('blade', 0.018, h, (x, y, h/2), leaf, 5, rot=(rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), 0), r2=0.002)
for k in range(40): ball('hill', (rnd.uniform(-40, 40), rnd.uniform(28, 40), 0), rnd.uniform(2, 5), leaf, (1.6, 1, 0.6), sub=3)
TX, TY = -3.0, 3.2
cyl('trunk', 0.3, 3.0, (TX, TY, 1.5), bark, 14, r2=0.2)
for dx, dy, dz, r in ((0, 0, 3.9, 1.35), (-.9, .1, 3.3, 1.0), (.95, 0, 3.4, 1.0), (0.1, -.7, 3.3, .95)): ball('crown', (TX+dx, TY+dy, dz), r, leaf, sub=3)
CAR = empty('car', (4.2, 2.2, 0))
def c(o): return child(o, CAR)
c(box('floor', (3.5, 1.55, 0.14), (0, 0, 0.3), tyre, 0.05)); c(box('hood', (1.15, 1.62, 0.5), (1.45, 0, 0.62), paint, 0.2, seg=5)); c(box('boot', (0.85, 1.62, 0.55), (-1.55, 0, 0.64), paint, 0.2, seg=5))
for y in (-0.77, 0.77): c(box('side', (2.0, 0.09, 0.55), (-0.1, y, 0.62), paint, 0.04))
c(box('roof', (1.55, 1.52, 0.1), (-0.3, 0, 1.6), paint, 0.05, seg=4))
for y in (-0.74, 0.74):
    c(box('ap', (0.09, 0.08, 0.94), (0.68, y, 1.24), paint, 0.02, (0, math.radians(-42), 0))); c(box('cp', (0.14, 0.08, 0.76), (-1.06, y, 1.24), paint, 0.03, (0, math.radians(14), 0)))
c(box('fg', (1.6, 0.012, 0.62), (-0.22, 0.74, 1.23), pane))
for x in (-1.25, 1.3):
    for y in (-0.8, 0.8): c(cyl('wh', 0.36, 0.24, (x, y, 0.36), tyre, rot=(math.pi/2, 0, 0), bevel=0.07)); c(cyl('rim', 0.2, 0.26, (x, y, 0.36), chrome, rot=(math.pi/2, 0, 0), bevel=0.02))
c(box('sb', (0.5, 0.55, 0.14), (-0.28, -0.3, 0.55), leather, 0.06)); c(box('sk', (0.14, 0.55, 0.75), (-0.6, -0.3, 0.95), leather, 0.07, (0, math.radians(-10), 0)))
def seg(a, b, r):
    a, b = Vector(a), Vector(b); o = cyl('seg', r, (b-a).length, (a+b)/2, glow, 8); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (b-a).to_track_quat('Z', 'Y'); return o
def bolt(x, y, z0, z1, n=11, r=0.045):
    P_ = [(x + (rnd.uniform(-.55, .55) if 0 < i < n else 0), y + (rnd.uniform(-.2, .2) if 0 < i < n else 0), z1 + (z0-z1)*i/n) for i in range(n+1)]
    S_ = [seg(P_[i], P_[i+1], r) for i in range(n)]
    for i in [j for j in (3, 5, 7) if j <= n]:
        q = P_[i]; d = rnd.choice((-1, 1)); m = (q[0]+d*rnd.uniform(.5, 1), q[1], q[2]-rnd.uniform(.5, .9)); S_ += [seg(q, m, r*.55), seg(m, (m[0]+d*.5, m[1], m[2]-.8), r*.35)]
    return S_
FAR = bolt(2.4, 16, 0, 15, 13, 0.09); BT = bolt(TX, TY, 4.9, 13); BJ = bolt(TX+.65, TY-.5, 0.9, 2.6, 5, 0.02); BG = bolt(1.9, 1.6, 0, 11); BC = bolt(3.9, 2.2, 1.66, 11)
ALLB = FAR + BT + BJ + BG + BC
SH = [torus('sh', 1, 0.02, (1.9, 1.6, 0.05), shock) for _ in range(4)]
ARC = [torus('arc', 1, 0.02, (4.1, 2.2, 1.0), shock, (math.pi/2, 0, 0)) for _ in range(2)]
RAIN = [cyl('rain', 0.006, 0.32, (0, 0, 0), rain, 5) for _ in range(330)]; RP = [(rnd.uniform(-5, 8), rnd.uniform(-3.5, 8), rnd.random()) for _ in RAIN]
CROSS = [box('x', (0.8, 0.03, 0.11), (0, 0, 0), red, 0.02, (0, a, 0)) for a in (math.radians(45), math.radians(-45))]
sky((0.018, 0.026, 0.05), (0.06, 0.085, 0.13), (0.15, 0.18, 0.22), 1.0)
bgn = S.world.node_tree.nodes['Background']
SUN = sun((math.radians(50), math.radians(18), math.radians(20)), 1.1, (0.7, 0.8, 1)); KEYL = area('key', (1, -5, 5), 260, (0.75, 0.85, 1), 4, (0, 0, 1)); KEYL = KEYL or bpy.data.objects.get('key')
SIT = dict(thigh_l=[(X, -1.5)], thigh_r=[(X, -1.5)], calf_l=[(X, 0.6)], calf_r=[(X, 0.6)])
def runp(t):
    q = math.sin(t*11); return dict(thigh_l=[(X, -0.25 + 0.75*q)], thigh_r=[(X, -0.25 - 0.75*q)], calf_l=[(X, 0.6 + 0.5*q)], calf_r=[(X, 0.6 - 0.5*q)], upperarm_l=[(Y, 0.55), (X, -0.7*q)], upperarm_r=[(Y, -0.55), (X, 0.7*q)], lowerarm_l=[(X, -1.3)], lowerarm_r=[(X, -1.3)])
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin
    for o in ALLB + CROSS + SH + ARC: o.hide_render = True
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); P = {}; rot = (0, 0, 0); root = (0, 0, 0); fl = 0.0; wet = shot != 'wait'
    def strike(B, t0, d=0.5):
        a = since - t0
        if 0 <= a < d and not (0.1 < a < 0.16):
            for o in B: o.hide_render = False
            return 1 - a/d
        return 0.0
    def cross(x, y, z, on):
        for c_ in CROSS: c_.hide_render = not on; c_.location = (x, y, z); c_.scale = [0.85]*3
    if shot == 'storm':
        fl = max(strike(FAR, 0.0, 0.6), strike(FAR, 1.9, 0.5)); P = dict(head=[(Z, 0.5*s(since*2)), (X, -0.25)], upperarm_l=[(Y, 0.3), (X, -0.5)], lowerarm_l=[(X, -1.0)])
        rot = (0, 0, 0.25); v.update(wide=1.0, fear=1.0, open=0.6)
        if u < 0.55: shoot((-0.9, -5.2, 1.0), (0.5, 2, 2.3), 34, 7, t=t)
        else: shoot((0.5, -2.3, 1.75), (0, 0, 1.5), 50, 3, t=t)
    elif shot == 'tree':
        k = smooth(0, 1.2, since); root = (0.6 - 2.65*k, 0.2 + 2.1*k, 0); rot = (0.12*(1-k), 0, -math.pi/2 - 0.6 if k < 0.97 else 0.3)
        if k < 0.97: P = runp(t)
        else: P = dict(upperarm_l=[(Y, 0.4), (X, -1.9)], upperarm_r=[(Y, -0.4), (X, -1.9)], lowerarm_l=[(X, -1.2)], lowerarm_r=[(X, -1.2)])
        fl = max(strike(BT, 1.72, 0.7), strike(BJ, 1.78, 0.6)); cross(TX+0.6, TY-1.6, 2.7, since > 2.3); v.update(wide=1.0, fear=1.0, open=0.7)
        shoot((0.2, -5.0, 1.5), (-1.9, 2.4, 2.1), 31, 7, 0.02*(0 < since-1.72 < 0.4), t)
    elif shot == 'flat':
        k = smooth(0, 0.6, since); rot = (-math.pi/2*k, 0, 0); root = (0, -0.9*k, 0.13*k); P = dict(upperarm_l=[(Y, 0.3)], upperarm_r=[(Y, -0.3)]); v.update(fear=1.0, wide=0.8)
        fl = strike(BG, 1.6, 0.6); a = since - 1.65
        for i, r in enumerate(SH):
            q = a*1.5 - i*0.28
            if 0 < q < 1.3: r.hide_render = False; r.scale = (0.2 + q*2.4, 0.2 + q*2.4, 1)
        cross(0, -0.3, 1.15, since > 2.2); shoot((-1.6, -4.8, 2.4), (0.6, 0.6, 0.6), 36, 6, 0.02*(0 < a < 0.4), t)
    elif shot == 'car':
        k = min(1, since/1.9); root = (-0.6 + 4.1*k, 0.1 + 0.9*k, 0); rot = (0, 0, math.pi/2 + 0.2); P = runp(t); v.update(fear=0.7, open=0.5)
        if since > 2.0: root = (3.92, 1.9, -0.33); rot = (0, 0, math.pi/2); P = dict(SIT, upperarm_l=[(Y, 0.66), (X, -0.5)], upperarm_r=[(Y, -0.72), (X, -0.5)], lowerarm_l=[(X, -1.1)], lowerarm_r=[(X, -1.1)])
        fl = strike(FAR, 0.9, 0.5)
        if since <= 2.0: shoot((2.0 + u, -6.0, 1.7), (1.9 + u, 1, 1.0), 36, 6, t=t)
        else: shoot((4.6, -1.4, 1.5), (4.0, 2, 1.1), 42, 4, t=t)
    elif shot == 'touch':
        root = (3.92, 1.9, -0.33); rot = (0, 0, math.pi/2); P = dict(SIT, upperarm_l=[(Y, 0.55), (X, -0.55)], upperarm_r=[(Y, -0.55), (X, -0.55)], lowerarm_l=[(X, -1.5)], lowerarm_r=[(X, -1.5)], head=[(Z, -0.5), (X, -0.1)])
        fl = strike(BC, 1.42, 0.8); a = since - 1.45
        for i, r in enumerate(ARC):
            if 0 < a < 1.6: r.hide_render = s(a*40 + i*2) < -0.3; r.location = (4.0, 1.38 + 1.6*i, 0.95); r.scale = (1.5, 0.95, 1)
        v.update(wide=1.0 if 0 < a < 1.2 else 0.3, fear=0.5)
        if u < 0.3: shoot((4.8, -1.3, 1.5), (4.0, 1.9, 1.1), 45, 3.5, t=t)
        else: shoot((3.0, -4.8, 1.5), (4.0, 2, 1.9), 34, 6, 0.02*(0 < a < 0.4), t)
    else:
        root = (2.2, 0.4, 0); rot = (0, 0, 0.1); P = dict(head=[(X, -0.3*smooth(0.3, 1, since))], upperarm_r=[(Y, -0.3), (X, -2.0*smooth(0.4, 1.0, since))], lowerarm_r=[(X, -0.9)]); v.update(squint=0.3, open=0.1)
        shoot((1.2, -4.3, 1.5), (2.5, 1, 1.35), 40, 5, t=t)
    for o, (x, y, p) in zip(RAIN, RP): o.hide_render = not wet; o.location = (x, y, 6*(1 - (t*1.5 + p) % 1))
    fl *= fl > 0; bgn.inputs['Strength'].default_value = (1.9 if wet else 3.4) + 5*fl; SUN.data.energy = (2.2 if wet else 3.4) + 5*fl; SUN.data.color = (0.7, 0.8, 1) if wet else (1, 0.9, 0.75)
    body(t, root, rot, **P); face(**v)
run(state)
