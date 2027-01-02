"""PELAGIA sets. Each lives in its own collection; show('city', 'deck') turns on just those."""
SETS = {}; ALWAYS = coll('always')
def begin(n): SETS[n] = coll(n); CUR[0] = SETS[n]
def show(*names):
    for n, c in SETS.items():
        if c.hide_render != (n not in names): c.hide_render = n not in names
def font_():
    import glob
    for p in glob.glob(os.path.join(bpy.utils.resource_path('LOCAL'), 'datafiles', 'fonts', 'Inter*')) + glob.glob(os.path.join(bpy.utils.resource_path('SYSTEM'), 'datafiles', 'fonts', 'Inter*')):
        try: return bpy.data.fonts.load(p)
        except Exception as e: print('font', e)
FONT = font_()
def label(body, size, loc, m, rot=(math.pi/2, 0, 0), ex=.004):
    o = text(body, size, loc, m, rot, ex); o.data.offset = size*.012
    if FONT: o.data.font = FONT
    return o
def lamp_(loc, e, c, size=1.0, aim=None):
    if aim is not None: return area('ar', loc, e, c, size, aim)
    l = bpy.data.lights.new('pt', 'POINT'); l.energy = e; l.color = c; l.shadow_soft_size = size; o = link(bpy.data.objects.new('pt', l)); o.location = loc; return o
# ---------------- the great city, its dome, neighbours and sea floor
begin('city'); PZ = (0, -225, 0); DK = Vector((0, -205, 70))
CITY = city('CITY', keep=lambda x, y: abs(x) < 44 and y < -140); box('ground', (560, 560, .2), (0, 0, 0), darkm); DOME = dome('DOME', 300)
SAT = [((520, 250), 120), ((-540, 170), 120), ((40, 640), 130), ((-440, -330), 105), ((452, -316), 105)]; TUBES = []
for i, ((x, y), r) in enumerate(SAT):
    o = link(bpy.data.objects.new('CITY2', CITY.data)); k = r/312; o.scale = (k,)*3; o.location = (x, y, 0); o.rotation_euler = (0, 0, i*1.1); D = dome('D%d' % i, r, .7, 2, 1.2); D.location = (x, y, 0); cyl('gd', r*.98, .4, (x, y, .0), darkm, 48)
    d = Vector((x, y, 0)).normalized(); a, b = d*297, Vector((x, y, 0)) - d*(r - 3); L = (b - a).length; yaw = math.atan2(d.y, d.x); T_ = empty('tube', a + Vector((0, 0, 13))); T_.rotation_euler = (0, 0, yaw); g = child(cyl('tg', 6, L, (L/2, 0, 0), tubeg, 32, (0, math.pi/2, 0)), T_); g.visible_shadow = False
    for q in range(int(L/12) + 1): child(torus('tr', 6.1, .45, (q*12, 0, 0), hull, (0, math.pi/2, 0), 32, 8), T_); child(box('tp', (1.6, 1.6, 20), (q*12, 0, -15), darkm), T_) if q % 2 == 0 else None
    for sd in (-1, 1): child(box('tl', (L, .25, .25), (L/2, sd*5.7, -2.2), trim), T_)
    child(box('rail', (L, 2.4, .5), (L/2, 0, -3.6), darkm), T_); TUBES.append((T_, L))
SEA = seabed('SEA', 1500, [(0, 0, 306)] + [(x, y, r + 6) for (x, y), r in SAT]); TR = [train(5), train(5)]
WH = Whale(); WH2 = Whale(70, 8.5); FISH = fish_school(70, (46, 30, 16), 1.7); TF = traffic(190, [whitel, trim, warml, redl], (4.2, 1.3, .9))
for i in range(60):   # rocks and glowing sea plants outside
    a = rnd.uniform(0, 6.3); r = rnd.uniform(330, 760); p = (r*math.cos(a), r*math.sin(a)); o = ball('rk', (*p, 2), rnd.uniform(4, 17), rock, (1, rnd.uniform(.7, 1.4), rnd.uniform(.5, 1.5)), 2)
    if i % 3 == 0: cyl('gp', .5, 16, (p[0] + 12, p[1], 9), spotg, 8, r2=.1)
for i in range(26):
    a = -math.pi/2 + rnd.uniform(-1.1, 1.1); r = rnd.uniform(350, 760); p = (r*math.cos(a), r*math.sin(a)); R_ = rnd.uniform(7, 16); ball('pod', (*p, 6), R_, panel, (1, 1, .6), 3); torus('pl', R_*1.0, .7, (*p, 6.4), (trim, warml)[i % 2], seg=40, rs=6); cyl('pb', .5, 26, (*p, 16), hull, 8); ball('pt', (*p, 30), 1.3, (redl, whitel)[i % 2], sub=2)
for sd in (-1, 1): box('way', (2.2, 520, 1), (sd*16, -560, 7), trim); box('wb', (24, 520, 2), (sd*4, -560, 5.5), darkm)
RAYS = [beam('ray%d' % i, (x + 90, y + 60, 620), (x, y, -20), 30, 130, (.2, .55, 1), .26) for i, (x, y) in enumerate([(-330, -520), (-120, -640), (140, -560), (330, -460), (-20, -380), (480, -140), (-480, -160)])]
KEY = sun_((.5, .35, .3), 1.5, (.55, .8, 1), .2)
def lanes(t, slow=1.0):
    for i, o in enumerate(TF):
        k = i % 5; w = (i*.618) % 1
        if k < 3: r = (60, 120, 190)[k]; h = (118, 74, 44)[k] + (i % 4)*6; a = w*math.tau + t*slow*(26/r)*(1 if k % 2 else -1); o.location = (r*math.cos(a), r*math.sin(a), h); o.rotation_euler = (0, 0, a + math.pi/2)
        else:
            L = 250; s = ((w*2*L + t*slow*(28 + i % 7)) % (2*L)) - L; q = ((i*7) % 7 - 3)*60; z = 1.6
            if k == 3: o.location = (q + 1.6, s, z); o.rotation_euler = (0, 0, math.pi/2)
            else: o.location = (s, q - 1.6, z); o.rotation_euler = (0, 0, 0)
            o.hide_render = math.hypot(o.location.x, o.location.y) > 280 or (abs(o.location.x) < 40 and o.location.y < -140)
def trains(t):
    for i, tr_ in enumerate(TR): T_, L = TUBES[(4, 3)[i]]; tr_.parent = T_; tr_.location = (((t*30) % (L + 90)) - 10, 0, -.4)
# ---------------- observation deck
begin('deck'); cyl('fl', 5.6, .3, DK + Vector((0, 0, -.16)), darkm, 72, bevel=.05); cyl('fl2', 4.9, .02, DK + Vector((0, 0, .0)), mat('deckf', (.07, .1, .14), .22, .5, coat=.3), 72); torus('fr', 5.2, .035, DK + Vector((0, 0, .02)), trim, seg=96, rs=6); torus('fr2', 2.4, .02, DK + Vector((0, 0, .02)), trim, seg=72, rs=6); cyl('py', 1.6, 70, DK + Vector((0, 0, -35.3)), hull, 32); cyl('un', 3, 2.4, DK + Vector((0, 0, -1.5)), hull, 48, r2=5.5)
torus('rail', 5.3, .045, DK + Vector((0, 0, 1.06)), hull, seg=96, rs=8); torus('rl2', 5.3, .016, DK + Vector((0, 0, 1.0)), trim, seg=96, rs=6); gw = lathe_ = cyl('gw', 5.3, .95, DK + Vector((0, 0, .53)), paneg, 96); gw.visible_shadow = False
for i in range(24): a = i/24*math.tau; cyl('ps', .03, 1.05, DK + Vector((5.3*math.cos(a), 5.3*math.sin(a), .53)), hull, 10)
DKL = [lamp_(DK + Vector((-2.6, -4.0, 3.6)), 190, (1, .86, .72), 2.2, DK + Vector((0, 0, 1.2))), lamp_(DK + Vector((3.4, 2.2, 3.2)), 260, (.35, .75, 1), 1.6, DK + Vector((0, 0, 1.2)))]
for l_ in DKL: l_.visible_glossy = False   # no pale lamp reflections on the deck floor
CARS = [hovercar(i) for i in range(7)]
# ---------------- school square
begin('school'); q = Vector(PZ); box('pl', (60, 60, .3), (q.x, q.y + 10, .2), panel, .02)
for i in range(-9, 10): box('pj', (.06, 60, .02), (q.x + i*3, q.y + 10, .36), darkm); box('pj', (60, .06, .02), (q.x, q.y + 10 + i*3, .36), darkm)
for sd in (-1, 1): box('pg', (.16, 44, .05), (q.x + sd*4.2, q.y + 2, .37), trim)
SY = q.y + 20; sch = windows('sch', (.62, .68, .74), [WARM, WHITE_, WARM], 2.2, 3.1, .85, 2.6, metal=.1)
for k, (w, h) in enumerate(((30, 4.2), (26, 7.6), (20, 11))): box('sb', (w, 9, 3.3), (q.x, SY + 3 + k*1.2, 2 + 3.5*k), sch, .2); box('sr', (w + 1.6, 10.4, .32), (q.x, SY + 2.6 + k*1.2, 3.8 + 3.5*k), panel, .1, seg=3); box('sl', (w + 1.4, .12, .1), (q.x, SY - 2.6 + k*1.2, 3.72 + 3.5*k), trim)
box('door', (5.4, .3, 3.0), (q.x, SY - 1.55, 1.85), darkm, .05); box('dl', (4.8, .1, 2.6), (q.x, SY - 1.75, 1.75), glow('doorl', (.8, .92, 1), 2.2)); box('dm', (.12, .2, 2.7), (q.x, SY - 1.82, 1.75), hull); box('sgn', (15.5, .3, 2.3), (q.x, SY - 2.5, 5.6), darkm, .08); label('PELAGIA SCHOOL', 1.55, (q.x, SY - 2.72, 5.6), whitel, ex=.05)
for sd in (-1, 1):
    for k in range(3): cyl('tr', .16, 1.4, (q.x + sd*(6.4 + k*.3), SY - 6 - k*6, 1.0), darkm, 12); ball('tc', (q.x + sd*(6.4 + k*.3), SY - 6 - k*6, 2.5), 1.15, plantm, (1, 1, 1.15), 3); cyl('tb', .9, .5, (q.x + sd*(6.4 + k*.3), SY - 6 - k*6, .55), hull, 24, bevel=.05)
KIDS = crowd(7, 4); lamp_((q.x - 8, SY - 20, 12), 2600, (1, .9, .78), 6, (q.x, SY - 8, 1)); lamp_((q.x + 8, SY - 12, 8), 900, (.5, .8, 1), 4, (q.x, SY - 8, 1))
# ---------------- mall
begin('mall'); MX = Vector((2500, 0, 0)); tile = mat('tile', (.5, .55, .62), .12, .1, coat=.7); box('mf', (20, 80, .3), MX + Vector((0, 20, -.15)), tile)
SHOPC = [(1, .45, .15), (.15, .8, 1), (1, .25, .5), (.35, 1, .5), (1, .8, .3), (.55, .4, 1)]; SHOPM = [glow('shop%d' % i, c, 1.7) for i, c in enumerate(SHOPC)]; NAMES = ['AQUA', 'NOVA', 'TIDE', 'CORAL', 'DRIFT', 'LUMEN', 'REEF', 'ORBIT', 'DEEP', 'PEARL']; n_ = 0
for fl in range(3):
    z = fl*4.6
    for sd in (-1, 1):
        if fl: box('gal', (3.6, 80, .35), MX + Vector((sd*8, 20, z - .18)), panel, .05); box('gt', (.12, 80, .12), MX + Vector((sd*6.2, 20, z - .12)), trim); g = box('gg', (.05, 80, 1), MX + Vector((sd*6.3, 20, z + .55)), paneg); g.visible_shadow = False; box('gr', (.09, 80, .07), MX + Vector((sd*6.3, 20, z + 1.08)), hull)
        for k in range(9):
            y = -14 + k*8; box('pi', (1.0, .7, 4.6), MX + Vector((sd*9.7, y - 4, z + 2.3)), hull, .1); m = SHOPM[(k*2 + fl + (sd > 0)) % 6]; box('bk', (.3, 7.3, 4.6), MX + Vector((sd*11.6, y, z + 2.3)), darkm); box('sg', (.15, 6.4, .7), MX + Vector((sd*9.6, y, z + 3.75)), darkm, .03); label(NAMES[n_ % 10], .62, MX + Vector((sd*9.5, y, z + 3.75)), m, (math.pi/2, 0, -sd*math.pi/2), .03); n_ += 1
            box('gl', (.06, 6.4, .1), MX + Vector((sd*9.6, y, z + 3.25)), m); box('in', (.1, 6.6, 2.2), MX + Vector((sd*11.4, y, z + 1.7)), m)
            for q_ in range(4): box('it', (.5, .6, .8 + .5*((q_*k) % 3)), MX + Vector((sd*10.7, y - 2.4 + q_*1.6, z + .7)), (hull, panel, darkm)[(q_ + k) % 3], .06)
for k in range(10): torus('rb', 11.2, .28, MX + Vector((0, -14 + k*8, 12.6)), hull, (math.pi/2, 0, 0), 48, 8, (1, .55, 1)); box('rl', (14, .15, .12), MX + Vector((0, -14 + k*8, 17.6)), trim)
ESC = [box('es', (1.6, 13, .4), MX + Vector((sd*3.4, 22, 2.2)), darkm, .05, (.36, 0, 0)) for sd in (-1, 1)]
for sd in (-1, 1): box('ee', (.06, 13, .1), MX + Vector((sd*2.55, 22, 3.2)), trim, rot=(.36, 0, 0)); box('ee', (.06, 13, .1), MX + Vector((sd*4.25, 22, 3.2)), trim, rot=(.36, 0, 0))
HOLOF = ball('hf', MX + Vector((0, 14, 9.5)), 1.5, additive('hfish', (.2, .75, 1), 1.6, 'rim'), (2.2, .8, 1), 3); WHM = Whale(26, 3.2); SHOP = crowd(13, 9)
for k in range(4): lamp_(MX + Vector((0, -8 + k*12, 11)), 1500, (.9, .95, 1), 7, MX + Vector((0, -8 + k*12, 0)))
# ---------------- homes under the artificial sun
SP = (0, -95, 66)
begin('homes'); hq = Vector(PZ); hw = windows('hw', (.66, .66, .62), [WARM, WARM, WHITE_], 2.6, 3.2, .6, 1.3, metal=.0); box('hl', (70, 130, .3), (0, hq.y + 20, .2), plantm); box('hp', (7, 130, .1), (0, hq.y + 20, .42), panel); box('canal', (3, 130, .06), (0, hq.y + 20, .5), mat('canal', (.02, .3, .42), .05, coat=1))
for sd in (-1, 1):
    for b in range(4):
        for k in range(5):
            w = 13 - 1.8*k; x = sd*(18.5 + .9*k); y = hq.y - 14 + b*19; box('hb', (w, 15, 3.2), (x, y, 2 + 3.3*k), hw, .15); box('hs', (w + 2.2, 15.6, .22), (x - sd*.9, y, 3.6 + 3.3*k), panel, .06); g = box('hg', (.05, 15, .8), (x - sd*(w/2 + 1.8), y, 4.1 + 3.3*k), paneg); g.visible_shadow = False
            for q_ in range(5): ball('hv', (x - sd*(w/2 + 1.3), y - 6 + q_*3, 3.95 + 3.3*k), .62, plantm, (1, 1.5, .9), 2)
    for b in range(9): cyl('tk', .18, 3, (sd*5.4, hq.y - 20 + b*8, 1.8), darkm, 10); ball('tc', (sd*5.4, hq.y - 20 + b*8, 4.2), 1.6, plantm, (1, 1, 1.2), 3)
SUNB = ball('SUNB', SP, 15, quiet(mat('sunb', (1, .85, .55), .5, emit=(1, .62, .2), strength=3)), sub=4); SUNR = [torus('sr', 16 + 4*i, .6, SP, hull, (math.pi/2 + .2*i, .3*i, 0), 64, 8) for i in range(2)]; HALO = [beam('hl%d' % i, SP, (60*math.cos(a), SP[1] - 50, SP[2] + 75*math.sin(a)), 9, 30, (1, .7, .35), .16) for i, a in enumerate([math.radians(-90 + 24*k) for k in range(-3, 4)])]
HSUN = sun_((math.radians(62), 0, math.radians(180)), 6.5, (1, .8, .5), .08); RES = crowd(5, 12)
# ---------------- farm
begin('farm'); FX = Vector((-2500, 0, 0)); box('ff', (16, 90, .3), FX + Vector((0, 25, -.15)), darkm); growl = glow('growl', (.9, .6, 1), 4); leafs = [rough_(mat('lf%d' % i, c, .55, sheen=.3), tuple(q*.6 for q in c), tuple(min(1, q*1.4) for q in c), 6, .3) for i, c in enumerate([(.08, .42, .08), (.16, .5, .06), (.03, .32, .16), (.4, .06, .1)])]
LM = []; fruit = [mat('tomato', (.85, .05, .02), .18, coat=.6), mat('berry', (.95, .45, .03), .2, coat=.6)]; stemm = mat('stemm', (.12, .34, .06), .5)
def plant(leaf, n, L, W, rise, fr=None):
    """real leaves around a stem; fr = fruit material for tomatoes and peppers"""
    v, f, mi = [], [], []; r_ = random.Random(n)
    for k in range(n):
        a = k*2.39996; q = k/n; l = L*(1.05 - .5*q); tilt = rise*(.25 + q*1.0); z0 = (.5*q if fr else .05)
        b = len(v)
        for i in range(5):
            u = i/4; w = W*math.sin(math.pi*min(.97, .12 + u*.85)); rr = l*u*math.cos(tilt*(1 - .35*u)); zz = z0 + l*u*math.sin(tilt*(1 - .2*u)) - .22*l*u*u
            for s_ in (-1, 0, 1): x = rr; y = s_*w; v.append((x*math.cos(a) - y*math.sin(a), x*math.sin(a) + y*math.cos(a), zz + .09*abs(s_) + .03*math.sin(u*9 + s_*2 + k)))
        for i in range(4):
            for s_ in range(2): c_ = b + i*3 + s_; f.append((c_, c_ + 3, c_ + 4, c_ + 1)); mi.append(0)
    o = mesh('plant', v, f, leaf, True); o.data.materials.append(fr or leaf)
    me = o.data; bm = bmesh.new(); bm.from_mesh(me)
    for p_ in range(len(mi)): bm.faces.ensure_lookup_table()
    if fr:
        for k in range(7):
            a = k*2.1; m_ = Matrix.Translation((.26*math.cos(a), .26*math.sin(a), .12 + .085*k)); before = set(bm.faces); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.115, matrix=m_)
            for q_ in bm.faces:
                if q_ not in before: q_.material_index = 1; q_.smooth = True
    bm.to_mesh(me); bm.free(); o.location = FX + Vector((0, -400, 0)); return me
LM = [plant(leafs[0], 20, .62, .17, 1.0), plant(stemm, 18, .46, .11, .8, fruit[0]), plant(leafs[3], 20, .6, .17, 1.0), plant(leafs[1], 18, .46, .11, .8, fruit[1])]
for sd in (-1, 1):
    for c in range(2):
        for lv in range(4):
            x, z = sd*(2.6 + c*3.1), .5 + lv*1.45; box('sh', (1.5, 84, .16), FX + Vector((x, 26, z)), panel, .03); box('gl', (.16, 84, .05), FX + Vector((x, 26, z + 1.3)), growl)
            for k in range(44): o = link(bpy.data.objects.new('lf', LM[(lv + c + (k//11)) % 4])); o.location = FX + Vector((x + rnd.uniform(-.25, .25), -14 + k*1.85, z + .4)); o.rotation_euler = (0, 0, rnd.uniform(0, 6)); o.scale = (rnd.uniform(1.15, 1.45),)*3
            cyl('wp', .07, 84, FX + Vector((x - sd*.7, 26, z + .1)), trim, 10, (math.pi/2, 0, 0))
        for k in range(15): box('fp', (.1, .1, 6), FX + Vector((sd*(1.85 + c*3.1), -14 + k*6, 3)), hull)
for k in range(15): torus('fr', 8.2, .22, FX + Vector((0, -14 + k*6, .2)), hull, (math.pi/2, 0, 0), 48, 8)
g = cyl('fg', 8.1, 88, FX + Vector((0, 26, .2)), domeg, 64, (math.pi/2, 0, 0)); g.visible_shadow = False; FARMER = crowd(3, 21); DRONE = empty('drone'); child(box('db', (.7, .7, .22), (0, 0, 0), panel, .1, seg=4), DRONE); child(ball('de', (0, -.3, -.08), .13, trim, sub=3), DRONE)
ROT = [child(cyl('dr', .32, .02, (sx*.5, sy*.5, .12), paneg, 24), DRONE) for sx in (-1, 1) for sy in (-1, 1)]; DB = beam('dbm', (0, 0, 0), (0, 0, -2), .1, 1.3, (.3, .9, 1), .7)
for k in range(5): lamp_(FX + Vector((0, -10 + k*12, 6.6)), 1500, (.95, .92, 1), 3, FX + Vector((0, -10 + k*12, 0)))
FWH = Whale(60, 7.5); box('fsb', (4.3, .16, 1.0), FX + Vector((0, 5.1, 5.15)), darkm, .05); label('PELAGIA FARMS', .5, FX + Vector((0, 5.0, 5.15)), whitel, ex=.02).visible_glossy = False; box('fsl', (4.3, .2, .07), FX + Vector((0, 5.0, 4.62)), trim)
for sx in (-1, 1): box('fsr', (.07, .07, 2.4), FX + Vector((sx*1.9, 5.1, 6.8)), hull)
begin('hsub'); HSUB = submarine()
# ---------------- submarine station
begin('dock'); DX = Vector((-130, -470, 34)); SUB = [submarine() for _ in range(3)]
for k in range(3):
    o = DX + Vector((k*34 - 10, 46, 0)); torus('gt', 12, 1.5, o, hull, (math.pi/2, 0, 0), 64, 12); torus('gl', 10.6, .3, o + Vector((0, -1.3, 0)), trim, (math.pi/2, 0, 0), 64, 8); cyl('gi', 10.4, .5, o + Vector((0, 3, 0)), glow('gate', (.35, .75, 1), .55), 48, (math.pi/2, 0, 0)); box('gs', (3, 4, 60), o + Vector((0, 1, -40)), darkm, .3); label('DOCK %d' % (k + 1), 3.2, o + Vector((0, -2, 15.6)), whitel, ex=.1)
box('db', (112, 12, 4), DX + Vector((24, 50, -15)), hull, .8, seg=3); box('dl', (110, .3, .5), DX + Vector((24, 43.8, -14)), trim); lamp_(DX + Vector((0, -20, 30)), 90000, (.6, .85, 1), 20, DX + Vector((20, 20, 0)))
# ---------------- transit control station with the city hologram
begin('station'); RX = Vector((0, 3000, 0)); cyl('rf', 9, .2, RX + Vector((0, 0, -.1)), mat('rfl', (.03, .04, .055), .13, .5, coat=.8), 96)
for r in (2.3, 4.6, 7.4): torus('rr', r, .025, RX + Vector((0, 0, .012)), trim, seg=96, rs=6)
for i in range(24):
    a = i/24*math.tau; p = RX + Vector((8.6*math.sin(a), 8.6*math.cos(a), 0)); box('rp', (.35, .5, 5.4), p + Vector((0, 0, 2.7)), hull, .08, (0, 0, -a), 3); a2 = (i + .5)/24*math.tau; p2 = RX + Vector((8.75*math.sin(a2), 8.75*math.cos(a2), 0)); box('rw', (2.1, .15, 5.4), p2 + Vector((0, 0, 2.7)), darkm, rot=(0, 0, -a2)); box('rs', (.05, .06, 4.6), p + Vector((-.28*math.sin(a), -.28*math.cos(a), 2.6)), trim, rot=(0, 0, -a))
SCRM = [glow('scr%d' % i, c, s) for i, (c, s) in enumerate([((.01, .09, .2), .8), ((.06, .5, .9), 1.1), ((.9, .45, .12), 1.0)])]; BARS = []
for i in range(-5, 6):
    if i % 2 == 0 and abs(i) < 5:
        a = (i + .5)/24*math.tau; e = empty('scr', RX + Vector((8.45*math.sin(a), 8.45*math.cos(a), 2.3))); e.rotation_euler = (0, 0, -a); child(box('s', (1.7, .05, 1.5), (0, 0, 0), SCRM[0], .02), e)
        for k in range(7): b = child(box('b', (.12, .03, .5), (-.66 + .22*k, -.045, -.35), SCRM[2 if (k + i) % 5 == 0 else 1]), e); BARS.append((b, k*.9 + i))
        child(box('bl', (1.4, .03, .03), (0, -.045, .5), SCRM[1]), e)
torus('rc', 5.2, .16, RX + Vector((0, 0, 5.1)), whitel, seg=96, rs=8); torus('rc2', 3.0, .1, RX + Vector((0, 0, 5.2)), trim, seg=96, rs=8); cyl('rt', 9, .2, RX + Vector((0, 0, 5.5)), darkm, 64)
cyl('tb', 1.55, .42, RX + Vector((0, 0, .21)), darkm, 72, r2=1.35, bevel=.03); torus('tt', 1.38, .035, RX + Vector((0, 0, .44)), trim, seg=96, rs=8); cyl('te', 1.25, .03, RX + Vector((0, 0, .44)), mat('tem', (.008, .02, .035), .2, .3, coat=.6), 72)
for i in range(6): a = i/6*math.tau + .5; e = empty('cs', RX + Vector((1.75*math.sin(a), 1.75*math.cos(a), 0))); e.rotation_euler = (0, 0, -a)
RL = [lamp_(RX + Vector((-2.4, -3.4, 4.2)), 170, (.85, .92, 1), 2.5, RX + Vector((0, 1, 1.2))), lamp_(RX + Vector((4.2, 3.6, 3.6)), 220, (.3, .7, 1), 2, RX + Vector((0, .8, 1.2))), lamp_(RX + Vector((-4.2, 4, 3.4)), 150, (.3, .7, 1), 2, RX + Vector((0, .8, 1.2)))]; [setattr(l_, 'visible_glossy', False) for l_ in RL]; MAPL = lamp_(RX + Vector((0, 0, 1.35)), 22, (.3, .75, 1), .7); ALERT = lamp_(RX + Vector((0, .2, .8)), 0, (1, .35, .1), .6)
HM = additive('holom', (.06, .42, 1), .3, 'holo'); HR = additive('holor', (.3, .8, 1), .8, 'rim'); HU = additive('holou', (1, .42, .08), 0, 'holo'); HL = additive('holol', (.12, .45, .8), .45, 'rim'); HS = additive('holos', (1, .22, .02), 3.0, 'flat'); HP = additive('holop', (.03, .2, .5), .012)
MAP = empty('MAP', RX + Vector((0, 0, 1.13)))
def copy_holo(src, sc, m, loc=(0, 0, 0), rot=0):
    o = link(bpy.data.objects.new('h', src.data.copy())); o.data.materials.clear(); o.data.materials.append(m); o.data.polygons.foreach_set('material_index', [0]*len(o.data.polygons)); o.scale = (sc, sc, sc*1.0) if not isinstance(sc, tuple) else sc; o.location = loc; o.rotation_euler = (0, 0, rot); o.visible_shadow = False; return child(o, MAP)
hc = city('hcity', 285, 24, 170, seed=5); hc.hide_render = True; hc.hide_viewport = True; HC = copy_holo(hc, (.0031, .0031, .0017), HM); child(torus('hr', .93, .007, (0, 0, 0), HR, seg=96, rs=6), MAP)
for i, ((x, y), r) in enumerate(SAT[:0]): pass
for k, (r, z) in enumerate(((1.0, -.1), (1.08, -.2), (.98, -.31), (1.05, -.42))): o = child(torus('hl', r, .005, (0, 0, z), HL, seg=72, rs=5), MAP); d = child(cyl('hd', r, .004, (0, 0, z), HP, 64), MAP); d.visible_shadow = False
SIG = child(ball('sig', (0, 0, -.5), .05, HS, sub=3), MAP); PING = [child(torus('pg', .1, .009, (0, 0, -.5), HS, seg=48, rs=5), MAP) for _ in range(3)]; HBM = beam('hbm', RX + Vector((0, 0, .46)), RX + Vector((0, 0, 1.7)), 2.3, 2.0, (.1, .5, 1), .07)
MSG = empty('MSG', RX + Vector((0, .1, 2.33))); mp_ = child(box('mp', (1.86, .012, .78), (0, .02, 0), additive('msgp', (.02, .2, .4), .35)), MSG); MT = glow('msgt', (1, .62, .2), 4); MT2 = glow('msgt2', (.6, .9, 1), 3)
for i, w in enumerate(('CONNECTION', 'REQUEST', 'RECEIVED')): child(label(w, .215, (0, 0, .215 - .215*i), MT if i != 1 else MT2), MSG)
for z in (-.39, .39): child(box('ml', (1.86, .012, .014), (0, 0, z), MT), MSG)
for x in (-.93, .93): child(box('ml', (.014, .012, .78), (x, 0, 0), MT), MSG)
# ---------------- down through the rock
begin('shaft'); SX = Vector((0, 6000, 0)); cols = [(.1, .12, .15), (.17, .12, .09), (.07, .09, .13), (.2, .15, .1), (.11, .07, .09), (.05, .06, .09)]; SM = [rough_(mat('str%d' % i, c, .85), tuple(q*.5 for q in c), tuple(q*1.5 for q in c), .35, 1.0) for i, c in enumerate(cols)]; cryst = [glow('cr0', (.05, .6, 1), 3), glow('cr1', (1, .35, .05), 4)]
from mathutils import noise as _nz
v, f, mi = [], [], []; n = 64; RN = 260; DP = 3.6
for j in range(RN):
    for i in range(n): a = i/n*math.tau; z = -j*DP; r = 15 + 5.5*_nz.noise((math.cos(a)*1.3, math.sin(a)*1.3, z*.035)) + 2.6*_nz.noise((math.cos(a)*4, math.sin(a)*4, z*.14)) + (1.6 if (j//5) % 2 else 0); v.append((r*math.cos(a), r*math.sin(a), z + 1.5*math.sin(a*2 + j)))
for j in range(RN - 1):
    for i in range(n): f.append((j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n)); mi.append((j//9 + (1 if _nz.noise((i*.3, j*.2, 1)) > .3 else 0)) % 6)
SH = mesh('shaft', v, f, SM[0]); [SH.data.materials.append(m) for m in SM[1:]]; SH.data.polygons.foreach_set('material_index', mi); SH.location = SX
for i in range(330): a = rnd.uniform(0, 6.3); z = -rnd.uniform(20, 900); r = 14.5; m = cryst[1 if z < -480 and rnd.random() < .8 else 0]; cyl('cy', rnd.uniform(.4, 1.2), rnd.uniform(4, 10), SX + Vector((r*math.cos(a), r*math.sin(a), z)), m, 6, (rnd.uniform(-.6, .6), math.pi/2*math.cos(a), a), .05)
for i in range(3): a = 1 + i*2.1; cyl('pipe', .5, 930, SX + Vector((12.5*math.cos(a), 12.5*math.sin(a), -465)), hull, 16)
END = cyl('end', 26, 1, SX + Vector((0, 0, -938)), glow('endg', (1, .55, .2), 9), 48); SHL = lamp_(SX, 9000, (.6, .8, 1), 2); CUR[0] = SETS['shaft']; SHB = [beam('sb%d' % i, SX + Vector((3*i - 3, 0, -930)), SX + Vector((6*i - 6, 2, -500)), 9, 3, (1, .55, .2), .25) for i in range(3)]
# ---------------- the crack in the seabed the camera dives into
begin('hole'); HXY = (222, -600); HZ = min(((v.co.x - HXY[0])**2 + (v.co.y - HXY[1])**2, v.co.z) for v in SEA.data.vertices)[1]; HO = Vector((*HXY, HZ)); rh = random.Random(4)
cyl('hd', 25, .6, HO + Vector((0, 0, 3.4)), mat('hdark', (.004, .005, .008), .9), 48); 
def blot(r, z, m, k):   # an uneven glowing opening
    n = 40; v = [(0, 0, 0)] + [(r*(1 + .16*math.sin(3*i/n*math.tau + k) + .1*math.sin(7*i/n*math.tau + 2*k))*math.cos(i/n*math.tau), r*(1 + .16*math.sin(3*i/n*math.tau + k) + .1*math.sin(7*i/n*math.tau + 2*k))*math.sin(i/n*math.tau), 0) for i in range(n)]
    mesh('blot', v, [(0, i + 1, (i + 1) % n + 1) for i in range(n)], m).location = HO + Vector((0, 0, z))
for i, (r, c, s_) in enumerate([(19, (.3, .05, .01), .5), (15, (.6, .12, .02), .9), (11, (.95, .24, .03), 1.5), (6.5, (1, .42, .08), 2.6)]): blot(r, 3.8 + .2*i, glow('hg%d' % i, c, s_), i)
for i in range(46): a = i/46*math.tau + rh.uniform(-.05, .05); r = rh.uniform(23, 31); o = ball('hr', HO + Vector((r*math.cos(a), r*math.sin(a), rh.uniform(1, 4))), rh.uniform(3, 7), SM[i % 6], (rh.uniform(.7, 1.3), rh.uniform(.7, 1.3), rh.uniform(.6, 1.2)), 2); [v.co.__imul__(1 + .22*math.sin(v.index*3.1 + i)) for v in o.data.vertices]; o.rotation_euler = (rh.uniform(0, 3), rh.uniform(0, 3), 0)
hcm = glow('hcm', (1, .28, .04), 1.3)
_S = [(v.co.x, v.co.y, v.co.z) for v in SEA.data.vertices if abs(v.co.x - HXY[0]) < 130 and abs(v.co.y - HXY[1]) < 130]
def ground(x, y): w = [(1/((x - a)**2 + (y - b)**2 + 1)**1.5, c) for a, b, c in _S]; return sum(p*c for p, c in w)/sum(p for p, c in w)
for i in range(11):   # jagged cracks that get thinner
    a = i/11*math.tau + rh.uniform(-.2, .2); p = Vector((HXY[0] + 23*math.cos(a), HXY[1] + 23*math.sin(a))); n = rh.randint(6, 10); v, f = [], []
    for k in range(n + 1):
        w = 1.7*(1 - k/n)**.8 + .05; d = Vector((math.cos(a), math.sin(a))); sd_ = Vector((-d.y, d.x)); g_ = ground(p.x, p.y) + 1.6; v += [(*(p + sd_*w), g_), (*(p - sd_*w), g_)]; a += rh.uniform(-.55, .55); p = p + Vector((math.cos(a), math.sin(a)))*rh.uniform(4, 9)
    mesh('crack', v, [(2*k, 2*k + 1, 2*k + 3, 2*k + 2) for k in range(n)], hcm)
HOB = [beam('hob%d' % i, HO + Vector((3*i - 3, 0, 4)), HO + Vector((14*i - 14, 0, 95)), 12, 34, (1, .5, .18), .35) for i in range(3)]; HOL = lamp_(HO + Vector((0, 0, 26)), 260000, (1, .5, .2), 8)
# ---------------- the civilization underneath
begin('under'); UG = [windows('ua', (.2, .1, .035), [(1, .62, .18), (1, .42, .1), (1, .8, .45)], 7, 9, .3, 1.7, True, .8), windows('ub', (.1, .04, .12), [(1, .3, .62), (.7, .3, 1), (1, .62, .2)], 7, 10, .3, 1.9, True, .8), windows('uc', (.05, .1, .1), [(.2, 1, .8), (1, .7, .25)], 8, 11, .28, 1.7, True, .8)]; goldl = glow('goldl', (1, .42, .06), 2.2); violl = glow('violl', (.55, .12, 1), 3); bronze = rough_(mat('bronze', (.42, .22, .08), .26, .95), (.32, .16, .05), (.52, .29, .12), .3, .05)
def spires(name, its, mats, n=6):
    """its: (x, y, base z, height, radius, material, twist, +1 up / -1 hanging)"""
    PR = [(1, 0), (1.02, .05), (.8, .06), (.8, .3), (.88, .303), (.88, .315), (.6, .32), (.6, .56), (.68, .563), (.68, .574), (.4, .58), (.4, .77), (.2, .775), (.2, .87), (.05, .874), (.02, 1)]; v, f, mi = [], [], []
    for x, y, z, h, r, m, tw, up in its:
        b = len(v)
        for j, (q, e) in enumerate(PR): v += [(x + r*q*math.cos(i/n*math.tau + tw + e*.9), y + r*q*math.sin(i/n*math.tau + tw + e*.9), z + up*h*e) for i in range(n)]
        for j in range(len(PR) - 1):
            for i in range(n): a = (b + j*n + i, b + j*n + (i+1) % n, b + (j+1)*n + (i+1) % n, b + (j+1)*n + i); f.append(a if up > 0 else a[::-1]); mi.append(3 if j in (4, 8) else m)
    o = mesh(name, v, f, None); [o.data.materials.append(m) for m in mats]; o.data.polygons.foreach_set('material_index', mi); return o
its = []; ru = random.Random(8)
for k in range(1150):
    a = k*2.39996; r = 130 + 1250*math.sqrt(k/1150); x, y = r*math.cos(a), r*math.sin(a)
    if abs(x) < 60 and y < 0 or (r < 300 and ru.random() < .6) or abs(math.sin(a*3)) < 34/r: continue
    h = ru.uniform(60, 190) + 260*math.exp(-((r - 330)/120)**2)*ru.uniform(.3, 1) + 90*math.exp(-((r - 800)/160)**2); its.append((x, y, 0, h, ru.uniform(11, 21) + h*.03, ru.choice((0, 0, 1, 2)), ru.uniform(0, 1), 1))
for k in range(6): a = k/6*math.tau; its.append((300*math.cos(a), 300*math.sin(a), 0, 620, 46, k % 2, a, 1))
for k in range(150): a = k*2.39996 + 1; r = 220 + 1000*math.sqrt(k/150); its.append((r*math.cos(a), r*math.sin(a), 905, ru.uniform(90, 330), ru.uniform(14, 34), ru.choice((0, 1)), 0, -1))
def near(x, y, a, b, m):   # keep the camera flights clear of towers
    d = Vector(b) - Vector(a); w = max(0, min(1, (Vector((x, y)) - Vector(a)).dot(d)/d.length_squared)); return (Vector((x, y)) - Vector(a) - d*w).length < m
its = [q for q in its if not near(q[0], q[1], (-360, -690), (180, -1180), 105) and not near(q[0], q[1], (60, -1010), (-40, -790), 120)]
SPI = spires('SPI', its, UG + [goldl]); box('uf', (3600, 3600, 1), (0, 0, -1), rough_(mat('uflo', (.05, .03, .05), .3, .6), (.03, .018, .03), (.09, .05, .07), .02, .1))
v, f = [], []; n = 60
for i in range(n + 1):
    for j in range(n + 1): x, y = (i/n*2 - 1)*1900, (j/n*2 - 1)*1900; v.append((x, y, 940 - (math.hypot(x, y)/1900)**3*700 + 70*_nz.noise((x*.004, y*.004, 4)) + 26*_nz.noise((x*.016, y*.016, 7))))
for i in range(n):
    for j in range(n): a = i*(n+1) + j; f.append((a, a+1, a+n+2, a+n+1))
ROOF = mesh('roof', v, f, rock, True); its = []
for k in range(6): a = k/6*math.tau; its.append(((1300, 16, 1.2), (700*math.cos(a), 700*math.sin(a), .6), 0, a)); its.append(((1300, 2.5, 2.4), (700*math.cos(a) - 14*math.sin(a), 700*math.sin(a) + 14*math.cos(a), 1.2), 1, a)); its.append(((1300, 2.5, 2.4), (700*math.cos(a) + 14*math.sin(a), 700*math.sin(a) - 14*math.cos(a), 1.2), 1, a))
heap('rivers', its, [goldl, violl]); [torus('ur', r, 3, (0, 0, 2), m, seg=128, rs=6) for r, m in ((210, violl), (520, goldl), (900, violl))]
CORE = ball('CORE', (0, 0, 330), 74, quiet(mat('corem', (1, .5, .12), .4, emit=(1, .42, .08), strength=3)), sub=5); CR = [torus('cr', 112 + 26*i, 6 - i, (0, 0, 330), (bronze, goldl, bronze)[i], seg=128, rs=10) for i in range(3)]; cyl('cb', 60, 250, (0, 0, 125), UG[0], 6, r2=26); cyl('cb2', 4, 520, (0, 0, 660), goldl, 12)
for k in range(3): a = k/3*math.tau; torus('arc', 300, 13, (0, 0, 0), bronze, (math.pi/2, 0, a), 128, 10, (1, 1.55, 1)); torus('arl', 300, 3, (0, 0, 0), goldl, (math.pi/2, 0, a), 128, 6, (1.05, 1.62, 1))
UT = traffic(260, [goldl, whitel, violl], (7, 2, 1.6)); UL = [lamp_((0, 0, 330), 2.2e7, (1, .6, .25), 70), lamp_((0, -900, 700), 6e6, (.6, .35, 1), 60)]; UWH = Whale(230, 27); UW2 = Whale(120, 14); UFI = fish_school(90, (70, 46, 34), 5.0, 7); bubm = additive('bubm', (.75, .85, 1), .55, 'rim'); BUB = [ball('bub', (0, 0, 0), 1, bubm, sub=3)]; BUB += [link(bpy.data.objects.new('bub', BUB[0].data)) for _ in range(150)]; rb = random.Random(6); BUP = [(rb.uniform(-1, 1), rb.uniform(-1, 1), rb.uniform(0, 1), rb.uniform(.5, 1.5)) for _ in BUB]; UB = [beam('ub%d' % i, (300*math.cos(a), 300*math.sin(a), 600), (340*math.cos(a), 340*math.sin(a), 920), 16, 70, (1, .55, .2), .5) for i, a in enumerate([k/6*math.tau for k in range(6)])]
def under_move(t):
    # bubbles rise around the camera so it always reads as deep water
    c = CAM.location; fw = CAM.matrix_world.to_3x3() @ Vector((0, 0, -1))
    for o, (x, y, z, s_) in zip(BUB, BUP): w = (z + t*.16*s_) % 1; o.location = c + fw*(170 + 90*y) + Vector((x*95 + 3*math.sin(t*3 + y*9), y*40, -120 + 250*w)); o.scale = (1.5*s_,)*3
    for i, o in enumerate(CR): o.rotation_euler = (1.2 + .5*i + t*(.35 - .12*i), .4*i + t*.22, t*.3)
    for i, o in enumerate(UT):
        w = (i*.618) % 1; k = i % 4
        if k < 3: r = (190, 420, 760)[k] + (i % 5)*9; a = w*math.tau + t*(60/r)*(1 if k % 2 else -1); o.location = (r*math.cos(a), r*math.sin(a), (430, 300, 200)[k] + (i % 7)*12); o.rotation_euler = (0, 0, a + math.pi/2)
        else: a = (i//4 % 6)/6*math.tau; s = 200 + ((w*1000 + t*95) % 1000); o.location = (s*math.cos(a), s*math.sin(a), 14 + (i % 3)*14); o.rotation_euler = (0, 0, a)
    for o in UT: o.hide_render = (o.location - c).length < 150   # nothing flies into the lens
CUR[0] = SETS['station']; HU_ = copy_holo(SPI, (.00062, .00062, .00075), HU, (0, 0, -.98)); CUR[0] = ALWAYS
SPK = specks()
CUR[0] = SETS['station']
if os.path.exists(os.path.join(HERE, 'undercity.jpg')):   # the big screen: a real picture of the hidden city
    im = bpy.data.images.load(os.path.join(HERE, 'undercity.jpg')); scm = quiet(mat('bigscr', (0, 0, 0), .3)); nt = scm.node_tree; tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = im; nt.links.new(tx.outputs[0], nt.nodes['Principled BSDF'].inputs['Emission Color']); nt.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.0
    BIGS = mesh('bigs', [(-3.5, 0, -1.45), (3.5, 0, -1.45), (3.5, 0, 1.45), (-3.5, 0, 1.45)], [(0, 1, 2, 3)], scm); uv = BIGS.data.uv_layers.new(name='UV'); [setattr(uv.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; BIGS.location = RX + Vector((0, 7.25, 2.75)); BIGE = [box('bge', sz, RX + Vector(p), glow('bge', (1, .5, .15), 2.5)) for sz, p in (((7.1, .06, .05), (0, 7.2, 1.28)), ((7.1, .06, .05), (0, 7.2, 4.22)), ((.05, .06, 2.95), (-3.53, 7.2, 2.75)), ((.05, .06, 2.95), (3.53, 7.2, 2.75)))]
else: BIGS, BIGE = None, []
HC = additive('hcon', (1, .5, .12), 0, 'flat'); HCL = child(cyl('hcl', .007, 1.0, (0, 0, -.45), HC, 12), MAP); HCP = [child(ball('hcp', (0, 0, 0), .02, HC, sub=3), MAP) for _ in range(5)]
CUR[0] = ALWAYS
