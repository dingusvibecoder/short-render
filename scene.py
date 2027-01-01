K_ = open('kit.py', encoding='utf8').read(); exec(K_[:K_.index('# ================= the dungeon hall')]); exec(open('village.py', encoding='utf8').read())
S.view_settings.exposure = .18; VIL.hide_render = True
def tint(n, c): return rough_(mat(n, c, .7), tuple(q*.94 for q in c), tuple(min(1, q*1.04) for q in c), 45, .15)
def em(n, c, s_): return mat(n, c, .4, emit=c, strength=s_)
dark = tint('dk', (.03, .03, .05)); blackh = rough_(mat('kh', (.02, .016, .02), .5, coat=.2), (.014, .01, .014), (.035, .03, .035), 14, .4); brownh = rough_(mat('bh', (.09, .04, .02), .6), (.06, .025, .012), (.12, .055, .028), 14, .4); blond = rough_(mat('bl', (1, .62, .1), .5, coat=.2), (.9, .52, .07), (1, .7, .16), 14, .35); redh = rough_(mat('rh', (.6, .1, .02), .5), (.5, .07, .015), (.7, .15, .03), 14, .35); grayh = tint('gh', (.7, .7, .74)); skin3 = mat('skin3', (.36, .17, .09), .5); navy = tint('navy', (.03, .05, .2)); vio = tint('vio', (.3, .04, .5)); green_ = tint('grn', (.05, .42, .14)); cyan_ = tint('cy', (.05, .55, .7)); white_ = tint('wh', (.85, .84, .8)); pinkm = tint('pk', (.8, .15, .4))
MAY = Guy(skin2, dark, dark, dark, browni, 1.04); n_ = lambda o: child(o, MAY.neck); n_(cyl('th', .27, .42, (0, .01, .76), dark, 36, bevel=.02)); n_(cyl('tb', .42, .04, (0, .01, .55), dark, 36)); n_(cyl('tr', .275, .09, (0, .01, .62), redv, 36)); child(box('sash', (.14, .36, .78), (0, 0, .32), goldm, .01, (0, .7, 0)), MAY.hip); [n_(box('ms', (.2, .07, .06), (sd*.09, -.27, .18), grayh, .03, (0, sd*.35, 0), 4)) for sd in (-1, 1)]
SON = Guy(skin, white_, white_, tint('kh_', (.45, .3, .12)), bluei if 'bluei' in globals() else greeni, .78); hair(SON, blond, 0); KID = Guy(skin, tint('kd', (1, .3, .03)), tint('kd2', (1, .3, .03)), jeans, browni, .76)
for nm, o in [(c.name, c) for c in LEO.neck.children if c.type == 'MESH']:
    if beanie in list(o.data.materials): q = o.copy(); ALWAYS.objects.link(q); q.parent = KID.neck
redi = mat('redi', (.9, .03, .02), .2, coat=1, emit=(1, .03, .01), strength=1.2); IRN = Guy(skin2, tint('ir', (.4, .01, .02)), dark, dark, redi, 1.42); n_ = lambda o: child(o, IRN.neck); hair(IRN, blackh, 1); n_(box('hb', (.6, .2, .7), (0, .27, .2), blackh, .08, seg=4)); [n_(ball('bn', (sd*.3, .05, .68), .17, blackh, sub=3)) for sd in (-1, 1)]; n_(box('scar', (.03, .02, .24), (.14, -.262, .33), mat('scr_', (.8, .25, .2), .6), .008, (0, .35, 0)))
def armour(g, sd): h = g.hand['l' if sd < 0 else 'r']; child(box('gl', (.38, .4, .34), (0, 0, -.06), steel, .09, seg=5), h); [child(ball('kn', (-.12 + .08*i, -.19, -.1), .05, goldm, sub=3), h) for i in range(4)]
armour(IRN, -1); armour(IRN, 1); child(box('blt', (.72, .46, .14), (0, 0, .02), goldm, .03), IRN.hip); child(cyl('bk', .17, .08, (0, -.24, .03), ruby, 28, (math.pi/2, 0, 0), bevel=.02), IRN.hip)
EX = []
for sk, a, hr, st in ((skin3, redv, blackh, 1), (skin, green_, redh, 0), (skin2, vio, blackh, 2), (skin, cyan_, brownh, 0), (skin3, pinkm, blond, 2), (skin2, navy, grayh, 0)): g = Guy(sk, a, a, dark, browni); hair(g, hr, st); EX.append(g)
RICH = Guy(skin, mat('silk', (.6, .03, .3), .25, coat=.6), mat('silk2', (.6, .03, .3), .25, coat=.6), white_, greeni); hair(RICH, grayh, 0); child(torus('ch', .2, .035, (0, -.12, .58), goldm, (.5, 0, 0)), RICH.hip)
# props: trash, rock, paper, scissors
bagm = mat('bagm', (.02, .025, .03), .25, coat=.7)
def bag(): e = empty('bag'); child(ball('b', (0, 0, .3), 1, bagm, (.34, .32, .34), 4), e); child(cyl('k', .05, .2, (0, 0, .68), bagm, 14, r2=.13), e); child(torus('r', .07, .025, (0, 0, .62), ruby), e); return e
BAG = bag(); BAG2 = bag(); BAG3 = bag()
ROCK = empty('rock'); rk = ball('r', (0, 0, 0), 1, stone[3], (.5, .42, .42), 4); child(rk, ROCK)
for v in rk.data.vertices: q = v.co; v.co *= 1 + .1*math.sin(q.x*9 + 1)*math.cos(q.z*7) + .06*math.sin(q.y*14)
PAP = empty('paper'); child(box('p', (.78, .03, 1.0), (0, 0, 0), paperw, .01), PAP); [child(box('l', (.58, .012, .035), (0, -.02, .32 - .15*i), mat('lnb', (.1, .3, .9), .6), .003), PAP) for i in range(5)]
def scis(broken=False):
    e = empty('scis')
    for sd in (-1, 1):
        q = child(empty('h'), e); q.rotation_euler = (0, sd*.33, 0); L = .62 if not (broken and sd > 0) else .28
        flat('bl', [(-.07, -.05), (.07, -.05), (.05*(.2 if L > .5 else 1), L), (-.04, L*.8)], steel, q, (0, .02*sd, .0), .03); child(torus('r', .15, .045, (-sd*.05, 0, -.3), ruby, (math.pi/2, 0, 0), 28), q); child(box('a', (.06, .05, .2), (-sd*.02, 0, -.12), ruby, .015), q)
    child(cyl('s', .035, .1, (0, 0, 0), goldm, 16, (math.pi/2, 0, 0)), e); return e
SCI = scis(); SCI2 = scis(); BRK = [scis(True) for _ in range(5)]; PP = [ROCK, PAP, SCI, SCI2, BAG, BAG2, BAG3, *BRK]
# ---- the town
TW = coll('town'); CUR[0] = TW; gr_ = mat('gr_', (.3, .68, .12), .9); rd_ = mat('rd_', (.12, .13, .2), .9); ln_ = mat('ln_', (1, 1, 1), .8); pv_ = mat('pv_', (.75, .74, .72), .9); wins = em('wins', (.35, .75, 1), .5)
mesh('g', [(-90, -60, 0), (90, -60, 0), (90, 120, 0), (-90, 120, 0)], [(0, 1, 2, 3)], gr_); BL = 12
for i in range(-5, 6): box('r', (3.2, 170, .04), (i*BL, 30, .02), rd_); box('rx', (170, 3.2, .05), (0, 30 + i*BL, .02), rd_); [box('ln', (.16, 1.2, .02), (i*BL, -30 + 2.6*j, .055), ln_) for j in range(44) if i == 0]; 
def hmesh(c1, c2, h_, flat_):
    o = [box('hb', (3.2, 3.2, h_), (0, 0, h_/2), c1, .05)]; o += [box('hw', (.62, .06, .8), (x, -1.62, z), ln_) for x in (-.9, .9) for z in [.9 + 1.5*j for j in range(int(h_/1.5))]] + [box('hw', (.46, .08, .64), (x, -1.63, z), wins) for x in (-.9, .9) for z in [.9 + 1.5*j for j in range(int(h_/1.5))]] + [box('hd', (.6, .08, 1.1), (0, -1.62, .55), wood2)]
    if flat_: o += [box('ht', (3.5, 3.5, .3), (0, 0, h_ + .1), c2, .05)]
    else: o += [mesh('hr', [(-1.9, -1.9, h_), (1.9, -1.9, h_), (1.9, 1.9, h_), (-1.9, 1.9, h_), (0, -1.9, h_ + 1.6), (0, 1.9, h_ + 1.6)], [(0, 1, 4), (1, 2, 5, 4), (2, 3, 5), (3, 0, 4, 5), (0, 3, 2, 1)], c2), box('hc', (.4, .4, 1.1), (.8, .5, h_ + 1.2), ruby)]
    for x in o: x.select_set(False)
    bpy.context.view_layer.update(); dd = bmesh.new(); ms = []
    for x in o:
        b_ = len(ms); tmp = bmesh.new(); tmp.from_mesh(x.data); tmp.transform(x.matrix_world); me = bpy.data.meshes.new('t'); tmp.to_mesh(me); tmp.free(); n0 = len(dd.faces); dd.from_mesh(me); dd.faces.ensure_lookup_table(); mm_ = x.data.materials[0]; 
        if mm_ not in ms: ms.append(mm_)
        for f_ in list(dd.faces)[n0:]: f_.material_index = ms.index(mm_)
        for c_ in list(x.users_collection): c_.objects.unlink(x)
    me = bpy.data.meshes.new('house'); dd.to_mesh(me); dd.free(); [me.materials.append(q) for q in ms]; return me
cw = [mat('cw%d' % i, c, .8) for i, c in enumerate([(.95, .9, .8), (1, .7, .15), (.1, .6, .9), (.95, .35, .5), (.5, .85, .5)])]; cr_ = [mat('cr%d' % i, c, .7) for i, c in enumerate([(1, .28, .02), (.85, .03, .05), (.1, .35, .9), (.5, .1, .7)])]; HM_ = [hmesh(cw[i % 5], cr_[i % 4], 3.2 if i % 2 else 4.6, i % 3 == 0) for i in range(8)]
TREES = []; 
for i in range(-5, 5):
    for j in range(-4, 6):
        for a in (-2.2, 2.2):
            for b in (-2.2, 2.2): o = link(bpy.data.objects.new('hs', HM_[rnd.randrange(8)])); o.location = (i*BL + 6 + a, 30 + j*BL - 30 + 6 + b - 0, 0); o.rotation_euler = (0, 0, 0 if b < 0 else math.pi)
        for _ in range(2): x, y_ = i*BL + 6 + rnd.choice((-4.1, 4.1)), j*BL + 6 + rnd.uniform(-3.5, 3.5); cyl('tt', .12, .9, (x, y_, .45), wood2, 8); ball('tl', (x, y_, 1.4), .65, mat('tlf', (.1, .5, .08), .8) if 'tlf' not in bpy.data.materials else bpy.data.materials['tlf'], sub=2)
CARS = [(box('car', (.95, 1.9, .6), (0, 0, .45), cr_[i % 4], .15, seg=4), rnd.randrange(-3, 4), rnd.random(), i % 2) for i in range(14)]
# ---- street where he collects trash
SX = 300; ST2 = coll('street'); CUR[0] = ST2; mesh('sg', [(SX-40, -20, 0), (SX+40, -20, 0), (SX+40, 40, 0), (SX-40, 40, 0)], [(0, 1, 2, 3)], gr_); box('sr', (80, 4.4, .05), (SX, -2.0, .01), rd_); box('sp', (80, 1.8, .12), (SX, 1.1, .03), pv_, .02); [box('sl', (1.3, .14, .02), (SX - 20 + 2.8*i, -2.0, .045), ln_) for i in range(15)]
for i, x in enumerate((-9, -4.6, -.2, 4.4, 9)): o = link(bpy.data.objects.new('hs', HM_[(i*3 + 1) % 8])); o.location = (SX + x, 4.9, 0); o.scale = (1.15,)*3
canm = mat('canm', (.25, .5, .28), .4, .3); CAN = empty('can'); child(cyl('c', .36, .95, (0, 0, .48), canm, 30, r2=.42, bevel=.02), CAN); CLD = child(cyl('l', .45, .08, (0, 0, .99), canm, 30, bevel=.02), CAN); CAN.location = (SX + 1.15, .9, .1)
BGM = [bag() for _ in range(5)]; [setattr(b_, 'location', p) or setattr(b_, 'rotation_euler', (0, 0, i)) for i, (b_, p) in enumerate(zip(BGM, ((SX + 1.9, 1.1, .1), (SX + 2.5, .8, .1), (SX - 2.1, 1.3, .1), (SX + 2.2, 1.5, .1), (SX - 2.7, 1.0, .1))))]
# ---- the hall
HX = 400; HL = coll('hall'); CUR[0] = HL; t1, t2 = mat('t1', (.88, .9, .9), .12, coat=.7), mat('t2', (.12, .5, .6), .12, coat=.7)
for i in range(14):
    for j in range(11): box('ft', (.99, .99, .06), (HX - 6.5 + i, -5 + j, -.03), t1 if (i + j) % 2 else t2, .004)
pur = rough_(mat('pur', (.1, .015, .22), .85), (.085, .012, .19), (.12, .02, .26), 20, .15); box('hw', (14, .2, 6.5), (HX, 5.4, 3.25), pur); [box('hw', (.2, 11, 6.5), (HX + sd*6.5, 0, 3.25), pur) for sd in (-1, 1)]; box('hc', (14, 11, .1), (HX, 0, 6.5), white_); box('hs', (14, .14, .3), (HX, 5.28, .15), goldm, .03); box('hs2', (14, .14, .16), (HX, 5.28, 5.9), goldm, .03); [cyl('cl', .3, 6.4, (HX + x, 4.9, 3.2), white_, 24) for x in (-5.4, -3.3, 3.3, 5.4)]
flat('med', [(1.35*math.sin(a), 1.35*math.cos(a)) for a in [i*math.tau/60 for i in range(60)]], ruby, empty('m'), (HX, 5.15, 3.9), .08); torus('mr', 1.36, .09, (HX, 5.1, 3.9), goldm, (math.pi/2, 0, 0), 64); FI = empty('fi', (HX, 5.0, 3.85)); child(box('f0', (.85, .16, .7), (0, 0, 0), goldm, .12, seg=5), FI); [child(box('f1', (.2, .2, .42), (-.33 + .22*i, -.05, .2), goldm, .07, seg=4), FI) for i in range(4)]; child(box('f2', (.6, .2, .2), (-.05, -.12, -.12), goldm, .08, (0, -.25, 0), 4), FI)
for x in (-4.35, 4.35): box('bn', (1.15, .05, 2.8), (HX + x, 5.2, 3.7), redv, .01); child(text('R P S', .3, (HX + x, 5.15, 4.3), goldm, extrude=.01), empty('z'))
TBL = [cyl('tb', 1.15, .12, (HX, 1.1, .98), wood2, 48, bevel=.04), cyl('tf', 1.02, .02, (HX, 1.1, 1.05), mat('felt', (.03, .5, .16), .95), 48), cyl('tl', .22, .95, (HX, 1.1, .48), goldm, 24, r2=.12)]
area('h1', (HX - 3, -5, 5), 420, (1, .94, .85), 3, (HX, 1, 1.4)); area('h2', (HX + 4, -2, 4), 130, (.75, .85, 1), 2.5, (HX, 1, 1.4)); area('h3', (HX, 3.5, 6), 260, (1, .9, .75), 3, (HX, 3, 0)); RL = area('h4', (HX, 4.6, 1.2), 0, (1, .05, .02), 3, (HX, 1.5, 2))
# ---- versus split
VX = 500; VS = coll('vs'); CUR[0] = VS; box('v1', (8, .1, 6), (VX, 2, 4.6), em('vb', (.01, .05, .3), .6)); box('v2', (8, .12, 6), (VX, .55, -1.36), em('vr', (.35, .01, .01), .6)); SPDL = [box('sp', (rnd.uniform(.6, 2.2), .02, .018), (0, 0, 0), em('spw', (1, 1, 1), 2) if i == 0 else bpy.data.materials['spw'], .004) for i in range(26)]; SPK = [(rnd.random(), rnd.uniform(0, 3.3), rnd.uniform(1.5, 4)) for _ in SPDL]; box('bar', (8, .05, .07), (VX, .46, 1.64), ln_, .01, (0, .12, 0)); area('va', (VX, -4, 5), 110, (.6, .75, 1), 2, (VX, 0, 2.6)); area('vb_', (VX, -4, -1), 110, (1, .45, .35), 2, (VX, 0, .5))
CUR[0] = ALWAYS; TGL = area('tgl', (0, -4, 4), 0, (1, .96, .88), 3, (0, 0, 1.3)); CONF = [box('cf', (.09, .01, .06), (0, 0, 0), cr_[i % 4] if i % 2 else goldm) for i in range(46)]; CFD = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.random(), rnd.uniform(.6, 1.3)) for _ in CONF]
VSUN = sun((math.radians(48), 0, math.radians(-32)), 3.6, (1, .95, .85), .02); VFILL.data.energy = 0; VKEY.data.energy = 0
GUYS = (LEO, KING, KPJ, BRO, MAY, SON, KID, IRN, RICH, *EX); SETS = ((TW, 't'), (ST2, 's'), (HL, 'h'), (VS, 'v'))
def zoomto(a, b, u): return tuple(p + (q - p)*u for p, q in zip(a, b))
def pop_(s, a, d=.22): u = max(0, min(1, (s - a)/d)); return max(.001, 1 + 2.2*(u - 1)**3 + 1.2*(u - 1)**2) if s > a else .001
def sets(w):
    for c_, n in SETS: c_.hide_render = n != w
def state(f):
    t, shot, u, s = shot_at(f); sn = math.sin; E = ENV[f] if f < len(ENV) else 0; bl = lambda k=0: .03 if (f + k*29) % 83 < 3 else 1.0; tk = E if E > .12 else None
    for g in GUYS: g.show(False)
    for e in list(PROPS) + PP: e.parent = None; vis(e, False)
    for o in CONF: o.hide_render = True
    out = shot in ('town', 'rich', 'poor', 'me', 'three', 'found', 'secret'); VSUN.hide_render = not out; VSUN.data.energy = 3.8; sky((.1, .4, .95), (.45, .75, 1), (.75, .9, 1), .75 if out else .4); TGL.data.energy = 0; RL.data.energy = 0; WMOOD = 0
    def leo(loc, yaw=0, **k): LEO.put(loc, yaw, **{**dict(eyes=bl(), mouth='flat'), **k})
    if shot == 'town':
        sets('t')
        for o, l, p, d_ in CARS: o.location = (l*BL + (.75 if d_ else -.75), ((p*90 + t*7*(1 if d_ else -1)) % 90) - 10, .4)
        shoot(zoomto((16, -24, 24), (4, -10, 17), u), zoomto((2, 12, 0), (0, 16, 0), u), 36, 40, 0, t); cam.dof.use_dof = False
    elif shot == 'rich':
        sets('t'); TGL.location = (-3, -14, 18); TGL.data.energy = 900; TGL.data.size = 4
        RICH.put((0, 3, 0), 0, la=(.6 + .2*sn(t*3), 1.2), ra=(.6 - .2*sn(t*3), 1.2), mouth='smile', eyes=bl(), brow=.2, head=(-.05, 0, .08*sn(t*3))); RICH.root.scale = (5.4,)*3; shoot(zoomto((1.5, -19, 7.5), (1, -16, 8), u), (0, 3, 8.4), 29, 40, 0, t); cam.dof.use_dof = False
        for o, l, p, d_ in CARS: o.location = (l*BL + (.75 if d_ else -.75), ((p*90 + t*7*(1 if d_ else -1)) % 90) - 10, .4)
    elif shot in ('poor', 'me', 'three'):
        sets('s'); TGL.location = (SX - 2, -5, 4); TGL.data.energy = 120
        if shot == 'poor': q = s*7; x = SX - 1.6 + .75*s; leo((x, .6, .1 + .03*abs(sn(q))), .95, lean=.22, ll=.45*sn(q), rl=-.45*sn(q), la=(-.5, .1), ra=(2.4, .3), head=(.1, 0, -.2), brow=-.4, mouth='frown'); place(BAG, (x - .5, .95, 1.0), (-.5, .3, .9), 1.35); shoot(zoomto((SX - .3, -4.0, 1.0), (SX + .2, -3.6, 1.1), u), (SX - .1, .8, 1.75), 32, 9, 0, t)
        elif shot == 'me': leo((SX, .5, .1), .05, la=(.3, .1), ra=(1.0, .2), head=(.05, 0, .05), brow=-.15, eyes=bl() if s < .9 else .5); hold(BAG, LEO, 'r', (0, -.1, -.95), (1.0, 0, 0), 1.0); shoot(zoomto((SX + .1, -2.6, 1.45), (SX, -1.5, 1.65), u), (SX, .5, 1.75), 36, 5, 0, t)
        else: leo((SX + .1, .55, .1), .25, la=(1.4, -.15), ra=(1.5 + .3*sn(t*9), -.15), head=(.35, 0, .2), brow=.15, look=(.2, -.7)); place(BAG2, (SX + .35, -.35, .1), (0, 0, .4), 1.5); shoot(zoomto((SX - .4, -3.4, 1.5), (SX - .2, -2.7, 1.5), u), (SX + .15, .4, 1.4), 34, 7, 0, t)
    elif shot in ('found', 'secret'):
        sets('s'); TGL.location = (SX - 2, -5, 4); TGL.data.energy = 130
        if shot == 'found':
            leo((SX, .5, .1), 0, la=(1.75, -.1), ra=(1.5, -.1), head=(.08, 0, .1*sn(t*3)), brow=.2, eyes=1.1 if s > 1.0 else bl(), look=(.3, -.4), mouth='flat'); k = pop_(s, .9); hold(BRK[0], LEO, 'l', (0, -.2, -.2), (1.75, 0, 0), 1.0*k)
            for i in range(1, 5): kk = smooth(1.2 + .12*i, 1.55 + .12*i, s); place(BRK[i], (SX - .9 + .45*i, -.55, .35 + 2.6*(1 - kk) if s > 1.2 + .12*i else -3), (1.1, i*1.3 + 5*(1 - kk), i), .62)
            place(BAG2, (SX + .9, .2, .1), (.9, 0, .6), 1.1); shoot(zoomto((SX + .25, -3.2, 1.4), (SX + .1, -2.5, 1.5), u), (SX, .4, 1.45), 35, 6, 0, t)
        else: leo((SX, .5, .1), 0, brow=.5, eyes=.75, head=(.12, 0, 0), look=(0, .3), mouth='smile' if s > .8 else 'flat'); hold(BRK[0], LEO, 'l', (0, -.2, -.2), (2.3, 0, 0), 1.0); LEO.ra = 0; shoot(zoomto((SX + .05, -1.6, 1.6), (SX, -.95, 1.75), u), (SX, .5, 1.78), 38, 5, 0, t)
    elif shot in ('kid', 'ten', 'ban'):
        sets('h'); [setattr(o, 'hide_render', True) for o in TBL]; A = .8; cu = s if shot == 'kid' else 9; ck = shot == 'ten'; b_ = .12*abs(sn(t*13)) if shot != 'ban' else 0
        for i, (g, x) in enumerate(zip(EX[:4], (-2.3, -1.35, 1.35, 2.3))): g.put((HX + x, 2.9, 0), -x*.12, la=(2.9, .3) if ck else (.3, .1), ra=(2.9, .3) if ck else (.3, .1), mouth='open', talk=.5 if ck else .2, eyes=1.2, drop=-.08*abs(sn(t*9 + i))*ck)
        KID.put((HX - .62, .6, b_*ck), .55 if shot != 'ban' else .2, la=(1.5 + .4*sn(t*13)*(shot != 'ban'), .05) if shot != 'ban' else (.2, .1), ra=(.2, .1) if not ck else (2.9, .3), mouth='smile' if shot != 'ban' else 'frown', brow=.2 if shot != 'ban' else -.6, eyes=bl(), head=(-.2*(shot == 'ban'), 0, .1))
        SON.put((HX + .62, .6, 0), -.55 if shot != 'ban' else -.2, la=(1.5 + .4*sn(t*13)*(shot != 'ban'), .05), ra=(.2, .1), mouth='frown' if s > A or shot != 'kid' else 'smile', brow=-.6 if s > A or shot != 'kid' else .3, eyes=1.1, look=(-.6, 0))
        if shot != 'ban':
            k = pop_(cu, A); place(ROCK, (HX - .6, .35, 2.15 + .05*sn(t*9)), (0, t*.0, .3), .75*k); place(SCI, (HX + .6, .35, 2.15), (0, .2*sn(t*20), 0), .62*pop_(cu, A + .05))
            if ck:
                for i, (o, (x, y_, p, q)) in enumerate(zip(CONF, CFD)): o.hide_render = False; o.location = (HX + x*2.6, 1.3 + y_*1.5, 3.8 - (s*1.5*q + p*2.6) % 3.8); o.rotation_euler = (t*6*q, t*5*p, p*6)
            shoot(zoomto((HX + .2, -3.9, 1.1), (HX + .05, -3.3, 1.2), u), (HX, .8, 1.65), 32, 8, .01*ck, t)
        else: MAY.put((HX + .15, 1.5, 0), .1, la=(1.9 + .1*sn(t*14), .2), ra=(.3, .3), mouth='frown', brow=.6, talk=.5*abs(sn(t*9)), eyes=1.1, lean=.1, head=(.15, 0, 0), look=(-.3, -.5)); SON.root.location.x = HX + .95; KID.root.location.x = HX - .85; shoot(zoomto((HX + .1, -3.0, .9), (HX + .05, -2.4, 1.0), u), (HX, 1.1, 1.65), 33, 7, .015*(.8 < s < 1.2), t)
    elif shot in ('bet', 'laugh'):
        sets('h'); [setattr(o, 'hide_render', shot == 'laugh') for o in TBL]
        for i, (g, x) in enumerate(zip(EX[:4], (-2.2, -1.3, 1.4, 2.3))): g.put((HX + x, 3.1, 0), -x*.1, eyes=1.2 if shot == 'bet' else .05, mouth='open', talk=.2 if shot == 'bet' else .3 + .3*abs(sn(t*9 + i)), brow=-.5*(shot == 'bet'), la=(1.5, -.3) if shot != 'bet' else (.3, .1), ra=(.3, .1), head=(-.15*(shot == 'laugh'), 0, .1*sn(t*9 + i)))
        if shot == 'bet':
            MAY.put((HX, 2.35, 0), 0, la=(1.35 + .1*u, -.2), ra=(1.35 + .1*u, -.2), mouth='smile', brow=.3, eyes=bl(), lean=.15, head=(.05, 0, 0), look=(0, -.4))
            for i, (o) in enumerate(TOY): o.hide_render = False; o.location = (HX - .48 + .32*(i % 4), .75 - .42*u + .3*(i//4), 1.06)
            shoot(zoomto((HX + .3, -2.6, 2.4), (HX + .1, -2.2, 2.0), u), (HX, 1.4, 1.5), 32, 8, 0, t)
        else: MAY.put((HX - .1, .7, 0), .1, la=(1.75, .35), ra=(1.2, -.35), talk=E, mouth='smile', brow=-.2, eyes=.45 if sn(t*9) > .2 else .8, head=(-.15 + .08*sn(t*14), 0, .1*sn(t*7)), lean=-.08, drop=.03*abs(sn(t*14))); shoot(zoomto((HX + .2, -2.9, 1.1), (HX + .1, -2.2, 1.25), u), (HX, .9, 1.8), 34, 6, 0, t)
    elif shot in ('iron', 'record', 'why', 'threat', 'oh', 'next', 'ready', 'count', 'down'):
        sets('h'); tb_ = shot not in ('iron', 'record', 'down', 'why', 'oh'); [setattr(o, 'hide_render', not tb_) for o in TBL]; RL.data.energy = 130 if shot in ('iron', 'record', 'threat', 'ready') else 20
        if shot == 'iron':
            y_ = 3.9 - 1.7*min(1, u*1.1); q = s*7; im = abs(sn(q)); IRN.put((HX, y_, .05*im), 0, ll=.45*sn(q), rl=-.45*sn(q), la=(-.3*sn(q), .25), ra=(.3*sn(q), .25), brow=.6, mouth='flat', eyes=.8, head=(.1, 0, 0)); [g.put((HX + x, .2, 0), math.pi, la=(2.7, .4), ra=(2.7, .4), lean=-.15) for g, x in zip(EX[:2], (-1.7, 1.7))]; shoot((HX + .1, -3.0, .6), (HX, y_, 2.15), 29, 9, .03*math.exp(-6*(1 - im)), t)
        elif shot == 'record': IRN.put((HX, 1.6, 0), .08*sn(t), la=(1.75, .2), ra=(.3, .3), brow=.5, mouth='smile', eyes=bl(), look=(0, -.2), head=(.05, 0, .06*sn(t*1.5))); place(ROCK, (HX - .72, .5, 2.5 + .06*sn(t*3)), (0, 0, t*.8), .8*pop_(s, 1.5)); shoot(zoomto((HX + .5, -3.6, 1.2), (HX + .1, -2.9, 1.4), u), (HX, 1.4, 2.25), 31, 8, 0, t)
        elif shot in ('why', 'oh'):
            leo((HX, .6, 0), .05, ra=(1.9 if shot == 'why' else .3, .0 if shot == 'why' else .1), la=(.3, .1), brow=-.2 if shot == 'why' else -.5, mouth='flat', eyes=bl() if shot == 'why' else 1.2 if s < .6 else .5, head=(0, .25 if shot == 'why' else 0, .15), look=(.3, .6) if shot == 'why' else (0, 0)); 
            if shot == 'why': place(PAP, (HX + .75, .5, 2.3 + .04*sn(t*3)), (0, .15*sn(t*2), 0), .6*pop_(s, .7))
            [g.put((HX + x, 2.6, 0), -x*.1, eyes=1.2, brow=-.6, mouth='frown', la=(1.2, -.3), ra=(1.2, -.3), bh=.03*sn(t*40)) for g, x in zip(EX[:4], (-2.1, -1.2, 1.2, 2.1))]; shoot(zoomto((HX + .1, -2.6, 1.4), (HX + .1, -2.1, 1.5), u), (HX + .1, .7, 1.7), 34, 6, 0, t)
        elif shot in ('threat', 'ready'): r_ = shot == 'ready'; IRN.put((HX, 2.45, 0), 0, lean=.22, la=(1.15, .25) if not r_ else (1.9 + .05*sn(t*9), .1), ra=(1.15, .25) if not r_ else (.9, .3), talk=E, brow=.7, mouth='smile', eyes=.8, head=(.0, 0, .08*sn(t*2)), look=(0, -.15)); shoot(zoomto((HX + .15, -1.5, 1.6), (HX, -.7, 1.8), u), (HX, 2.0, 2.3), 33, 6, .04*math.exp(-5*s) + .003, t)
        elif shot == 'next':
            i_ = min(3, int(s/.55)); ph = s - .55*i_; IRN.put((HX, 2.5, 0), 0, lean=.1, la=(1.2 + .6*math.exp(-8*ph), .1), ra=(.5, .3), brow=.6, mouth='smile', eyes=.9); g = EX[i_]; h_ = min(1, ph/.5); g.put((HX - .1 + (1 if i_ % 2 else -1)*2.6*h_*h_, -.3, 1.6*h_*(1 - h_)*3), math.pi if 0 else .3, roll=(-1 if i_ % 2 else 1)*2.4*h_, la=(2.9, .6), ra=(2.9, .6), eyes=1.3, mouth='open', talk=.8, brow=-.7); place(ROCK, (HX, .9, 1.55), (0, 0, i_), .8*pop_(ph, 0)); shoot(zoomto((HX + .2, -4.4, 1.3), (HX + .1, -4.0, 1.4), u), (HX, 1.2, 1.9), 30, 8, .05*math.exp(-9*ph), t)
        elif shot == 'down':
            k = smooth(.2, .55, s); leo((HX, .5, 0), 0, ra=(.9*(1 - k) + .1, .25), la=(.1, .1), brow=.35, mouth='flat', eyes=bl(), head=(.1*(1 - k) - .03, 0, 0)); place(BAG, (HX + .62, .25, .55*(1 - k)), (0, 0, .5), 1.0); [g.put((HX + x, 2.8, 0), -x*.15, eyes=1.25, mouth='open', talk=.3, head=(0, 0, 0)) for g, x in zip(EX[:4], (-2.1, -1.2, 1.3, 2.2))]; shoot(zoomto((HX + .3, -3.8, .6), (HX + .15, -2.9, .9), u), (HX + .1, .6, 1.45), 32, 7, .03*math.exp(-9*abs(s - .55)), t)
        else:
            q = abs(sn(s*math.pi/.65)); leo((HX - .95, .3, 0), .9, la=(1.25 + .5*q, .05), ra=(.3, .1), brow=.5, mouth='flat', eyes=1, look=(.7, .3)); IRN.put((HX + 1.05, 1.2, 0), -.8, la=(.4, .2), ra=(1.05 + .5*q, .0), brow=.7, mouth='smile', eyes=.9, look=(-.6, -.3)); k = s < .65; place(ROCK if k else PAP, (HX, .6, 2.55), (0, 0, .2), .7*pop_(s, 0 if k else .65)); shoot(zoomto((HX + .1, -4.2, 1.2), (HX, -3.5, 1.3), u), (HX, .8, 1.8), 31, 8, .03*math.exp(-8*(s % .65)), t)
    else:
        sets('v'); j = .012*sn(t*47)*math.exp(-1.5*s); leo((VX - .0 + .25*(1 - u) + j, 1.0, -.72), 0, brow=.5, eyes=.85, head=(.05, 0, 0)); LEO.root.scale = (1.9,)*3; IRN.put((VX - .25*(1 - u), -.05, -1.47), 0, brow=.75, mouth='smile', eyes=.85, head=(.05, 0, 0))
        for o, (p, z, v_) in zip(SPDL, SPK): up = z > 1.6; o.location = (VX + ((p*5 + t*v_*3*(1 if up else -1)) % 5) - 2.5, 1.7 if up else .42, z)
        shoot((VX, -2.75, 1.62), (VX, 0, 1.62), 40, 30, 0, t); cam.dof.use_dof = False
CUR[0] = HL; TOY = [link(bpy.data.objects.new('toy', HM_[i % 8])) for i in range(8)]; [setattr(o, 'scale', (.085,)*3) for o in TOY]; CUR[0] = ALWAYS
_s0 = state
def state(f):
    for o in TOY: o.hide_render = True
    LEO.root.scale = (1,)*3; _s0(f)
run(state)
