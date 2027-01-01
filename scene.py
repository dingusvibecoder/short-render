exec(open('common.py', encoding='utf8').read())
shell = mat('sh', (.72, .72, .7), .45); trimq = mat('tm', (.5, .5, .5), .5); seatq = noisy(mat('st', (.03, .09, .28), .7), (.02, .07, .22), (.05, .13, .36), 40, bump=.2); headq = mat('hq', (.72, .74, .78), .7); carpet = noisy(mat('cp', (.07, .08, .13), .95), (.05, .06, .1), (.1, .11, .17), 30); lampq = mat('lq', (1, .97, .9), .3, emit=(1, .96, .88), strength=4)
yel = mat('ymq', (1, .66, .02), .45, emit=(1, .6, .01), strength=.25); tube = mat('tbq', (.8, .85, .85), .2, trans=.4); beltq = mat('blq', (.05, .05, .06), .6); skyq = mat('skq', (.3, .6, 1), .5, emit=(.28, .55, 1), strength=2.6); cloudm = mat('cdq', (1, 1, 1), 1, emit=(.85, .92, 1), strength=.5); paper = mat('ppq', (.9, .88, .82), .8); red = mat('redx', (.8, .02, .02), .35, emit=(.8, .02, .02), strength=1.7); gl = mat('glq', (.8, .9, .95), .03, trans=.9); cabin = []
WY, WZ = 1.28, 1.12                      # window wall at +Y; seats face -X... the man faces -X, window on his right (+Y)
def add(o): cabin.append(o); return o
add(box('fl', (9, 3.2, .08), (0, -.3, -.04), carpet)); add(box('ce', (9, 2.2, .08), (0, -.3, 2.28), shell)); add(box('bin', (9, .62, .42), (0, .88, 1.98), shell, .12, seg=4)); add(box('bin2', (9, .03, .03), (0, .56, 1.84), lampq))
add(box('low', (9, .1, .84), (0, WY, .42), shell, .02)); add(box('up', (9, .1, .55), (0, WY, 1.62), shell, .02)); XW = [-2.4 + .8*i for i in range(7)]
for i in range(8): add(box('mid', (.5, .1, .56), (-2.8 + .8*i, WY, WZ), shell, .02))
for x in XW:
    add(torus('wr', .185, .03, (x, WY - .05, WZ), trimq, (math.pi/2, 0, 0), sq=(.82, 1.15, 1)))
add(box('rw', (9, .1, 2.3), (0, -2.3, 1.1), shell)); add(box('bulk', (.1, 3.6, 2.4), (-4.4, -.4, 1.1), shell)); add(box('bulk2', (.1, 3.6, 2.4), (4.4, -.4, 1.1), shell))
SKY = add(box('sky', (14, .05, 5), (0, WY + 2.2, 1.1), skyq)); PUF = [ball('pu', (rnd.uniform(-6, 6), WY + rnd.uniform(1.4, 2.0), rnd.uniform(-.2, 1.4)), rnd.uniform(.15, .45), cloudm, (1.8, .3, .7), 3) for _ in range(22)]; cabin += PUF; PX = [o.location.x for o in PUF]
GLS = [box('gw', (.3, .012, .42), (x, WY + .02, WZ), gl, .004) for x in XW]; HW = 3             # the one that breaks is at x=0
def seat(x, y):
    add(box('s1', (.5, .48, .15), (x, y, .43), seatq, .06, seg=4)); add(box('s2', (.15, .48, .78), (x + .3, y, .84), seatq, .07, (0, .16, 0), 4)); add(box('s3', (.13, .36, .2), (x + .37, y, 1.24), headq, .06, (0, .16, 0), 4)); add(box('s5', (.4, .36, .34), (x, y, .18), trimq, .03))
    for sy in (-1, 1): add(box('s4', (.44, .055, .05), (x - .02, y + sy*.27, .66), trimq, .02))
for r in range(-3, 4):
    for y in (.82, .26):
        if r >= 0: seat(r*.95 + .12, y)
    for y in (-1.25, -1.8):
        if r >= -1: seat(r*.95 + .12, y)
def mask(x, y):
    e = empty('mk', (x, y, 0)); c = lambda o: child(o, e); c(cyl('m1', .052, .075, (0, 0, 0), yel, 28, r2=.038, bevel=.008)); c(ball('m2', (0, 0, -.075), .04, tube, (1, .6, 1.3), 3)); c(cyl('m3', .005, .9, (0, .02, .48), tube, 8)); return e
MK = [(mask(x, y), x, y) for x in (-1.9 + .95*i for i in range(5)) for y in (.82, .26)]; MM = mask(0, 0)
BL = [box('b1', (.055, .44, .012), (0, 0, 0), beltq, .004), box('b2', (.07, .1, .03), (0, 0, 0), chrome, .008)]
SH = [box('sg', (rnd.uniform(.02, .07), .006, rnd.uniform(.02, .07)), (0, 0, 0), gl) for _ in range(50)]; SV = [(rnd.uniform(-.5, .5), rnd.uniform(.5, 2.5), rnd.uniform(-.5, .5)) for _ in SH]
PP = [box('pp', (.16, .21, .003), (0, 0, 0), paper) for _ in range(26)]; PV = [(rnd.uniform(-2.2, 2.2), rnd.uniform(-1.8, .4), rnd.uniform(.7, 1.9), rnd.random()) for _ in PP]; ST = [cyl('sl', .0016, .5, (0, 0, 0), cloudm, 5) for _ in range(60)]; SP = [(rnd.uniform(-1, 1), rnd.uniform(-.7, .7), rnd.random()) for _ in ST]
# outside view
PL = empty('pl'); c = lambda o: child(o, PL); wht = mat('wtq', (.85, .87, .9), .25, coat=.6); blu = mat('buq', (.03, .12, .5), .3, coat=.6)
c(cyl('fu', .62, 8, (0, 0, 0), wht, 40, rot=(0, math.pi/2, 0))); c(ball('no', (-4, 0, 0), .62, wht, (1.9, 1, 1), 4)); c(ball('ta', (4, 0, .08), .62, wht, (2.9, .98, .95), 4)); c(box('st', (8.4, 1.25, .12), (.2, 0, -.05), blu, .03)); c(box('cw', (.2, .75, .17), (-4.75, 0, .3), black, .05))
for sy in (-1, 1):
    for i in range(18): c(box('wi', (.12, .02, .17), (-3.0 + i*.36, sy*.6, .17), black, .02))
    w = c(box('wg', (1.5, 5.2, .11), (.9, sy*3.0, -.3), wht, .05, (sy*.07, 0, sy*-.45))); c(cyl('en', .3, 1.2, (-.1, sy*2.0, -.68), blu, 28, rot=(0, math.pi/2, 0), bevel=.05)); c(box('ht', (.8, 1.9, .07), (5.2, sy*1.0, .3), wht, .03, (0, 0, sy*-.45)))
c(box('vt', (1.3, .08, 1.9), (5.1, 0, 1.2), blu, .04, (0, .55, 0)))
OC = [ball('oc', (rnd.uniform(-22, 22), rnd.uniform(17, 44), rnd.uniform(-22, 3)), rnd.uniform(1, 2.6), cloudm, (1.7, 1, .55), 3) for _ in range(44)]; OP = [o.location.copy() for o in OC]
sky((.06, .18, .5), (.3, .5, .85), (.6, .72, .88), .55); BGN = S.world.node_tree.nodes['Background']; SUN = sun((math.radians(50), math.radians(15), math.radians(20)), 3); KEY = area('key', (-1.5, -1.5, 2.1), 30, (1, .95, .88), 1, (0, .5, 1)); WIN = area('win', (0, 1.2, 1.15), 22, (.7, .85, 1), .5, (-.2, 0, 1)); AMB = area('amb', (-3.2, -.2, 1.9), 34, (.9, .95, 1), 1.2, (0, .5, 1)); CROSS = crosses(.4); R_ = -math.pi/2
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin; out = shot == 'dive' and u < .55
    for o in cabin + GLS + BL: o.hide_render = out
    for o in list(PL.children) + OC: o.hide_render = not out
    for o in SH + PP + ST + CROSS: o.hide_render = True
    for o in (KEY, WIN, AMB): o.hide_render = out
    SUN.hide_render = not out; BGN.inputs['Strength'].default_value = 1.1 if out else .55
    for o, x in zip(PUF, PX): o.location.x = ((x + 6 + t*3.5) % 12) - 6
    GLS[HW].hide_render = True; broke = shot == 'blow'; drop = {'blow': 0, 'suck': smooth(1.0, 1.5, since)}.get(shot, 1)
    for e, x, y in MK:
        near = abs(x) < .1 and y > .5
        for o in e.children: o.hide_render = out or drop < .02 or (near and shot in ('mask', 'help', 'dive'))
        e.location = (x + -.28 + .05*s(t*4 + x*3), y + .1*(shot in ('suck', 'mask')) + .04*s(t*5 + x), 1.42 + .5*(1-drop)); e.rotation_euler = (.25*s(t*4 + x), .2*s(t*5 + y), 0)
    for o in MM.children: o.hide_render = True
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); root = (.16, .82, -.45); rot = (0, 0, R_); sit = dict(thigh_l=[(X, -1.5)], thigh_r=[(X, -1.5)], calf_l=[(X, 1.45)], calf_r=[(X, 1.45)]); wind = shot in ('blow', 'suck', 'mask')
    BL[0].location = (-.05, .82, .66); BL[1].location = (-.1, .82, .675)
    if wind:
        for o, (x, y, p) in zip(ST, SP): q = (t*3.2 + p) % 1; o.hide_render = False; z = 1.12 + y*(1-q)*.9; o.location = (x*(1-q)*1.3, -1.2 + 2.5*q, z); o.rotation_euler = (math.pi/2 - .3*y*(1-q), 0, .5*x*(1-q))
        for o, (x, y, z, p) in zip(PP, PV): q = (t*.9 + p) % 1; w = q*q; o.hide_render = False; o.location = (x*(1-w), y + (1.35 - y)*w, z + (1.12 - z)*w); o.rotation_euler = (t*9*p + p*9, t*7 + p*5, t*5*p); o.scale = [1 - .6*w]*3
    if broke:
        for o, (x, y, z) in zip(SH, SV):
            if since < 1.1: o.hide_render = False; o.location = (x*since*.8 + x*.15, WY - .05 + (y*since if y > 1.3 else -y*since*.9), WZ + z*since + z*.3 - .8*since*since); o.rotation_euler = (since*9*x, since*8*z, since*7)
        P = dict(sit, **arm('r', lift=1.0, bend=.9, out=.3), **arm('l', lift=1.0, bend=1.9, inn=.3), head=[(Z, .5), (X, .1)], spine_01=[(Y, -.12)]); v.update(wide=1, fear=1, open=1); shoot((-1.75 + .2*u, -.35, 1.35), (.02, .95, 1.1), 27, 5, .016, t)
    elif shot == 'suck':
        k = .5 + .5*s(t*6); P = dict(sit, **arm('r', lift=1.2, bend=.4, out=.9), **arm('l', lift=1.1, bend=.8, out=-.1), head=[(Z, .7), (Y, -.15)], spine_01=[(Y, -.3 - .1*k)]); v.update(fear=1, open=.9, squint=.3)
        if u < .6: shoot((-2.0, -.55, 1.55), (-.02, .9, 1.02), 29, 5, .014, t)
        else: BL[1].scale = [1.3]*3; shoot((-.85, .1, 1.12), (-.06, .82, .68), 32, 3, .008, t)
    elif shot == 'mask':
        k = smooth(.5, 1.2, since); m = smooth(1.3, 1.9, since); P = dict(sit, **arm('r', lift=.9 + .9*k*(1-m), bend=1.0 + .9*m, inn=.25, fin=.3*m), **arm('l', lift=.6 + .2*m, bend=1.5 + .3*m, inn=.35, fin=.35), head=[(X, -.25*(1-m)), (Y, -.05)]); v.update(wide=1 - .6*m, fear=1, open=.5*(1-m))
        for o in MM.children: o.hide_render = False
        a = Vector((-.3, .84, 1.5)).lerp((-.035, .815, 1.185), m); MM.location = a; MM.rotation_euler = (0, -math.pi/2*m*.9, 0)
        if u < .45: shoot((-1.9, -.5, 1.3), (-.1, .8, 1.25), 30, 4, .01, t)
        else: shoot((-1.15, .25, 1.3), (-.02, .82, 1.17), 40, 3.5, .006, t)
    elif shot == 'help' or (shot == 'dive' and not out):
        P = dict(sit, **(arm('l', lift=.9, bend=.8, out=.35) if shot == 'help' else arm('l', lift=.35, bend=.9)), **arm('r', lift=.35, bend=.9), head=[(Z, -.35*(shot == 'help'))]); v.update(squint=.2, fear=.4)
        for o in MM.children: o.hide_render = False
        MM.location = (-.035, .815, 1.185); MM.rotation_euler = (0, -math.pi/2*.9, -.35*(shot == 'help')); 
        if shot == 'help': MM.location = (-.03, .76, 1.185)
        tl = 0 if shot == 'help' else .22; shoot((-1.7, -.3, 1.42 + tl), (-.05, .75, 1.08), 32, 4, .004 if not tl else .014, t)
    elif out:
        k = u/.55; PL.location = (-3.5*k + 2.0, 15, 3.2 - 6.5*k); PL.rotation_euler = (-.2, -.45 - .1*s(t), -.35); P = dict(); root = (0, -60, 0)
        for o, p in zip(OC, OP): o.location = (p.x + 7*since, p.y, p.z + 6*since)
        shoot((-2.5, -5.5, 0), (-.3, 15, -.3*k), 32, 11, .006, t)
    else:
        P = dict(sit, **arm('r', lift=.12, bend=1.05, inn=.35, fin=.55), **arm('l', lift=.12, bend=1.05, inn=.35, fin=.55), head=[(X, .3*(1 - smooth(1.2, 1.7, since)))]); v.update(open=.15); BL[1].scale = [1.3]*3
        for e, x, y in MK:
            for o in e.children: o.hide_render = True
        GLS[HW].hide_render = False
        if u < .45: shoot((-.95, .0, 1.1), (-.06, .82, .7), 32, 3, t=t)
        else: shoot((-1.8, -.35, 1.35), (0, .8, 1.02), 32, 4, t=t)
    body(t, root, rot, **P); face(**v)
run(state)
