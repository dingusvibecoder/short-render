K_ = open('kit.py', encoding='utf8').read(); exec(K_[:K_.index('# ================= the dungeon hall')]); exec(open('village.py', encoding='utf8').read())
S.view_settings.exposure = .18
def tint(n, c): return rough_(mat(n, c, .75), tuple(q*.92 for q in c), tuple(min(1, q*1.05) for q in c), 45, .2)
dark = tint('dk', (.03, .03, .05)); brownh = rough_(mat('bh', (.09, .04, .02), .6, coat=.15), (.06, .025, .012), (.12, .055, .028), 14, .4); blackh = rough_(mat('kh', (.02, .016, .02), .5, coat=.2), (.014, .01, .014), (.035, .03, .035), 14, .4); skin3 = mat('skin3', (.36, .17, .09), .5)
EX = []
for i, (sk, sh_, st, hr) in enumerate([(skin3, tint('e0', (.05, .38, .12)), 2, goldm), (skin2, tint('e1', (.03, .16, .6)), 0, blackh), (skin, tint('e2', (.5, .12, .35)), 1, brownh)]): g = Guy(sk, sh_, sh_, dark, browni); hair(g, hr, st); EX.append(g)
# grandma
lil = tint('lil', (.42, .2, .6)); cream_ = tint('crm', (.85, .72, .6)); gray = rough_(mat('grh', (.55, .55, .6), .6), (.45, .45, .5), (.66, .66, .7), 16, .35); pinkm = mat('pkm', (.9, .2, .4), .5)
GM = Guy(skin, lil, lil, tint('skt', (.16, .08, .25)), browni, .92); n_ = lambda o: child(o, GM.neck)
n_(box('hr', (.6, .6, .2), (0, .03, .58), gray, .09, seg=5)); n_(box('hb', (.6, .2, .5), (0, .24, .36), gray, .08, seg=5)); [n_(box('hs', (.07, .34, .3), (sd*.3, .1, .42), gray, .03, seg=4)) for sd in (-1, 1)]; n_(ball('bun', (0, .1, .8), .18, gray)); n_(torus('bn', .12, .03, (0, .1, .7), pinkm)); [n_(ball('cur', (x, -.24, .6 + .015*(x*x*20)), .085, gray, sub=3)) for x in (-.2, -.07, .07, .2)]
glr = mat('glr', (.85, .55, .1), .25, .9); [n_(torus('gl', .105, .014, (sd*.125, -.275, .31), glr, (math.pi/2, 0, 0), 32)) for sd in (-1, 1)]; n_(box('gb', (.05, .014, .016), (0, -.28, .32), glr, .004))
h_ = lambda o: child(o, GM.hip); h_(box('ap', (.5, .03, .62), (0, -.185, .2), cream_, .03)); h_(box('sk', (.68, .42, .44), (0, 0, -.16), tint('skt2', (.16, .08, .25)), .07)); h_(box('ap2', (.5, .03, .4), (0, -.225, -.14), cream_, .03)); [h_(ball('fl', (x, -.215 - .03*(z < .05), z), .035, pinkm, (1, .4, 1), 3)) for x, z in ((-.15, .35), (.1, .42), (.0, .2), (.17, .12), (-.14, -.02), (.08, -.14), (-.1, -.25), (.18, -.26))]; [h_(ball('pl', (sd*.0 + .085*i, -.17, .58 - .012*(4 - abs(i))), .032, tooth, sub=3)) for i in range(-3, 4) for sd in (1,)]
CAKE = empty('cake'); pinkc = mat('pkc', (1, .42, .6), .35, coat=.5); child(cyl('c1', .3, .2, (0, 0, .1), mat('spg', (.7, .4, .16), .8), 40, bevel=.02), CAKE); child(cyl('c2', .315, .09, (0, 0, .21), pinkc, 40, bevel=.03), CAKE); [child(ball('ch', (.2*math.cos(a), .2*math.sin(a), .29), .05, mat('chy', (.8, .01, .02), .15, coat=1), sub=3), CAKE) for a in np_] if (np_ := [i*math.tau/7 for i in range(7)]) else 0; child(cyl('cp', .42, .025, (0, 0, -.01), tooth, 40), CAKE)
# sparkles for the teleport
SPK = [ball('sk', (0, 0, 0), .03 + .03*rnd.random(), mat('skm%d' % (i % 3), [(1, .8, .2), (1, .4, .8), (.5, .9, 1)][i % 3], .4, emit=[(1, .75, .15), (1, .3, .7), (.4, .85, 1)][i % 3], strength=5) if i < 3 else bpy.data.materials['skm%d' % (i % 3)], sub=2) for i in range(44)]; SD = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.random(), rnd.random()) for _ in SPK]; puffm = mat('puf', (1, .9, .97), .9, emit=(1, .8, .95), strength=.5); PUF = [ball('pf', (0, 0, 0), .2, puffm, sub=3) for _ in range(9)]
def pop_at(c, dt):
    for o, (x, y_, p, q) in zip(SPK, SD): k = dt*1.3; o.hide_render = not 0 < k < 1; r = .35 + 1.1*(1 - (1 - min(1, max(0, k)))**3)*(.5 + .5*q); a = p*math.tau; o.location = (c[0] + r*math.cos(a), c[1] - .2 + .4*y_, c[2] + 1.1 + r*math.sin(a)*1.1); o.scale = (max(.01, 1 - k),)*3
    for i, o in enumerate(PUF): k = dt*3.2; o.hide_render = not 0 < k < 1; a = i/9*math.tau; o.location = (c[0] + (.3 + .7*k)*math.cos(a), c[1] + .25, c[2] + .9 + (.5 + .7*k)*math.sin(a)); o.scale = (max(.01, 2.1*(1 - k)),)*3
def gpop(s, a): u = max(0, min(1, (s - a)/.2)); return 0 if s < a else max(.02, 1 + 2.2*(u - 1)**3 + 1.2*(u - 1)**2)
# ---- classroom and hallway
SC_ = coll('school'); CUR[0] = SC_; crw = rough_(mat('crw', (.85, .74, .52), .85), (.82, .71, .5), (.88, .78, .56), 30, .1); flr = mat('flr', (.62, .42, .22), .3, coat=.3); board = rough_(mat('brd', (.03, .2, .1), .7), (.025, .17, .085), (.05, .25, .13), 6, .1); dayw = mat('dayw', (.5, .8, 1), .3, emit=(.5, .8, 1), strength=1.5); locm = mat('locm', (.04, .5, .55), .35, .2, coat=.5); ltw = mat('ltw', (1, 1, 1), .5, emit=(1, .97, .9), strength=3)
CXX = 100
for i in range(18): box('pk', (.6, 9, .06), (CXX - 5.1 + .6*i, -.5, -.03), flr, .008)
box('w', (11, .2, 4.4), (CXX, 3.2, 2.2), crw); [box('w', (.2, 9, 4.4), (CXX + x, -.5, 2.2), crw) for x in (-4.2, 4.2)]; box('sk', (11, .1, .25), (CXX, 3.08, .12), tooth, .02); box('ce', (11, 9, .1), (CXX, -.5, 4.45), tooth); [box('lt', (1.9, .5, .06), (CXX + x, 1.0, 4.38), ltw, .02) for x in (-1.6, 1.6)]
box('bf', (3.9, .1, 1.75), (CXX, 3.06, 2.35), wood2, .03); box('bb', (3.7, .1, 1.55), (CXX, 3.02, 2.35), board, .01); chalk = mat('chk', (.95, .95, .9), .9, emit=(1, 1, .95), strength=.5); BT = {k: text(k, .5, (CXX, 2.95, 2.45), chalk, extrude=.004) for k in ('MONDAY', 'LUNCH 12:00')}; BT['LUNCH 12:00'].data.size = .42
for x in (-3.1, 3.1): box('wf', (1.3, .12, 1.7), (CXX + x, 3.06, 2.4), tooth, .03); box('wg', (1.12, .12, 1.52), (CXX + x, 3.03, 2.4), dayw); box('wm', (.06, .14, 1.52), (CXX + x, 3.0, 2.4), tooth)
def desk(x, y_): box('dt', (1.1, .62, .07), (x, y_, .92), wood2, .03); [box('dl', (.06, .06, .9), (x + a, y_ + b, .45), steel, .01) for a in (-.45, .45) for b in (-.22, .22)]
desk(CXX, -.5); [desk(CXX + x, y_) for x, y_ in ((-1.9, .5), (1.9, .5), (-1.0, 1.6), (1.1, 1.6))]; area('cl', (CXX - 2, -4, 4), 260, (1, .95, .85), 3, (CXX, 0, 1.3)); area('cl2', (CXX, .5, 4.2), 150, (1, 1, 1), 3, (CXX, .5, 0)); area('cl3', (CXX + 3, 2, 3), 60, (.7, .85, 1), 1.5, (CXX, 0, 1.4))
LK = coll('lock'); CUR[0] = LK; LX = 130; box('lf', (9, 7, .06), (LX, -1, -.03), mat('tile', (.72, .74, .76), .15, coat=.6)); box('lw', (9, .2, 4.4), (LX, 1.2, 2.2), crw); box('lc', (9, 7, .1), (LX, -1, 4.4), tooth); box('ltt', (3, .6, .06), (LX, -.8, 4.33), ltw); 
for i in range(-5, 6):
    if i == 0: [box('lb', (.06, .8, 2.5), (LX + sd*.58, .7, 1.25), locm, .02) for sd in (-1, 1)]; box('lt_', (1.2, .8, .08), (LX, .7, 2.52), locm, .02); box('lin', (1.1, .05, 2.5), (LX, 1.06, 1.25), dark); continue
    box('lb', (.66, .8, 2.56), (LX + i*.68 + (.24 if i > 0 else -.24), .7, 1.28), locm, .03); x = LX + i*.68 + (.24 if i > 0 else -.24); [box('lv', (.34, .02, .03), (x, .29, 2.1 + .09*j), dark) for j in range(3)]; box('lh', (.05, .05, .2), (x + .22, .28, 1.35), chrome_ if 'chrome_' in globals() else steel, .01)
LD = empty('ld', (LX - .55, .3, 0)); child(box('d', (1.1, .05, 2.44), (.55, 0, 1.25), locm, .02), LD); [child(box('v', (.5, .02, .035), (.55, -.03, 1.72 + .1*j), dark), LD) for j in range(5)]; child(box('h', (.05, .05, .2), (.98, -.04, 1.2), steel, .01), LD); child(box('st', (.3, .01, .3), (.3, -.03, 1.0), goldm, .0, (0, .2, 0)), LD)
area('ll', (LX - 2, -4.5, 3.6), 230, (1, .95, .88), 2.5, (LX, .3, 1.3)); area('ll2', (LX + 2.4, -3, 2), 60, (.6, .85, 1), 1.5, (LX, .3, 1.3)); area('ll3', (LX, -.3, 2.4), 9, (1, .9, .8), .4, (LX, .8, 1.2))
# ---- the moon
MN = coll('moon'); CUR[0] = MN; MX = 160; moonm = rough_(mat('mnm', (.5, .5, .54), .95), (.36, .36, .4), (.62, .62, .66), 2.2, .5); gx = []
NM = 60; cr = [(rnd.uniform(-7, 7), rnd.uniform(-3, 14), rnd.uniform(.4, 1.5)) for _ in range(20)]
def mz(x, y_):
    z = .1*math.sin(x*.9)*math.cos(y_*.7)
    for a, b, r in cr:
        d = math.hypot(x - a, y_ - b)/r
        if d < 1.4 and math.hypot(a, b) > 1.9: z += (-.32*(1 - d*d) if d < 1 else .0) + .16*math.exp(-((d - 1)/.2)**2)
    return z - .0032*max(0, y_)**2
mesh('mn', [(MX - 9 + 18*i/NM, -5 + 22*j/NM, mz(-9 + 18*i/NM, -5 + 22*j/NM)) for j in range(NM + 1) for i in range(NM + 1)], [(j*(NM+1)+i, j*(NM+1)+i+1, (j+1)*(NM+1)+i+1, (j+1)*(NM+1)+i) for j in range(NM) for i in range(NM)], moonm, True); starm = mat('stm', (1, 1, 1), .5, emit=(1, 1, 1), strength=5); [ball('st', (MX + rnd.uniform(-16, 16), 26, rnd.uniform(-2, 26)), rnd.uniform(.03, .09), starm, sub=1) for _ in range(130)]
earth = rough_(mat('ear', (.05, .25, .8), .5, emit=(.05, .25, .8), strength=.5), (.03, .2, .8), (.1, .5, .18), 1.1, .0); ball('ear', (MX + 2.3, 20, 9.5), 2.3, earth, sub=5)
for g_, c_ in ((0, (.95, .95, .97)),): rk = mat('rk', c_, .3, coat=.6); cyl('r1', .6, 2.4, (MX - 2.0, 3.6, 1.8), rk, 36, bevel=.05); cyl('r2', .6, .9, (MX - 2.0, 3.6, 3.45), ruby, 36, r2=.04); [box('rf', (.1, .8, .9), (MX - 2.0 + .62*math.cos(a), 3.6 + .62*math.sin(a), .75), ruby, .03, (0, 0, a + math.pi/2)) for a in (-.4, 1.6, 3.5)]; ball('rw', (MX - 1.95, 3.02, 2.3), .26, dayw, (1, .4, 1), 4); torus('rwt', .27, .05, (MX - 1.95, 3.0, 2.3), goldm, (math.pi/2, 0, 0))
MS = sun((math.radians(52), 0, math.radians(-40)), 3.2, (1, .97, .92), .01); area('ma', (MX + 3, -5, 3), 160, (.5, .65, 1), 3, (MX, 0, 1.3))
CUR[0] = ALWAYS; domem = mat('domem', (.9, .97, 1), .04, coat=1); domem.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .13; DOME = child(ball('dome', (0, 0, .33), .56, domem, sub=5), LEO.neck); DRIM = child(torus('dr', .36, .06, (0, 0, -.06), tooth), LEO.neck); PACK = child(box('pk', (.62, .28, .7), (0, .3, .3), tooth, .07, seg=4), LEO.hip)
# ---- the kitchen
KT = coll('kit'); CUR[0] = KT; KX = 200; kw = rough_(mat('kw', (.5, .72, .55), .85), (.48, .69, .52), (.53, .75, .58), 30, .1)
for i in range(18): box('pk', (.6, 9, .06), (KX - 5.1 + .6*i, -.5, -.03), flr, .008)
box('w', (11, .2, 4.6), (KX, 2.6, 2.3), kw); box('wf', (2.3, .12, 1.7), (KX + .1, 2.48, 2.65), tooth, .03); WG = box('wg', (2.1, .12, 1.5), (KX + .1, 2.45, 2.65), dayw); nightw = mat('ngw', (.03, .05, .2), .2, emit=(.03, .05, .2), strength=1); WN = box('wn', (2.1, .12, 1.5), (KX + .1, 2.44, 2.65), nightw); MOON = ball('mo', (KX + .6, 2.37, 2.95), .17, mat('moy', (1, .95, .7), .5, emit=(1, .95, .7), strength=3), (1, .1, 1), 3); [box('wm', s_, (KX + .1, 2.4, 2.65), tooth) for s_ in ((.06, .12, 1.5), (2.1, .12, .06))]; [box('cu', (.5, .12, 1.95), (KX + .1 + sd*1.28, 2.36, 2.6), redv, .05, seg=4) for sd in (-1, 1)]
box('cn', (3, .8, 1.1), (KX - 3.1, 2.1, .55), tooth, .03); box('ct', (3.1, .9, .08), (KX - 3.1, 2.1, 1.14), wood2, .02); box('fr', (1.2, .9, 2.7), (KX + 2.9, 2.1, 1.35), mat('frg', (.9, .25, .2), .25, coat=.8), .1, seg=5); box('fh', (.05, .08, .6), (KX + 2.45, 1.6, 1.8), steel, .02)
box('tt', (3.1, 1.15, .1), (KX, -.55, .95), wood2, .04); [box('tl', (.12, .12, .92), (KX + a, -.55 + b, .46), wood2, .02) for a in (-1.35, 1.35) for b in (-.4, .4)]
CALF = box('ca', (.62, .05, .72), (KX - 1.75, 2.45, 2.75), tooth, .02); box('ca2', (.62, .06, .2), (KX - 1.75, 2.44, 3.03), ruby, .01); DAYT = [text(k, .2, (KX - 1.75, 2.38, 2.68), ink, extrude=.004) for k in ('THU', 'FRI', 'SAT', 'SUN')]
CUR[0] = ALWAYS; PLATE = empty('plate'); child(cyl('p', .34, .03, (0, 0, .015), tooth, 40, r2=.38), PLATE); child(ball('mb', (-.1, 0, .1), 1, mat('mp', (.85, .7, .35), .6), (.16, .15, .09), 3), PLATE); child(ball('cy', (.13, -.04, .1), .1, mat('mt', (.25, .09, .03), .5, coat=.3), (1, 1, .7), 3), PLATE); [child(ball('pea', (.08 + .05*(i % 3), .14 - .03*(i//3), .05), .03, mat('pea', (.1, .5, .05), .5) if i == 0 else bpy.data.materials['pea'], sub=2), PLATE) for i in range(7)]
FOOD = [BOWL]; 
def burger(): e = empty('bg'); child(ball('a', (0, 0, .2), 1, mat('bun', (.75, .38, .1), .4, coat=.3), (.2, .2, .12), 4), e); child(cyl('b', .2, .07, (0, 0, .13), mat('pat', (.16, .06, .03), .7), 30, bevel=.02), e); child(cyl('c', .225, .025, (0, 0, .18), mat('let', (.2, .6, .05), .5), 30), e); child(cyl('d', .19, .08, (0, 0, .05), bpy.data.materials['bun'], 30, bevel=.02), e); return e
def pizza(): e = empty('pz'); ms = mat('chs', (1, .6, .08), .4, coat=.3); child(cyl('a', .42, .05, (0, 0, .03), bpy.data.materials['bun'], 40, bevel=.02), e); child(cyl('b', .37, .03, (0, 0, .06), ms, 40), e); [child(cyl('p', .06, .02, (.24*math.cos(a*1.05), .24*math.sin(a*1.05), .08), ruby, 16), e) for a in range(6)]; return e
BGS = [burger() for _ in range(3)]; PZ = pizza(); TABLE = BGS + [PZ]
area('kl', (KX - 2.5, -4.5, 3.8), 260, (1, .93, .82), 3, (KX, 0, 1.3)); area('kl2', (KX + 2.6, -2.5, 2.4), 60, (.8, .9, 1), 1.5, (KX, 0, 1.3)); box('kce', (11, 9, .1), (KX, -.5, 4.3), tooth); KL3 = area('kl3', (KX, 1.2, 4.1), 60, (1, .9, .7), 2, (KX, 0, 1)) if 1 else area('kl3', (KX, 1.9, 3.9), 60, (1, .9, .7), 2, (KX, 0, 1)); KLS = [o for o in KT.objects if o.type == 'LIGHT']; KLE = [o.data.energy for o in KLS]
CUR[0] = ALWAYS
for a in [VSUN]: a.data.color = (1, .96, .88)
GUYS = (LEO, KING, KPJ, BRO, GM, *EX); SETS = ((SC_, 's'), (LK, 'l'), (MN, 'm'), (KT, 'k'))
def zoomto(a, b, u): return tuple(p + (q - p)*u for p, q in zip(a, b))
def sets(w):
    for c_, n in SETS: c_.hide_render = n != w
    VIL.hide_render = True
def gran(s, a, loc, yaw, **k):
    z = gpop(s, a); pop_at(loc, s - a)
    if z: GM.put(loc, yaw, **k); GM.root.scale = (z*.92,)*3
    return z
def state(f):
    t, shot, u, s = shot_at(f); sn = math.sin; E = ENV[f] if f < len(ENV) else 0; bl = lambda k=0: .03 if (f + k*29) % 83 < 3 else 1.0
    for g in GUYS: g.show(False)
    for e in PROPS + (CAKE, PLATE, *TABLE): e.parent = None; vis(e, False)
    for o in SPK + PUF: o.hide_render = True
    for o in (DOME, DRIM, PACK): o.hide_render = True
    for v in (VSUN, VFILL, VKEY, MS): v.hide_render = True
    for k, o in BT.items(): o.hide_render = (k == 'MONDAY') != (shot in ('open', 'mon', 'eat'))
    sky((.3, .55, .95), (.55, .75, 1), (.7, .8, .95), .55); chew = .12 + .5*abs(sn(t*11)); lad = dict(ra=(1.9 + .2*sn(t*7), .15))
    if shot in ('open', 'mon', 'eat'):
        sets('s'); A = .45 if shot == 'open' else 1.3 if shot == 'mon' else -9
        for i, (g, (x, y_)) in enumerate(zip(EX, ((-1.9, .95), (1.9, .95), (1.1, 2.05)))): hit = s > A; g.put((CXX + x, y_, -.05), (-x*.25 if hit else 0), la=(1.1, -.1) if not hit else (2.2, .5), ra=(1.1, -.1) if not hit else (2.2, .5), eyes=bl(i) if not hit else 1.2, mouth='open' if hit else 'flat', talk=.5 if hit else None, head=(.1, 0, -x*.2 if hit else 0))
        hit = s > A; scared = hit and shot != 'eat'
        LEO.put((CXX - .15, 0, -.05), .0 if not hit else -.35, la=(1.05, -.1) if not scared else (2.3, .6), ra=(1.05, -.1) if not scared else (2.2, .5), eyes=bl(5) if not hit else 1.25, pup=1 if not hit else .7, mouth='smile' if shot == 'open' and not hit else 'flat' if not hit else 'open', talk=.6 if scared else None, brow=-.5 if hit else 0, bh=.04*hit, lean=-.1*scared, head=(.05, 0, .1*sn(t*2)) if not hit else (-.05, 0, -.45), look=(.7 if hit else 0, .1))
        loc = (CXX + .72, -.15, 0)
        if shot == 'eat': GM.put(loc, .35, lean=.12, la=(.5, .1), ra=(1.75 + .1*sn(t*9), -.25), talk=E, brow=.55, eyes=1, mouth='frown', head=(.08, 0, .15), look=(-.7, -.1)); place(BOWL, (CXX + .05, -.55, .96), sc=.75); hold(SPOON, GM, 'r', (0, -.05, 0), (1.9, 0, 0), 1.3); shoot(zoomto((CXX + .2, -3.0, 1.45), (CXX + .25, -2.3, 1.5), u), (CXX + .3, 0, 1.5), 35, 6, .01*(s < .3), t)
        else:
            z = gran(s, A, loc, .3, la=(1.5, .05), ra=(2.3 + .2*sn(t*9), .3), mouth='smile', eyes=bl(8), brow=.1, head=(-.02, 0, .2), look=(-.5, 0))
            if z: hold(BOWL, GM, 'l', (.1, -.1, 0), (1.5, 0, 0), .75); hold(SPOON, GM, 'r', (0, -.05, 0), (2.3, 0, 0), 1.3)
            shoot(zoomto((CXX + .15, -3.9, 1.35), (CXX + .25, -3.2, 1.45), u), (CXX + .25, .2, 1.6), 33, 8, .02*math.exp(-5*abs(s - A)), t)
    elif shot in ('tue', 'soup'):
        sets('l'); cl = smooth(1.2, 1.9, s) if shot == 'tue' else 1
        if shot == 'tue':
            LD.rotation_euler = (0, 0, -1.9*(1 - cl)); LEO.put((LX, .72 - .9*(1 - smooth(.1, .9, s)), 0), .5*sn(t*5)*(1 - cl), la=(.1, .03), ra=(1.5*(1 - cl), .0), eyes=bl(), mouth='smile', brow=.3, head=(0, 0, .5*sn(t*4)), look=(sn(t*4), 0)); shoot(zoomto((LX + .5, -4.0, 1.3), (LX + .1, -3.0, 1.45), u), (LX, .5, 1.5), 32, 8, 0, t)
        else:
            LD.rotation_euler = (0, 0, -2.1); LEO.put((LX - .33, .78, 0), .15, la=(.2, .02), ra=(.1, .02), eyes=1.3, pup=.6, mouth='open', talk=.5, brow=-.7, bh=.05, head=(0, 0, -.6), look=(1, .2)); loc = (LX + .3, .55, .02); gran(s, .0, loc, -.0, la=(1.45, .0), ra=(.2, .05), talk=E if E > .15 else None, mouth='smile', eyes=bl(8), brow=.1, head=(0, 0, .35), look=(-.4, 0)); hold(BOWL, GM, 'l', (.0, -.12, 0), (1.45, 0, 0), .7); shoot(zoomto((LX + .15, -2.3, 1.45), (LX + .05, -1.8, 1.5), u), (LX, .5, 1.5), 33, 6, .03*math.exp(-6*s), t)
    elif shot in ('wed', 'skinny'):
        sets('m'); MS.hide_render = False; sky((.001, .001, .004), (.001, .001, .004), (.001, .001, .004), 1); [setattr(o, 'hide_render', False) for o in (DOME, DRIM, PACK)]; jp = .5*abs(sn(t*2.2)) if shot == 'wed' else 0
        if shot == 'wed': LEO.put((MX - .1, 0, jp), .2*sn(t*2), la=(3.0 + .2*sn(t*5), .25), ra=(3.0 - .2*sn(t*5), .25), ll=.3*jp, rl=-.3*jp, eyes=bl(), mouth='smile', talk=.5*(E > .3)*E + .1, bh=.02); shoot(zoomto((MX + .5, -4.6, 1.0), (MX + .3, -3.9, 1.1), u), (MX + .1, 2, 2.0), 29, 9, 0, t)
        else: LEO.put((MX - .55, .15, 0), -.3, la=(.3, .1), ra=(.3, .1), eyes=1.3, pup=.6, mouth='flat', brow=-.6, bh=.04, head=(0, 0, -.5), look=(1, 0)); gran(s, 0, (MX + .55, .05, .05), .3, la=(1.5, .1), ra=(1.9 + .15*sn(t*8), .0), talk=E if E > .15 else None, mouth='frown', brow=-.3, eyes=bl(8), head=(.05, 0, .35 + .1*sn(t*6)), look=(-.7, -.3)); hold(BOWL, GM, 'l', (.1, -.12, 0), (1.5, 0, 0), .7); hold(SPOON, GM, 'r', (0, -.05, 0), (1.9, 0, 0), 1.3); shoot(zoomto((MX + .05, -3.4, 1.35), (MX + .05, -2.7, 1.45), u), (MX + .02, .3, 1.55), 34, 7, .02*math.exp(-6*s), t)
    else:
        sets('k'); nt_ = shot in ('days', 'quiet') ; sad = shot in ('gone', 'days', 'quiet', 'push'); dk = {'gone': .75, 'days': .55, 'quiet': .38, 'push': .45}.get(shot, 1)
        for o, e in zip(KLS, KLE): o.data.energy = e*dk; o.data.color = (1, .93, .82) if not sad else (.7, .8, 1)
        nn = shot == 'quiet' or shot == 'push' or (shot == 'days' and (s*1.3 % 1) > .5); WG.hide_render = nn; WN.hide_render = MOON.hide_render = not nn
        dy = 0 if shot in ('thu', 'gone') else min(3, 1 + int(s/max(.1, 2.3)*2.0)) if shot == 'days' else 3
        for i, o in enumerate(DAYT): o.hide_render = i != dy
        if shot == 'thu':
            LEO.put((KX, .2, -.05), 0, la=(1.5 + .7*abs(sn(t*8)), -.25), ra=(1.5 + .7*abs(sn(t*8 + 1.5)), -.25), eyes=bl(), mouth='open', talk=chew, brow=.2, head=(.05*sn(t*16), 0, .06*sn(t*7)), bh=.0); hold(BGS[0], LEO, 'l', (0, -.1, -.1), (1.5, 0, 0), .9); hold(BGS[1], LEO, 'r', (0, -.1, -.1), (1.5, 0, 0), .9); place(PZ, (KX - .85, -.6, 1.0)); place(BGS[2], (KX + .55, -.75, 1.0)); place(BOWL, (KX + 1.05, -.45, 1.0), sc=.75); place(PLATE, (KX - .05, -.8, 1.0)); shoot(zoomto((KX + .2, -3.9, 1.6), (KX + .1, -3.2, 1.65), u), (KX, .2, 1.6), 34, 7, 0, t)
        elif shot in ('gone', 'days', 'quiet'):
            LEO.put((KX - .1, .2, -.05), 0, la=(1.25, -.25), ra=(1.25, -.25), eyes=bl(), mouth='frown', brow=-.5*(shot != 'gone'), head=(.12 if shot != 'gone' else 0, 0, .55*sn(t*1.5) if shot == 'gone' else -.35), look=(-.3 + sn(t*1.5)*(shot == 'gone'), -.2)); place(PLATE, (KX - .05, -.65, 1.0))
            a, b = {'gone': ((KX + .2, -3.6, 1.6), (KX + .2, -3.9, 1.65)), 'days': ((KX - .1, -4.3, 1.8), (KX - .1, -4.1, 1.8)), 'quiet': ((KX + .3, -2.7, 1.55), (KX + .15, -2.2, 1.6))}[shot]; shoot(zoomto(a, b, u), (KX - .1, .4, 1.6 if shot != 'days' else 1.85), 34, 7, 0, t)
        elif shot == 'push': k = smooth(.6, 1.1, s); LEO.put((KX - .1, .2, -.05), 0, la=(1.3 + .15*k, -.1), ra=(1.3 + .15*k, -.1), eyes=bl(), mouth='flat', brow=-.2, head=(.15 - .1*k, 0, .5*k), look=(.9*k, 0)); place(PLATE, (KX - .1, -.5 - .38*k, 1.0)); shoot(zoomto((KX + .05, -3.2, 1.75), (KX + .05, -2.8, 1.75), u), (KX - .05, .2, 1.5), 34, 6, 0, t)
        elif shot == 'dessert': LEO.put((KX - .55, .2, .05*abs(sn(t*10))), -.35, la=(3.05, .25), ra=(3.05, .25), eyes=1.2, mouth='smile', talk=.7, brow=-.2, bh=.05, head=(-.05, 0, -.3), look=(.7, 0)); gran(s, 0, (KX + .55, .2, 0), .25, la=(1.5, -.2), ra=(1.5, -.2), talk=E if E > .15 else None, mouth='smile', eyes=bl(8), head=(0, 0, .3), look=(-.5, -.1)); place(CAKE, (KX + .42, -.5, 1.02), sc=1.0); place(PLATE, (KX - .6, -.75, 1.0)); shoot(zoomto((KX + .05, -3.5, 1.6), (KX + .05, -2.9, 1.65), u), (KX, .2, 1.6), 34, 7, .02*math.exp(-6*s), t)
        else: LEO.put((KX - .42, .2, 0), -.25, la=(1.6 + .5*abs(sn(t*5)), -.2), ra=(.2, .25), eyes=0 if sn(t*2) > .3 else 1, mouth='smile', talk=E*.6 if E > .3 else None, head=(.0, .15, -.15)); GM.put((KX + .4, .25, 0), .2, la=(.2, .25), ra=(1.4, -.1), mouth='smile', eyes=0 if sn(t*1.7) > .0 else 1, head=(0, -.2, .1)); GM.root.scale = (.92,)*3; place(CAKE, (KX + .05, -.55, 1.02)); hold(SPOON, LEO, 'l', (0, -.05, 0), (1.9, 0, 0), 1.0); shoot(zoomto((KX + .1, -2.9, 1.65), (KX, -3.7, 1.7), u), (KX, .2, 1.6), 34, 7, 0, t)
_s0 = state
def state(f):
    _s0(f); m_ = shot_at(f)[1] in ('wed', 'skinny')
    for o in (DOME, DRIM, PACK): o.hide_render = not m_
run(state)
