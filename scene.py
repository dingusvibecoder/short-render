exec(open('common.py', encoding='utf8').read())
paint = mat('paint', (0.55, 0.02, 0.015), 0.18, 0.55, coat=1.0); tyre = mat('tyre', (0.015, 0.015, 0.016), 0.7)
pane = mat('pane', (0.75, 0.85, 0.9), 0.02, trans=0.95); seat = leather; dash = mat('dash', (0.03, 0.03, 0.035), 0.45)
lamp = mat('lamp', (1, 0.9, 0.7), 0.1, emit=(1, 0.9, 0.7), strength=1.5); red = mat('redx', (0.8, 0.02, 0.02), 0.35, emit=(0.8, 0.02, 0.02), strength=1.5)
CAR = empty('car')
def c(o): return child(o, CAR)
c(box('floor', (3.5, 1.55, 0.14), (0, 0, 0.3), dash, 0.05))
c(box('hood', (1.15, 1.62, 0.5), (1.45, 0, 0.62), paint, 0.2, seg=5)); c(box('boot', (0.85, 1.62, 0.55), (-1.55, 0, 0.64), paint, 0.2, seg=5))
c(box('farside', (2.0, 0.09, 0.55), (-0.1, 0.77, 0.62), paint, 0.04))
DOOR = c(box('neardoor', (2.0, 0.09, 0.55), (-0.1, -0.77, 0.62), paint, 0.04))
HANDLE = c(box('handle', (0.18, 0.04, 0.045), (-0.55, -0.83, 0.74), chrome, 0.015))
c(box('roof', (1.55, 1.52, 0.1), (-0.3, 0, 1.6), paint, 0.05, seg=4))
for y in (-0.74, 0.74):
    c(box('apillar', (0.09, 0.08, 0.94), (0.68, y, 1.24), paint, 0.02, (0, math.radians(-42), 0)))
    c(box('cpillar', (0.14, 0.08, 0.76), (-1.06, y, 1.24), paint, 0.03, (0, math.radians(14), 0)))
c(box('bpillar', (0.08, 0.06, 0.7), (-0.2, 0.74, 1.23), paint, 0.02))
c(box('farglass', (1.6, 0.012, 0.62), (-0.22, 0.74, 1.23), pane))
GLASS = c(box('nearglass', (1.55, 0.012, 0.62), (-0.22, -0.75, 1.23), pane))
c(box('shield', (0.012, 1.45, 0.9), (0.66, 0, 1.25), pane, rot=(0, math.radians(-42), 0)))
for x in (-1.25, 1.3):
    for y in (-0.8, 0.8):
        c(cyl('wheel', 0.36, 0.24, (x, y, 0.36), tyre, rot=(math.pi/2, 0, 0), bevel=0.07)); c(cyl('rim', 0.2, 0.26, (x, y, 0.36), chrome, rot=(math.pi/2, 0, 0), bevel=0.02))
for y in (-0.55, 0.55):
    c(box('head', (0.04, 0.3, 0.13), (2.03, y, 0.7), lamp, 0.02)); c(box('tail', (0.04, 0.3, 0.12), (-1.98, y, 0.75), red, 0.02))
c(box('seatbase', (0.5, 0.55, 0.14), (-0.28, -0.3, 0.55), seat, 0.06)); c(box('seatback', (0.14, 0.55, 0.75), (-0.6, -0.3, 0.95), seat, 0.07, (0, math.radians(-10), 0)))
c(box('dashb', (0.3, 1.45, 0.25), (0.72, 0, 0.88), dash, 0.09))
c(torus('wheelst', 0.17, 0.025, (0.42, -0.3, 0.98), black, (0, math.radians(70), 0)))
BELT = c(box('belt', (0.05, 0.075, 0.72), (-0.34, -0.47, 0.98), black, 0.01, (math.radians(-32), 0, 0)))
BUCKLE = c(box('buckle', (0.1, 0.07, 0.05), (-0.22, -0.55, 0.66), chrome, 0.012))
# the lake
LAKE = water('lake', 40, 0.62, (0.035, 0.17, 0.2))
box('bed', (40, 40, 0.2), (0, 0, -3.5), mat('mud', (0.02, 0.05, 0.05), 0.9))
for k in range(46):
    x = rnd.uniform(-19, 19); y = rnd.uniform(9, 17); h = rnd.uniform(1.4, 3.2)
    cyl('tree', h*0.28, h, (x, y, 0.6+h/2), leaf, 10, r2=0.01)
box('shore', (44, 8, 0.6), (0, 14, 0.45), concrete, 0.2)
DROPS = [ball('drop', (0, 0, 0), rnd.uniform(0.012, 0.04), pane, sub=2) for _ in range(90)]
DIRS = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(1.2, 3.2)) for _ in DROPS]
SHARDS = [box('shard', (rnd.uniform(0.02, 0.08), 0.006, rnd.uniform(0.02, 0.08)), (0, 0, 0), pane) for _ in range(60)]
SV = [(rnd.uniform(-0.8, 0.8), rnd.uniform(-1.4, -0.2), rnd.uniform(-0.2, 0.9)) for _ in SHARDS]
CROSS = [box('x', (0.62, 0.02, 0.08), (0, 0, 0), red, 0.015, (0, a, 0)) for a in (math.radians(45), math.radians(-45))]
sky((0.09, 0.22, 0.5), (0.45, 0.62, 0.8), (0.55, 0.65, 0.72), 0.9)
sun((math.radians(48), math.radians(20), math.radians(25)), 3.2)
area('cab', (-0.2, -2.4, 2.0), 45, (1, 0.93, 0.85), 1.2, (-0.2, 0, 1.0))
def splash(t0, t, x, y, z):
    for o, (dx, dy, v) in zip(DROPS, DIRS):
        a = t - t0 - abs(dx)*0.1
        if 0 < a < 1.3:
            p = (x + dx*(0.9 + a*1.2), y + dy*(0.6 + a), z + v*a - 3.4*a*a)
            if p[2] > z - 0.1: o.hide_render = False; o.location = p
SIT = dict(thigh_l=[(X, -1.5)], thigh_r=[(X, -1.5)], calf_l=[(X, 1.45)], calf_r=[(X, 1.45)], upperarm_l=[(Y, 0.72), (X, -0.55)], upperarm_r=[(Y, -0.72), (X, -0.55)], lowerarm_l=[(X, -0.35)], lowerarm_r=[(X, -0.35)])
R = math.pi/2
def state(f):
    t, shot, u, since = shot_at(f)
    for o in DROPS + SHARDS + CROSS: o.hide_render = True
    wave_(LAKE, t)
    DOOR.hide_render = shot in ('belt', 'door'); HANDLE.hide_render = DOOR.hide_render
    GLASS.hide_render = shot == 'belt' or shot == 'door' or (shot == 'window' and since > 1.6) or shot in ('climb', 'swim')
    BELT.hide_render = shot in ('climb', 'swim', 'window', 'door'); BUCKLE.hide_render = BELT.hide_render
    cz = {'belt': 0.1, 'door': 0.06, 'window': 0.03}.get(shot, 0.02) + math.sin(t*1.6)*0.025; tilt = 0.0; pitch = 0.0
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); P = dict(SIT); root = (-0.28, -0.3, -0.33 + cz); rot = (0, 0, R)
    if shot == 'plunge':
        fall = smooth(0.15, 0.95, since); cz = 2.2*(1-fall)**2 - 0.12 - 0.3*math.sin(min(1, max(0, since-0.95)*2)*math.pi)
        pitch = 0.28*(1 - smooth(0.9, 1.8, since)); root = (-0.28, -0.3, -0.33 + cz)
        splash(0.9, t - LINES[0]['start'] + 0.22, 1.2, -0.3, 0.62); v.update(wide=1.0, fear=1.0, open=0.55)
        if u < 0.55: shoot((4.6 - u, -6.4, 2.3), (0.2, 0, 0.9), 46, 5, 0.03 if 0.9 < since < 1.4 else 0, t)
        else: shoot((1.9, -2.7, 1.55), (-0.1, -0.2, 1.05), 52, 3, 0.012, t)
    elif shot == 'float':
        v.update(fear=0.8, wide=0.6)
        P['head'] = [(Z, 0.7*math.sin(since*2.4))]
        if u < 0.55: shoot((-4.4 + u, -6.2, 3.1 - u), (0, 0, 0.75), 36, 6, t=t)
        else: shoot((0.9, -2.5, 1.35), (-0.2, -0.3, 1.1), 55, 2.8, t=t)
    elif shot == 'belt':
        k = smooth(0.9, 1.2, since); BELT.hide_render = k > 0.6; BUCKLE.hide_render = False
        P['upperarm_r'] = [(Y, -0.6), (X, -0.25)]; P['lowerarm_r'] = [(X, -0.45 - 0.6*k)]; P['head'] = [(X, 0.3)]
        v.update(squint=0.3)
        shoot((0.15 - 0.2*u, -2.55 + 0.45*u, 1.3), (-0.2, -0.3, 0.9), 55, 3, t=t)
    elif shot == 'door':
        push = smooth(0.3, 0.8, since); shk = math.sin(since*16)*0.05 if since > 0.9 else 0
        P['upperarm_r'] = [(Y, -0.5), (X, -0.7*push)]; P['lowerarm_r'] = [(X, -0.7 + shk)]; P['head'] = [(Z, -0.5*push)]
        v.update(angry=0.8, squint=0.5, open=0.2)
        if u < 0.45: shoot((-0.1, -2.7, 1.35), (-0.2, -0.3, 1.0), 55, 3, t=t)
        else:
            DOOR.hide_render = False; HANDLE.hide_render = False; GLASS.hide_render = False
            for cr in CROSS:
                cr.hide_render = False; s_ = 1.5 - 0.5*smooth(0.45, 0.55, u); cr.scale = (s_, 1, s_); cr.location = (-0.15, -1.05, 1.0)
            shoot((-2.4 + u*0.5, -3.8, 1.6), (-0.2, -0.6, 0.85), 55, 4, t=t)
    elif shot == 'window':
        t1 = since - 1.6; k = smooth(0.2, 1.4, since)
        P['upperarm_r'] = [(Y, -0.55), (X, -0.9)]; P['lowerarm_r'] = [(X, -1.0 - 0.35*math.sin(since*9) if since < 1.6 else -0.5)]; P['head'] = [(Z, -0.55)]
        GLASS.scale = (1, 1, max(0.05, 1 - 0.75*k)); GLASS.location.z = 1.23 - 0.23*k
        if t1 > 0:
            for o, (vx, vy, vz) in zip(SHARDS, SV):
                o.hide_render = False; o.location = (-0.3 + vx*t1*1.3, -0.8 + vy*t1, max(0.62, 1.15 + vz*t1 - 3*t1*t1)); o.rotation_euler = (t1*vx*9, t1*vz*7, vy*3)
        v.update(angry=0.6, open=0.25)
        if u < 0.5: shoot((-1.3, -3.0, 1.55), (-0.3, -0.6, 1.1), 55, 3, t=t)
        else: shoot((1.0, -2.9, 1.25), (-0.3, -0.7, 1.05), 55, 3, 0.02 if 0 < t1 < 0.3 else 0, t)
    elif shot == 'climb':
        cz = -0.2 - 0.14*u; k = smooth(0.2, 1.8, since)
        if k < 0.5:
            root = Vector((-0.28, -0.3, -0.33 + cz)).lerp((-0.3, -0.95, 0.35 + cz), k*2); P.update(upperarm_l=[(Y, 0.2), (X, -2.4)], upperarm_r=[(Y, -0.2), (X, -2.4)])
        else:
            root = Vector((-0.3, -0.95, 0.35 + cz)).lerp((-0.35, 0, 1.62 + cz), (k-0.5)*2); P = dict(upperarm_l=[(Y, 0.55), (X, -0.35)], upperarm_r=[(Y, -0.55), (X, -0.35)], thigh_l=[(X, -0.5*(1-u))], calf_l=[(X, 0.8*(1-u))])
        rot = (0, 0, R*(1-k)); v.update(wide=0.4)
        shoot((3.6 - 1.4*u, -5.0, 3.0), (-0.3, -0.2, 1.5 + cz), 48, 5, t=t)
    else:
        cz = -0.35 - 1.5*smooth(0.2, 3.5, since); pitch = -0.16*smooth(0, 2, since)
        k = smooth(0.0, 2.2, since); root = (1.2 + 1.7*k, -1.4 - 0.5*k, -0.72 + math.sin(t*5)*0.04); rot = (math.radians(20), 0, math.radians(40))
        P = dict(upperarm_l=[(Y, 0.3), (X, -1.6 + 1.3*math.sin(t*7))], upperarm_r=[(Y, -0.3), (X, -1.6 - 1.3*math.sin(t*7))], head=[(X, -0.3)])
        v.update(open=0.3); splash(0.1, (since % 0.7), root[0], root[1], 0.62)
        if u < 0.6: shoot((4.2, -7.2, 2.8), (1.9, -0.9, 0.6), 45, 5, t=t)
        else: shoot((root[0]+1.0, root[1]-2.4, 1.55), (root[0], root[1], 0.95), 55, 3, t=t)
    CAR.location = (0, 0, cz); CAR.rotation_euler = (0, pitch, 0)
    body(t, root, rot, **P); face(**v)
run(state)
