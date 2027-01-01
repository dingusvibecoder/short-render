K_ = open('kit.py', encoding='utf8').read(); exec(K_[:K_.index('# ================= the dungeon hall')]); i_ = K_.index('# ================= the dragon'); exec(K_[i_:K_.index('# ================= the castle at sunrise')]); exec(open('village.py', encoding='utf8').read())
CUR[0] = ALWAYS; i_ = K_.index('DUST = ['); exec(K_[i_:K_.index('GUYS = (')])
def tint(n, c): return rough_(mat(n, c, .75), tuple(q*.92 for q in c), tuple(min(1, q*1.05) for q in c), 45, .2)
dark = tint('dk', (.03, .03, .05)); brownh = rough_(mat('bh', (.09, .04, .02), .6, coat=.15), (.06, .025, .012), (.12, .055, .028), 14, .4); blackh = rough_(mat('kh', (.02, .016, .02), .5, coat=.2), (.014, .01, .014), (.035, .03, .035), 14, .4); skin3 = mat('skin3', (.36, .17, .09), .5)
DAVE = Guy(skin3, tint('dv', (.05, .38, .12)), tint('dv2', (.05, .38, .12)), dark, browni); hair(DAVE, blackh, 1); MAY = Guy(skin2, tint('sut', (.05, .05, .1)), tint('sut2', (.05, .05, .1)), dark, greeni)
child(cyl('th', .27, .42, (0, .01, .76), dark, 36, bevel=.02), MAY.neck); child(cyl('tb', .42, .04, (0, .01, .55), dark, 36), MAY.neck); child(cyl('tr', .275, .09, (0, .01, .62), redv, 36), MAY.neck); child(box('sash', (.14, .36, .78), (0, 0, .32), goldm, .01, (0, .7, 0)), MAY.hip); [child(box('ms', (.2, .07, .06), (sd*.09, -.27, .18), brownh, .03, (0, sd*.35, 0), 4), MAY.neck) for sd in (-1, 1)]
EX = []
for i, (sk, sh_, st, hr) in enumerate([(skin2, jeans, 0, blackh), (skin, pj, 1, brownh), (skin3, redv, 2, goldm), (skin, tint('pk', (.5, .12, .35)), 0, goldm)]): g = Guy(sk, sh_, sh_, dark, browni); hair(g, hr, st); EX.append(g)
# the goose
gw = rough_(mat('gw', (.86, .86, .88), .7), (.8, .8, .83), (.93, .93, .94), 25, .35); beak = mat('beak', (1, .36, .02), .35, coat=.5); beakd = mat('beakd', (.35, .03, .03), .5)
GO = empty('goose'); GB = child(empty('gb', (0, 0, .42)), GO); child(ball('b', (0, .05, 0), 1, gw, (.3, .44, .3), 4), GB); child(cyl('t', .16, .32, (0, .5, .1), gw, 20, (-1.1, 0, 0), .03), GB); GN = [child(ball('n%d' % i, (0, 0, 0), .118 - .0016*i, gw, sub=3), GB) for i in range(20)]; GH = child(empty('gh'), GB); child(ball('h', (0, 0, 0), .155, gw, (1, 1.12, 1), 4), GH)
BU = child(empty('bu', (0, -.1, -.01)), GH); child(cyl('bk', .085, .2, (0, -.13, -.015), beak, 20, (math.pi/2, 0, 0), .03), BU); BD = child(empty('bd', (0, -.1, -.04)), GH); child(cyl('bk2', .07, .17, (0, -.11, -.01), beak, 20, (math.pi/2, 0, 0), .025), BD); child(box('bt', (.07, .12, .015), (0, -.1, .025), beakd, .004), BD)
GE = []
for sd in (-1, 1):
    e = child(empty('e', (sd*.08, -.135, .06)), GH); e.rotation_euler = (-.1, 0, sd*.42); child(ball('ew', (0, 0, 0), .05, eyew, (1, .5, 1.1), 3), e); pu = child(ball('ep', (0, -.022, 0), .026, ink, (1, .4, 1.1), 3), e); child(ball('eg', (-.008, -.034, .012), .008, glint, sub=2), e); b = child(box('eb', (.13, .035, .03), (0, -.022, .06), ink, .008), e); GE.append((e, pu, b, sd))
GWG = [(child(empty('gw', (sd*.26, -.08, .1)), GB), sd) for sd in (-1, 1)]; [child(ball('w', (sd*.03, .22, -.02), 1, gw, (.07, .36, .2), 4), e) for e, sd in GWG]; GL = []
for sd in (-1, 1): e = child(empty('gl', (sd*.13, .05, .24)), GO); child(cyl('l', .028, .22, (0, 0, -.1), beak, 12), e); child(box('f', (.17, .24, .035), (0, -.06, -.215), beak, .015), e); GL.append(e)
SUNG = empty('sgl')
def goose(t, loc, yaw=0, sc=1.0, walk=0, neck=(0, -.3, .78), hr=(0, 0, 0), beak_=0.0, angry=.35, flap=0.0, pup=(0, 0)):
    vis(GO, True); GO.location = loc; GO.rotation_euler = (0, .1*math.sin(walk), yaw); GO.scale = (sc,)*3; a = Vector((0, -.3, .12)); b = Vector(neck); m1, m2 = a + Vector((0, -.2, .3)), b + Vector((0, .1, -.25))
    for i, o in enumerate(GN): u = i/19; o.location = (1-u)**3*a + 3*(1-u)**2*u*m1 + 3*(1-u)*u*u*m2 + u**3*b
    GH.location = b; GH.rotation_euler = hr; BU.rotation_euler = (-beak_*.5, 0, 0); BD.rotation_euler = (beak_*.8, 0, 0)
    for e, sd in GWG: e.rotation_euler = (0, sd*-flap, sd*flap*.5)
    for e, k in zip(GL, (1, -1)): e.rotation_euler = (.6*k*math.sin(walk), 0, 0)
    for e, pu, b_, sd in GE: b_.rotation_euler = (0, sd*-angry, 0); pu.location = (pup[0]*.012, -.022, pup[1]*.012)
MOUSE = empty('mouse'); grey = tint('gry', (.3, .28, .3)); child(ball('mb', (0, .05, .13), 1, grey, (.12, .18, .13), 3), MOUSE); child(ball('mh', (0, -.14, .17), 1, grey, (.1, .12, .1), 3), MOUSE); [child(ball('me', (sd*.08, -.1, .27), 1, grey, (.07, .025, .07), 3), MOUSE) for sd in (-1, 1)]; [child(ball('my', (sd*.045, -.245, .2), .018, ink, sub=2), MOUSE) for sd in (-1, 1)]; child(ball('mn', (0, -.265, .165), .02, ruby, sub=2), MOUSE); child(cyl('mt', .012, .4, (0, .38, .1), ruby, 8, (1.3, 0, 0), .003), MOUSE)
# the two wheels, each with pictures standing on it
WY = 4.6; bluep = mat('blp', (.02, .12, .55), .4, coat=.4, emit=(.02, .15, .8), strength=.35); bluel = mat('bll', (.08, .3, .85), .4, coat=.4, emit=(.05, .3, .9), strength=.3); redp = mat('rdp', (.5, .015, .015), .4, coat=.4, emit=(.8, .02, .02), strength=.35); redl = mat('rdl', (.85, .1, .05), .4, coat=.4, emit=(.9, .08, .04), strength=.3); bulb = mat('bulb', (1, .8, .4), .4, emit=(1, .7, .25), strength=5)
STG = coll('stage'); CUR[0] = STG; box('stg', (5.6, 1.6, .5), (0, WY + .3, .25), wood2, .05); [box('sp', (.25, .25, 7.4), (x, WY + .25, 3.7), wood, .04) for x in (-2.25, 2.25)]; box('stp', (5.2, .3, .8), (0, WY + .2, 7.5), wood2, .05); child(text('THE FRIDAY WHEELS', .44, (0, WY + .0, 7.5), bulb, extrude=.02), SUNG); [ball('bl', (x*.43 - 2.4, WY + .02, 7.5 + sg*.33), .05, bulb, sub=2) for x in range(12) for sg in (-1, 1)]
def icon_goose(p): child(ball('a', (0, -.1, -.1), 1, gw, (.24, .05, .17), 3), p); child(cyl('b', .055, .36, (-.15, -.1, .08), gw, 12), p); child(ball('c', (-.16, -.1, .27), .095, gw, sub=3), p); child(cyl('d', .05, .17, (-.3, -.1, .26), beak, 12, (0, -math.pi/2, 0), .01), p); child(ball('e', (-.18, -.2, .3), .02, ink, sub=2), p); child(box('f', (.1, .02, .022), (-.18, -.21, .335), ink, .004, (0, -.5, 0)), p)
def icon_dragon(p): child(box('a', (.42, .1, .3), (0, -.08, .03), scale, .08), p); child(box('b', (.3, .12, .16), (0, -.12, -.16), scale, .05), p); [child(ball('e', (sd*.11, -.15, .07), .06, yel_, (1, .5, 1), 3), p) for sd in (-1, 1)]; [child(ball('p', (sd*.11, -.19, .07), .02, ink, (.6, .5, 1.8), 2), p) for sd in (-1, 1)]; [child(cyl('h', .05, .22, (sd*.17, -.08, .26), horn, 10, (0, sd*.45, 0), .006), p) for sd in (-1, 1)]; [child(cyl('t', .02, .07, (x, -.17, -.26), tooth, 8, (math.pi, 0, 0), .003), p) for x in (-.09, -.03, .03, .09)]
yel_ = mat('yel_', (1, .7, .05), .3, emit=(1, .6, .03), strength=1.4)
def icon_knight(p): child(box('a', (.34, .1, .36), (0, -.08, 0), steel, .08), p); child(box('b', (.26, .03, .05), (0, -.14, .03), ink, .01), p); child(box('c', (.05, .1, .2), (0, -.09, .25), redv, .02), p); child(box('d', (.04, .03, .3), (0, -.145, -.02), goldm, .01), p)
def icon_mouse(p): child(ball('a', (0, -.08, -.05), 1, grey, (.18, .06, .17), 3), p); [child(ball('b', (sd*.17, -.08, .14), 1, grey, (.11, .03, .11), 3), p) for sd in (-1, 1)]; [child(ball('c', (sd*.07, -.15, 0), .025, ink, sub=2), p) for sd in (-1, 1)]; child(ball('d', (0, -.15, -.07), .03, ruby, sub=2), p)
def icon_ghost(p): child(ball('a', (0, -.07, .05), 1, paperw, (.18, .05, .2), 3), p); child(box('b', (.35, .09, .22), (0, -.07, -.1), paperw, .03), p); [child(ball('c', (sd*.07, -.14, .07), 1, ink, (.03, .02, .05), 2), p) for sd in (-1, 1)]
def icon_bear(p): child(ball('a', (0, -.08, 0), 1, brownh, (.2, .06, .18), 3), p); [child(ball('b', (sd*.15, -.08, .16), .07, brownh, sub=3), p) for sd in (-1, 1)]; child(ball('c', (0, -.14, -.05), 1, wood2, (.09, .05, .07), 3), p); [child(ball('e', (sd*.07, -.15, .05), .022, ink, sub=2), p) for sd in (-1, 1)]
def wheel(z, a_, b_, icons):
    W = empty('whl', (0, WY, z)); n = len(icons); sl = []
    for i in range(n):
        q0, q1 = (i - .5)/n*math.tau, (i + .5)/n*math.tau; pts = [(0, 0)] + [(1.5*math.sin(q0 + (q1 - q0)*j/10), 1.5*math.cos(q0 + (q1 - q0)*j/10)) for j in range(11)]; flat('sl', pts, a_ if i % 2 else b_, W, (0, 0, 0), .1)
        p = child(empty('ic', (.98*math.sin(i/n*math.tau), 0, .98*math.cos(i/n*math.tau))), W); p.rotation_euler = (0, i/n*math.tau, 0); p.scale = (1.35,)*3; icons[i](p); sl.append(p)
    child(torus('wr', 1.53, .09, (0, .03, 0), goldm, (math.pi/2, 0, 0), 64), W); child(cyl('wc', .2, .2, (0, -.05, 0), goldm, 24, (math.pi/2, 0, 0), bevel=.03), W)
    for i in range(16): child(ball('wb', (1.53*math.sin(i/16*math.tau), -.08, 1.53*math.cos(i/16*math.tau)), .05, bulb, sub=2), W)
    flat('pn', [(-.17, .2), (.17, .2), (0, -.28)], paperw, empty('z'), (0, WY - .22, z + 1.6), .06); return W, sl
WB, IB = wheel(5.55, bluep, bluel, [icon_goose, icon_knight, icon_bear, icon_goose, icon_knight, icon_bear]); WR_, IR = wheel(2.25, redp, redl, [icon_dragon, icon_mouse, icon_ghost, icon_dragon, icon_mouse, icon_ghost])
NEWF = child(empty('nf', tuple(IR[0].location)), WR_); NEWF.scale = (1.5,)*3; icon_goose(NEWF); CUR[0] = ALWAYS
def spin(W, s, stop, idx, d=1.6, n=6, turns=3.0): q = max(0, min(1, (s - stop + d)/d)); e = 1 - (1 - q)**3; W.rotation_euler = (0, -idx/n*math.tau + (1 - e)*turns*math.tau, 0)
HS = [house(-5.6, 9.5, 1.3, (.06, .15, .5), ''), house(0, 11, 1.3, (.08, .35, .12), ''), house(5.6, 9.5, 1.3, (.5, .05, .05), '')]
for o in [o for h in HS for o in h.children_recursive]:
    for c_ in list(o.users_collection): c_.objects.unlink(o)
    VIL.objects.link(o)
FF = [flame('ff%d' % i, i + 2, 1.7) for i in range(12)]; TEAR = mat('tear', (.3, .65, 1), .05, coat=1, emit=(.2, .5, 1), strength=.6); TR = [ball('tr', (0, 0, 0), .11, TEAR, (1, 1, 1.4), 3) for _ in range(12)]
GUYS = (LEO, KING, KPJ, BRO, DAVE, MAY, *EX)
def zoomto(a, b, u): return tuple(p + (q - p)*u for p, q in zip(a, b))
def pop_(s, a, d=.22): u = max(0, min(1, (s - a)/d)); return 1 + 2.2*(u - 1)**3 + 1.2*(u - 1)**2 if u > 0 else 0.0
def night_(): sky((.012, .02, .09), (.1, .05, .2), (.28, .1, .22), .9); VSUN.data.energy = .9; VSUN.data.color = (.4, .5, 1); VFILL.data.energy = 620; VFILL.data.color = (.3, .36, 1)
def day_(): sunset(); VSUN.data.energy = 2.3; VSUN.data.color = (1, .52, .25); VFILL.data.energy = 520; VFILL.data.color = (.5, .55, 1)
def dust(t, c, r, k):
    for o, (x, p, q) in zip(DUST, DSD): u = (t*.55 + p) % 1; o.hide_render = k <= 0; o.location = (c[0] + x*r*(.5 + u), c[1] + (q - .8)*r*.6, c[2] + u*1.3*q); o.scale = ((.25 + .9*u)*q*k*(1 - u)**.4,)*3
def state(f):
    t, shot, u, s = shot_at(f); sn = math.sin; E = ENV[f] if f < len(ENV) else 0; bl = lambda k=0: .03 if (f + k*29) % 83 < 3 else 1.0
    for g in GUYS: g.show(False)
    for e in PROPS + (CLAW, GO, MOUSE): e.parent = None; vis(e, False)
    for o in DRG + DUST + EMB + FF + TR: o.hide_render = True
    fight = shot in ('land', 'hide', 'walkup', 'honk', 'back', 'fire', 'blink', 'bite', 'cry'); STG.hide_render = fight or shot in ('won', 'stare'); night_() if fight else day_()
    for o in NEWF.children_recursive: o.hide_render = shot != 'next'
    for o in IR[0].children_recursive: o.hide_render = shot == 'next'
    DR0 = (0, 5.6, 0); hd = (0, -3.0, 3.5)
    if shot == 'wheels':
        spin(WB, s, 2.6, 1, 2.9, turns=4); spin(WR_, s, 2.6, 1, 2.9, turns=-4); LEO.put((.55, .1, 0), .1, la=(2.5 + .2*sn(t*8), .5), ra=(.3, .2), eyes=bl(), mouth='smile', talk=E if E > .3 else None, head=(-.05, 0, .05), bh=.02)
        for i, (g, x) in enumerate(zip(EX, (-1.7, -.75, 1.75, 2.5))): g.put((x, 1.5 + .4*(i % 2), .08*abs(sn(t*7 + i))), math.pi + .1*sn(t*3 + i), la=(2.6 + .3*sn(t*9 + i), .3), ra=(2.6 + .3*sn(t*9 + i*2), .3), head=(-.3, 0, 0))
        shoot(zoomto((-.3, -3.7, 1.1), (-.1, -3.2, 1.2), u), (.05, 3, 3.3), 29, 10, 0, t)
    elif shot == 'rules':
        b_ = u < .5; spin(WB, s, 1.5, 2, 1.6); spin(WR_, s, 3.0, 2, 1.6); z = 5.55 if b_ else 2.25; shoot(zoomto((.9, -.6, z - 1.6), (.5, .1, z - 1.3), (u*2) % 1), (0, WY, z), 30, 8, 0, t)
    elif shot == 'dave':
        spin(WB, 9, 1, 1); spin(WR_, 9, 1, 1); BRO.put((-.95, .7, 0), .25, la=(1.2, .6), ra=(1.2, .6), ll=.1, brow=.3, mouth='smile', eyes=bl()); DAVE.put((.55, .5, 0), .1, la=(2.5, .5), ra=(2.5, .5), eyes=bl(4), mouth='open', talk=.6, bh=.03, drop=.05*abs(sn(t*9))); k = pop_(s, 1.5); place(MOUSE, (1.35, -.9, .1*abs(sn(t*9))), (0, 0, -.5), 1.9*max(.01, k)); shoot(zoomto((.3, -4.3, .7), (.35, -3.8, .8), u), (.05, .5, 1.5), 32, 8, 0, t)
    elif shot == 'turn':
        spin(WB, s, 5, 0, 5, turns=9); spin(WR_, s, 5, 0, 5, turns=-9); LEO.put((0, .6, 0), 0, la=(.1, .06), ra=(.1, .06), eyes=bl() if bl() < 1 else 1.15, pup=.8, brow=-.5, bh=.03, mouth='frown', head=(0, 0, .5*sn(t*3)), look=(sn(t*3), .5)); shoot(zoomto((.1, -2.6, 1.15), (0, -1.9, 1.3), u), (0, .8, 1.65), 34, 6, 0, t)
    elif shot == 'red':
        spin(WR_, s, 1.0, 3, 1.5); spin(WB, 0, 9, 0); shoot(zoomto((.5, .2, 1.5), (0, 1.6, 2.0), smooth(.6, 1.1, s)), (0, WY, 2.3 + .55*smooth(.6, 1.1, s)), 31, 8, .03*math.exp(-3*max(0, s - 1))*(s > 1), t)
    elif shot == 'blue':
        spin(WB, s, 1.45, 3, 2.2, turns=4); spin(WR_, 9, 1, 3)
        if s < 2.0: shoot(zoomto((.5, .4, 4.8), (0, 1.6, 5.4), smooth(.8, 1.5, s)), (0, WY, 5.6 + .5*smooth(.8, 1.5, s)), 31, 8, 0, t)
        else: LEO.put((-.55, .5, 0), .2, eyes=1.2, pup=.7, mouth='flat', brow=-.4, head=(.12, 0, .45), look=(1, -.8)); goose(t, (.6, .2, 0), -.1, 1.35, pup=(0, 0)); shoot((.1, -2.7, 1.0), (.05, .3, 1.05), 34, 6, 0, t)
    elif shot == 'mayor':
        spin(WB, 9, 1, 3); spin(WR_, 9, 1, 3); MAY.put((-.75, .5, 0), .35, la=(1.5 + .2*sn(t*8), .3), ra=(.4, .5), talk=E, mouth='smile', brow=.1, eyes=bl(), bh=.02, head=(-.05, 0, .1*sn(t*4))); LEO.put((.65, .5, 0), -.2, la=(1.2, -.2), ra=(1.2, -.2), eyes=bl(3), mouth='frown', brow=-.5, head=(.1, 0, -.1), look=(-.7, 0)); goose(t, (1.45, -.3, 0), -.25, 1.0, hr=(0, 0, .1)); shoot(zoomto((.1, -3.9, 1.1), (.05, -3.4, 1.15), u), (.05, .5, 1.5), 31, 8, 0, t)
    elif shot == 'land':
        d_ = max(0, 1 - s/.55); im = math.exp(-3.5*max(0, s - .55))*(s > .55); dragon(t, (0, 6.4, 9*d_*d_), (.1*sn(t), -2.9, 4.2 - .5*im), (.2, 0, .06*sn(t*2)), jaw=.15 + .6*smooth(.7, .95, s), slit=3.6, dil=.4, wing=1.0*d_ + .55, glow=1.8); dust(s, (0, 4, 0), 3.4, 1.5*im); LEO.put((-1.1, -.9, 0), math.pi + .2, la=(2.3, .6), ra=(2.3, .6), lean=-.1); goose(t, (.7, -1.0, 0), math.pi, 1.25); shoot(zoomto((.6, -5.4, .7), (.3, -4.8, .8), u), (0, 3.5, 3.0), 26, 9, .09*im + .01, t)
    elif shot == 'hide':
        a = s < 1.7; LEO.put((-3.3, 3.9, 0), .15, la=(.9, -.15), ra=(.9, -.15), eyes=1.2, pup=.6, brow=-.7, bh=.04, mouth='open', talk=.3 + .2*sn(t*20), head=(0, 0, .35*sn(t*2))); goose(t, (-1.0, .9, 0), 1.9 - 3.3*0, 1.25)
        if a: shoot(zoomto((-2.7, -.2, 1.2), (-2.9, .4, 1.3), u), (-3.3, 3.8, 1.35), 33, 6, .004, t)
        else: dragon(t, DR0, hd, (.25, 0, 0), jaw=.2, slit=3.6, dil=.4, wing=.45, glow=1.6); goose(t, (.3, -.6, 0), .1 + .0, 1.5, hr=(0, 0, .15*sn(t*2)), angry=.5); shoot(zoomto((.1, -3.3, .7), (.15, -2.7, .75), u), (.2, 1.5, 1.55), 30, 7, 0, t)
    elif shot == 'walkup':
        y_ = -2.0 + 1.1*s; w_ = s*13; dragon(t, DR0, hd, (.45, 0, .05*sn(t)), jaw=.1, slit=3.6, dil=.4, wing=.4, glow=1.6); goose(t, (0, y_, .03*abs(sn(w_))), math.pi, 1.4, walk=w_, neck=(0, -.3 - .05*sn(w_), .8)); shoot((.5, y_ - 2.3, .6), (0, 2.6, 2.3), 26, 9, 0, t)
    elif shot == 'honk':
        h = math.exp(-2.2*max(0, s - .35))*(s > .35); goose(t, (0, .4, 0), 0, 1.5, neck=(0, -.3 - .3*h, .82 + .05*h), hr=(-.1*h, 0, 0), beak_=1.3*h, angry=.65, flap=.9*h*(1 + .3*sn(t*30))); dragon(t, (0, 7.6, 0), (0, -2.9, 2.2), (.1, 0, 0), jaw=.05, slit=3.4 - 1.6*h, dil=.4, lid=-.15, wing=.3, glow=1.4); shoot(zoomto((.25, -1.9, 1.35), (.1, -1.35, 1.4), u), (0, .5, 1.5), 32, 5, .05*h, t)
    elif shot == 'back':
        k = smooth(.3, .8, s); dragon(t, (0, 5.4 + 1.5*k, 0), (.05*sn(t*9), -2.4 + .6*k, 4.0 + .35*k), (.32, .12*sn(t*3), 0), jaw=.22, slit=3.4 - 2.2*k, dil=.4 - .1*k, lid=-.1, wing=.1, glow=1.3); goose(t, (.0, -.9, 0), math.pi, 1.45); shoot(zoomto((.6, -4.4, .8), (.5, -4.1, .9), u), (0, 3.5, 2.7), 27, 9, .05*math.exp(-5*abs(s - .8)), t)
    elif shot in ('fire', 'blink'):
        fr = shot == 'fire' or s < .5; n_ = 12
        for i, o in enumerate(FF):
            o.hide_render = not fr or (shot == 'fire' and s < .15 + .04*i); q = i/(n_ - 1); o.location = (.35*sn(i*2.3)*(1 + q), 2.0 - 2.5*q, 1.9 - 1.9*q); o.scale = (.9 + 1.5*q, 1, 1.0 + 1.3*q)
        if shot == 'fire': dragon(t, DR0, (0, -3.1, 2.9), (.35, 0, .05*sn(t*8)), jaw=.85, slit=3.8, dil=.35, wing=.6, glow=2); goose(t, (0, -1.1, 0), math.pi, 1.4); VKEY.data.energy = 500; shoot(zoomto((1.9, -4.6, 1.0), (1.6, -4.2, 1.1), u), (0, 1.0, 1.8), 27, 9, .03, t)
        else: gw.node_tree.nodes['Principled BSDF']; goose(t, (0, .3, 0), 0, 1.6, angry=.6, hr=(0, .25*smooth(1.2, 1.6, s), 0)); dragon(t, (0, 7.5, 0), (0, -2.6, 2.7), (.15, 0, 0), jaw=.4, slit=1.4, dil=.3, lid=-.15, glow=1.3); dust(t, (0, .9, 0), 1.2, .7*max(0, 1 - s/1.6)*(s > .4)); shoot(zoomto((.15, -2.3, 1.4), (.05, -1.45, 1.55), u), (0, .4, 1.55), 34, 5, 0, t)
    elif shot == 'bite':
        k = smooth(.15, .45, s); sh_ = .22*sn(t*26)*(s > .5); dragon(t, (0, 5.4, 0), (sh_, -3.2, 1.9 + .25*k), (.05, sh_, sh_), jaw=.1 + .6*k, slit=1.2, dil=.28, lid=-.2, wing=.9 + .4*sn(t*15), glow=1.3); goose(t, (sh_*1.3, -.9 - .1*k + .35*k, 1.75*k), math.pi, 1.3, neck=(0, -.55, .45), hr=(.3, 0, 0), beak_=.5, angry=.7, flap=1.0 + .6*sn(t*34)); shoot(zoomto((1.5, -3.6, 1.6), (1.2, -3.1, 1.7), u), (0, 1.2, 2.15), 29, 7, .03*k, t)
    elif shot == 'cry':
        fl = smooth(1.9, 3.6, s); dragon(t, (0, 5.4 + 9*fl, 11*fl*fl), (0, -2.9, 3.2), (.4 - .5*fl, .1*sn(t*12), .12*sn(t*10)), jaw=.55 + .15*sn(t*13), slit=1.0, dil=.72, lid=.25, sit=1 - fl, wing=.1 + (1.0 + .6*sn(t*14))*min(1, fl*6), glow=.9); goose(t, (.9, -1.2, 0), math.pi - .3, 1.3, neck=(0, -.3, .85))
        for i, o in enumerate(TR): q = (t*1.3 + i/12) % 1; sd = 1 if i % 2 else -1; o.hide_render = fl > .1; o.location = (sd*(.75 + 1.1*q), 1.6 - .5*q, 3.6 + 1.1*q - 4.2*q*q)
        shoot(zoomto((.2, -5.2, .9), (.2, -4.8, 1.0), u), (0, 3.0, 2.7 + 3.2*fl), 26, 9, .01, t)
    elif shot == 'won':
        k = smooth(1.3, 1.9, s); LEO.put((.1, .8, 0), .1 - 1.4*k, la=(2.6*(1 - k) + .3, .5), ra=(2.6*(1 - k) + .3, .5), eyes=bl(), mouth='smile', bh=.04, talk=.4 if s < 1.2 else None, drop=.06*abs(sn(t*9))*(1 - k)); goose(t, (-1.1, 2.2, 0), .25, 1.2); shoot(zoomto((.3, -3.0, 1.1), (.0, -2.6, 1.2), u), (-.25, .8, 1.4), 32, 6, 0, t)
    elif shot == 'stare':
        if s < 1.2: goose(t, (0, .2, 0), 0, 1.6, angry=.75, hr=(.1, 0, 0)); shoot(zoomto((0, -2.4, 1.3), (0, -1.1, 1.62), u*1.6), (0, .2, 1.62), 34, 5, 0, t)
        else: LEO.put((.35, .9, 0), .15, eyes=1.3, pup=.55, mouth='flat', brow=-.7, bh=.05, la=(.8, -.1), ra=(.8, -.1), head=(0, 0, .04*sn(t*40))); goose(t, (-.35, -.9, 0), math.pi - .25, 1.25); shoot((-.1, -3.1, 1.0), (.1, .5, 1.3), 34, 6, 0, t)
    else:
        spin(WB, s, 2.2, 1, 2.3); spin(WR_, s, 2.2, 0, 2.3, turns=4); k = smooth(1.9, 2.8, s)
        for i, (g, x) in enumerate(zip((LEO, *EX), (0, -1.5, -.8, .9, 1.7))): g.put((x, 1.0 + .5*(i % 2), 0), math.pi, la=(.2 + 2.3*k, .5), ra=(.2 + 2.3*k, .5), head=(-.3, 0, 0))
        shoot(zoomto((.5, -4.2, 1.3), (0, .9, 2.55), k), (0, WY, 3.0 + .1*k), 28 + 3*k, 9, 0, t)
    if shot != 'fire': VKEY.data.energy = 260 if fight else 150
    burn(t, 2.2)
run(state)
