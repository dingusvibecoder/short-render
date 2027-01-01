# the village square at sunset, shared by two stories. Houses at y=7, the dark house on the hill behind
VIL = coll('village'); CUR[0] = VIL
mesh('vg', [(-60, -40, -.03), (60, -40, -.03), (60, 60, -.03), (-60, 60, -.03)], [(0, 1, 2, 3)], grass)
its = []
for k_ in range(1, 9):
    n = int(k_*6.5)
    for i in range(n): a = i/n*math.tau + k_*.3; its.append(((.84*k_*math.tau/n*.9, .78, .12), (k_*.84*math.cos(a), k_*.84*math.sin(a), rnd.uniform(-.02, .01)), a + math.pi/2))
blocks('plz', its, [rough_(mat('pv%d' % i, c, .55, coat=.1), tuple(q*.8 for q in c), tuple(q*1.15 for q in c), 4, .2) for i, c in enumerate([(.3, .24, .2), (.36, .29, .23), (.25, .21, .2)])], .035)
signm = mat('signm', (.03, .025, .03), .5); paperw = mat('paperw', (1, .96, .88), .6, emit=(1, .95, .85), strength=.7); redw = mat('redw', (1, .05, .03), .4, emit=(1, .03, .02), strength=6); darkw = rough_(mat('darkw', (.03, .025, .035), .8), (.02, .016, .025), (.045, .04, .055), 6, .3)
def house(x, y_, sc, roofc, label, wall_m=plaster, win=warmw, z=0):
    H = empty('hs', (x, y_, z)); H.scale = (sc,)*3; c = lambda o: child(o, H); fr = wood if wall_m is plaster else darkw
    c(box('hw', (3.5, 2.6, 2.4), (0, 1.3, 1.2), wall_m, .03)); R_ = rough_(mat('rf' + label, roofc, .7), tuple(q*.7 for q in roofc), tuple(q*1.2 for q in roofc), 7, .5)
    g = mesh('gb', [(-1.75, 0, 2.4), (1.75, 0, 2.4), (0, 0, 4.05), (-1.75, 2.6, 2.4), (1.75, 2.6, 2.4), (0, 2.6, 4.05)], [(0, 1, 2), (4, 3, 5), (0, 2, 5, 3), (1, 4, 5, 2)], wall_m); c(g)
    for sd in (-1, 1):
        for i in range(6): c(box('sh', (.46, 3.3, .1), (sd*(.2 + .335*i), 1.3, 4.1 - .315*i), R_, .03, (0, sd*.76, 0)))
    for bx in (-1.7, 1.7): c(box('bm', (.16, .14, 2.4), (bx, -.02, 1.2), fr, .02))
    c(box('bm', (3.5, .14, .16), (0, -.02, 2.4), fr, .02)); c(box('dr', (.85, .1, 1.55), (0, -.03, .78), wood2 if wall_m is plaster else darkw, .03)); c(ball('kn', (.3, -.12, .8), .05, goldm, sub=2))
    for bx in (-1.1, 1.1): c(box('wn', (.62, .08, .66), (bx, -.02, 1.35), win, .02)); c(box('w1', (.05, .1, .66), (bx, -.05, 1.35), fr)); c(box('w2', (.62, .1, .05), (bx, -.05, 1.35), fr)); c(box('ws', (.78, .18, .07), (bx, -.06, .99), fr, .02))
    c(box('ch', (.4, .4, 1.3), (1.1, 1.8, 3.9), stone[3], .04))
    if label: c(box('sg', (2.3, .1, .62), (0, -.1, 2.82), signm, .04)); t_ = text(label, .42 if len(label) < 7 else .33, (0, -.16, 2.82), paperw, extrude=.01); c(t_)
    return H
def lamp(x, y_):
    cyl('lp', .06, 2.9, (x, y_, 1.45), iron, 12); box('lh', (.3, .3, .38), (x, y_, 3.0), warmw, .05); cyl('lt', .26, .2, (x, y_, 3.28), iron, 4, r2=.02, rot=(0, 0, .785))
    l = bpy.data.lights.new('ll', 'POINT'); l.energy = 130; l.color = (1, .6, .25); l.shadow_soft_size = .2; o = link(bpy.data.objects.new('ll', l)); o.location = (x*.9, y_ - .35, 2.75)
for x in (-3.3, 3.3): lamp(x, 3.4)
for i, (x, y_, s_) in enumerate([(-9.5, 9, 1.3), (9.8, 10, 1.5), (-2.4, 13, 1.1), (3.4, 13, 1.3), (13, 7, 1.1), (-13, 12, 1.5), (7.2, 15, 1.4)]):
    cyl('tk', .22*s_, 2.4*s_, (x, y_, 1.2*s_), wood, 12); [ball('tl', (x + dx*s_, y_ + dy*s_, (2.9 + dz)*s_), r_*s_, leaf, sub=3) for dx, dy, dz, r_ in ((0, 0, .4, 1.15), (.7, .1, -.1, .8), (-.7, -.1, -.05, .85))]
for i in range(26): x = -13 + i*1.04; box('fc', (.12, .08, .95), (x, 6.2, .45), wood2, .02) if abs(abs(x) - 2.5) > .0 and not any(abs(x - h) < 2.0 for h in (-5, 0, 5)) else None
VSUN = sun((math.radians(63), 0, math.radians(-50)), 2.3, (1, .52, .25), .03); VFILL = area('vf', (4, -9, 5), 520, (.5, .55, 1), 6, (0, 2, 1)); VKEY = area('vk', (-2.5, -6, 3.5), 150, (1, .8, .6), 2, (0, 0, 1.2))
CL_V = [ball('cv', (x + dx, 42, z + dz), r_, mat('cloudv', (.9, .45, .35), 1, emit=(.9, .4, .3), strength=.25) if i == j == 0 else bpy.data.materials['cloudv'], (1.5, .5, .75), 3) for i, (x, z) in enumerate([(-14, 17), (9, 21), (20, 13)]) for j, (dx, dz, r_) in enumerate([(0, 0, 2.2), (2.6, -.4, 1.7), (-2.7, -.5, 1.6), (.9, 1.0, 1.6)])]
def sunset(): sky((.06, .09, .24), (.75, .26, .16), (1, .5, .2), 1.0)
def hair(g, m, style=0):
    c = lambda o: child(o, g.neck); c(box('h0', (.6, .54, .2), (0, .015, .5), m, .09, seg=5)); c(box('hb', (.59, .16, .42), (0, .2, .32), m, .07, seg=4))
    for sd in (-1, 1): c(box('hs', (.07, .34, .26), (sd*.285, .05, .38), m, .03, seg=3))
    if style == 0:
        for i in range(5): c(box('hf', (.15, .12, .17), (-.24 + .12*i, -.235, .455 + .02*(i % 2)), m, .045, (.2, .25*(i - 2)*.4, 0), 3))
        for i in range(4): c(cyl('ht', .1, .2, (-.2 + .13*i, .02, .64), m, 8, (.3, (i - 1.5)*.35, 0), .01))
    elif style == 1:
        for i, (x, z) in enumerate([(-.2, .56), (0, .62), (.2, .56), (-.12, .6), (.12, .61)]): c(ball('hc', (x, -.1 + .12*(i % 2), z), .15, m, sub=3))
    else: c(box('cap', (.61, .56, .16), (0, 0, .53), m, .07, seg=5)); c(box('pk', (.48, .3, .05), (0, -.36, .46), m, .02, seg=3))
def label(g, s_, size=.16): child(text(s_, size, (0, -.172, .36), paperw, extrude=.004), g.hip)
CUR[0] = ALWAYS
