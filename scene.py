exec(open('common.py', encoding='utf8').read())
from mathutils import Euler
cloud = mat('cloudq', (0.95, 0.96, 0.98), 1.0, emit=(0.8, 0.86, 0.95), strength=0.35); snow = noisy(mat('snow', (0.86, 0.9, 0.95), 0.8), (0.78, 0.83, 0.9), (0.95, 0.96, 0.98), 2, bump=0.25); pine = noisy(mat('pine', (0.02, 0.1, 0.05), 0.8), (0.01, 0.06, 0.03), (0.04, 0.15, 0.07), 7)
fields = [noisy(mat('fd%d' % i, c_, 0.95), tuple(x*.75 for x in c_), c_, .25) for i, c_ in enumerate(((.12, .24, .06), (.24, .3, .08), (.36, .3, .12), (.07, .17, .05), (.3, .22, .1)))]
lake = mat('lakeq', (.01, .1, .2), .08, coat=.5); pack = mat('packq', (.7, .05, .03), .6); strap = mat('strapq', (.03, .03, .035), .6); hand = mat('handq', (1, .6, .02), .4, emit=(1, .5, .01), strength=.8); red = mat('redx', (.8, .02, .02), .35, emit=(.8, .02, .02), strength=1.8); green = mat('greenq', (.03, .7, .15), .35, emit=(.03, .7, .15), strength=1.5)
cA = mat('canA', (.85, .12, .03), .6, sheen=.3); cB = mat('canB', (.92, .9, .85), .6, sheen=.3)
# far ground (patchwork), only for the sky shots
GND = empty('gnd', (0, 0, -260)); random_ = rnd
for i in range(-9, 10):
    for j in range(-9, 10):
        k_ = lake if (i-2)**2 + (j-3)**2 < 5 else snow if i < -3 and j > 1 else fields[rnd.randrange(5)]
        o = child(box('fld', (40.1, 40.1, 1), (i*40, j*40, 0), k_), GND)
for k in range(260):
    a, d = rnd.uniform(-180, -20), rnd.uniform(-140, 140); child(cyl('ft', 3, 10, (a, d, 5), pine, 6, r2=.1), GND)
CL = []
for k in range(26):
    e = empty('cl'); CL.append((e, rnd.uniform(-26, 26), rnd.uniform(4, 42), rnd.random()))
    for q in range(6): child(ball('cb', (rnd.uniform(-2, 2), rnd.uniform(-.8, .8), rnd.uniform(-.3, .5)), rnd.uniform(.7, 1.5), cloud, (1.2, 1, .75), 3), e)
STR = [cyl('st', .004, 1.6, (0, 0, 0), cloud, 5) for _ in range(46)]; SP = [(rnd.uniform(-2.2, 2.2), rnd.uniform(-1.6, 2.5), rnd.random()) for _ in STR]
# landing ground
LG = empty('lg'); child(box('sn', (60, 60, 2), (0, 0, -1), snow), LG)
for k in range(60):
    a = rnd.uniform(0.1, 3.05); d = rnd.uniform(4, 20); h = rnd.uniform(3, 6); x, y = d*math.cos(a), d*math.sin(a)
    for q in range(3): child(cyl('pn', h*(.3 - .07*q), h*.45, (x, y, h*(.3 + .25*q)), pine, 9, r2=.02), LG)
DRIFT = child(ball('dr', (0, 0, -.25), 1.0, snow, (2.0, 1.6, .75), 4), LG)
PUFF = [ball('pf', (0, 0, 0), rnd.uniform(.05, .2), snow, sub=2) for _ in range(90)]; PV = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(.8, 3)) for _ in PUFF]
PK = empty('pk'); child(box('pack', (.34, .2, .5), (0, 0, 0), pack, .07, seg=4), PK)
for s_ in (-1, 1): child(box('strp', (.05, .33, .035), (s_*.13, -.14, .2), strap, .01), PK); child(box('strq', (.05, .02, .46), (s_*.13, -.3, .0), strap, .008), PK)
HAN = child(torus('han', .045, .012, (-.15, -.33, .0), hand, (math.pi/2, 0, 0)), PK)
def canopy():
    e = empty('can'); n, m = 20, 8; 
    for g in range(n):
        v, f = [], []
        for i in range(m+1):
            th = (math.pi/2)*(i/m)
            for j in range(4): a = 2*math.pi*(g + j/3)/n; b = 1 + .05*math.sin(math.pi*j/3); v.append((2.3*math.sin(th)*b*math.cos(a), 2.3*math.sin(th)*b*math.sin(a), 1.5*math.cos(th)))
        for i in range(m):
            for j in range(3): f.append((i*4+j, (i+1)*4+j, (i+1)*4+j+1, i*4+j+1))
        child(mesh('gore', v, f, cA if g % 2 else cB, True), e)
        a = 2*math.pi*g/n; p, q_ = Vector((2.3*math.cos(a), 2.3*math.sin(a), 0)), Vector((.15*(1 if math.cos(a) > 0 else -1), 0, -3.3)); o = cyl('ln', .006, (q_-p).length, (p+q_)/2, strap, 5); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (q_-p).to_track_quat('Z', 'Y'); child(o, e)
    return e
CAN = canopy()
RAG = [cyl('rag', .1, 1.5, (0, 0, 0), (cA, cB)[i % 2], 12, r2=.22) for i in range(5)]
CROSS = [box('x', (.8, .03, .11), (0, 0, 0), red, .02, (0, a, 0)) for a in (math.radians(45), math.radians(-45))]
RINGS = [torus('rg', 1, .05, (0, 0, 0), m_) for m_ in (green, red)]
sky((.08, .25, .7), (.36, .6, .9), (.66, .8, .92), 1.0); sun((math.radians(42), math.radians(20), math.radians(25)), 3.6); area('fl', (0, -4, -1), 130, (.8, .9, 1), 3, (0, 0, 0))
def show(e, on):
    for o in e.children: o.hide_render = not on
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin
    for o in CROSS + RINGS + PUFF + RAG: o.hide_render = True
    airb = shot not in ('land', 'lived'); show(GND, airb); show(LG, not airb); show(CAN, False); HAN.hide_render = False
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); w = .05*s(t*13); root = (0, .9 + .05*s(t*2), .05*s(t*3)); rot = (math.pi/2 - .18 + .04*s(t*5), .08*s(t*2.1), 0)
    flat = dict(upperarm_l=[(Y, -.35 + w), (X, .25)], upperarm_r=[(Y, .35 - w), (X, .25)], lowerarm_l=[(Y, -.9)], lowerarm_r=[(Y, .9)], thigh_l=[(Y, -.3), (X, .15 + w)], thigh_r=[(Y, .3), (X, .15 - w)], calf_l=[(X, .7 + w)], calf_r=[(X, .7 - w)], head=[(X, -.75)]); P = dict(flat)
    if shot == 'drop':
        v.update(wide=1, fear=1, open=1); P.update(upperarm_l=[(Y, -.1 + .5*s(t*9)), (X, .2)], upperarm_r=[(Y, .1 + .5*s(t*8)), (X, .2)]); rot = (math.pi/2 - .25 + .15*s(t*4), .25*s(t*3), 0)
        for i, o in enumerate(RAG): o.hide_render = False; o.location = (.14*s(i*2 + t*6), .1 + .1*s(t*7 + i), 1.05 + .1*i); o.rotation_euler = (.25*s(t*9 + i), .3*s(t*11 + i*2), 0)
        if u < .5: shoot((.35, -2.1, -.15), (0, 0, .15), 34, 4, .012, t)
        else: shoot((1.7, -3.0, 2.9), (0, 0, .2), 30, 6, .012, t)
    elif shot == 'spare':
        k = smooth(.7, 1.3, since); op = smooth(1.8, 2.5, since); P.update(upperarm_r=[(Y, -.3*k + .35*(1-k)), (X, -.5*k)], lowerarm_r=[(X, -1.9*k), (Z, -.6*k)]); HAN.hide_render = since > 1.75; v.update(squint=.3)
        if op > .02:
            root = (0, 0, -1.0 + .2*s(t*2)); rot = (.12*s(t*2), 0, 0); P = dict(upperarm_l=[(Y, .2), (X, -2.7)], upperarm_r=[(Y, -.2), (X, -2.7)], thigh_l=[(X, -.25)], calf_l=[(X, .4)], head=[(X, -.4)]); show(CAN, True); CAN.location = (0, .1, 3.75); CAN.scale = (.12 + .88*op, .12 + .88*op, 1); shoot((2.6, -9.5, -.4), (0, 0, 2.1), 30, 8, t=t)
        else: shoot((-.55, -2.1, -.45), (-.05, 0, -.02), 40, 3.5, .006, t)
    elif shot == 'flat':
        if u < .5: shoot((0, -2.9, -1.0), (0, .25, .05), 32, 5, .008, t)
        else: shoot((.8 - u, -1.0, 4.6), (0, .3, 0), 28, 6, .008, t)
        v.update(squint=.5)
    elif shot == 'aim':
        rot = (math.pi/2 + .25, .18*s(t), 0); shoot((.9, -1.6, 4.0), (0, .7, -.6), 26, 7, .006, t); g = u < .55; v.update(squint=.4)
        RINGS[0].hide_render = not g; RINGS[1].hide_render = g; o = RINGS[0 if g else 1]; o.location = (-6.5, 9, -16) if g else (3.3, 9.5, -16); o.scale = [2.6 + .25*s(t*8)]*2 + [2.6]; 
        for c_ in CROSS: c_.hide_render = g; c_.location = (3.3, 9.5, -15.5); c_.scale = (4, 4, 4); c_.rotation_euler = (math.radians(-65), c_.rotation_euler[1], 0)
    elif shot == 'land':
        h = 9*(1 - min(1, since/1.5))**1.0; k = smooth(1.5, 1.75, since); root = (0, 0, h + .35 - 1.0*k); rot = (-.12, 0, .2); P = dict(thigh_l=[(X, -.6 - .7*k)], thigh_r=[(X, -.6 - .7*k)], calf_l=[(X, .8 + .8*k)], calf_r=[(X, .8 + .8*k)], upperarm_l=[(Y, .25), (X, -2.3)], upperarm_r=[(Y, -.25), (X, -2.3)], lowerarm_l=[(X, -1.6)], lowerarm_r=[(X, -1.6)]); v.update(squint=1, fear=.6); a = since - 1.5
        for o, (x, y, z) in zip(PUFF, PV):
            z_ = .5 + z*a*2 - 2.6*a*a
            if 0 < a < 1.8 and z_ > .1: o.hide_render = False; o.location = (x*(.5 + a*1.5), y*(.5 + a*1.5), z_)
        shoot((1.1, -5.2, 1.5), (0, 0, 1.3 + .55*h*(since < 1.5)), 32, 6, .03*(0 < a < .5), t)
    else:
        k = smooth(.2, 1.6, since); root = (0, -1.5*k, -.65 + .65*k); rot = (0, 0, .1); P = dict(thigh_l=[(X, -1.3*(1-k))], thigh_r=[(X, -1.3*(1-k))], calf_l=[(X, 1.6*(1-k))], calf_r=[(X, 1.6*(1-k))], **both(lift=.1 + .25*smooth(1.8, 2.3, since), bend=.2 + .6*smooth(1.8, 2.3, since), out=.1), head=[(X, -.25*smooth(1.8, 2.4, since))]); v.update(open=.35, wide=.3); shoot((.7, -5.6 + .5*u, 1.5), (0, -.8, 1.15), 36, 5, t=t)
    for e, x, y, p in CL:
        q = (t*.22 + p) % 1; e.location = (x, y, -45 + q*75); show(e, airb and not (abs(x) < 5 and y < 9))
    for o, (x, y, p) in zip(STR, SP): o.hide_render = not airb or (shot == 'spare' and since > 1.9); o.location = (x, y + .6, -3 + ((t*2.6 + p) % 1)*7)
    R_ = Euler(rot, 'XYZ').to_matrix(); PK.location = Vector(root) + R_ @ Vector((0, .17, 1.22)); PK.rotation_euler = rot
    body(t, root, rot, **P); face(**v)
run(state)
