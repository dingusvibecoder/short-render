exec(open('common.py', encoding='utf8').read())
sand = mat('sand', (0.62, 0.45, 0.24), 0.9); foam = mat('foam', (0.9, 0.95, 0.97), 0.6, emit=(0.9, 0.95, 0.97), strength=0.25)
arrow = mat('arrow', (1.0, 0.6, 0.02), 0.4, emit=(1.0, 0.55, 0.02), strength=1.4); red = mat('redx', (0.8, 0.02, 0.02), 0.35, emit=(0.8, 0.02, 0.02), strength=1.6)
SEA = water('sea', 60, 0.62, (0.01, 0.13, 0.2), amp=0.06, res=200)
box('bed', (60, 60, 0.2), (0, 0, -3.5), mat('deep', (0.005, 0.03, 0.05), 0.9))
box('beach', (60, 12, 1.0), (0, 20, 0.3), sand, 0.3)
for k in range(30): ball('green', (rnd.uniform(-22, 22), rnd.uniform(23, 26), rnd.uniform(0.9, 1.6)), rnd.uniform(0.5, 1.2), leaf, sub=2)
for k in range(70): ball('foam', (rnd.choice((-1, 1))*rnd.uniform(4, 15), rnd.uniform(12.6, 13.8), 0.65), rnd.uniform(0.08, 0.3), foam, (1.6, 0.8, 0.25), sub=2)
def chev(): 
    e = empty('chev')
    for s in (-1, 1): child(box('w', (0.46, 0.12, 0.04), (s*0.16, 0, 0), arrow, 0.03, (0, 0, math.radians(38*s))), e)
    return e
ARR = [chev() for _ in range(6)]
CROSS = [box('x', (0.9, 0.03, 0.12), (0, 0, 0), red, 0.02, (0, a, 0)) for a in (math.radians(45), math.radians(-45))]
DROPS = [ball('drop', (0, 0, 0), rnd.uniform(0.008, 0.024), foam, sub=2) for _ in range(80)]
DIRS = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(1.0, 2.6)) for _ in DROPS]
sky((0.08, 0.25, 0.6), (0.4, 0.65, 0.88), (0.75, 0.82, 0.85), 1.0)
sun((math.radians(42), math.radians(22), math.radians(20)), 3.6)
def splash(a, x, y):
    for o, (dx, dy, v) in zip(DROPS, DIRS):
        q = a - abs(dx)*0.15
        if 0 < q < 0.9: o.hide_render = False; o.location = (x + dx*(0.35 + q*0.7), y + dy*(0.35 + q*0.7), 0.64 + v*q - 3.4*q*q)
L = -0.76
def state(f):
    t, shot, u, since = shot_at(f)
    for o in DROPS + CROSS + [c for a in ARR for c in a.children]: o.hide_render = True
    wave_(SEA, t); v = dict(blink=1.0 if f % 71 < 3 else 0.0); bob = math.sin(t*2.4)*0.05
    def arrows(x, y, d=-1, yaw=0):
        for i, a in enumerate(ARR):
            for c in a.children: c.hide_render = False
            a.location = (x + (1.15 if i % 2 else -1.15), y + ((i*1.3 + d*t*1.6) % 7.8) - 3.9, 0.76); a.rotation_euler = (0, 0, yaw)
    stroke = lambda s: dict(upperarm_l=[(Y, 0.35), (X, -1.7 + 1.5*math.sin(t*s))], upperarm_r=[(Y, -0.35), (X, -1.7 - 1.5*math.sin(t*s))], thigh_l=[(X, 0.35*math.sin(t*s))], thigh_r=[(X, -0.35*math.sin(t*s))])
    if shot == 'pull':
        y = 2.5 - 5.0*u; root = (0, y, L + bob); rot = (0, 0, math.pi*0.9)
        P = stroke(9); P['head'] = [(Z, 0.7*math.sin(since*3))]; v.update(fear=1.0, wide=1.0, open=0.6)
        arrows(0, y); splash(since % 0.8, 0, y)
        if u < 0.5: shoot((0.7, y + 2.9, 1.5), (0, y, 0.95), 50, 3, 0.012, t)
        else: shoot((2.4, y - 5.5, 3.6), (0, y + 1.5, 0.6), 40, 6, t=t)
    elif shot == 'fight':
        root = (0, -0.4 + 0.25*math.sin(since*2), L + bob); rot = (math.radians(24), 0, math.pi)
        P = stroke(13); v.update(angry=0.8, squint=0.6, open=0.4); arrows(0, 0); splash(since % 0.45, 0, 0.1)
        if u < 0.55: shoot((4.4, -5.2, 3.4), (0, 0.6, 0.6), 42, 5, t=t)
        else:
            for c in CROSS: c.hide_render = False; c.location = (0, -0.6, 2.0); c.scale = [1.2 - 0.3*smooth(0.55, 0.65, u)]*3
            shoot((1.6, -4.4, 2.1), (0, 0, 1.25), 50, 4, t=t)
    elif shot == 'float':
        root = (0, -0.9, 0.56 + bob); rot = (-math.pi/2, 0, 0)
        P = dict(upperarm_l=[(Y, -0.5)], upperarm_r=[(Y, 0.5)], thigh_l=[(Y, 0.15)], thigh_r=[(Y, -0.15)]); v.update(blink=smooth(1.2, 1.8, since)*0.9)
        if u < 0.5: shoot((0.4, -2.6, 4.6 - u), (0, 0, 0.62), 45, 5, t=t)
        else: shoot((3.4, -0.6, 2.3), (0, 0, 0.7), 48, 4, t=t)
    elif shot == 'side':
        x = -2.5 + 5.5*u; root = (x, 0, L + bob); rot = (math.radians(20), 0, math.pi/2)
        P = stroke(8); v.update(squint=0.3, open=0.25); arrows(-0.6, 0); splash(since % 0.7, x, 0)
        shoot((x*0.7 + 0.4, -5.4, 2.7), (x*0.85, 0, 0.8), 40, 6, t=t)
    elif shot == 'wave':
        root = (0, 0, L + bob); rot = (0, 0, 0.15)
        P = dict(upperarm_r=[(Y, -0.45 + 0.35*math.sin(since*9)), (X, -2.9)], upperarm_l=[(Y, -0.2), (X, -0.9 + 0.2*math.sin(t*5))], lowerarm_r=[(X, -0.2)])
        v.update(fear=0.5, open=0.5 + 0.4*math.sin(since*8)); splash(since % 0.9, -0.4, 0)
        if u < 0.5: shoot((0.6, -3.4, 2.0), (0, 0, 1.3), 48, 3.5, t=t)
        else: shoot((-1.7, -5.2, 2.9), (0, 0.6, 1.0), 42, 6, t=t)
    else:
        k = smooth(0.0, 2.6, since); y = 14.4 + 2.6*k; root = (0, y, 0.8); rot = (0, 0, math.pi if u < 0.7 else 0)
        s = math.sin(t*6)*(1-smooth(2.4, 2.8, since))
        P = dict(thigh_l=[(X, 0.5*s)], thigh_r=[(X, -0.5*s)], calf_l=[(X, 0.4*max(0, s))], calf_r=[(X, 0.4*max(0, -s))]); v.update(open=0.2)
        if u < 0.7: shoot((2.5, y - 6.5, 3.2), (0, y + 1, 1.4), 45, 5, t=t)
        else: shoot((0.5, y - 3.4, 2.2), (0, y, 1.9), 55, 3, t=t)
    body(t, root, rot, **P); face(**v)
run(state)
