exec(open('common.py', encoding='utf8').read())
cab = mat('cabq', (0.07, 0.16, 0.2), 0.4, coat=0.2); top_ = marble; tile = mat('tile', (0.72, 0.68, 0.6), 0.2, coat=0.5); grout = mat('grout', (0.35, 0.33, 0.3), 0.9); steel = mat('steel', (0.55, 0.56, 0.58), 0.25, 0.9)
iron = mat('iron', (0.025, 0.025, 0.028), 0.35, 0.6); oil = mat('oil', (0.75, 0.45, 0.06), 0.05, coat=0.8); red = mat('redx', (0.8, 0.02, 0.02), 0.35, emit=(0.8, 0.02, 0.02), strength=1.8); wat = mat('wat', (0.45, 0.75, 0.95), 0.05, trans=0.7)
F1 = mat('f1', (1, 0.16, 0.01), 0.5, emit=(1, 0.12, 0.005), strength=7); F2 = mat('f2', (1, 0.42, 0.03), 0.5, emit=(1, 0.33, 0.015), strength=11); F3 = mat('f3', (1, 0.8, 0.3), 0.5, emit=(1, 0.72, 0.2), strength=15); smoke = mat('smoke', (0.12, 0.12, 0.13), 1.0); wood = darkwood; whitew = mat('ww', (0.7, 0.67, 0.6), 0.6)
box('floor', (12, 12, 0.1), (0, 0, -0.05), wood); box('wall', (9, 0.1, 3.4), (0, 1.3, 1.7), grout); box('ceil', (12, 12, 0.1), (0, 0, 3.4), whitew)
for i in range(24):
    for j in range(6): box('t', (0.285, 0.03, 0.135), (-3.4 + i*0.3 + 0.15*(j % 2), 1.24, 1.02 + j*0.15), tile, 0.008)
for x in (-2.55, -1.55, 1.55, 2.55): box('cb', (0.97, 0.62, 0.86), (x, 0.93, 0.45), cab, 0.015); box('hnd', (0.3, 0.03, 0.03), (x, 0.59, 0.76), chrome, 0.01)
for x in (-2.05, 2.05): box('ctop', (2.0, 0.7, 0.05), (x, 0.92, 0.91), top_, 0.012)
for x in (-2.55, -1.6, 1.6, 2.55): box('up', (0.9, 0.36, 0.8), (x, 1.1, 2.5), cab, 0.015)
box('stove', (2.05, 0.66, 0.9), (0, 0.92, 0.46), steel, 0.02); box('oven', (1.3, 0.02, 0.45), (0, 0.58, 0.42), black, 0.02); box('glass', (2.0, 0.64, 0.02), (0, 0.92, 0.925), black, 0.005); box('hood', (1.3, 0.5, 0.3), (0, 1.05, 2.45), steel, 0.05)
KN = [cyl('kn', 0.045, 0.05, (-0.45 + 0.3*i, 0.56, 0.8), chrome if i != 2 else red, 24, rot=(math.pi/2, 0, 0), bevel=0.01) for i in range(4)]; TICK = box('tick', (0.012, 0.012, 0.07), (0.15, 0.53, 0.8), black)
PX, PY, PZ = 0.15, 0.85, 0.96
PAN = cyl('pan', 0.25, 0.09, (PX, PY, PZ+0.03), iron, 48, bevel=0.015); OIL = cyl('oil', 0.225, 0.01, (PX, PY, PZ+0.076), oil, 48); box('ph', (0.07, 0.42, 0.03), (PX+0.0, PY-0.42, PZ+0.05), iron, 0.012)
LID = empty('lid'); child(cyl('l1', 0.27, 0.03, (0, 0, 0), steel, 48, bevel=0.012), LID); child(cyl('l2', 0.045, 0.05, (0, 0, 0.04), black, 24, bevel=0.01), LID)
CUP = cyl('cup', 0.075, 0.16, (0, 0, 0), chrome, 32, bevel=0.01)
DOOR = empty('door', (-1.3, -1.6, 0))
HALL = [box('hw', (8, 0.14, 3.4), (-5.32, -1.6, 1.7), whitew), box('hw', (8, 0.14, 3.4), (3.72, -1.6, 1.7), whitew), box('hw', (1.03, 0.13, 1.1), (-0.8, -1.6, 2.87), whitew)]; child(box('dr', (1.0, 0.06, 2.3), (0.5, 0, 1.15), whitew, 0.015), DOOR); child(ball('knob', (0.9, -0.07, 1.05), 0.04, gold, sub=3), DOOR)
FL = [flame('fl%d' % i, i + 1, 2.4) for i in range(7)]; FP = [(0, 0, 1.0), (-.09, -.05, .8), (.1, -.06, .75), (-.16, .05, .6), (.17, .04, .62), (.02, -.12, .55), (0, .1, .9)]
BALL = [flame('bl%d' % i, i + 20, 2.2) for i in range(5)]; BP = [(0, 0, 1), (-.45, -.1, .8), (.45, -.12, .85), (-.2, -.25, .7), (.25, -.3, .65)]
SM = [ball('sm', (0, 0, 0), 0.13, smoke, sub=3) for _ in range(14)]; WD = [ball('wd', (0, 0, 0), rnd.uniform(.012, .035), wat, sub=2) for _ in range(60)]; WP = [(rnd.uniform(-.07, .07), rnd.uniform(-.07, .07), rnd.random()) for _ in WD]
CROSS = [box('x', (0.55, 0.03, 0.085), (0, 0, 0), red, 0.02, (0, a, 0)) for a in (math.radians(45), math.radians(-45))]
sky((0.1, 0.1, 0.12), (0.12, 0.12, 0.14), (0.08, 0.08, 0.1), 0.7); area('room', (1.5, -3.0, 3.2), 130, (1, 0.9, 0.78), 2, (0, 0.6, 1)); area('fill', (-2.5, -3, 2), 60, (0.7, 0.8, 1), 2, (0, 0.6, 1)); FIRE = area('firel', (PX, PY-0.5, 1.6), 1, (1, 0.45, 0.12), 0.5, (PX, -1.5, 1.2))
bpy.data.lights.new('pl', 'POINT'); PL = link(bpy.data.objects.new('pl', bpy.data.lights['pl'])); PL.data.color = (1, 0.42, 0.1); PL.data.shadow_soft_size = 0.3; PL.location = (PX, PY-0.1, 1.5)
def flames(t, size, blast=0.0):
    for i, (o, (x, y, k)) in enumerate(zip(FL, FP)):
        o.hide_render = size < 0.03; h = k*size*(0.85 + 0.12*math.sin(t*8 + i*2)); o.location = (PX + x, PY + y, PZ + 0.07); o.scale = (0.34*(.5 + .5*size), 1, max(.01, h))
    for i, (o, (x, y, k)) in enumerate(zip(BALL, BP)):
        o.hide_render = blast < 0.03; o.location = (PX + x*blast, PY + y*blast, PZ + 0.02); o.scale = (1.15*blast + .05, 1, max(.01, (1.95 + 0.15*math.sin(t*7 + i))*k*blast))
    PL.data.energy = 45*size*(1 + 0.25*math.sin(t*23)) + 260*blast*(1 + 0.15*math.sin(t*19)); PL.location.z = 1.4 + 0.5*blast; PL.location.y = PY - 0.35; burn(t)
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin
    for o in CROSS + WD + SM + HALL: o.hide_render = True
    for o in DOOR.children + tuple(HALL): o.hide_render = shot != 'run'
    LID.location = (-0.75, 0.9, 0.96); CUP.hide_render = True; OIL.hide_render = False; DOOR.rotation_euler = (0, 0, math.radians(95)); TICK.rotation_euler = (0, math.radians(90), 0)
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); P = {}; root = (-0.1, 0.0, 0); rot = (0, 0, math.pi); size, bl = 0.8, 0.0
    if shot in ('water', 'boom'):
        t0 = 0.55 if shot == 'water' else 1.85; a = since - t0; bl = smooth(0, 0.25, a)*(1 - 0.35*smooth(0.9, 2, a)) if a > 0 else 0
        b = smooth(0, 0.35, a); root = (-0.75 - 0.35*b, 0.15 - 0.55*b, 0); rot = (0.28*b, 0, math.pi - 0.75); 
        P = dict(upperarm_r=[(Y, -0.35), (X, -1.35 - 0.9*b)], lowerarm_r=[(X, -0.3 - 0.6*b)], upperarm_l=[(Y, 0.3), (X, -0.3 - 1.9*b)], lowerarm_l=[(X, -0.3 - 0.9*b)], head=[(X, -0.25*b), (Z, 0.3*b)]); v.update(wide=b, fear=b, open=0.2 + 0.8*b)
        if a < 0.35:
            CUP.hide_render = False; CUP.location = (-0.12, 0.62, 1.52); CUP.rotation_euler = (0, math.radians(35 + 75*smooth(-0.5, -0.1, a)), 0.3)
            for o, (x, y, p) in zip(WD, WP):
                q = a + 0.35 - p*0.3
                if 0 < q < 0.42: o.hide_render = False; o.location = (-0.05 + 0.5*q + x, 0.66 + 0.45*q + y, 1.5 - 2.9*q*q)
        if shot == 'boom' and u < 0.5:
            OIL.hide_render = False
            for i, (o, (x, y, p)) in enumerate(zip(WD, WP)):
                q = (since*0.9 + p) % 1; o.hide_render = False; o.location = (PX + x*2.4, PY - 0.1 + y*1.6, PZ + 0.3 - 0.21*min(1, q*1.5)); 
            size = 0.55; shoot((PX + 0.5, PY - 1.55, 1.6), (PX, PY, 1.1), 48, 4, t=t)
        elif shot == 'water': shoot((0.9, -3.5, 1.7), (-0.38, 0.5, 1.45), 35, 5, 0.03*(0 < a < 0.5), t)
        else: shoot((1.3, -3.9, 1.5), (-0.4, 0.4, 1.55), 34, 5, 0.035*(0 < a < 0.6), t)
    elif shot == 'off':
        k = smooth(0.8, 1.3, since); m = smooth(1.4, 1.7, since); TICK.rotation_euler = (0, math.radians(90*(1-m)), 0); root = (-0.15, 0.02, 0); rot = (0, 0, math.pi); P = dict(upperarm_r=[(Y, -0.45), (X, -0.75*k)], lowerarm_r=[(X, -0.35)], head=[(X, 0.35)]); v.update(squint=0.3); size = 0.75
        for c_ in CROSS: c_.hide_render = True
        if u < 0.45: shoot((1.7, -2.3, 1.7), (0, 0.5, 1.1), 40, 4, t=t)
        else: shoot((0.75, -0.75, 1.15), (0.15, 0.6, 0.86), 46, 3.5, t=t)
    elif shot == 'lid':
        k = smooth(0.5, 1.5, since); LID.location = (-0.6 + 0.75*k, 0.9 - 0.05*k, 1.13 + 0.12*s(k*math.pi) - 0.08*smooth(1.45, 1.6, since)); size = 0.75*(1 - smooth(1.2, 1.65, since)); root = (-0.5, 0.02, 0); rot = (0, 0, math.pi - 0.1 - 0.35*k); P = dict(upperarm_r=[(Y, -0.6 + 0.25*k), (X, -1.15)], lowerarm_r=[(X, -0.25)], head=[(X, 0.25)]); v.update(squint=0.4)
        if since > 1.7:
            for i, o in enumerate(SM): q = ((since-1.7)*0.5 + i/14) % 1; o.hide_render = True; o.location = (PX + 0.2*s(i*2.3), PY - 0.05, PZ + 0.15 + q*0.9); o.scale = [0.25 + 0.35*q*(1-q)*4*0.6]*3
        if u < 0.5: shoot((1.9, -2.3, 1.8), (-0.12, 0.5, 1.2), 34, 4, t=t)
        else: shoot((0.9, -0.75, 1.65), (PX, PY, 1.06), 42, 3.5, t=t)
    elif shot == 'leave':
        LID.location = (PX, PY, 1.05); size = 0; root = (-0.55, -0.35, 0); rot = (0, 0, 0.35); P = dict(upperarm_l=[(Y, 0.45), (X, -0.55)], upperarm_r=[(Y, -0.45), (X, -0.55)], lowerarm_l=[(X, -1.5), (Z, 0.7)], lowerarm_r=[(X, -1.5), (Z, -0.7)], head=[(Z, 0.5*smooth(0.8, 1.2, since))]); v.update(squint=0.2)
        for c_ in CROSS: c_.hide_render = not (0.6 < since < 2.4); c_.location = (PX, 0.35, 1.42)
        shoot((0.5 - 0.3*u, -3.3, 1.6), (-0.3, 0.3, 1.2), 38, 4, t=t)
    else:
        k = min(1, since/2.3); q = s(t*11); size = 1.0; bl = 0.8; LID.location = (-0.75, 0.9, 0.96); m = smooth(2.3, 2.7, since); DOOR.rotation_euler = (0, 0, math.radians(95*(1-m)))
        root = (-0.55 - 0.2*k, -0.5 - 1.95*k, 0); rot = (0, 0, -0.1 if k < 1 else math.pi); P = dict(thigh_l=[(X, -0.25+0.7*q)], thigh_r=[(X, -0.25-0.7*q)], calf_l=[(X, 0.6+0.5*q)], calf_r=[(X, 0.6-0.5*q)], upperarm_l=[(Y, 0.55), (X, -0.7*q)], upperarm_r=[(Y, -0.55), (X, 0.7*q)], lowerarm_l=[(X, -1.3)], lowerarm_r=[(X, -1.3)]) if k < 1 else dict(upperarm_r=[(Y, -0.3), (X, -0.9)], lowerarm_r=[(X, -2.0), (Z, 0.5)])
        v.update(fear=0.8, open=0.5, wide=0.6); shoot((-2.5 + 0.8*u, -6.6 + 1.3*u, 1.75), (-0.75, -1.6, 1.3), 38, 6, t=t)
    flames(t, size, bl); body(t, root, rot, **P); face(**v)
run(state)
