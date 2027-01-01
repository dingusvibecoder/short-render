K_ = open('kit.py', encoding='utf8').read(); exec(K_[:K_.index('# ================= the dungeon hall')]); exec(open('village.py', encoding='utf8').read())
def tint(n, c): return rough_(mat(n, c, .75), tuple(q*.92 for q in c), tuple(min(1, q*1.05) for q in c), 45, .2)
blue, green, red_ = tint('sb', (.03, .16, .6)), tint('sg', (.05, .38, .12)), tint('sr', (.62, .03, .03)); dark = tint('dk', (.03, .03, .05)); brownh = rough_(mat('bh', (.09, .04, .02), .6, coat=.15), (.06, .025, .012), (.12, .055, .028), 14, .4); blackh = rough_(mat('kh', (.02, .016, .02), .5, coat=.2), (.014, .01, .014), (.035, .03, .035), 14, .4)
skin3 = mat('skin3', (.36, .17, .09), .5); lilac = mat('lil', (.42, .55, .3), .5); robe = tint('robe', (.07, .02, .13)); yel_i = mat('yi', (1, .75, .05), .2, coat=1, emit=(1, .7, .05), strength=2)
B_ = Guy(skin, blue, blue, dark, browni); hair(B_, brownh, 0); label(B_, '100%'); G_ = Guy(skin3, green, green, dark, browni); hair(G_, blackh, 1); label(G_, '0%'); R_ = Guy(skin2, red_, red_, dark, greeni); hair(R_, red_, 2); label(R_, 'ZZZ')
EX = []
for i, (sk, sh_, st, hr) in enumerate([(skin2, jeans, 0, blackh), (skin, pj, 1, brownh), (skin3, redv, 2, goldm), (skin, tint('pk', (.5, .12, .35)), 0, goldm), (skin2, tint('tl', (.03, .35, .35)), 1, brownh)]): g = Guy(sk, sh_, sh_, dark, browni); hair(g, hr, st); EX.append(g)
W = Guy(lilac, robe, robe, robe, yel_i, 1.05); c = lambda o: child(o, W.neck)
c(cyl('br', .62, .04, (0, .02, .5), robe, 40)); c(cyl('hc', .36, .5, (0, .03, .76), robe, 30, r2=.19)); c(cyl('hc2', .2, .42, (.05, .03, 1.15), robe, 30, (0, .28, 0), .02)); c(torus('hb', .355, .035, (0, .03, .56), goldm)); c(cyl('nose', .07, .24, (0, -.35, .2), lilac, 16, (math.pi/2 - .25, 0, 0), .015))
for sd in (-1, 1): c(box('hr', (.09, .42, .6), (sd*.31, .05, .12), fur, .04)); c(cyl('er', .1, .42, (sd*.42, .02, .28), lilac, 10, (0, sd*1.35, 0), .01))
child(box('skirt', (.74, .46, .5), (0, 0, -.22), robe, .08), W.hip)
# a phone, and the giant battery with its workers
scr = mat('scr', (.1, .8, .3), .3, emit=(.1, .9, .3), strength=1.6); PH = empty('ph'); child(box('pb', (.2, .035, .38), (0, 0, 0), black, .025, seg=3), PH); PS = child(box('ps', (.175, .012, .34), (0, -.017, 0), scr, .01), PH); PB = child(box('pi', (.09, .01, .16), (0, -.026, 0), paperw, .01), PH)
BH = coll('battery'); CUR[0] = BH; X0 = 300; NR = 6; PW, RH = 3.5, .62
shell = mat('shell', (.03, .32, .16), .3, .2, coat=.6, emit=(.02, .5, .2), strength=.18); inner = rough_(mat('inn', (.03, .06, .07), .6), (.02, .04, .05), (.045, .085, .1), 5, .2); divm = mat('divm', (.6, .75, .8), .1, trans=.7, coat=1); ledL = mat('ledL', (.05, .3, 1), .4, emit=(.05, .3, 1), strength=3); ledR = mat('ledR', (.1, 1, .3), .4, emit=(.1, 1, .3), strength=3)
Hh = NR*RH; box('bb', (PW + .3, .15, Hh + .3), (X0, .62, Hh/2 + .7), inner, .03); WL = box('bl', (.16, 1.0, Hh + .46), (X0 - PW/2 - .08, .15, Hh/2 + .7), shell, .06, seg=4); WR = box('br', (.16, 1.0, Hh + .46), (X0 + PW/2 + .08, .15, Hh/2 + .7), shell, .06, seg=4)
box('bt', (PW + .32, 1.0, .18), (X0, .15, Hh + .87), shell, .06, seg=4); box('bq', (PW + .32, 1.0, .18), (X0, .15, .55), shell, .06, seg=4); box('bn', (.9, .6, .3), (X0, .15, Hh + 1.1), steel, .08, seg=4)
for r in range(1, NR): box('sh', (PW, .85, .05), (X0, .18, .68 + RH*r), shell, .012)
for r in range(NR): box('dv', (.05, .8, RH*.34), (X0, .2, .68 + RH*r + RH*.82), divm, .01); box('ll', (PW*.47, .03, .025), (X0 - PW*.25, .5, .66 + RH*(r+1) - .05), ledL); box('lr', (PW*.47, .03, .025), (X0 + PW*.25, .5, .66 + RH*(r+1) - .05), ledR)
DOORB = empty('dorb', (X0 - PW/2 - .16, -.36, 0)); child(box('db', (PW + .32, .1, Hh + .5), (PW/2 + .16, 0, Hh/2 + .7), shell, .04), DOORB); child(text('100%', 1.0, (PW/2 + .16, -.07, Hh/2 + .9), paperw, extrude=.02), DOORB)
box('ped', (4.6, 2.4, .5), (X0, .3, .2), stone[2], .06); mesh('bg', [(X0-30, -30, 0), (X0+30, -30, 0), (X0+30, 14, 0), (X0-30, 14, 0)], [(0, 1, 2, 3)], slab[0])
CUTS = [box('cr', (.024, .02, rnd.uniform(.3, .7)), (X0 + PW/2 + .08 + rnd.uniform(-.05, .05), -.37, .9 + .55*i), mat('crk', (1, .2, .03), .4, emit=(1, .1, .01), strength=2.2) if i == 0 else bpy.data.materials['crk'], .004, (0, rnd.uniform(-.6, .6), 0)) for i in range(7)]
AK = area('ak', (X0 - 2.5, -5, 5), 330, (.7, 1, .8), 3, (X0, 0, 2.3)); AR = area('ar', (X0 + 3.5, -3, 2), 120, (.5, .4, 1), 2, (X0, 0, 2)); HOTL = area('hl', (X0, -3, .6), 0, (1, .2, .03), 3, (X0, 0, 2.4))
BF = [flame('bf%d' % i, i + 3, 1.5) for i in range(7)]; 
def mini():
    bm = bmesh.new()
    def add(sz, lo, mi, bev=0):
        t_ = bmesh.ops.create_cube(bm, size=1); bmesh.ops.transform(bm, matrix=Matrix.Translation(lo) @ Matrix.Diagonal((*sz, 1)), verts=t_['verts'])
        for f_ in {f_ for v_ in t_['verts'] for f_ in v_.link_faces}: f_.material_index = mi
    add((.13, .08, .13), (0, 0, .17), 0); add((.055, .07, .1), (-.033, 0, .05), 1); add((.055, .07, .1), (.033, 0, .05), 1); add((.045, .07, .12), (-.09, 0, .17), 2); add((.045, .07, .12), (.09, 0, .17), 2); add((.135, .12, .12), (0, 0, .3), 2); bmesh.ops.bevel(bm, geom=list(bm.edges), offset=.012, segments=2, affect='EDGES')
    add((.022, .01, .034), (-.03, -.062, .31), 3); add((.022, .01, .034), (.03, -.062, .31), 3); add((.15, .135, .05), (0, 0, .365), 4)
    me = bpy.data.meshes.new('mini'); bm.to_mesh(me); bm.free()
    for m in (orange, jeans, skin, ink, goldm): me.materials.append(m)
    return me
ME = mini(); WK = []
for r in range(NR):
    for i in range(8): o = link(bpy.data.objects.new('wk', ME)); o.scale = (1.28,)*3; WK.append((o, r, i, rnd.random()))
CUR[0] = ALWAYS
# witch's room
RM = coll('room'); CUR[0] = RM; RX = 200
for i in range(16): box('rp', (.48, .1, 5), (RX - 3.9 + .5*i, 2.4, 2.5), darkw if i % 3 else wood, .02)
box('rf', (9, 9, .1), (RX, -1, -.05), wood, .01); box('rt', (2.9, 1.0, .12), (RX, -.1, .92), wood2, .03); [box('rl', (.14, .14, .9), (RX + x, y_, .45), wood2, .02) for x in (-1.3, 1.3) for y_ in (-.45, .25)]
for i, (x, h_, m_) in enumerate([(-1.15, .3, scr), (-.88, .2, yel_i), (1.0, .26, mat('pot', (.6, .1, .9), .2, emit=(.6, .1, .9), strength=2))]): cyl('jr', .1, h_, (RX + x, .1, .98 + h_/2), m_, 20, bevel=.02); cyl('jl', .06, .06, (RX + x, .1, 1.01 + h_), wood, 12)
cyl('cn', .06, .3, (RX + 1.25, -.25, 1.13), tooth, 16); CFL = flame('cfl', 9, 1.8); CFL.scale = (.16, 1, .3); [box('shf', (2.2, .3, .07), (RX - 1.9, 2.2, z), wood2, .01) for z in (2.5, 3.4)]; [cyl('sj', .11, .3, (RX - 2.7 + .32*i, 2.15, 2.69 + .9*(i % 2)), (scr, ruby, yel_i, goldm)[i % 4], 14, bevel=.02) for i in range(6)]
area('r1', (RX + 1.7, -1.4, 1.7), 42, (1, .55, .2), .5, (RX, .5, 1.5)); area('r2', (RX - 2.5, -1.8, 2.8), 70, (.25, 1, .4), 1.2, (RX, .5, 1.4)); area('r3', (RX, 1.9, 3.8), 50, (.55, .25, 1), 1.5, (RX, .3, 1.4))
CUR[0] = ALWAYS
HS = [house(-5, 7, 1.15, (.06, .15, .5), '100%'), house(0, 7.6, 1.15, (.08, .35, .12), '0% FIRST'), house(5, 7, 1.15, (.5, .05, .05), 'SLEEP')]; DH_ = house(-6.2, 16, 1.9, (.03, .025, .04), '', darkw, redw, 1.6); cyl('dhill', 7, 2.2, (-6.2, 18, .5), grass, 40, r2=5)
for o in [o for h in HS + [DH_] for o in h.children_recursive] + [bpy.data.objects['dhill']]:
    for c_ in list(o.users_collection): c_.objects.unlink(o)
    VIL.objects.link(o)
PODI = box('pod', (1.3, 1.1, .7), (0, 0, .35), stone[3], .05)
GUYS = (LEO, KING, KPJ, BRO, B_, G_, R_, W, *EX)
def zoomto(a, b, u): return tuple(p + (q - p)*u for p, q in zip(a, b))
def sets(w):
    for c_, n in ((VIL, 'v'), (BH, 'b'), (RM, 'r')): c_.hide_render = n != w
def phone(g, side, pct=1, rot=(1.5, 0, 0), loc=(0, -.1, -.1), sc=1.35):
    hold(PH, g, side, loc, rot, sc); k = pct; col_ = (.9, .05, .03) if k < .25 else (.1, .9, .3); e_ = scr.node_tree.nodes['Principled BSDF']; e_.inputs['Base Color'].default_value = (*col_, 1); e_.inputs['Emission Color'].default_value = (*col_, 1); PS.scale.z = max(.03, k); PS.location.z = -.17*(1 - k)
def workers(t, ch, squeeze=0.0, fear=0.0, way=0):
    """ch 0 = all left, 1 = all right"""
    for o, r, i, p in WK:
        g_ = max(0, min(1, ch*1.6 - .6*p)); g_ = g_*g_*(3 - 2*g_); q = .16 + i*.19; sp = 1 - .33*squeeze; xl = X0 - PW/2 + .02 + q*sp; xr = X0 + PW/2 - .02 - (1.49 - q + .16)*sp; x = xl + (xr - xl)*g_; mv = 4*g_*(1 - g_); jit = fear*.018*math.sin(t*40 + p*50)
        o.location = (x + jit, .1 + .16*((i*3 + r) % 3) - .1, .71 + RH*r + .05*mv*abs(math.sin(t*16 + p*9)) + fear*.03*abs(math.sin(t*19 + p*30))); o.rotation_euler = (0, .12*mv*math.sin(t*16 + p*9), 1.2*way*min(1, mv*4) + .15*math.sin(t*2 + p*9))
def state(f):
    t, shot, u, s = shot_at(f); sn = math.sin; E = ENV[f] if f < len(ENV) else 0; bl = lambda k=0: .03 if (f + k*29) % 83 < 3 else 1.0
    for g in GUYS: g.show(False)
    for e in PROPS + (PH,): e.parent = None; vis(e, False)
    for o in BF + [CFL] + CUTS: o.hide_render = True
    PODI.hide_render = True; sets('v'); sunset(); HOTL.data.energy = 0; WL.location.x = X0 - PW/2 - .08; WR.location.x = X0 + PW/2 + .08
    POS = [(-3.3, 1.5), (-2.3, 2.6), (2.5, 2.6), (3.3, 1.4), (0, 3.0)]
    if shot in ('open', 'fight', 'which', 'blame'):
        ang = shot in ('fight', 'blame'); A_ = lambda k: (1.0 + .6*sn(t*9 + k) if ang else .25, .25 + .2*(ang)*sn(t*7 + k))
        for i, (g, (x, y_)) in enumerate(zip(EX, POS)): g.put((x, y_, 0), -x*.13 + .2*sn(t + i), la=A_(i), ra=A_(i + 2), eyes=bl(i), mouth='open' if ang and sn(t*8 + i) > 0 else 'smile' if not ang else 'frown', brow=.4*ang, talk=.5 if ang and sn(t*8 + i) > 0 else None)
        for k, (g, x, yw) in enumerate(((B_, -1.25, .55), (G_, 0, 0), (R_, 1.25, -.55))):
            op = ang and sn(t*10 + k*2) > -.2; lk = (0, 0) if not ang else ((1, 0), (sn(t*4) > 0 and 1 or -1, 0), (-1, 0))[k]; w_ = (1.5 + .3*sn(t*11 + k), .45) if ang else (1.45, -.05)
            g.put((x, .3 + .12*(k == 1)*-1, 0), yw*(1 if ang else .35) + (.4*sn(t*4) if ang and k == 1 else 0), la=w_ if ang and k != 2 else (.2, .15) if ang else (.15, .1), ra=w_ if (ang and k != 0) or not ang else (.2, .15), eyes=bl(k + 7), brow=.55 if ang else 0, mouth='smile', talk=.7 if op else None, head=(.25 if not ang else 0, 0, .1*sn(t*5 + k)), look=lk)
        if shot == 'open': phone(G_, 'r', 1)
        if shot == 'which':
            LEO.put((0, -1.3, 0), 0, la=(.2 + 1.3*pop_(s, .5), .7), ra=(.2 + 1.3*pop_(s, .5), .7), eyes=bl(3), mouth='smile', talk=E if E > .3 else None, bh=.02)
            for g, x in ((B_, -1.55), (G_, 0), (R_, 1.55)): g.root.location = (x, .9, 0)
            G_.show(False); shoot(zoomto((0, -5.6, 1.5), (0, -6.4, 1.7), u), (0, 2, 2.35), 31, 9, 0, t)
        else: shoot(zoomto((.5, -5.4, 1.05), (.1, -4.7, 1.25), u), (0, 2, 2.3 if not ang else 2.1), 31, 8, .006*ang, t)
    elif shot in ('hundred', 'drain', 'pillow'):
        k = ('hundred', 'drain', 'pillow').index(shot); g = (B_, G_, R_)[k]; hx = (-5, 0, 5)[k]; yh = 2.6; PODI.hide_render = False; PODI.location = (hx*.8, yh, .35)
        g.put((hx*.8, yh, .7), .12 - .1*k, la=(1.9 + .25*sn(t*6), .35) if k < 2 else (2.3, -.25), ra=(.3, .35) if k < 2 else (2.3, -.25), eyes=bl(k) if k < 2 else 0, mouth='smile', talk=E if E > .2 and k < 2 else None, brow=.25, head=(-.05, .12*sn(t*3) if k < 2 else .3, .1*sn(t*4)))
        phone(g, 'l', (1, .04, 1)[k], sc=1.9)
        for i, x in enumerate((-1.5, 1.4)): EX[i].put((hx*.8 + x, yh - 1.7, 0), math.pi - .3*x*-1*.5, la=(.3, .1), ra=(2.4 + .3*sn(t*10 + i), .3) if i else (.3, .1), head=(-.25, 0, 0))
        shoot(zoomto((hx*.8 - .5 + .5*k, -2.3, 1.05), (hx*.8 - .3 + .3*k, -1.75, 1.2), u), (hx*.86, yh + .5, 2.25), 31, 7, 0, t)
    elif shot == 'try':
        LEO.put((0, .2, 0), .05, la=(1.55, -.05), ra=(1.2 + .25*sn(t*12), .05), head=(.2, 0, .05*sn(t*6)), eyes=bl(), mouth='smile', look=(.5, -.6)); phone(LEO, 'l', .5 + .5*sn(t*7), sc=1.6); shoot(zoomto((.5, -2.7, 1.3), (.3, -2.2, 1.35), u), (0, .5, 1.55), 36, 4, 0, t)
    elif shot == 'dead':
        k = s > 1.3; LEO.put((0, .2, 0), .05, la=(1.5, -.02), ra=(1.5 + .9*k, .5*k), head=(.05, 0, .06), eyes=1.25 if k else bl(), pup=.6 if k else 1, brow=-.6 if k else 0, bh=.04*k, mouth='open' if k else 'smile', talk=.7 if k else None, look=(.7, -.4)); phone(LEO, 'l', .3 if not k else .02, sc=1.6); shoot(zoomto((.3, -2.5, 1.45), (.1, -1.75, 1.5), u), (0, .3, 1.5), 38, 4, .01*k, t)
    elif shot == 'walk':
        y_ = 4.2 + 1.2*s; q = s*8; LEO.put((-3.4 - .35*s, y_, .03*abs(sn(q))), math.pi - .25, ll=.5*sn(q), rl=-.5*sn(q), la=(-.4*sn(q), .08), ra=(.4*sn(q), .08), head=(-.15, 0, 0)); sky((.02, .025, .09), (.18, .06, .13), (.4, .12, .1), .8); VSUN.data.energy = .35
        for h in HS: [setattr(o, 'hide_render', True) for o in h.children_recursive]
        shoot(zoomto((-2.0, y_ - 4.2, .8), (-2.3, y_ - 3.9, .8), u), (-5.2, 14, 4.2), 30, 9, 0, t)
    elif shot == 'witch':
        sets('r'); sky((.01, .02, .02), (.01, .03, .02), (.01, .02, .02), .4); CFL.hide_render = False; CFL.location = (RX + 1.25, -.25, 1.27); W.put((RX + .05, .55, .1), 0, lean=.14, la=(1.3 + .15*sn(t*3), .25), ra=(1.5 + .2*sn(t*2.3), .1), talk=E, brow=.3, eyes=bl(), mouth='smile', head=(-.08, .1*sn(t*1.6), .1*sn(t*1.1)), look=(0, -.5)); LEO.put((RX - .85, -1.35, 0), math.pi - .45, la=(1.3, .1), ra=(.2, .1), head=(-.1, 0, 0)); phone(LEO, 'l', .02)
        shoot(zoomto((RX - .05, -3.9, 1.5), (RX + .1, -3.2, 1.5), u), (RX + .05, .4, 1.55), 34, 5, 0, t)
    elif shot == 'after':
        LEO.put((0, .2, 0), .05, la=(2.6, .35), ra=(.3, .3), head=(-.05, .08*sn(t*5), 0), eyes=0 if sn(t*3) > .6 else 1, mouth='smile', bh=.04, drop=.04*abs(sn(t*8))); phone(LEO, 'l', .8, rot=(2.6 + .2, 0, 0), sc=1.9); shoot(zoomto((.35, -2.9, 1.2), (.2, -2.5, 1.3), u), (.05, .5, 1.75), 34, 5, 0, t)
    else:
        sets('b'); sky((.01, .03, .05), (.012, .05, .06), (.01, .03, .035), .6); DOORB.rotation_euler = (0, 0, -1.95); W.put((X0 + 2.35, -1.3, 0), -.5, la=(.2, .1), ra=(1.9 + .1*sn(t*3), .3), eyes=bl(), mouth='smile', brow=.2, look=(-.8, .5), head=(-.1, 0, -.25)); LEO.put((X0 - 2.0, -1.5, 0), math.pi - .75, la=(.3, .1), ra=(.3, .1), head=(-.3, 0, 0))
        ch, sq, fe = .5, 0, 0; cp, tg, mm = zoomto((X0 + .2, -7.9, 1.6), (X0 + .1, -7.2, 1.8), u), (X0, 0, 2.75), 30
        if shot == 'openb': DOORB.rotation_euler = (0, 0, -1.95*smooth(.5, 1.7, s)); workers(t, .5)
        elif shot == 'guys': cp, tg, mm = zoomto((X0 - .9, -2.9, 2.3), (X0 + .5, -2.6, 2.4), u), zoomto((X0 - .8, .2, 2.25), (X0 + .5, .2, 2.3), u), 34; ch = .5
        elif shot == 'right': ch = .5 + .5*smooth(.3, 2.2, s)
        elif shot == 'left': ch = 1 - smooth(.3, 2.1, s)
        elif shot == 'full':
            k = smooth(.3, 1.6, s); ch, sq, fe = 1, k, k; WR.location.x += .05*k*(1 + sn(t*37)); cp, tg, mm = zoomto((X0 + .9, -4.6, 2.3), (X0 + 1.1, -3.4, 2.5), u), (X0 + 1.0, .2, 2.55), 33; HOTL.data.energy = 120*k; W.show(False); LEO.show(False)
            for i, o in enumerate(CUTS): o.hide_render = s < 1.5 + .25*i
        elif shot == 'empty': ch, sq, fe = 0, .8, .6; cp, tg, mm = zoomto((X0 - .6, -5.0, 2.3), (X0 - .9, -3.8, 2.4), u), (X0 - .9, .2, 2.5), 33; W.show(False); LEO.show(False)
        elif shot == 'heat':
            ch, sq, fe = 1, .9, 1; HOTL.data.energy = 620 + 120*sn(t*17)
            for i, o in enumerate(BF): o.hide_render = False; o.location = (X0 - 1.8 + .6*i, -.55 - .1*(i % 2), .4); o.scale = (1.0, 1, 1.7 + .3*(i % 3))
        elif shot == 'middle': ch = .5 + .12*sn(t*1.6); W.put((X0 + 1.2, -2.3, 0), .15, la=(1.1, .5), ra=(1.5 + .1*sn(t*4), .4), eyes=bl(), mouth='smile', talk=E, brow=.1, head=(0, 0, .08*sn(t*2))); cp, tg, mm = zoomto((X0 + .5, -6.6, 1.5), (X0 + .55, -6.0, 1.55), u), (X0 + .4, 0, 2.35), 31
        if shot != 'openb': workers(t, ch, sq, fe, {'right': 1, 'left': -1}.get(shot, 0))
        shoot(cp, tg, mm, 9, .012*(shot == 'heat'), t)
    burn(t, 1.6)
def pop_(s, a, d=.22): u = max(0, min(1, (s - a)/d)); return 1 + 2.2*(u - 1)**3 + 1.2*(u - 1)**2 if u > 0 else 0.0
_st = state
def state(f):
    VSUN.data.energy = 2.3
    for h in HS: [setattr(o, 'hide_render', False) for o in h.children_recursive]
    _st(f)
run(state)
