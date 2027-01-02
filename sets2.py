"""PELAGIA sets for episode 2: the forgotten corridor, the old elevator, the control room, the deep map. Run after sets.py."""
def tint(m, c, s=None):
    p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*c, 1); p.inputs['Emission Color'].default_value = (*c, 1)
    if s is not None: p.inputs['Emission Strength'].default_value = s
def power(m, s): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = s
def mix3(a, b, u): return tuple(x + (y - x)*u for x, y in zip(a, b))
oldm = rough_(mat('oldm', (.2, .2, .19), .45, .7), (.13, .135, .14), (.3, .25, .2), 1.6, .12); rust = rough_(mat('rust', (.2, .1, .05), .7, .4), (.12, .07, .04), (.34, .17, .07), 3, .3); wallm = rough_(mat('wallm', (.16, .22, .26), .5, .35), (.11, .16, .2), (.22, .28, .32), .9, .08); yelm = rough_(mat('yelm', (.8, .48, .05), .5), (.6, .34, .03), (.9, .56, .08), 4, .1); steel = rough_(mat('steel', (.34, .4, .46), .28, .85), (.28, .34, .4), (.42, .48, .54), 1.2, .05)
# ---------------- the elevator: one object, used in the corridor and in the control room. local y = 0 is the door, the cabin is behind it
begin('cab'); CAB = empty('CAB'); CW, CDp, CH = 2.1, 3.7, 3.5; EL = glow('el', (.1, .55, 1), 3.0); ER = glow('er', (.72, .92, 1), 5.0); ES = glow('es', (.02, .05, .09), .5); ET = glow('et', (.35, .92, 1), 5.0); EB = glow('eb', (.2, .7, 1), 3.0); EPASS = glow('epass', (.5, .85, 1), 7)
def c_(o): return child(o, CAB)
c_(box('cf', (2*CW, CDp, .16), (0, CDp/2, -.08), steel)); c_(box('cc', (2*CW, CDp, .16), (0, CDp/2, CH + .08), oldm))
for x in (-.9, 0, .9): c_(box('fl', (.03, CDp - .5, .012), (x, CDp/2, .006), EL))
for sd in (-1, 1):
    c_(box('cw', (.14, CDp, CH), (sd*(CW + .07), CDp/2, CH/2), steel)); c_(cyl('hr', .035, CDp - .5, (sd*(CW - .1), CDp/2, 1.0), hull, 12, (math.pi/2, 0, 0)))
    for k in range(4): y = .45 + k*.93; c_(box('cp', (.05, .78, 2.5), (sd*(CW - .03), y, 1.75), wallm, .02)); c_(box('cs', (.05, .05, 3.1), (sd*(CW - .03), y + .465, 1.65), EL))
    c_(box('ck', (.06, CDp, .09), (sd*(CW - .04), CDp/2, .07), ER)); c_(box('ct', (.06, CDp, .09), (sd*(CW - .04), CDp/2, CH - .1), ER))
    for k in range(5): c_(box('rv', (.03, .05, .05), (sd*(CW - .07), .25 + .8*k, .42), hull, .01))
c_(torus('ring', .95, .07, (0, CDp/2, CH - .06), ER, seg=64, rs=8)); c_(torus('ring2', 1.25, .025, (0, CDp/2, CH - .05), EL, seg=64, rs=6))
# the back wall is glass: lights of the shaft race past
c_(box('cb1', (1.0, .14, CH), (-1.65, CDp + .05, CH/2), steel)); c_(box('cb2', (1.0, .14, CH), (1.65, CDp + .05, CH/2), steel)); gb = c_(box('cg', (2.3, .03, CH), (0, CDp + .05, CH/2), paneg)); gb.visible_shadow = False
c_(box('sh', (5, .2, 12), (0, CDp + 1.6, 1), rust)); PASS = [c_(box('ps', (3.4, .08, .12), (0, CDp + 1.35, 0), EPASS)) for _ in range(4)]; PIPE = [c_(cyl('pp', .09, 12, (x, CDp + 1.3, 1), oldm, 12)) for x in (-1, .2, .9)]
# doors with a narrow lit window each
DOOR = []; DO = 1.3
for sd in (-1, 1):
    e = c_(empty('door', (sd*DO/2, .1, 0))); DOOR.append((e, sd)); child(box('d', (DO, .12, 2.8), (0, 0, 1.4), oldm, .015), e)
    for s2 in (-1, 1):
        child(box('dp', (DO*.72, .03, 1.0), (0, s2*.07, .75), steel, .02), e); child(box('dq', (DO*.72, .03, .8), (0, s2*.07, 2.15), steel, .02), e); child(box('ds', (DO*.9, .03, .05), (0, s2*.07, 1.5), EL), e); child(box('dy', (.07, .03, 2.7), (-sd*(DO/2 - .05), s2*.065, 1.4), yelm), e)
def doors(u):
    for e, sd in DOOR: e.location.x = sd*(DO/2 + u*1.22)
# the facade, outside and inside
for s2, y in ((-1, -.12), (1, .24)):
    for sd in (-1, 1): c_(box('fj', (.42, .2, 3.3), (sd*(DO + .2), y, 1.65), oldm if s2 < 0 else steel, .03))
    c_(box('fh', (2*DO + .8, .24, .68), (0, y, 3.15), oldm if s2 < 0 else steel, .03))
for sd in (-1, 1):
    c_(box('fg', (.05, .05, 2.85), (sd*(DO + .03), -.24, 1.42), EL)); c_(box('gm', (.34, .5, 3.9), (sd*(DO + .62), -.1, 1.95), rust, .05)); c_(box('gl', (.04, .04, 3.3), (sd*(DO + .62), -.37, 1.8), EL))
    for k in range(5): c_(box('hz', (.3, .03, .1), (sd*(DO + .2), -.235, .2 + .17*k), yelm if k % 2 == 0 else ink, 0, (0, .6*sd, 0)))
    for k in range(6): c_(ball('bo', (sd*(DO + .2), -.23, 1.25 + .32*k), .03, hull, sub=2))
c_(box('ft', (2*DO + 1.9, .6, .3), (0, -.05, 3.75), rust, .06)); c_(box('sc', (2.2, .06, .5), (0, -.26, 3.16), ES, .02)); c_(box('sci', (2.5, .06, .56), (0, .38, 3.14), ES, .02)); c_(box('fgt', (2*DO, .05, .05), (0, -.24, 2.84), EL))
c_(box('cpn', (.26, .06, .55), (DO + .21, -.25, 1.42), steel, .02)); CALL = c_(cyl('cbt', .065, .04, (DO + .21, -.295, 1.46), EB, 24, (math.pi/2, 0, 0)))
OUT = c_(label('LEVEL 100', .36, (0, -.3, 3.16), ET)); INN = {}
for k_, s_ in (('99', 'LEVEL 099'), ('100', 'LEVEL 100')): INN[k_] = [c_(label(s_, .4, (0, .42, 3.14), ET, (math.pi/2, 0, math.pi)))]
def glyph(x, k):
    """symbols nobody knows: rings, strokes and dots"""
    o = [torus('g', .15, .018, (0, 0, 0), ET, (math.pi/2, 0, 0), 32 if k % 2 == 0 else 3 + k, 6)]; r_ = random.Random(k + 3)
    for i in range(3): a = r_.randint(0, 5)*math.pi/3; o.append(box('g', (.03, .03, .22), (.06*math.cos(a), 0, .06*math.sin(a)), ET, rot=(0, a, 0)))
    o.append(ball('g', (0, 0, -.2 if k % 2 else .2), .028, ET, sub=2)); e = empty('ge', (x, .43, 3.14)); [child(q, e) for q in o]; c_(e); return o
INN['sym'] = sum((glyph(-.92 + .46*i, i) for i in range(5)), [])
for o in sum(INN.values(), []): o.visible_glossy = False   # no mirrored text on the hair
def inner(k):
    for n, os_ in INN.items():
        for o in os_: o.hide_render = n != k
cpb = c_(box('pb', (.05, .5, 1.0), (-CW + .06, .95, 1.35), darkm, .02)); 
for i in range(18): c_(cyl('pbb', .035, .03, (-CW + .1, .8 + .14*(i % 3), 1.75 - .14*(i//3)), EB if i != 17 else redl, 16, (0, math.pi/2, 0)))
def clight(loc, e, c, s, aim=None):
    l = bpy.data.lights.new('cl', 'AREA' if aim else 'POINT'); l.energy = e; l.color = c; o = link(bpy.data.objects.new('cl', l)); o.location = loc
    if aim: l.size = s; o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    else: l.shadow_soft_size = s
    o.visible_glossy = False; c_(o); return (l, e)
CL = [clight((0, 1.9, CH - .25), 75, (.8, .93, 1), 1.6, (0, 1.8, 0)), clight((-1.5, 3.2, 1.9), 34, (.2, .6, 1), .5), clight((1.5, .7, 2.3), 26, (.35, .7, 1), .5), clight((0, 3.3, 2.5), 25, (.9, .95, 1), 1.2, (0, .6, 1.4))]
def cabin(t, k=1.0, move=0.0, lit=1.0):
    """k: lights, move: 0 standing still .. 1 falling fast, lit: outside screen and frame"""
    for l, e in CL: l.energy = e*k
    power(EL, 3.0*lit*k + .05); power(ER, 5*k + .05); power(ET, 5*lit + .02); power(EB, 3*lit + .1)
    for i, o in enumerate(PASS): o.hide_render = move <= 0; o.location.z = ((i/4*8 + move*t*13) % 8) - 2.2
# ---------------- the forgotten corridor
begin('hall'); EX = Vector((0, 0, 0)); HW = 3.0; HH = 4.3; HA, HB_ = -17, 6; tubes_ = glow('tubes', (1, .82, .6), 5); HSIG = glow('hsig', (1, .55, .12), 2.2)
def h_(x, y, z): return EX + Vector((x, y, z))
box('hf', (2*HW, HB_ - HA, .2), h_(0, (HA + HB_)/2, -.1), rough_(mat('hfl', (.08, .1, .12), .2, .55, coat=.3), (.05, .065, .08), (.13, .14, .15), .8, .06)); box('hc', (2*HW + .6, HB_ - HA, .2), h_(0, (HA + HB_)/2, HH + .1), oldm)
for i in range(24): box('gr', (1.9, .05, .012), h_(0, HA + .5 + i*.95, .008), oldm)
for sd in (-1, 1): box('gs', (.05, HB_ - HA, .02), h_(sd*1.05, (HA + HB_)/2, .01), yelm); box('sk', (.1, HB_ - HA, .3), h_(sd*(HW - .05), (HA + HB_)/2, .15), rust)
n_ = 6; st = (HB_ - HA)/n_
for i in range(n_ + 1): 
    y = HA + i*st
    for sd in (-1, 1): box('rb', (.42, .4, HH), h_(sd*(HW - .1), y, HH/2), oldm, .05); box('rb2', (.5, .5, .12), h_(sd*(HW - .1), y, 1.0), rust, .03)
    box('rt', (2*HW, .4, .34), h_(0, y, HH - .17), oldm, .05)
for i in range(n_):   # left: windows to the sea, right: panels and pipes
    y = HA + (i + .5)*st; box('wl', (.25, st, 1.15), h_(-HW - .1, y, .57), wallm); box('wu', (.25, st, 1.1), h_(-HW - .1, y, HH - .55), wallm); g_ = box('wg', (.04, st - .4, 2.1), h_(-HW - .1, y, 2.2), paneg); g_.visible_shadow = False
    for z in (1.17, 3.18): box('wf', (.3, st, .09), h_(-HW - .03, y, z), steel, .02)
    box('wm', (.16, .1, 2.1), h_(-HW - .08, y, 2.2), steel, .02); box('wr', (.25, st, HH), h_(HW + .1, y, HH/2), wallm)
    for k in range(2): box('wp', (.06, st*.38, 1.5), h_(HW - .05, y + (k - .5)*st*.45, 2.0), (oldm, steel, wallm)[(i + k) % 3], .03)
    if i % 2: box('cb', (.22, .8, 1.1), h_(HW - .12, y, 1.9), rust, .03); ball('cbl', h_(HW - .26, y + .2, 2.3), .035, redl, sub=2); ball('cbl', h_(HW - .26, y, 2.3), .035, trim, sub=2)
for k, (x, z, r, m) in enumerate(((2.55, 3.7, .13, rust), (2.25, 3.85, .09, oldm), (-2.5, 3.8, .12, oldm), (-2.2, 3.9, .06, yelm), (2.62, .55, .1, oldm), (2.62, .8, .06, rust))):
    cyl('pi', r, HB_ - HA, h_(x, (HA + HB_)/2, z), m, 16, (math.pi/2, 0, 0))
    for i in range(6): cyl('pj', r*1.35, .12, h_(x, HA + 1.8 + i*3.7, z), steel, 16, (math.pi/2, 0, 0))
for i in range(4): x = -.6 + .4*i; mesh('wire', *(lambda P: ([(p[0] + a, p[1] + b, p[2] + c) for p in P for a, b, c in ((-.015, 0, 0), (.015, 0, 0), (0, 0, .03))], [(3*j + q, 3*j + (q+1) % 3, 3*j + 3 + (q+1) % 3, 3*j + 3 + q) for j in range(len(P) - 1) for q in range(3)]))([h_(x + .15*math.sin(i + u*.5), HA + u*.6, HH - .36 - .28*abs(math.sin(u*.5 + i))) for u in range(38)]), ink)
LAMPH = []
for i in range(5):
    y = HA + 2.2 + i*4.6; box('lh', (1.5, .34, .1), h_(0, y, HH - .42), steel, .03); m = glow('lt%d' % i, (1, .84, .62), 6); box('lt', (1.35, .2, .04), h_(0, y, HH - .48), m); l = area('hl', h_(0, y, HH - .55), 60, (1, .82, .6), 1.3, h_(0, y, 0)); l.visible_glossy = False; LAMPH.append((m, l))
for sd in (-1, 1): box('fwall', (HW - DO - .55, .5, HH), h_(sd*(HW + DO + .75)/2, HB_ + .1, HH/2), wallm)
box('fw2', (2*HW, .5, HH - 3.6), h_(0, HB_ + .15, (HH + 3.6)/2), wallm)
label('SECTOR 99', .26, h_(HW - .1, -4.2, 2.1), HSIG, (math.pi/2, 0, -math.pi/2)); label('LOWEST LEVEL', .13, h_(HW - .1, -4.2, 1.85), HSIG, (math.pi/2, 0, -math.pi/2))
for i in range(9): r_ = random.Random(i); box('crate', (r_.uniform(.4, .8), r_.uniform(.4, .8), r_.uniform(.35, .7)), h_((-1)**i*r_.uniform(2.2, 2.5), (-14, -12.5, -11, -9.6, -7.9, -15, 1.6, 2.6, -13)[i], .25), (rust, oldm, wallm)[i % 3], .03, (0, 0, r_.uniform(-.3, .3)))
HGLOW = lamp_(h_(0, 4.6, 2.6), 0, (.3, .75, 1), .8); HFILL = lamp_(h_(0, -6, 2.5), 60, (.75, .88, 1), 1.6, h_(0, -2, 1.3)); HFILL.visible_glossy = False; HBLUE = lamp_(h_(-4.4, -4, 4), 420, (.2, .55, 1), 4, h_(1.5, -3, .8)); HFISH = fish_school(26, (3, 9, 2.4), .32, 8)
def hall(t, k=1.0, on=0.0, door=0.0, mv=0.0, cabk=1.0):
    """k: old lamps, on: the elevator has woken up, door: 0 shut 1 open"""
    show('hall', 'cab', 'cast'); CAB.location = EX + Vector((0, HB_, 0)); CAB.rotation_euler = (0, 0, 0); doors(door); cabin(t, cabk if on > 0 else 0, mv, on); OUT.hide_render = on < .05; HGLOW.data.energy = 70*on + 90*door; water_(.02, (.006, .03, .06), (.02, .12, .24), (.03, .18, .32), .5)
    for i, (m, l) in enumerate(LAMPH): q = k*(1 - .06*(math.sin(t*9 + i) > .93)); power(m, 6*q + .02); l.data.energy = 60*q
    swim_school(HFISH, h_(-7, -4, 2.3), (.1, 1.3, 0), t)
# ---------------- the control room nobody knew about
begin('ctrl'); CX = Vector((0, 0, 0)); BLU, WRN = (.08, .5, 1), (1, .3, .04); CA = glow('ca', BLU, 4); CB = glow('cb', (.45, .85, 1), 5); CC = glow('cc', BLU, 1.5); CD = glow('cd', (.02, .1, .25), 1.0); CP = glow('cp', (.6, .92, 1), 8); CM = [CA, CB, CC, CD, CP]; cfl = rough_(mat('cfl', (.02, .028, .04), .14, .6, coat=.7), (.015, .022, .034), (.03, .04, .055), .3, .02)
def v_(x, y, z): return CX + Vector((x, y, z))
def pol(r, a, z): return CX + Vector((r*math.sin(a), -r*math.cos(a), z))    # a = 0 is where the elevator is
FZ = -7.0; cyl('cf', 36, .4, v_(0, 0, FZ - .2), cfl, 96)
for r in (11, 15, 20, 26, 31): torus('fr', r, .07, v_(0, 0, FZ + .02), CA, seg=128, rs=6)
ELN = []
for i in range(24):
    a = (i + .5)/24*math.tau; o = box('el', (.14, 22, .05), pol(20.5, a, FZ + .03), CC, rot=(0, 0, a)); 
    for q in range(3): p = box('pu', (.3, 1.5, .09), (0, 0, 0), CP, .03); p.rotation_euler = (0, 0, a); ELN.append((p, a, q/3 + (i*.37) % 1))
# wall: hundreds of panels in rows, tall ribs between them
it = [[], [], []]; rw = random.Random(8)
for row in range(13):
    for i in range(96):
        a = (i + .5)/96*math.tau; z = FZ + 1.6 + row*1.75
        if i % 8 == 0 or (abs((a + math.pi) % math.tau - math.pi) < .12 and z < 12): continue
        w, h = rw.uniform(1.2, 1.75), rw.uniform(.7, 1.35); p = (34.2*math.sin(a), -34.2*math.cos(a), z); k = rw.randrange(3); it[k].append(((w, .08, h), p, rw.choice((0, 0, 0, 1, 2)), a))
        for s in range(rw.randint(1, 4)): ww = rw.uniform(.3, w*.8); r2 = 34.1; it[k].append(((ww, .06, .06), (r2*math.sin(a) + .2*(rw.random() - .5)*math.cos(a), -r2*math.cos(a) + .2*(rw.random() - .5)*math.sin(a), z - h*.35 + s*.2), rw.choice((2, 2, 3)), a))
PN = [glow('pn%d' % i, (.03, .2, .45), 1.0) for i in range(3)]; WPN = glow('wpn', (.01, .05, .12), .8)
for k in range(3): o = heap('pan', it[k], [WPN, PN[k], CC, CB]); o.location = CX
cw = [(35.2*math.sin(i/96*math.tau), 35.2*math.cos(i/96*math.tau), z) for z in (FZ, 20) for i in range(96)]; o = mesh('cwall', cw, [(i, (i+1) % 96, 96 + (i+1) % 96, 96 + i) for i in range(96)], darkm, True); o.location = CX
for i in range(12):
    a = (i + .5)/12*math.tau; box('crb', (1.5, 1.6, 26), pol(33.6, a, 6), hull, .2, (0, 0, a)); box('crl', (.16, .1, 24), pol(32.75, a, 6), CA, rot=(0, 0, a)); box('crs', (1.0, 7, .8), pol(29.5, a, 17), hull, .15, (.35, 0, a)); torus('crt', .9, .1, pol(32.6, a, 3), CB, (math.pi/2, 0, a), 24, 6)
cyl('ctop', 36, .5, v_(0, 0, 20), darkm, 96)
for r, m, w in ((30, CA, .16), (22, CB, .2), (13, CB, .28), (7, CA, .12)): torus('ctr', r, w, v_(0, 0, 19.4 - (r < 20)*.6), m, seg=128, rs=8)
for r in (18, 10): torus('ctd', r, .9, v_(0, 0, 19), hull, seg=96, rs=10, sq=(1, 1, .5))
# bridge from the elevator, platform round the hologram, upper gallery
bridgem = rough_(mat('bridgem', (.06, .08, .11), .42, .3), (.045, .06, .085), (.085, .11, .15), .7, .05)
def deck_(w, L, y, z=0): box('bd', (w, L, .3), v_(0, y, z - .15), bridgem, .04); box('bd2', (w*.6, L, .5), v_(0, y, z - .5), darkm, .06)
deck_(4.6, 19.2, -20.5, -.012); 
for sd in (-1, 1):
    box('be', (.09, 19.2, .07), v_(sd*2.22, -20.5, .03), CB); cyl('br', .05, 20.5, v_(sd*2.2, -19.9, 1.05), hull, 12, (math.pi/2, 0, 0)); g_ = box('bg', (.03, 20.5, .85), v_(sd*2.2, -19.9, .55), paneg); g_.visible_shadow = False
    for i in range(10): box('bp', (.08, .08, 1.05), v_(sd*2.2, -29.8 + i*2.2, .52), hull)
for i in range(9): box('bl', (3.6, .05, .015), v_(0, -29 + i*2.3, .008), CC)
ring = [(r*math.sin(i/96*math.tau), -r*math.cos(i/96*math.tau), z) for z in (0, -.3) for r in (8.2, 11.2) for i in range(96)]; fr_ = []
for i in range(96): j = (i+1) % 96; fr_ += [(i, 96 + i, 96 + j, j), (96 + i, 288 + i, 288 + j, 96 + j), (192 + i, i, j, 192 + j), (288 + i, 192 + i, 192 + j, 288 + j)]
o = mesh('plat', ring, fr_, bridgem); o.location = CX; torus('pr', 8.25, .05, v_(0, 0, .03), CB, seg=128, rs=6); torus('pr2', 11.15, .05, v_(0, 0, .03), CB, seg=128, rs=6)
for i in range(64):
    a = i/64*math.tau
    if abs((a + math.pi) % math.tau - math.pi) > .24: box('rp', (.07, .07, 1.0), pol(11.1, a, .5), hull)
gal = [(r*math.sin(i/96*math.tau), -r*math.cos(i/96*math.tau), 0) for r in (27.5, 31) for i in range(96)]
for z in (5.4, 11.5): o = mesh('gal', gal, [(i, 96 + i, 96 + (i+1) % 96, (i+1) % 96) for i in range(96)], hull); o.location = v_(0, 0, z); torus('gl', 27.5, .09, v_(0, 0, z), CB, seg=128, rs=6); torus('gr', 27.5, .05, v_(0, 0, z + 1.1), hull, seg=128, rs=6)
# curved holographic displays hanging in the air
def arc(r, a0, a1, z0, z1, m, n=16, name='arc'):
    v = [(r*math.sin(a0 + (a1 - a0)*i/n), -r*math.cos(a0 + (a1 - a0)*i/n), z) for z in (z0, z1) for i in range(n + 1)]; o = mesh(name, v, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], m); o.location = CX; o.visible_shadow = False; o.visible_glossy = False; return o
AP1 = additive('ap1', (.02, .2, .5), .5); AP2 = additive('ap2', (.15, .65, 1), 1.1); AP3 = additive('ap3', (.5, .9, 1), 1.6); ARCB = []
for i in range(7):
    a = math.radians(-129 + 43*i); 
    if abs(a) < .1: continue
    for lv, (r, z0, z1) in enumerate(((16.5, 2.6, 6.2), (20, 8.0, 11.6))):
        a_ = a + (lv*.3); w = .29
        if abs(a_) < 1.25 and lv == 0: continue
        arc(r, a_ - w, a_ + w, z0, z1, AP1); [arc(r - .03, a_ - w, a_ + w, z, z + .05, AP3) for z in (z0, z1)]; [arc(r - .03, q - .003, q + .003, z0, z1, AP3, 1) for q in (a_ - w, a_ + w)]
        for k in range(13): q = a_ - w*.86 + k*w*.14; h = rw.uniform(.3, 1.7); b = arc(r - .05, q, q + w*.09, 0, 1, AP2, 1, 'bar'); b.location = v_(0, 0, z0 + .25); ARCB.append((b, h, rw.uniform(0, 6)))
        for k in range(5): arc(r - .05, a_ - w*.86, a_ - w*.86 + w*rw.uniform(.5, 1.6), z1 - .35 - .24*k, z1 - .27 - .24*k, AP2)
# the hologram: the city on top, 99 levels under it, and something below the last level
PMAP = empty('PMAP', v_(0, 0, 6.6)); HC1 = additive('hc1', (.05, .42, 1), .5, 'holo'); HC2 = additive('hc2', (.25, .8, 1), .9, 'rim'); HC3 = additive('hc3', (.1, .5, .95), .38, 'rim'); HC4 = additive('hc4', (.34, .2, 1), .3, 'holo'); HC5 = additive('hc5', (.5, .9, 1), 2.2); HC6 = additive('hc6', (.34, .2, 1), .5, 'rim')
def holo_city(sc, m, par, loc=(0, 0, 0), rot=0):
    o = link(bpy.data.objects.new('h', hc.data.copy())); o.data.materials.clear(); o.data.materials.append(m); o.data.polygons.foreach_set('material_index', [0]*len(o.data.polygons)); o.scale = sc; o.location = loc; o.rotation_euler = (0, 0, rot); o.visible_shadow = False; o.visible_glossy = False; return child(o, par)
holo_city((.0225, .0225, .0225), HC1, PMAP); hd_ = child(dome('hd', 6.7, .72, 2, .035, False), PMAP)
for o in hd_.children_recursive: o.data.materials.clear(); o.data.materials.append(HC3); o.visible_shadow = False
LEV = []
for k in range(20): r = 5.9 - .1*k + .25*math.sin(k*1.3); o = child(torus('lv', r, .02, (0, 0, -.35 - .29*k), HC2 if k % 5 == 0 else HC3, seg=72, rs=5), PMAP); o.visible_shadow = False; LEV.append(o)
for i in range(10): a = i/10*math.tau; o = child(box('lc', (.03, .03, 5.9), (4.6*math.cos(a), 4.6*math.sin(a), -3.2), HC3), PMAP); o.visible_shadow = False
DEEP = holo_city((.0165, .0165, -.022), HC4, PMAP, (0, 0, -7.2), .4)
for k, (r, z) in enumerate(((5.3, -7.3), (4.2, -9.0), (2.7, -10.6))): o = child(torus('dr', r, .03, (0, 0, z), HC6, seg=72, rs=5), PMAP); o.visible_shadow = False
FLOWS = [child(box('fw', (.07, .07, .5), (0, 0, 0), HC5), PMAP) for _ in range(40)]
for o in FLOWS: o.visible_shadow = False
cyl('pb', 4.2, 1.2, v_(0, 0, FZ + .6), darkm, 64, r2=3.2, bevel=.1); torus('pbr', 3.3, .09, v_(0, 0, FZ + 1.22), CB, seg=96, rs=8); PBM = beam('pbm', v_(0, 0, FZ + 1.2), v_(0, 0, 7), 6, 9, (.1, .5, 1), .1)
# the console Maya touches
KX = v_(0, -10.3, 0); box('kb', (2.6, .55, .95), KX + Vector((0, 0, .47)), hull, .08); box('kt', (2.8, .8, .07), KX + Vector((0, -.05, .98)), darkm, .02, (.28, 0, 0)); box('ks', (2.5, .58, .02), KX + Vector((0, -.07, 1.025)), CD, 0, (.28, 0, 0)); box('kg', (2.7, .04, .05), KX + Vector((0, -.3, .1)), CB)
for i in range(11): box('kk', (.14, .1, .02), KX + Vector((-1.1 + .22*i, -.16 + .16*(i % 3), 1.03 + .045*(i % 3))), (CB, CC, CA)[i % 3], 0, (.28, 0, 0))
HAND = glow('hand', (.5, .9, 1), 2); torus('kh', .17, .018, KX + Vector((.3, -.12, 1.035)), HAND, (.28, 0, 0), 40, 6); torus('kh2', .25, .01, KX + Vector((.3, -.12, 1.035)), HAND, (.28, 0, 0), 40, 6)
RIP = [torus('rip', 1, .012, KX + Vector((.3, -.12, 1.06)), CP, (.28, 0, 0), 64, 5) for _ in range(3)]
box('tower', (5.4, 4.6, 24), v_(0, -32.9, 15.95), hull, .1); box('tw1', (1.2, 4.4, 4), v_(-2.75, -32.3, 1.9), hull, .05); box('tw2', (1.2, 4.4, 4), v_(2.75, -32.3, 1.9), hull, .05)
CKEY = area('ck', v_(0, -20, 5), 300, (1, .88, .76), 3, v_(0, -16, 1)); CRIM = area('cr', v_(0, -8, 7), 500, (.25, .6, 1), 5, v_(0, -16, 1)); CHL = lamp_(v_(0, 0, 5), 2600, (.2, .6, 1), 5); CUP = area('cu', v_(0, 0, 18), 5200, (.35, .65, 1), 24, v_(0, 0, 0)); CWR = lamp_(v_(0, -6, 9), 0, (1, .32, .06), 3)
for o in (CKEY, CRIM, CHL, CUP, CWR): o.visible_glossy = False
def ctrl(t, q=None, wake=1.0, surge=0.0, warn=0.0, k=1.0, at=(0, -16, 1.4), frm=(-2.5, -20, 4), rip=None, deep=1.0, rim=1.0):
    """wake: room powered, surge: energy racing through the city, warn: blue turns to warning orange"""
    show('ctrl', 'cab', 'cast'); CAB.location = v_(0, -30, 0); CAB.rotation_euler = (0, 0, math.pi); water_(.0085, mix3((.004, .012, .03), (.03, .01, .006), warn), mix3((.008, .03, .07), (.07, .02, .012), warn), mix3((.01, .04, .09), (.08, .025, .012), warn), .5)
    pu = 1 - .22*warn*(.5 + .5*math.sin(t*6)); b = mix3(BLU, WRN, warn); w = mix3((.45, .85, 1), (1, .55, .2), warn); g = wake*k*pu
    tint(CA, b, 4*g); tint(CB, w, 5*g); tint(CC, b, (1.5 + 2*surge)*g); tint(CP, mix3((.6, .92, 1), (1, .7, .35), warn), 8*g); tint(CD, mix3((.02, .1, .25), (.3, .07, .01), warn), 1.0*g)
    for i, m in enumerate(PN): tint(m, mix3((.03, .22, .5), (.5, .13, .02), warn), (1.0 + .5*math.sin(t*(1.1 + .4*i) + i*2))*g)
    for m, s in ((AP1, .5), (AP2, 1.1), (AP3, 1.6)): gain(m, s*g); m.node_tree.nodes['em'].inputs[0].default_value = (*mix3((.1, .5, 1), (1, .35, .06), warn), 1)
    gain(HC1, (.2 + .12*surge)*g); gain(HC2, .7*g); gain(HC3, .38*g); gain(HC4, .34*g*deep); gain(HC6, .5*g*deep); gain(HC5, 2.2*g*surge)
    PMAP.rotation_euler = (0, 0, t*.1); CHL.data.energy = 480*g*(1 - .5*warn); CUP.data.energy = 2400*g; CUP.data.color = mix3((.35, .65, 1), (1, .5, .25), warn); CRIM.data.color = mix3((.25, .6, 1), (1, .36, .08), warn); CWR.data.energy = 900*warn*pu*k
    for o, a, p in ELN: u = (t*(.28 + .5*surge) + p) % 1; o.location = pol(10.5 + 20*u, a, FZ + .06)
    for o, h, p in ARCB: o.scale.z = h*(.6 + .4*math.sin(t*1.6 + p)*math.sin(t*.7 + p*2)) + .1
    for i, o in enumerate(FLOWS): u = (t*.9 + i*.618) % 1; a = i*2.4; r = 4.6*(1 - .0*u); o.hide_render = surge <= 0; o.location = (r*math.cos(a), r*math.sin(a), -6.4 + 8.5*u); o.scale = (1, 1, 1 + 2*surge)
    for i, o in enumerate(RIP): u = -1 if rip is None else (rip*1.1 - i*.22); o.hide_render = not 0 < u < 1; o.scale = (.2 + 1.5*max(0, u),)*3
    A = Vector(at); F_ = Vector(frm); CKEY.location = CX + F_; CKEY.rotation_euler = (A - F_).to_track_quat('-Z', 'Y').to_euler(); CRIM.location = v_(A.x + 2.6, A.y + 5, 5.5); CRIM.rotation_euler = (CX + A - CRIM.location).to_track_quat('-Z', 'Y').to_euler(); CKEY.data.energy = 112*k; CRIM.data.energy = 300*k*rim
# ---------------- the map zooms out: city on the sea floor, a line down to the signal
begin('deep'); QX = Vector((0, 0, 0)); QR = empty('QR', QX); QG = additive('qg', (.06, .35, .8), .42); holo_city((.03, .03, .03), HC1, QR, (0, 0, .2)); QD = child(dome('qd', 9, .7, 2, .05, False), QR)
for o in QD.children_recursive: o.data.materials.clear(); o.data.materials.append(HC2)
from mathutils import noise as nz
def qz(x, y): d = math.hypot(x, y); return -.1 + smooth(9, 24, d)*(7*nz.noise((x*.05, y*.05, 1)) + 2.4*nz.noise((x*.16, y*.16, 4)) + 1.5)
v, f = [], []
for ax in (0, 1):
    for i in range(61):
        c = -75 + 2.5*i
        for j in range(60):
            p = []
            for s in (-75 + 2.5*j, -75 + 2.5*(j + 1)): x, y = (c, s) if ax else (s, c); p.append((x, y, qz(x, y)))
            n = len(v); k = .035; v += [(p[0][0] - k*ax, p[0][1] - k*(1 - ax), p[0][2]), (p[0][0] + k*ax, p[0][1] + k*(1 - ax), p[0][2]), (p[1][0] + k*ax, p[1][1] + k*(1 - ax), p[1][2]), (p[1][0] - k*ax, p[1][1] - k*(1 - ax), p[1][2])]; f.append((n, n+1, n+2, n+3))
child(mesh('qgrid', v, f, QG), QR); QS = additive('qs', (1, .25, .03), 2.4); QL = additive('ql', (1, .5, .16), 1.0); QT = additive('qt', (.3, .75, 1), .8); QZ = -62
for k in range(3): child(torus('qi', 9.4 + 1.2*k, .05, (0, 0, -.05), HC2, seg=96, rs=5), QR)
DASH = [child(box('qd', (.1, .1, 1.5), (0, 0, -3*i - 3), QL), QR) for i in range(19)]
for i in range(20): child(box('qt', (1.0 if i % 5 else 2.4, .05, .05), (3, 0, -3*i - 3), QT), QR)
QSIG = child(ball('qs', (0, 0, QZ), .9, QS, sub=3), QR); QP = [child(torus('qp', 1, .045, (0, 0, QZ), QS, seg=72, rs=5), QR) for _ in range(5)]
