exec(open('common.py', encoding='utf8').read())
steel = mat('steel', (0.5, 0.52, 0.55), 0.28, 0.9); panel = mat('panel', (0.33, 0.2, 0.1), 0.35, coat=0.4); floorm = mat('floorm', (0.09, 0.09, 0.1), 0.25, coat=0.4)
conc = noisy(mat('concq', (0.3, 0.3, 0.3), 0.9), (0.22, 0.22, 0.22), (0.36, 0.36, 0.35), 3, bump=0.2); rope = mat('rope', (0.28, 0.28, 0.3), 0.35, 0.9)
red = mat('redx', (0.8, 0.02, 0.02), 0.35, emit=(0.8, 0.02, 0.02), strength=1.8); green = mat('greenx', (0.05, 0.7, 0.2), 0.4, emit=(0.05, 0.7, 0.2), strength=1.6)
lampm = mat('lampm', (1, 0.95, 0.85), 0.3, emit=(1, 0.95, 0.85), strength=6); spark = mat('spark', (1, 0.6, 0.15), 0.3, emit=(1, 0.55, 0.12), strength=14); yel = mat('yel', (1, 0.7, 0.05), 0.4, emit=(1, 0.65, 0.03), strength=1.2)
CAB = empty('cab')
def c(o): return child(o, CAB)
W_, D_, H_ = 1.9, 1.7, 2.5
c(box('fl', (W_, D_, 0.12), (0, 0, -0.06), floorm)); c(box('ce', (W_, D_, 0.12), (0, 0, H_+0.06), steel))
c(box('bk', (W_, 0.06, H_), (0, D_/2, H_/2), panel)); 
for s_ in (-1, 1): c(box('sd', (0.06, D_, H_), (s_*W_/2, 0, H_/2), steel)); c(cyl('rail', 0.022, D_*0.85, (s_*(W_/2-0.09), 0, 1.0), chrome, rot=(math.pi/2, 0, 0)))
c(cyl('railb', 0.022, W_*0.85, (0, D_/2-0.09, 1.0), chrome, rot=(0, math.pi/2, 0)))
for x in (-0.45, 0.45): c(box('lamp', (0.5, 0.9, 0.02), (x, 0, H_-0.015), lampm, 0.01))
KP = c(box('kp', (0.02, 0.26, 0.7), (W_/2-0.045, -0.35, 1.35), black, 0.01))
for i in range(8): c(cyl('btn', 0.032, 0.02, (W_/2-0.06, -0.42 + 0.13*(i % 2), 1.6 - 0.12*(i//2)), lampm if i == 3 else chrome, 20, rot=(0, math.pi/2, 0)))
ALARM = c(cyl('alarm', 0.045, 0.03, (W_/2-0.06, -0.35, 1.1), red, 24, rot=(0, math.pi/2, 0)))
DL = c(box('dl', (W_/2, 0.05, H_), (-W_/4, -D_/2, H_/2), steel)); DR = c(box('dr', (W_/2, 0.05, H_), (W_/4, -D_/2, H_/2), steel))
# the shaft
box('back', (5, 0.2, 90), (0, 1.5, 0), conc)
for s_ in (-1, 1): box('wl', (0.2, 5, 90), (s_*2.0, -0.6, 0), conc); box('guide', (0.1, 0.16, 90), (s_*1.13, 0, 0), rope)
BEAMS = [box('beam', (4.0, 0.12, 0.22), (0, 1.36, 0), yel if i % 3 == 0 else steel) for i in range(16)]
ROPES = [cyl('rp', 0.03, 24, (-0.4+0.2*i, 0, 0), rope, 12) for i in range(5)]
BROKE = cyl('brk', 0.03, 1.5, (0, 0, 0), rope, 12); CL = [box('cl', (0.22, 0.3, 0.34), (s_*1.0, 0, 0), red, 0.03) for s_ in (-1, 1)]
SPK = [ball('spk', (0, 0, 0), rnd.uniform(0.01, 0.028), spark, sub=1) for _ in range(90)]; SD = [(rnd.uniform(-1, 1), rnd.uniform(-1.2, 0), rnd.uniform(-.4, 1), rnd.random(), rnd.choice((-1, 1))) for _ in SPK]
CROSS = [box('x', (0.75, 0.03, 0.11), (0, 0, 0), red, 0.02, (0, a, 0)) for a in (math.radians(45), math.radians(-45))]
sky((0.05, 0.06, 0.09), (0.09, 0.1, 0.13), (0.06, 0.06, 0.08), 1.2); IN = area('in', (0, -0.1, 2.4), 42, (1, 0.94, 0.84), 1.2, (0, 0, 0)); child(IN, CAB)
area('front', (0.5, -5.5, 2.5), 300, (0.9, 0.95, 1), 3, (0, 0, 1)); area('top', (1.2, -3.2, 7), 260, (1, 0.85, 0.65), 2, (0, 0, 3))
def sparks(a, z):
    for o, (x, y, v, p, s_) in zip(SPK, SD):
        q = (a*2.2 + p) % 1; o.hide_render = False; o.location = (s_*1.08 + x*0.5*q, -0.1 + y*q, z + v*q*1.1 - 1.4*q*q)
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin
    for o in SPK + CROSS + CL + [BROKE]: o.hide_render = True
    for o in ROPES: o.hide_render = False
    DL.hide_render = DR.hide_render = True; cz = 0.0; roll = 0.0; v = dict(blink=1.0 if f % 71 < 3 else 0.0); P = {}; root = (0, 0.15, 0); rot = (0, 0, 0); speed = 0.0
    DL.location.x, DR.location.x = -W_/4, W_/4
    shake = 0.0
    if shot == 'snap':
        k = smooth(0.05, 1.0, since); speed = 7*since; root = (0, 0.15, 0.22*k + 0.04*s(t*9)); roll = 0.03*s(t*15)
        P = dict(upperarm_l=[(Y, -0.45 - 0.2*s(t*8))], upperarm_r=[(Y, 0.45 + 0.2*s(t*9))], thigh_l=[(X, -0.5), (Y, 0.2)], calf_l=[(X, 0.9)], thigh_r=[(X, -0.15), (Y, -0.25)], calf_r=[(X, 0.6)], head=[(X, -0.3)])
        v.update(wide=1.0, fear=1.0, open=1.0); shake = 0.02
        if u < 0.6: shoot((0.2, -3.6, 1.6), (0, 0, 1.3), 38, 5, shake, t)
        else: shoot((0.9, -6.5, 4.5), (0, 0, 1.8), 36, 7, shake, t)
    elif shot == 'cables':
        v.update(wide=0.3); P = dict(head=[(X, -0.5)]); k = since - 0.35; BROKE.hide_render = False; ROPES[2].hide_render = True; BROKE.location = (0.25*min(1, max(0, k)), -0.1, 3.3); BROKE.rotation_euler = (0.5, 0.5*min(1, max(0, k)), 0)
        if u < 0.7: shoot((1.5 - u*0.8, -3.2, 4.6), (0, 0, 3.4), 40, 4, t=t)
        else: shoot((0.9, -6.0, 3.4), (0, 0, 2.1), 36, 6, t=t)
    elif shot == 'brake':
        k = smooth(1.0, 1.35, since); speed = 8*(1-k); 
        for i, o in enumerate(CL): o.hide_render = False; o.location = ((-1, 1)[i]*(1.0 + 0.06*k), 0, H_ + 0.3)
        if 1.05 < since < 2.3: sparks(since, H_ + 0.3)
        v.update(fear=0.8, wide=0.8, open=0.3); P = dict(upperarm_l=[(Y, -0.1)], upperarm_r=[(Y, 0.1)], thigh_l=[(X, -0.5*k)], calf_l=[(X, 0.9*k)], thigh_r=[(X, -0.5*k)], calf_r=[(X, 0.9*k)]); root = (0, 0.15, -0.09*k); shake = 0.03 if 1.0 < since < 1.7 else 0.008
        if u < 0.6: shoot((1.9, -3.0, 3.7), (0.75, 0, 2.75), 40, 4, shake, t)
        else: shoot((0.3, -5.6, 2.9), (0, 0, 1.7), 36, 6, shake, t)
    elif shot == 'jump':
        q = max(0, min(1, (since-0.7)/0.75)); h = 0.5*s(q*math.pi); speed = 5*(1-smooth(1.35, 1.5, since)); root = (0, 0.15, h - 0.25*smooth(0.3, 0.65, since)*(1-q) - 0.3*smooth(1.45, 1.6, since)); b = smooth(0.3, 0.65, since)*(1-q) + smooth(1.45, 1.6, since)
        P = dict(thigh_l=[(X, -0.95*b)], thigh_r=[(X, -0.95*b)], calf_l=[(X, 1.7*b)], calf_r=[(X, 1.7*b)], upperarm_l=[(Y, 0.3), (X, -2.6*q*(1-b))], upperarm_r=[(Y, -0.3), (X, -2.6*q*(1-b))]); v.update(angry=0.5, open=0.5)
        for c_ in CROSS: c_.hide_render = since < 1.7; c_.location = (0, -1.0, 1.75)
        shake = 0.03 if 1.45 < since < 1.8 else 0; shoot((-0.3, -4.0, 1.5), (0, 0, 1.25), 38, 5, shake, t)
    elif shot == 'lie':
        k = smooth(0.0, 0.5, since); speed = 5*(1-smooth(2.6, 2.8, since)); rot = (-math.pi/2*k, 0, math.radians(-62)*k); root = (-0.72*k, -0.5*k + 0.15*(1-k), 0.13*k)
        j = smooth(0.7, 1.2, since); P = dict(upperarm_l=[(Y, 0.66-0.9*j), (X, -1.1*j)], upperarm_r=[(Y, -0.66+0.9*j), (X, -1.1*j)], lowerarm_l=[(X, -0.15-1.9*j)], lowerarm_r=[(X, -0.15-1.9*j)]); v.update(squint=0.6, fear=0.5)
        shake = 0.025 if 2.7 < since < 3.1 else 0; shoot((0.4, -3.9, 2.3 + 0.3*u), (0.05, 0, 0.45), 36, 5, shake, t)
    elif shot == 'doors':
        DL.hide_render = DR.hide_render = False
        if u < 0.5:
            g = 0.1 + 0.04*s(since*6); DL.location.x = -W_/4 - g; DR.location.x = W_/4 + g; 
            for c_ in CROSS: c_.hide_render = since < 1.0; c_.location = (0, -1.05, 1.75)
            shoot((0.3, -3.8, 1.5), (0, -0.5, 1.3), 40, 5, t=t); P = dict(upperarm_l=[(Y, 0.5), (X, -1.3)], upperarm_r=[(Y, -0.5), (X, -1.3)]); root = (0, -0.15, 0); v.update(angry=0.8)
        else:
            DL.hide_render = DR.hide_render = True; root = (0.45, -0.3, 0); rot = (0, 0, math.pi/2); P = dict(upperarm_r=[(Y, -0.5), (X, -1.15)], lowerarm_r=[(X, -0.25)], head=[(X, 0.2)]); ALARM.scale = [1.25 + 0.25*s(t*12)]*3
            shoot((-0.3, -2.6, 1.6), (0.62, -0.2, 1.3), 40, 3.5, t=t)
    else:
        DL.hide_render = DR.hide_render = False; k = smooth(0.1, 0.9, since); DL.location.x = -W_/4 - 0.9*k; DR.location.x = W_/4 + 0.9*k; m = smooth(1.0, 2.6, since); root = (0, 0.15 - 1.3*m, 0); q = s(t*7)*(0 < m < 1)
        P = dict(thigh_l=[(X, 0.45*q)], thigh_r=[(X, -0.45*q)], calf_l=[(X, 0.4*max(0, q))], calf_r=[(X, 0.4*max(0, -q))]); v.update(open=0.1); shoot((0.5, -4.8, 1.6), (0, 0, 1.25), 40, 5, t=t)
    for i, b in enumerate(BEAMS): b.location.z = ((i*1.6 + speed*since*0.9) % 25.6) - 10
    for o in ROPES: o.location.z = H_ + 12.1
    CAB.location = (0, 0, cz); CAB.rotation_euler = (0, roll, 0); body(t, root, rot, **P); face(**v)
run(state)
