K_ = open('kit.py', encoding='utf8').read(); exec(K_[:K_.index('# ================= the dungeon hall')]); exec(open('village.py', encoding='utf8').read())
S.view_settings.exposure = .15
def tint(n, c): return rough_(mat(n, c, .75), tuple(q*.92 for q in c), tuple(min(1, q*1.05) for q in c), 45, .2)
camo = rough_(mat('camo', (.07, .1, .04), .8), (.03, .05, .02), (.12, .15, .06), 7, .2); camod = tint('camod', (.04, .06, .03)); black_ = tint('bk_', (.02, .02, .025)); brownh = rough_(mat('bh', (.09, .04, .02), .6), (.06, .025, .012), (.12, .055, .028), 14, .4)
def setm(m, c, s_): b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Strength'].default_value = s_
# ---- the star girl
sg = mat('sg', (1, .8, .45), .4, emit=(1, .62, .15), strength=1); sdr = mat('sdr', (1, .97, .85), .5, emit=(1, .8, .4), strength=.5); sbl = mat('sbl', (.25, .3, .9), .4, emit=(.2, .3, 1), strength=.3); sh_ = rough_(mat('shr', (1, .9, .6), .4, emit=(1, .75, .3), strength=.8), (.95, .8, .5), (1, .95, .75), 9, .2)
ST_ = Guy(sg, sdr, sdr, sbl, mat('siris', (.35, .15, .9), .2, coat=1), .9); n_ = lambda o: child(o, ST_.neck)
n_(box('h0', (.6, .58, .2), (0, .04, .6), sh_, .09, seg=5)); n_(box('h1', (.6, .18, .75), (0, .26, .25), sh_, .08, seg=5)); [n_(box('h2', (.1, .3, .62), (sd*.31, .06, .3), sh_, .045, seg=4)) for sd in (-1, 1)]; [n_(box('h3', (.17, .07, .15), (x, -.25, .57 - .02*abs(i)), sh_, .03, (0, .15*i, 0), 4)) for i, x in ((-1, -.19), (0, 0), (1, .19))]
def starpts(R_, r_, n=5): return [((R_ if i % 2 == 0 else r_)*math.sin(i*math.pi/n), (R_ if i % 2 == 0 else r_)*math.cos(i*math.pi/n)) for i in range(2*n)]
gold_e = mat('golde', (1, .75, .1), .3, emit=(1, .65, .05), strength=2.5)
for sd in (-1, 1): n_(ball('bn', (sd*.27, .05, .76), .15, sh_, sub=3)); e = n_(empty('an', (sd*.1, .03, .68))); child(cyl('as', .013, .34, (sd*.06, 0, .16), sh_, 8, (0, sd*.35, 0)), e); flat('ast', starpts(.1, .045), gold_e, e, (sd*.13, 0, .36), .05)
flat('chest', starpts(.13, .06), gold_e, ST_.hip, (0, -.2, .36), .03); child(box('skr', (.66, .42, .24), (0, 0, -.02), sdr, .08, seg=4), ST_.hip)
bpy.ops.object.light_add(type='POINT'); GLOW = bpy.context.object; GLOW.data.color = (1, .7, .25); GLOW.data.shadow_soft_size = .35
for c_ in list(GLOW.users_collection): c_.objects.unlink(GLOW)
ALWAYS.objects.link(GLOW); SGM = [(sg, .3), (sdr, .1), (sbl, .12), (sh_, .32), (gold_e, 2.5)]
def glow(k, loc=None): [setm(m, 0, s_*k) for m, s_ in SGM]; GLOW.data.energy = 20*k; GLOW.hide_render = loc is None; GLOW.location = loc or (0, 0, 0)
# ---- soldiers
def army(g, gen=False):
    h = lambda o: child(o, g.neck)
    if gen: h(cyl('cp', .36, .14, (0, .0, .6), camo, 36, bevel=.03)); h(cyl('ct', .42, .07, (0, .0, .7), camo, 36, bevel=.03)); h(box('cv', (.5, .24, .03), (0, -.34, .54), black_, .014, (.25, 0, 0))); flat('cs', starpts(.08, .035), goldm, g.neck, (0, -.37, .63), .03); h(box('ms', (.34, .07, .08), (0, -.27, .17), brownh, .035, seg=4)); [child(box('md', (.07, .02, .05), (-.15 + .08*(i % 3), -.18, .42 - .07*(i//3)), (ruby, goldm, blue_)[i % 3], .005), g.hip) for i in range(6)]
    else: h(ball('hm', (0, .02, .5), 1, camod, (.36, .37, .26), 4)); h(cyl('hr', .39, .03, (0, .0, .47), camod, 36)); child(box('vs', (.6, .4, .46), (0, 0, .34), camod, .05, seg=4), g.hip)
blue_ = mat('blu_', (.05, .2, .9), .3); skin3 = mat('skin3', (.36, .17, .09), .5)
GEN = Guy(skin2, camo, camo, camo, greeni, 1.06); army(GEN, True); SOL = [Guy(k, camo, camo, camo, browni) for k in (skin, skin3, skin2, skin)]; [army(g) for g in SOL]
# ---- the farm at night
CUR[0] = ALWAYS; dirt = rough_(mat('dirt', (.16, .085, .045), .95), (.1, .05, .025), (.22, .12, .06), 3.5, .6); road = rough_(mat('road', (.05, .05, .06), .85), (.04, .04, .05), (.07, .07, .08), 30, .3); cleaf = rough_(mat('cleaf', (.1, .32, .05), .55), (.06, .22, .03), (.18, .45, .08), 6, .2); corn_ = mat('corn_', (1, .65, .05), .45); barnr = rough_(mat('barnr', (.5, .035, .025), .7), (.42, .03, .02), (.58, .05, .035), 5, .2)
CRX, CRY = 1.0, 4.5; NG = 90
def gz(x, y_): d = math.hypot(x - CRX, y_ - CRY); return (-1.1*(1 - (d/1.9)**2) if d < 1.9 else 0) + .42*math.exp(-((d - 2.05)/.42)**2)
GRD = mesh('gr', [(-13 + 26*i/NG, -6 + 30*j/NG, gz(-13 + 26*i/NG, -6 + 30*j/NG)) for j in range(NG + 1) for i in range(NG + 1)], [(j*(NG+1)+i, j*(NG+1)+i+1, (j+1)*(NG+1)+i+1, (j+1)*(NG+1)+i) for j in range(NG) for i in range(NG)], dirt, True)
GRF = mesh('gf', [(-60, -20, -.06), (60, -20, -.06), (60, 90, -.06), (-60, 90, -.06)], [(0, 1, 2, 3)], dirt); GRF.location.z = -1.3
def stalk():
    bm = bmesh.new()
    def q(p, m): f = bm.faces.new([bm.verts.new(v) for v in p]); f.material_index = m
    for i in range(4): a = i*math.pi/2; b = a + math.pi/2; q([(.03*math.cos(a), .03*math.sin(a), 0), (.03*math.cos(b), .03*math.sin(b), 0), (.02*math.cos(b), .02*math.sin(b), 2.1), (.02*math.cos(a), .02*math.sin(a), 2.1)], 0)
    for i in range(11):
        a = i*2.4; z = .25 + i*.17; L = .62 - .02*i; c, s_ = math.cos(a), math.sin(a)
        for (r0, z0, w0), (r1, z1, w1) in zip(((0, 0, .05), (L*.4, .28, .085), (L*.8, .24, .06)), ((L*.4, .28, .085), (L*.8, .24, .06), (L*1.1, 0, .01))): q([(r0*c - w0*s_, r0*s_ + w0*c, z + z0), (r0*c + w0*s_, r0*s_ - w0*c, z + z0), (r1*c + w1*s_, r1*s_ - w1*c, z + z1), (r1*c - w1*s_, r1*s_ + w1*c, z + z1)], 0)
    for z, a in ((.95, .5), (1.25, 3.3)):
        t_ = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.07); bmesh.ops.transform(bm, matrix=Matrix.Translation((.1*math.cos(a), .1*math.sin(a), z)) @ Matrix.Diagonal((1, 1, 2.2, 1)), verts=t_['verts'])
        for f in {f for v in t_['verts'] for f in v.link_faces}: f.material_index = 1
    me = bpy.data.meshes.new('corn'); bm.to_mesh(me); bm.free(); me.materials.append(cleaf); me.materials.append(corn_); return me
CMH = stalk(); CRN = coll('corn'); CUR[0] = CRN
for x0, x1, y0, y1, st in ((-9, 9.5, 7.4, 12.5, .42), (-9, -3.6, 1.5, 7.4, .45), (4.6, 9.5, 1.5, 7.4, .45)):
    y_ = y0
    while y_ < y1:
        x = x0
        while x < x1:
            o = link(bpy.data.objects.new('c', CMH)); o.location = (x + rnd.uniform(-.1, .1), y_ + rnd.uniform(-.1, .1), 0); o.rotation_euler = (rnd.uniform(-.08, .08), rnd.uniform(-.08, .08), rnd.uniform(0, 6)); k = rnd.uniform(.75, 1.05); o.scale = (k*1.25, k*1.25, k); x += st
        y_ += st*1.1
CUR[0] = ALWAYS; BN = empty('barn', (-4.6, 17, 0)); bx = lambda *a, **k: child(box(*a, **k), BN); bx('b', (6, 7, 4.2), (0, 0, 2.1), barnr, .05)
child(mesh('bg', [(-3, -3.5, 4.2), (3, -3.5, 4.2), (2.1, -3.5, 5.9), (0, -3.5, 6.9), (-2.1, -3.5, 5.9), (-3, 3.5, 4.2), (3, 3.5, 4.2), (2.1, 3.5, 5.9), (0, 3.5, 6.9), (-2.1, 3.5, 5.9)], [(0, 1, 2, 3, 4), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], barnr), BN)
bx('bd', (2.2, .1, 2.6), (0, -3.55, 1.3), tooth, .02); bx('bd2', (1.95, .12, 2.35), (0, -3.57, 1.3), barnr, .02); [bx('bx', (.16, .14, 3.0), (0, -3.6, 1.3), tooth, .01, (0, sd*.69, 0)) for sd in (-1, 1)]; bx('bw', (1.1, .1, 1.0), (0, -3.55, 4.9), warmw, .02); bx('bt', (6.1, .12, .2), (0, -3.55, 4.2), tooth, .02)
for a, b in (((-3.1, 4.1), (-2.15, 5.95)), ((-2.2, 5.9), (0, 7.0)), ((3.1, 4.1), (2.15, 5.95)), ((2.2, 5.9), (0, 7.0))): L = math.hypot(b[0]-a[0], b[1]-a[1]); bx('br', (L + .15, 7.5, .14), ((a[0]+b[0])/2, 0, (a[1]+b[1])/2 + .05), tooth, .02, (0, -math.atan2(b[1]-a[1], b[0]-a[0]), 0))
WMX = (5.6, 16); cyl('wt', .16, 7, (*WMX, 3.5), steel, 10, r2=.06); WMF = empty('wmf', (WMX[0], WMX[1] - .35, 7.0)); [child(box('bl', (.34, .03, 1.35), (.9*math.sin(a), 0, .9*math.cos(a)), tooth, .01, (0, a, 0)), WMF) for a in [i*math.tau/10 for i in range(10)]]; child(cyl('hb', .2, .12, (0, 0, 0), ruby, 20, (math.pi/2, 0, 0)), WMF)
box('rd', (40, 2.6, .05), (0, -2.9, .0), road); [box('rl', (1.2, .1, .02), (-12 + 2.4*i, -2.9, .032), goldm) for i in range(11)]; [(box('fp', (.14, .14, 1.0), (x, -1.15, .5), wood, .02)) for x in (5, 7, 9)]; [box('fr', (w, .06, .13), (x, -1.15, z), wood2, .02) for x, w in ((7, 4.4),) for z in (.45, .82)]
STARS = coll('stars'); CUR[0] = STARS; stm = mat('stm', (1, 1, 1), .5, emit=(1, .95, .85), strength=6); [ball('s', (rnd.uniform(-40, 40), 60, rnd.uniform(3, 62)), rnd.uniform(.06, .2), stm, sub=1) for _ in range(190)]
CUR[0] = ALWAYS; SMK = [ball('smk', (0, 0, 0), .5, rough_(mat('smk', (.13, .11, .13), .95), (.07, .06, .07), (.2, .17, .2), 3, .5) if i == 0 else bpy.data.materials['smk'], sub=3) for i in range(26)]; SKD = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.random(), rnd.uniform(.6, 1.3)) for _ in SMK]; FF = [flame('ff%d' % i, i + 2, 1.7) for i in range(10)]; CHK = [box('ck', (.25, .22, .2), (0, 0, 0), dirt, .04) for _ in range(20)]
METE = empty('met'); flat('me', starpts(.75, .34), gold_e, METE, (0, 0, 0), .3); TRAIL = [ball('tr', (0, 0, 0), .4, gold_e, sub=2) for _ in range(12)]
# truck, trampoline, phone, the Sun
TRK = empty('truck'); tb = lambda *a, **k: child(box(*a, **k), TRK); tb('a', (2.0, 2.0, 1.3), (0, 0, 1.25), camo, .12, seg=4); tb('b', (2.1, 3.4, 1.7), (0, 2.8, 1.75), camod, .2, seg=5); tb('c', (1.8, .1, .6), (0, -1.0, 1.5), mat('wsh', (.05, .09, .13), .05, coat=1), .03); tb('g', (1.3, .08, .4), (0, -1.0, .9), black_, .02); hl = mat('hl', (1, .95, .8), .3, emit=(1, .9, .65), strength=9); [child(cyl('hl', .16, .08, (sd*.78, -1.02, .95), hl, 20, (math.pi/2, 0, 0)), TRK) for sd in (-1, 1)]; [child(cyl('w', .48, .36, (sd*.95, y_, .48), black_, 28, (0, math.pi/2, 0), bevel=.06), TRK) for sd in (-1, 1) for y_ in (-.2, 2.2, 3.5)]
TMP = empty('tramp'); child(torus('t1', 1.25, .09, (0, 0, .75), blue_), TMP); TMB = child(cyl('t2', 1.2, .03, (0, 0, .75), black_, 48), TMP); [child(cyl('t3', .05, .75, (1.2*math.cos(a), 1.2*math.sin(a), .37), steel, 10), TMP) for a in [i*math.tau/6 for i in range(6)]]
PH = empty('ph'); child(box('pb', (.2, .035, .38), (0, 0, 0), black, .025, seg=3), PH); [child(cyl('pc', .025, .02, (-.055, .022, .12 - .06*i), steel, 14, (math.pi/2, 0, 0)), PH) for i in range(2)]; child(cyl('pl', .018, .02, (.04, .022, .12), hl, 12, (math.pi/2, 0, 0)), PH)
SUNF = empty('sunf'); sm = mat('sunm', (1, .42, .02), .6, emit=(1, .3, .01), strength=.75); child(ball('sb', (0, 0, 0), 1, sm, sub=5), SUNF); RAY = child(empty('ray'), SUNF); sr = mat('sunr', (1, .7, .05), .6, emit=(1, .55, .04), strength=1.0); [child(cyl('r', .17, .5 if i % 2 else .34, (1.28*math.sin(a), .1, 1.28*math.cos(a)), sr, 12, (0, a, 0), .01), RAY) for i, a in [(i, i*math.tau/18) for i in range(18)]]
SE = []
for sd in (-1, 1): e = child(empty('se', (sd*.34, -.88, .2)), SUNF); child(ball('w', (0, 0, 0), 1, eyew, (.19, .08, .22), 4), e); p = child(ball('p', (0, -.07, 0), 1, ink, (.085, .04, .11), 3), e); child(ball('g', (-.03, -.11, .04), .025, glint, sub=2), e); b = child(box('b', (.5, .1, .09), (0, -.07, .27), ink, .035, seg=4), e); SE.append((p, b, sd)); child(ball('ck', (sd*.56, -.76, -.12), 1, mat('sck', (1, .2, .1), .6, emit=(1, .15, .05), strength=.7), (.12, .05, .08), 3), SUNF)
SM = child(ball('sm', (0, -.9, -.3), 1, ink, (.2, .08, .12), 4), SUNF); [child(cyl('cu', .06, .5, (x, -.62, .86), sh_, 12, (1.2, 0, 0)), SUNF) for x in ()]
SHOT_L = area('kl', (-3, -6, 4), 200, (.7, .75, 1), 2.5, (0, 1, 1.3)); SUNL = area('sl', (0, 20, 9), 0, (1, .55, .15), 8, (0, 0, 1.2)); SKEY = area('sk', (3, -7, 6), 0, (1, .8, .5), 4, (0, 2, 1.3))
GUYS = (LEO, KING, KPJ, BRO, ST_, GEN, *SOL); VIL.hide_render = True
def zoomto(a, b, u): return tuple(p + (q - p)*u for p, q in zip(a, b))
def smoke(c, r, h, k, t, dark_=1):
    for o, (x, y_, p, q) in zip(SMK, SKD): u = (t*.5 + p) % 1; o.hide_render = k <= .02; o.location = (c[0] + x*r*(.3 + u*.7), c[1] + y_*r*.6, c[2] + u*h*q); o.scale = ((.5 + 1.5*u)*q*k*(1 - u)**.35 + .001,)*3
def sunmom(loc, sc, t, ang=1.0, mo=0.0, look=(0, 0)):
    vis(SUNF, True); SUNF.location = loc; SUNF.scale = (sc,)*3; SUNF.rotation_euler = (.1, 0, .03*math.sin(t*2)); RAY.rotation_euler = (0, t*.35, 0); SM.scale = (.2 + .05*mo, .08, .03 + .17*mo)
    for p, b, sd in SE: b.rotation_euler = (0, -sd*.45*ang, 0); b.location.z = .27 - .03*ang; p.location = (look[0]*.06, -.07, look[1]*.07)
def state(f):
    t, shot, u, s = shot_at(f); sn = math.sin; E = ENV[f] if f < len(ENV) else 0; bl = lambda k=0: .03 if (f + k*29) % 83 < 3 else 1.0; tk = E if E > .12 else None
    for g in GUYS: g.show(False)
    for e in PROPS + (TRK, TMP, PH, SUNF, METE): e.parent = None; vis(e, False)
    for o in SMK + FF + CHK + TRAIL: o.hide_render = True
    day = shot in ('sun', 'ohno', 'here', 'end'); rise = smooth(0, 1.0, s) if shot == 'sun' else 1.0 if day else 0
    if day: sky(tuple(a + (b - a)*rise for a, b in zip((.03, .03, .12), (.2, .42, .85))), tuple(a + (b - a)*rise for a, b in zip((.1, .06, .22), (.95, .6, .28))), tuple(a + (b - a)*rise for a, b in zip((.25, .1, .2), (1, .75, .4))), .75)
    else: sky((.012, .018, .08), (.07, .05, .2), (.3, .12, .2), 1.0)
    STARS.hide_render = day and rise > .5; VSUN.data.energy = 1.3 + 2.0*rise; VSUN.data.color = (.5, .58, 1) if not day else (1, .8, .5); VFILL.data.energy = 620; VFILL.data.color = (.4, .45, 1) if not day else (1, .8, .6); VKEY.data.energy = 190; SHOT_L.data.energy = 430 if not day else 120; SUNL.data.energy = 5000*rise; SKEY.data.energy = 420*rise; glow(0); WMF.rotation_euler = (0, t*.8, 0); CRN.hide_render = False
    C0 = (CRX, CRY, gz(CRX, CRY)); rim = (-.55, .9, 0)
    def leo(loc, yaw=0, **k): LEO.put(loc, yaw, **{**dict(eyes=bl(), mouth='smile'), **k})
    def star(loc, yaw=0, k=1.0, **q): ST_.put(loc, yaw, **{**dict(eyes=bl(7), mouth='frown'), **q}); glow(k, (loc[0] - .2*math.sin(-yaw)*0, loc[1] - .9, loc[2] + 1.5))
    if shot == 'crash':
        h_ = 1.05; q = min(1, s/h_); w_ = s*8; lx = -1.35 + .25*min(s, 1.1)
        if s < h_: vis(METE, True); p = (CRX + 6*(1 - q), CRY + 9*(1 - q), .3 + 13*(1 - q)); METE.location = p; METE.rotation_euler = (0, t*7, 0); METE.scale = (1.1,)*3; GLOW.hide_render = False; GLOW.location = (p[0], p[1] - 1, p[2]); GLOW.data.energy = 900
        if s < h_:
            for i, o in enumerate(TRAIL): o.hide_render = False; d_ = .05*i; o.location = (p[0] + 6*d_, p[1] + 9*d_, p[2] + 13*d_); o.scale = (1.3*(1 - i/12),)*3
        im = math.exp(-2.6*max(0, s - h_))*(s >= h_)
        if s >= h_:
            GLOW.hide_render = False; GLOW.location = (CRX, CRY - 1, 1.6); GLOW.data.energy = 2600*im + 120; k = s - h_; smoke((CRX, CRY, .2), 1.2 + 1.6*min(1, k*2), 2.6, min(1.5, .5 + k*2.5), t)
            for i, o in enumerate(FF): a = i*.63; o.hide_render = False; o.location = (CRX + (.5 + .9*min(1, k*3))*math.cos(a), CRY + .8*math.sin(a) - .5, .0); o.scale = (1.5, 1, (2.4*math.exp(-1.3*k) + .5)*(1 + .2*sn(t*9 + i)))
            for i, (o, (x, y_, p_, q_)) in enumerate(zip(CHK, SKD)): o.hide_render = False; o.location = (CRX + x*6*k, CRY + y_*4*k - 2*k, max(.1, .4 + (5 + 5*p_)*k - 7*k*k)); o.rotation_euler = (k*9*x, k*9*y_, k*5); o.scale = (1 + q_,)*3
        sc_ = s > h_ + .12; leo((lx, -.6, .0 if sc_ else .03*abs(sn(w_))), .35 if not sc_ else .6, ll=.4*sn(w_)*(not sc_), rl=-.4*sn(w_)*(not sc_), la=(-.4*sn(w_), .1) if not sc_ else (2.9, .4), ra=(.4*sn(w_), .1) if not sc_ else (2.9, .4), eyes=1.0 if not sc_ else 1.3, pup=1 if not sc_ else .6, mouth='smile' if not sc_ else 'open', talk=tk if not sc_ else .8, lean=-.2*sc_, bh=.05*sc_, brow=-.5*sc_, head=(0, 0, -.5*sc_)); shoot(zoomto((-1.0, -4.9, 1.1), (-.7, -4.3, 1.2), u), (-.1, 2, 2.3), 28, 10, .11*im, t)
    elif shot == 'phone':
        smoke((CRX, CRY, .3), 1.2, 2.6, .7, t); leo((-.15, .2, 0), .05, la=(1.55, -.15), ra=(.3, .2), talk=tk, mouth='open' if u < .5 else 'smile', brow=-.3, eyes=1.2, bh=.03, head=(.05, 0, .1*sn(t*3))); hold(PH, LEO, 'l', (0, -.12, -.1), (1.55, 0, 0), 1.5); glow(.6, (CRX, CRY - .6, 1)); shoot(zoomto((.15, -2.5, 1.0), (.05, -2.0, 1.15), u), (-.05, .4, 1.55), 34, 5, 0, t)
    elif shot in ('back', 'fell', 'dim'):
        k = {'back': 1.1, 'fell': 1.0 - .25*u, 'dim': .7 - .6*smooth(.2, 1.0, s)}[shot]; smoke((CRX + .5, CRY + 1.0, .1), .9, 2.0, .5, t); b_ = shot == 'back'; zc = gz(CRX, CRY - .5); star((CRX, CRY - .5, zc), -.05, k, la=(1.5, -.1) if b_ else (.7, -.2), ra=(1.5, -.1) if b_ else (.7, -.2), talk=tk, brow=-.6, bh=.04, eyes=1.2 if b_ else bl(7) if shot == 'fell' else .55, head=(.1 if shot != 'dim' else .3, 0, .08*sn(t*(26 if b_ else 2))), look=(0, .3 if shot == 'fell' else -.3*(shot == 'dim')))
        a, b = {'back': ((CRX + .1, CRY - 3.0, 1.3), (CRX, CRY - 2.3, 1.1)), 'fell': ((CRX + .4, CRY - 2.9, 1.2), (CRX + .25, CRY - 2.5, 1.05)), 'dim': ((CRX + .1, CRY - 2.3, .9), (CRX, CRY - 1.9, .8))}[shot]; shoot(zoomto(a, b, u), (CRX, CRY - .5, zc + 1.45), 35, 5, .01*b_, t)
    elif shot in ('girl', 'out'):
        leo((.55, 1.95, .38), .0, la=(.4, .15) if shot == 'girl' else (.2, .1), ra=(1.9, .5) if shot == 'girl' else (2.5 + .1*sn(t*12), -.3), talk=tk, mouth='smile', brow=-.3, head=(.15, 0, .15*(1 if shot == 'girl' else -1)), eyes=1.15 if shot == 'girl' else bl(), look=(.1, -.4), bh=.02); glow(.8, (.8, .6, .8)); shoot(zoomto((1.0, -.9, 1.2), (.85, -.5, 1.3), u), (.5, 2.0, 1.95), 34, 6, 0, t)
    elif shot in ('army', 'lamp', 'haha', 'ohno'):
        oh = shot == 'ohno'; place(TRK, (1.5, 3.3, .1), (0, 0, .2)); TRK.scale = (1.25,)*3; CRN.hide_render = False
        for i, (g, x) in enumerate(zip(SOL, (-1.75, -.95, .95, 1.75))): mv = (1 - min(1, s/.6))*2.2 if shot == 'army' else 0; q_ = s*14; g.put((x, 1.5 + .4*(i % 2) + mv, .1), 0, la=(1.5, -.1) if not oh else (2.9, .4), ra=(1.4, -.1) if not oh else (2.9, .4), ll=.4*sn(q_)*(mv > 0), rl=-.4*sn(q_)*(mv > 0), eyes=bl(i) if not oh else 1.3, mouth='flat' if not oh else 'open', brow=.4 if not oh else -.6, talk=.6 if oh else None)
        ha = shot == 'haha'; GEN.put((0, .3, .05), .05, la=(1.9, .55) if shot == 'army' else (1.55 + .1*sn(t*6), -.1) if shot == 'lamp' else (.9, .6), ra=(.8, .6) if not oh else (1.0, -.3), talk=tk, mouth='open' if oh else 'smile' if ha else 'flat', brow=.55 if not oh else -.45, eyes=(bl(3) if not ha else .6) if not oh else 1.35, pup=1 if not oh else .5, head=(-.12 if ha else 0, 0, .06*sn(t*(9 if ha else 2))), bh=.05*oh); smoke((0, 4, .1), 3, 1.5, .4, t)
        shoot(zoomto((.35, -3.4, .8), (.15, -2.7, .95), u) if not oh else zoomto((.1, -2.4, 1.3), (0, -1.4, 1.5), u), (0, .6, 1.75), 32, 7, .03*math.exp(-4*s)*(shot == 'army'), t)
    elif shot == 'nolamp': leo((-.1, .2, 0), .1, la=(2.0, 1.1), ra=(2.0, 1.1), talk=tk, brow=.6, mouth='frown', eyes=1.1, lean=.08); star((.45, 1.05, 0), -.2, .7, la=(1.2, -.1), ra=(1.2, -.1), brow=-.6, head=(0, 0, .2)); shoot(zoomto((.1, -3.0, 1.0), (.05, -2.3, 1.15), u), (.1, .4, 1.5), 34, 6, 0, t)
    elif shot == 'run':
        q = s*15; y_ = 2.2 - 2.4*s; leo((-.45, y_, .08*abs(sn(q))), 0, lean=.2, ll=.9*sn(q), rl=-.9*sn(q), la=(1.2*sn(q), .2), ra=(-1.2*sn(q), .2), talk=.7, mouth='open', brow=-.4, eyes=1.2); star((.5, y_ + .3, .08*abs(sn(q + 1))), 0, .8, lean=.2, ll=.9*sn(q + 1), rl=-.9*sn(q + 1), la=(2.8, .4), ra=(2.8, .4), mouth='open', talk=.5, brow=-.5)
        for i, (g, x) in enumerate(zip(SOL, (-1.6, -.5, .7, 1.7))): g.put((x, y_ + 3.0 + .5*(i % 2), .08*abs(sn(q + i))), 0, lean=.2, ll=.9*sn(q + i), rl=-.9*sn(q + i), la=(1.5, 0), ra=(1.5, 0), brow=.6, mouth='open')
        place(TRK, (0, y_ + 7, 0), (0, 0, .05*sn(t*5))); shoot((.3, y_ - 3.4, .8), (0, y_ + 1.5, 1.75), 29, 9, .02, t)
    elif shot in ('high', 'howhigh', 'space', 'mom', 'who', 'fail'):
        k = {'high': .6, 'howhigh': .6, 'space': .65, 'fail': .3, 'who': .25, 'mom': .2}[shot]; X0 = -4.4; sad = shot in ('fail', 'who', 'mom'); y0 = .6
        leo((X0 - .5, y0, 0), .3, la=(.3, .1) if not sad else (1.0, -.1), ra=(.3, .1) if shot != 'howhigh' else (2.3, .2), talk=tk if shot in ('howhigh', 'who', 'fail') else None, mouth='smile' if not sad else 'frown', brow=-.3 - .3*sad, head=(.05, 0, .45), look=(.7, 0)); star((X0 + .5, y0, -.0), -.3 if shot != 'space' else -.1, k, la=(.3, .1) if shot != 'space' else (.2, .1), ra=(.3, .1) if shot != 'space' else (3.0, .1), talk=tk if shot in ('high', 'space', 'mom') else None, head=(.15*sad, 0, -.4) if shot != 'space' else (-.3, 0, 0), look=(-.6, -.3*sad) if shot != 'space' else (0, 1), brow=-.4, eyes=bl(7) if not sad else .6)
        fx = {'high': .25, 'howhigh': -.3, 'space': .35, 'mom': .35, 'who': -.3, 'fail': 0}[shot]; shoot(zoomto((X0 + fx, y0 - 2.9, 1.25), (X0 + fx, y0 - 2.4, 1.3), u), (X0 + fx*.8, y0 + .1, 1.5), 34, 6, 0, t)
    elif shot in ('tramp', 'jump'):
        TX, TY = -1.4, .9; place(TMP, (TX, TY, 0))
        if shot == 'tramp': leo((TX - .0, TY - 1.75, 0), .1, la=(3.0, .25), ra=(.3, .2), talk=tk, brow=.3, mouth='smile', head=(0, 0, .1)); star((TX + 1.25, TY - 1.3, 0), -.5, .6, la=(.2, .1), ra=(.2, .1), mouth='flat', head=(0, 0, -.3), brow=-.2); shoot(zoomto((TX + .5, TY - 5.2, 1.2), (TX + .4, TY - 4.6, 1.2), u), (TX + .25, TY - 1.2, 1.5), 32, 7, 0, t)
        else:
            P_ = .62; ph = (s % P_)/P_; n_ = int(s/P_); H = (1.1, 2.0, 2.9, 3.4)[min(n_, 3)]; z = .78 + 4*H*ph*(1 - ph); TMB.location.z = .75 - .25*max(0, 1 - min(ph, 1 - ph)*9); leo((TX - .42, TY, z), .2, la=(3.0, .3), ra=(3.0, .3), ll=.3*sn(ph*6), rl=-.3*sn(ph*6), mouth='open', talk=.6, eyes=1.15, head=(-.15, 0, .2)); star((TX + .42, TY, z + .05), -.2, .6, la=(3.0, .3), ra=(3.0, .3), ll=-.3*sn(ph*6), rl=.3*sn(ph*6), mouth='open', talk=E, head=(-.2, 0, -.2), look=(0, .8)); shoot((TX + .5, TY - 4.9, .9), (TX, TY, 1.9 + .45*z), 27, 9, 0, t)
    elif shot == 'sun':
        sunmom((1.2, 26, -5 + 14.5*rise), 6.6, t, 1.0, max(0, E), (-.1, -.9)); leo((-.75, -.3, 0), math.pi - .1, la=(.3, .15), ra=(.3, .15)); star((.1, -.4, 0), math.pi, .9, la=(2.9, .4), ra=(2.9, .4)); GEN.put((1.1, .2, 0), math.pi + .1, la=(1.4, .5), ra=(1.4, .5), lean=-.2)
        for g, x in zip(SOL[:2], (-1.9, 1.9)): g.put((x, 1.4, 0), math.pi, la=(2.9, .3), ra=(2.9, .3), lean=-.2)
        shoot(zoomto((-.1, -4.8, 1.0), (-.1, -4.2, 1.1), u), (.3, 6, 3.7), 26, 12, .035*rise*(E > .2), t); cam.dof.use_dof = False
    elif shot == 'here': sunmom((-.5, 26, 10.5), 5.6, t, -.6, .1, (0, -.9)); leo((-.55, .2, 0), .15, la=(.3, .1), ra=(1.5, .8), talk=tk, mouth='smile', brow=-.2); star((.5, .25, .05*abs(sn(t*9))), -.1, 1.1, la=(3.0, .4), ra=(3.0, .4), mouth='smile', brow=-.1, eyes=bl(7)); shoot(zoomto((.2, -3.7, .8), (.1, -3.2, .9), u), (-.05, 2, 2.35), 28, 10, 0, t)
    else:
        up = smooth(.2, 2.4, s); sunmom((1.8, 26, 11), 5.2, t, -.7, 0, (-.5, -.6)); leo((-.3, .2, 0), .1, la=(3.0 + .25*sn(t*8), .35), ra=(.3, .15), talk=tk, mouth='smile', head=(0, 0, .1*sn(t*2))); star((1.0 + .6*up, 3 + 10*up, .5 + 8.5*up*up), .2*sn(t*2), 1.2, la=(3.0, .4), ra=(2.9 + .2*sn(t*9), .4), mouth='smile'); 
        for g, x in zip((GEN, *SOL[:2]), (-1.7, -2.7, 2.0)): g.put((x, 2.0, 0), .1, la=(2.9, -.2), ra=(.1, .05), mouth='smile', eyes=bl(2)); 
        shoot(zoomto((.1, -3.6, .9), (0, -4.4, 1.0), u), (.1, 2, 2.5), 28, 10, 0, t)
    burn(t, 2)
run(state)
