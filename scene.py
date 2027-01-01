exec(open('common.py', encoding='utf8').read())
grass = noisy(mat('gq', (.13, .24, .05), .95), (.08, .16, .03), (.21, .33, .09), 2, bump=.4); bark = noisy(mat('bq', (.18, .11, .06), .95), (.1, .06, .03), (.27, .18, .11), 8, bump=.7); hiveq = noisy(mat('hvq', (.55, .36, .14), .9), (.38, .23, .08), (.7, .5, .22), 11, bump=.7); mudq = mat('mdq', (.13, .08, .04), .95); hole = mat('hlq', (.01, .006, .003), 1)
bY = mat('by', (.95, .5, .02), .5, emit=(.9, .45, .01), strength=.25); bK = mat('bk', (.02, .012, .008), .5); wing = mat('wgq', (.8, .88, .95), .1, trans=.7); petals = [mat('pt%d' % i, c_, .6) for i, c_ in enumerate(((.9, .12, .2), (.95, .75, .1), (.9, .9, .95), (.5, .15, .7)))]; glow = mat('glq', (1, .08, .04), .4, emit=(1, .06, .02), strength=3); cardq = mat('crq', (.05, .3, .8), .25, coat=.5); path = noisy(mat('ptq', (.42, .33, .2), .95), (.32, .24, .14), (.52, .42, .28), 4, bump=.3)
box('g', (120, 120, 4), (0, 62.0, -2), grass); box('g2', (120, 60, 4), (-61.5, -28, -2), grass); box('g3', (120, 60, 4), (66.5, -28, -2), grass); box('g4', (8, 55, 4), (2.5, -33.4, -2), grass)   # leaves a pond hole at x -1.5..6.5, y -5.9..2
POND = water('pond', 8.4, -.12, (.02, .16, .2), amp=.02, res=90); POND.location = (2.5, -1.95, -.12); box('pb', (9, 9, .2), (2.5, -1.95, -2.6), mudq); PW = [box('pw', s_, p_, mudq) for s_, p_ in (((8.4, .2, 2.6), (2.5, 2.05, -1.4)), ((8.4, .2, 2.6), (2.5, -5.95, -1.4)), ((.2, 8.2, 2.6), (-1.55, -2, -1.4)), ((.2, 8.2, 2.6), (6.55, -2, -1.4)))]
LAWN = box('lawn', (8.2, 8.2, .3), (2.5, -1.95, -.151), grass)      # covers the pond in every other shot
for k in range(40):
    x = rnd.uniform(-26, 26); y = rnd.uniform(13, 34); h = rnd.uniform(4, 7); cyl('tk', .22, h, (x, y, h/2), bark, 10, r2=.12); [ball('cr', (x + rnd.uniform(-.9, .9), y, h - q*.9 + .3), rnd.uniform(1.3, 2.3), leaf, (1, 1, .85), 3) for q in range(2)]
for k in range(320):
    x, y = rnd.uniform(-7, 9), rnd.uniform(2.3, 12); h = rnd.uniform(.12, .38); cyl('gs', .013, h, (x, y, h/2), leaf, 4, rot=(rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), 0), r2=.002)
    if k % 3 == 0: ball('fl', (x, y, h + .02), .045, petals[k % 4], (1, 1, .5), 2)
TR = [cyl('bt', .34, 5, (-1.9, 1.2, 2.5), bark, 20, r2=.24), cyl('bb', .1, 2.6, (-.8, 1.0, 2.62), bark, 12, rot=(0, math.radians(80), 0), r2=.05)] + [ball('bc', (-1.9 + rnd.uniform(-1.8, 1.8), 1.8 + rnd.uniform(-.5, 1.2), rnd.uniform(4.2, 5.6)), rnd.uniform(1, 1.6), leaf, sub=3) for _ in range(9)]
HIVE = empty('hive', (-.35, .8, 2.12)); [child(ball('hv', (0, 0, .24 - i*.095), .17 + .1*math.sin((i+.7)/7*math.pi), hiveq, (1, 1, .42), 4), HIVE) for i in range(7)]; child(ball('ho', (.03, -.235, -.12), .05, hole, (1, .6, 1), 3), HIVE)
# one bee, 170 linked copies
def bee():
    vs, fs, ms = [], [], []
    def el(c, r, m, n=8, k=6):
        b = len(vs)
        for i in range(k+1):
            for j in range(n): a, h = 2*math.pi*j/n, math.pi*i/k; vs.append((c[0] + r[0]*math.cos(h), c[1] + r[1]*math.sin(h)*math.cos(a), c[2] + r[2]*math.sin(h)*math.sin(a)))
        for i in range(k):
            for j in range(n): fs.append((b+i*n+j, b+i*n+(j+1) % n, b+(i+1)*n+(j+1) % n, b+(i+1)*n+j)); ms.append(m(i) if callable(m) else m)
    el((-.55, 0, 0), (.75, .42, .42), lambda i: i % 2, 10, 8); el((.35, 0, .05), (.4, .38, .38), 0); el((.85, 0, 0), (.25, .28, .26), 1)
    for s_ in (-1, 1): el((.05, s_*.55, .5), (.28, .6, .04), 2)
    me = bpy.data.meshes.new('bee'); me.from_pydata(vs, [], fs); [me.materials.append(m) for m in (bY, bK, wing)]
    for p, m in zip(me.polygons, ms): p.material_index = m; p.use_smooth = True
    return me
BM = bee(); BEES = [link(bpy.data.objects.new('be', BM)) for _ in range(190)]; BP = [(rnd.uniform(0, 6.28), rnd.uniform(-1, 1), rnd.uniform(.25, 1), rnd.uniform(.7, 1.6), rnd.random()) for _ in BEES]
def swarm(t, cx, cy, cz, r, n=190, flat=1.0, stretch=(0, 0), size=.03, gap=.25):
    for i, (o, (a, z, d, sp, p)) in enumerate(zip(BEES, BP)):
        o.hide_render = i >= n; a2 = a + t*3.4*sp; q = gap + (r-gap)*d; w = math.sqrt(max(0, 1 - z*z*.8)); x = cx + q*w*math.cos(a2) + .09*math.sin(t*17*sp + a*5) - stretch[0]*p; y = cy + q*w*math.sin(a2) + .09*math.cos(t*15*sp + a*3) - stretch[1]*p; h = cz + flat*q*z + .08*math.sin(t*19 + a*7); o.location = (x, y, max(.1, h)); o.rotation_euler = (.3*math.sin(t*20 + a), .2*math.sin(t*23 + p*9), a2 + math.pi/2); o.scale = [size*(.8 + .5*p)]*3
CAR, DOOR = make_car((.75, .05, .04), (6.0, 7.2, 0)); CROSS = crosses(.8); DR = [ball('dr', (0, 0, 0), rnd.uniform(.012, .04), wing, sub=2) for _ in range(80)]; DV = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(1.4, 3.6)) for _ in DR]
STG = [ball('sg', (0, 0, 0), .011, glow, sub=2) for _ in range(4)]; CARD = box('cd', (.1, .008, .065), (0, 0, 0), cardq, .004)
sky((.1, .3, .66), (.45, .68, .9), (.75, .84, .82), 1.0); sun((math.radians(44), math.radians(-22), math.radians(-18)), 3.8, (1, .94, .8)); area('fl', (0, -4, 3), 110, (.9, .96, 1), 3, (0, 0, 1))
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin; wet = shot == 'water'; LAWN.hide_render = wet; POND.hide_render = not wet; wave_(POND, t) if wet else None
    for o in CROSS + DR + STG + [CARD]: o.hide_render = True
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); root = (0, 0, 0); rot = (0, 0, 0); P = {}; HIVE.rotation_euler = (.1*s(t*14)*(shot == 'swarm'), .12*s(t*12)*(shot == 'swarm'), 0); DOOR.rotation_euler = (0, 0, 0); CAR.location = (6.0, 7.2, 0)
    if shot == 'swarm':
        k = smooth(.7, 1.4, since); root = (.45, -.25, 0); rot = (-.06*k, 0, -.45); P = dict(**both(lift=1.1 + .5*k, bend=1.1 + .5*k, out=.35), head=[(X, -.35 + .2*k), (Z, -.35)]); v.update(wide=1, fear=1, open=.9); swarm(t, -.25 + .55*k, .6 - .8*k, 2.05 - .4*k, .55 + .5*u, gap=.3, size=.034)
        if u < .6: shoot((.75, -3.0, 1.35), (.05, .2, 1.62), 34, 5, .008, t)
        else: shoot((-1.6, -3.3, 1.5), (.2, 0, 1.3), 34, 5, .01, t)
    elif shot == 'swat':
        root = (.4, -.6, 0); q = t*9; rot = (0, 0, .4*s(t*3)); P = dict(**arm('l', lift=1.6 + .8*s(q), bend=.5, out=.4 + .4*s(q*.7)), **arm('r', lift=1.6 - .8*s(q), bend=.5, out=.4 - .4*s(q*.8)), head=[(Z, .5*s(q*.5))], thigh_l=[(Y, -.12)], thigh_r=[(Y, .12)]); v.update(angry=1, open=.9, squint=.4); swarm(t, .4, -.6, 1.35, .75 + .35*u, gap=.42, size=.034)
        for c_ in CROSS: c_.hide_render = since < 1.0; c_.location = (.4, -1.2, 2.15); c_.scale = [.8]*3
        shoot((-.3, -4.2, 1.5), (.35, -.5, 1.3), 36, 5, .006, t)
    elif shot == 'run':
        x = .9 + 3.6*u; root = (x, 3.4, 0); rot = (.1, 0, heading(1, -.1)); P = dict(running(t), **both(lift=1.0, bend=2.0, inn=.45, fin=.3), head=[(X, .2)]); v.update(fear=1, squint=.5, open=.4); swarm(t, x - .55, 3.5, 1.35, .6, stretch=(.9, 0), flat=.8, gap=.1, size=.036); shoot((x + .9, -2.4, 1.5), (x - .3, 3.4, 1.0), 42, 6, .008, t)
    elif wet:
        k = smooth(0, .55, since); root = (2.5, -1.9 + 1.6*(1-k), -1.75 + 1.9*(1-k) + .6*s(k*math.pi) + .06*s(t*3)); P = dict(**both(lift=.5, bend=.4, out=.6 + .25*s(t*4)), thigh_l=[(X, -.4 + .3*s(t*5))], thigh_r=[(X, -.4 - .3*s(t*5))], calf_l=[(X, .6)], calf_r=[(X, .6)], head=[(X, -.35*k)]); v.update(wide=.8, fear=.8, open=.1); swarm(t, 2.5, -1.9, .62, .95, flat=.45, gap=.15, size=.036); a = since - .5
        for o, (x, y, z) in zip(DR, DV):
            h = -.1 + z*a - 3.6*a*a
            if 0 < a < 1 and h > -.1: o.hide_render = False; o.location = (2.5 + x*(.3 + a), -1.9 + y*(.3 + a), h)
        for c_ in CROSS: c_.hide_render = since < 1.2; c_.location = (2.5, -2.6, 1.7); c_.scale = [.9]*3
        shoot((2.2, -7.4, 1.9), (2.5, -1.9, .35), 32, 6, .006, t)
    elif shot == 'car':
        k = min(1, since/1.5); inn = since > 1.65; m = smooth(1.75, 2.0, since); DOOR.rotation_euler = (0, 0, 1.15*(1-m)); seat_ = (6.0 - .28, 7.2 - .3, -.33)
        if not inn: root = (1.5 + 4.0*k, 3.4 + 2.4*k, 0); rot = (.08, 0, heading(4, 2.4)); P = dict(running(t), **both(lift=1.0, bend=2.0, inn=.45, fin=.3)); swarm(t, root[0] - .9, root[1] - .5, 1.3, .7, stretch=(1.8, 1), flat=.8, gap=.1, size=.036)
        else: root = seat_; rot = (0, 0, math.pi/2); P = dict(sitting(), **both(lift=.45, bend=.7), head=[(Z, -.7), (X, .05)]); swarm(t, 5.7, 5.5, 1.3, .9, n=150, flat=.7, gap=.1, size=.036)
        v.update(fear=.8 - .4*m, open=.6 - .4*m); shoot((3.6 + .8*u, 1.3, 1.6), (5.5, 7, 1.0), 33, 7, .004, t) if not inn else shoot((5.0, 3.4, 1.5), (5.75, 6.9, 1.05), 38, 5, t=t)
    else:
        for o in BEES: o.hide_render = True
        root = (3.4, 4.4, 0); rot = (0, 0, .1); q = s(since*5); P = dict(**arm('l', lift=.35, bend=1.2, inn=.3, fin=.6), **arm('r', lift=.3, bend=1.15 + .12*q, inn=.45, fin=.6 + .15*q), head=[(X, .35), (Z, .1)]); v.update(squint=.4)
        bpy.context.view_layer.update(); body(t, root, rot, **P); bpy.context.view_layer.update(); mw = ARM.matrix_world; a_, b_ = (mw @ ARM.pose.bones['lowerarm_l'].head), (mw @ ARM.pose.bones['lowerarm_l'].tail); d_ = b_ - a_
        for i, o in enumerate(STG): o.hide_render = since > .9 + i*.55; o.location = a_ + d_*(.35 + .17*i) + Vector((0, -.045, .025))
        CARD.hide_render = False; CARD.location = a_ + d_*(.62 + .3*q) + Vector((0, -.07, .045)); CARD.rotation_euler = (.6, .3, .2)
        if u < .6: shoot((3.0, 2.7, 1.45), (3.4, 4.3, 1.22), 40, 3.5, t=t)
        else: shoot((3.7, 1.1, 1.45), (3.5, 4.4, 1.15), 40, 5, t=t)
    body(t, root, rot, **P); face(**v)
run(state)
