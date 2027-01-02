"""PELAGIA sets for episode 3: the observation tower lounge, thousands of glowing sea creatures, the Elder. Run after sets.py."""
toothm = mat('switchw', (.92, .92, .9), .4); orng2 = mat('hazard', (.95, .42, .04), .5)
def lock(a, b, w, m, _=None, bend=(0, 0, 0)):
    """one leaf: a blade from a to b, widest at a third, bowed by bend"""
    a, b, bend = Vector(a), Vector(b), Vector(bend); d = (b - a).normalized(); sd = d.cross(Vector((0, 0, 1))); sd = sd.normalized() if sd.length > .01 else Vector((1, 0, 0)); nr = sd.cross(d); V, F = [], []
    for i in range(9): u = i/8; c = a.lerp(b, u) + bend*(4*u*(1 - u)); h = w*(math.sin(math.pi*min(1, .12 + .88*u**.7)) + .03); V += [c - sd*h, c + nr*h*.28, c + sd*h]
    for i in range(8): k = 3*i; F += [(k, k+1, k+4, k+3), (k+1, k+2, k+5, k+4)]
    me = bpy.data.meshes.new('leaf'); me.from_pydata(V, [], F); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True]*len(F)); o = bpy.data.objects.new('leaf', me); CUR[0].objects.link(o); return o
def power(m, s): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = s
def tint3(m, c): m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (*c, 1)
def mix3(a, b, u): return tuple(x + (y - x)*u for x, y in zip(a, b))
RM = Vector((0, -430, 95))                       # floor of the lounge; the window looks along +y at the city
def R_(x, y, z=0.0): return RM + Vector((x, y, z))
begin('lounge'); WX = 7.0; NB = 7
floorm = rough_(mat('lfloor', (.1, .15, .2), .16, .3, coat=.7), (.085, .13, .175), (.12, .18, .235), .8, .01); wallp = rough_(mat('lwall', (.5, .58, .66), .45, .1, coat=.2), (.45, .53, .61), (.55, .63, .71), 1.2, .02); walld = rough_(mat('lwalld', (.06, .12, .2), .4, .3, coat=.3), (.05, .1, .17), (.075, .145, .24), 1.1, .03); LSTRIP = glow('lstrip', (.15, .75, 1), 4); LWARM = glow('lwarm', (1, .78, .5), 4); LRED = glow('lred', (1, .1, .03), 0); sofa = cloth('sofa', (.02, .2, .26), .2); wood = rough_(mat('wood', (.3, .16, .07), .45, coat=.3), (.24, .12, .05), (.36, .2, .09), 2.5, .1)
box('fl', (2*WX, 9.6, .3), R_(0, 0, -.15), floorm); box('un', (2*WX + .6, 10.2, 1.0), R_(0, 0, -.8), hull, .2, seg=3); cyl('pole', 2.2, 100, R_(0, 0, -51), hull, 32); torus('ur', 4.5, .3, R_(0, 0, -1.6), trim, seg=64, rs=8)
for x in (-4.2, 0, 4.2): box('fs', (.05, 9.4, .012), R_(x, 0, .005), LSTRIP)
for i in range(-3, 4): box('fj', (.02, 9.5, .006), R_(i*2, 0, .002), darkm)
for y in (-3, -1, 1, 3): box('fj', (2*WX, .02, .006), R_(0, y, .002), darkm)
prof = [(-4.6 + 9.2*math.sin(a), 1.0 + 3.9*math.cos(a)) for a in [i/18*math.pi/2 for i in range(19)]]     # the glass vault: from the back wall over their heads down to the front
v, f = [], []
for x in (-WX, WX): v += [R_(x, y, z) for y, z in prof]
f = [(i, i + 1, 19 + i + 1, 19 + i) for i in range(18)]; VAULT = mesh('vault', v, f, clear_glass('vaultg', (.6, .85, 1), .018, .1), True); VAULT.visible_shadow = False
for b in range(NB + 1):   # ribs
    x = -WX + b*2*WX/NB; v = []; f = []
    for y, z in prof:
        a = math.atan2((y + 4.6)/9.2, (z - 1)/3.9); n = Vector((0, math.sin(a), math.cos(a)))
        for dx, dn in ((-.07, 0), (.07, 0), (.07, .2), (-.07, .2)): v.append(R_(x + dx, y, z) + n*dn)
    f = [(i*4 + j, i*4 + (j+1) % 4, i*4 + 4 + (j+1) % 4, i*4 + 4 + j) for i in range(18) for j in range(4)]; mesh('rib', v, f, panel)
    v = [q + Vector(((-.02 if i % 4 in (0, 3) else .02) - (-.07 if i % 4 in (0, 3) else .07), 0, -.012)) for i, q in enumerate(v)]; mesh('ribl', v, f, LSTRIP)
for i in (6, 12): y, z = prof[i]; box('rx', (2*WX, .1, .1), R_(0, y, z), panel, .02)
box('kw', (2*WX, .3, 1.0), R_(0, 4.72, .5), wallp, .04); box('kc', (2*WX, .5, .1), R_(0, 4.62, 1.03), panel, .03, seg=3); box('kl', (2*WX, .03, .05), R_(0, 4.55, .9), LSTRIP); box('kb', (2*WX, .03, .08), R_(0, 4.56, .1), LSTRIP)
for sd in (-1, 1):       # side walls, glass above
    box('sw', (.3, 9.4, 2.0), R_(sd*(WX + .1), 0, 1.0), wallp, .04); box('sl', (.04, 9.2, .06), R_(sd*(WX - .07), 0, 1.9), LSTRIP)
    v = [R_(sd*WX, y, z) for y, z in prof] + [R_(sd*WX, 4.6, 1.0), R_(sd*WX, -4.6, 1.0)]; g = mesh('sg', v, [tuple(range(len(v)))], paneg); g.visible_shadow = False
# back wall: panels, the light switch, a screen, the lever nobody noticed
BY = -4.6; box('bw', (2*WX, .3, 5.0), R_(0, BY - .15, 2.5), wallp)
for i in range(-3, 4): box('bp', (1.86, .06, 1.15), R_(i*2, BY + .03, .72), walld, .03, seg=3); box('bq', (1.86, .05, 2.5), R_(i*2, BY + .02, 2.7), wallp, .03, seg=3)
box('bl', (2*WX, .05, .06), R_(0, BY + .06, 1.38), LSTRIP); box('bt', (2*WX, .2, .16), R_(0, BY + .1, 4.6), LWARM)
SWX = 2.0; box('sp', (.5, .05, .74), R_(SWX, BY + .07, 1.84), hull, .05, seg=4); box('sp2', (.42, .05, .5), R_(SWX, BY + .085, 1.78), paper, .03, seg=3); SWT = empty('swt', R_(SWX, BY + .115, 1.78)); child(box('sw', (.17, .1, .3), (0, 0, 0), toothm, .03, seg=3), SWT); SWL = child(box('swl', (.05, .02, .05), (0, .055, .09), LWARM, .01), SWT); LBK = (math.pi/2, 0, math.pi)      # words on the back wall read from the window side
label('HALLWAY', .088, R_(SWX, BY + .105, 2.1), ink, LBK)
DOORX = -.2; box('dr', (1.7, .12, 2.9), R_(DOORX, BY + .05, 1.45), walld, .04); box('dr2', (1.5, .1, 2.7), R_(DOORX, BY + .1, 1.38), panel, .03, seg=3); box('drl', (.05, .03, 2.5), R_(DOORX, BY + .16, 1.35), LSTRIP); box('drs', (1.3, .06, .3), R_(DOORX, BY + .1, 3.15), darkm, .03); label('ELEVATOR', .17, R_(DOORX, BY + .14, 3.15), whitel, LBK)
LVX = -3.5; LVB = [box('lb', (1.7, .2, 1.9), R_(LVX, BY + .12, 1.75), darkm, .05, seg=3), box('lb2', (1.54, .06, 1.3), R_(LVX, BY + .23, 1.45), hull, .03, seg=3), box('ls', (1.56, .05, .42), R_(LVX, BY + .23, 2.42), mat('lvs', (.45, .02, .015), .4, coat=.4), .03, seg=3)]; LVT = label('OUTER GATES', .215, R_(LVX, BY + .262, 2.42), glow('lvt', (1, .93, .85), 2.5), LBK, .004)
for k in range(8): box('hz', (.1, .02, .1), R_(LVX - .7 + .2*k, BY + .262, .9), (orng2 if k % 2 == 0 else ink), 0, (0, .6, 0))
box('lslot', (.14, .03, .95), R_(LVX, BY + .262, 1.5), ink, .03); LEVER = empty('lever', R_(LVX, BY + .2, 1.5)); child(cyl('la', .05, .62, (0, .31, 0), hull, 16, (math.pi/2, 0, 0)), LEVER); child(box('lh', (.56, .13, .13), (0, .62, 0), mat('lvh', (.75, .02, .015), .25, coat=.8), .06, seg=5), LEVER); LVL = [label(w, .1, R_(LVX + .5, BY + .265, z), ink, LBK) for w, z in (('SHUT', 1.92), ('OPEN', 1.08))]
ALB = ball('alb', R_(LVX, BY + .3, 2.95), .16, LRED, (1, 1, 1), 3); cyl('albb', .2, .08, R_(LVX, BY + .26, 2.78), hull, 24)
box('sofa', (3.2, 1.0, .45), R_(4.9, BY + .85, .32), sofa, .12, seg=4); box('sofb', (3.2, .3, .7), R_(4.9, BY + .4, .75), sofa, .12, seg=4); [box('sofc', (1.0, .9, .16), R_(3.9 + k*1.0, BY + .9, .6), sofa, .07, seg=4) for k in range(3)]
for x, y in ((-6.3, 3.7), (6.3, 3.7), (-6.2, -3.9)):
    cyl('pt', .3, .5, R_(x, y, .25), panel, 32, r2=.38, bevel=.03)
    for k in range(13): a = k*2.4; lock(R_(x, y, .45), R_(x + .5*math.cos(a), y + .5*math.sin(a), 1.0 + .5*((k*7) % 5)/5), .09, plantm, None, (.1*math.cos(a), .1*math.sin(a), .25))
TSCOPE = empty('ts', R_(-5.2, 3.3, 0)); child(cyl('ta', .05, 1.3, (0, 0, .65), hull, 12), TSCOPE); child(cyl('tt', .14, .9, (0, .1, 1.4), panel, 24, (1.25, 0, 0), .11), TSCOPE); child(cyl('tr', .15, .06, (0, .5, 1.53), trim, 24, (1.25, 0, 0)), TSCOPE); child(cyl('tf', .35, .05, (0, 0, .03), hull, 24), TSCOPE)
# lamps
LW = area('lw', R_(0, 4.1, 3.9), 300, (.5, .8, 1), 5, R_(0, 0, 1.1)); LC = area('lc', R_(-2.4, -2.6, 4.4), 220, (1, .84, .66), 3, R_(0, .8, 1)); LC2 = area('lc2', R_(3.6, -2.2, 4.3), 120, (1, .84, .66), 3, R_(1.5, .5, 1)); LF = area('lf', R_(0, 0, 0), 30, (.95, .97, 1), 1.4, R_(0, 1, 1)); LAL = lamp_(R_(LVX, BY + .8, 2.9), 0, (1, .12, .04), .2); LSW = lamp_(R_(SWX - .3, BY + 1.6, 3.2), 0, (1, .8, .55), .8)
for l_ in (LW, LC, LC2, LF, LSW): l_.visible_glossy = False
# ---------------- props: the tuna sandwich, the tablet is TAB
bread = rough_(mat('bread', (.8, .52, .24), .7), (.68, .4, .16), (.88, .62, .32), 9, .3); crust = mat('crust', (.42, .2, .06), .6); tuna = rough_(mat('tuna', (.85, .5, .42), .6), (.75, .38, .3), (.95, .68, .58), 14, .5); lettuce = mat('lettuce', (.2, .6, .06), .45)
SAND = empty('sand'); SB = [child(box('b1', (.34, .3, .07), (0, 0, .085), bread, .03, seg=4), SAND), child(box('b2', (.34, .3, .07), (0, 0, -.085), bread, .03, seg=4), SAND), child(box('tu', (.34, .31, .07), (0, 0, .0), tuna, .025, seg=3), SAND)]
child(ball('fhd', (.24, 0, .0), .085, tuna, (1.3, .55, .8), 3), SAND); child(ball('fey', (.27, -.045, .025), .02, paper, sub=2), SAND); child(ball('fep', (.273, -.06, .025), .011, ink, sub=2), SAND); child(cyl('ftl', .1, .03, (-.24, 0, 0), tuna, 3, (math.pi/2, 0, 0)), SAND)      # the fish still has a face
for i in range(9): child(ball('let', (-.15 + .037*i, -.15, .045 + .012*math.sin(i*2)), .04, lettuce, (1, .6, .35), 2), SAND)
# ---------------- the creatures
begin('swarm'); CBODY = rough_(mat('cbody', (.03, .05, .12), .35, .1, coat=.5), (.018, .03, .085), (.05, .085, .19), .9, .1); COLS = [(.06, .42, 1), (.5, .14, 1), (.06, .9, .95)]; CG = [[glow('cg%d_%d' % (c, g), COLS[c], 4) for g in range(3)] for c in range(3)]; NPH = 6
def surf(grid, gl, closed=False):
    """rows of points -> mesh pieces; gl(i, j) says which cells glow"""
    v = [p for r in grid for p in r]; n = len(grid[0]); f, mi = [], []
    for i in range(len(grid) - 1):
        for j in range(n if closed else n - 1): a, b = i*n + j, i*n + (j+1) % n; f.append((a, b, b + n, a + n)); mi.append(1 if gl(i, j) else 0)
    return v, f, mi
def join(parts, mats):
    v, f, mi = [], [], []
    for a, b, c in parts: k = len(v); v += a; f += [tuple(q + k for q in p) for p in b]; mi += c
    me = bpy.data.meshes.new('cr'); me.from_pydata(v, [], f); me.update(); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index', mi); me.polygons.foreach_set('use_smooth', [True]*len(f)); return me
def ray(ph):        # a giant glider: nose along +y, wings along x
    P = []
    for side in (1, -1):
        g = []
        for i in range(19):
            s = (i/18*2 - 1); q = abs(s); L = .62*(1 - q**1.7)**.8 + .02; y0 = .34 - .42*q**1.25; z = .26*q**1.5*math.sin(ph - q*1.5); g.append([(s*.95, y0 - L*c + .0*q, z + side*.085*(1 - q)**.7*math.sin(math.pi*min(1, c*.96 + .03))**.7) for c in [k/8 for k in range(9)]])
        P.append(surf(g, lambda i, j: j == 0 or (j in (3, 5) and i % 3 == 1) or (i in (4, 13) and j < 6)))
    P.append(surf([[(.012*math.cos(a)*(1 - u*.8) + .05*math.sin(ph - u*5)*u, -.28 - .75*u, .012*math.sin(a)*(1 - u*.8)) for a in (0, 1.57, 3.14, 4.71)] for u in [k/9 for k in range(10)]], lambda i, j: i % 2 == 0, True)); return P
def bell(ph):       # a drifting bell with long ribbons
    k = 1 + .14*math.sin(ph); g = [[(.34*math.sin(b)*math.cos(a)*(k if b > .6 else 1)*(1 + .05*math.cos(6*a)), .36*math.cos(b)/k**.5, .34*math.sin(b)*math.sin(a)*(k if b > .6 else 1)*(1 + .05*math.cos(6*a))) for a in [i/18*math.tau for i in range(18)]] for b in [.05 + i/8*1.75 for i in range(9)]]; P = [surf(g, lambda i, j: i == 7 or (j % 3 == 0 and i > 1), True)]
    for r in range(7):
        a = r/7*math.tau; L = .9 + .35*math.sin(r*2.1); c, s = math.cos(a), math.sin(a); rw = []
        for i in range(12): u = i/11; w = .03*(1 - u*.7); o = .24*(1 - .35*u) + .05*math.sin(ph*1 - u*6 + r)*u; rw.append([(c*o - s*w, -.06 - L*u, s*o + c*w), (c*o + s*w, -.06 - L*u, s*o - c*w)])
        P.append(surf(rw, lambda i, j, r=r: r % 2 == 0 or i % 3 == 0))
    return P
def worm(ph):       # a long ribbon serpent with a lantern head
    g = []
    for i in range(27): u = i/26; w = (.085*min(1, (u + .03)*9)*(1 - .93*u**1.6)); x = .16*math.sin(ph - u*7)*u**.7; g.append([(x + w*math.cos(a)*.8, .55 - 1.5*u, w*math.sin(a)*(1.9 if math.sin(a) > .5 else 1)) for a in [k/8*math.tau for k in range(8)]])
    P = [surf(g, lambda i, j: (i % 3 == 1 and j in (0, 3, 7, 4)) or i == 0, True)]
    for sd in (-1, 1): P.append(surf([[(sd*(.07 + .3*math.sin(math.pi*c)*k + 0), .42 - .34*c - .06*k, .04*k*math.sin(ph) + .0) for k in (0, .5, 1)] for c in [q/6 for q in range(7)]], lambda i, j: j == 1))
    return P
MESH = {(s, c, g, p): join(fn(p/NPH*math.tau), [CBODY, CG[c][g]]) for s, fn in enumerate((ray, bell, worm)) for c in range(3) for g in range(3) for p in range(NPH)}
rs = random.Random(21); SW = []; NRING, NCAN = 620, 900
for i in range(NRING + NCAN):
    sp = 0 if i % 20 < 11 else 1 if i % 20 < 16 else 2; c = rs.choice((0, 0, 1, 2)); g = rs.randrange(3); o = link(bpy.data.objects.new('cr', MESH[(sp, c, g, 0)])); o.visible_shadow = False
    big = rs.random()**3; SW.append(dict(o=o, sp=sp, c=c, g=g, ph=rs.random()*NPH, size=(20 + 46*big)*(1, .85, 1.25)[sp], ring=i < NRING, a=rs.random()*math.tau, r=360 + 640*rs.random()**.8, h=rs.uniform(-1, 1), x=rs.uniform(-900, 900), y=rs.uniform(-560, 760), z=rs.uniform(0, 1)**1.2, d=rs.random()))
def sym_points():
    """Pelagia's system sign: a ring, two closed gates, a bar between them"""
    P = [(math.cos(i/120*math.tau), math.sin(i/120*math.tau), 0) for i in range(120)]
    for sd in (-1, 1): P += [(sd*(.12 + .56*math.sin(math.pi*i/44)), -.62 + 1.24*i/44, 1) for i in range(45)]
    P += [(0, -.74 + 1.48*i/34, 2) for i in range(35)]; P += [(math.cos(a)*1.2, math.sin(a)*1.2, 1) for q in range(4) for a in [q*math.pi/2 + math.pi/4 + (k - 3)*.045 for k in range(7)]]; return P
SYM = sym_points(); SYMI = random.Random(2).sample([i for i, w in enumerate(SW) if w['sp'] != 1], len(SYM)); SYMO = {i: p for i, p in zip(SYMI, SYM)}; SC, SR = Vector((0, 170, 348)), 158
def flow(T_, w):
    """where a creature is after T_ seconds of travelling; yaw it swims along"""
    if w['ring']: a = w['a'] - T_*.05; r = w['r']; z = 150 + (r - 360)*.42 + 70*w['h'] + 14*math.sin(T_*.6 + w['a']*3); p = Vector((r*1.15*math.cos(a), 60 + r*math.sin(a), z)); yaw = a + math.pi
    else: x = (w['x'] + 30*T_ + 900) % 1800 - 900; p = Vector((x, w['y'] + 40*math.sin(x*.004 + 1), 262 + 250*w['z'] + 26*math.sin(x*.006 + w['y']*.01))); yaw = -math.pi/2
    d = p - RM; h = math.hypot(d.x, d.y)
    if h < 130 and p.z < RM.z + 190: p.z = RM.z + 190 + 40*w['d']
    if h > 130 and d.y < 0 and d.y > -500 and p.z < RM.z + 90: p.z += 100
    return p, yaw
def swarm(t, trav, stop=0.0, turn=0.0, sym=0.0, glow_=1.0, sync=0.0, look=RM, dim=1.0, show_=True):
    """trav = how long they have travelled; turn 0..1 they all face the tower; sym 0..1 they form the sign"""
    for c in range(3):
        for g in range(3): q = .62 + .38*math.sin(t*1.7 + g*2.1 + c); s_ = .5 + .5*math.sin(t*math.tau*.62); power(CG[c][g], glow_*dim*(6.5*(q*(1 - sync) + (.28 + .95*s_**2)*sync)))
    for i, w in enumerate(SW):
        p, yaw = flow(trav, w); k = smooth(w['d']*.55, w['d']*.55 + .45, turn); pitch = 0
        if i in SYMO and sym > 0: x, z, _ = SYMO[i]; e = smooth(.35*w['d'], .65 + .35*w['d'], sym); p = p.lerp(SC + Vector((x*SR, 0, z*SR)), e)
        elif sym > 0: d = Vector((p.x, 0, p.z)) - Vector((SC.x, 0, SC.z)); p += Vector((d.x, 0, max(d.z, -20))).normalized()*smooth(0, 1, sym)*max(0, 290 - d.length)*(1 if abs(p.y - SC.y) < 2000 else 0)
        if k > 0: d = look - p; y2 = math.atan2(-d.x, d.y); dy = (y2 - yaw + math.pi) % math.tau - math.pi; yaw += dy*k; pitch = math.atan2(d.z, math.hypot(d.x, d.y))*k
        o = w['o']; o.location = p; o.rotation_euler = (pitch, .25*math.sin(t*.8 + w['a'])*(1 - .7*stop), yaw); ss = w['size']*(1 if not (sym > 0) else (1 if i not in SYMO else 1 + (24/w['size'] - 1)*smooth(0, .8, sym))); o.scale = (ss,)*3
        o.data = MESH[(w['sp'], w['c'], w['g'], int(w['ph'] + t*(1.5 if w['sp'] == 0 else 2.2)*(1 - .6*stop)*NPH/3.2) % NPH)]; o.hide_render = not show_ or (p - CAM.location).length < w['size']*1.6
# ---------------- the Elder: the biggest one, old, clever, a little scary
begin('elder'); EB = rough_(mat('ebody', (.03, .055, .13), .42, .05, coat=.45), (.015, .028, .075), (.055, .1, .21), .12, .5); EG = glow('eglow', (.1, .75, 1), 3); EG2 = glow('eglow2', (.55, .25, 1), 3); EEY = glow('eeye', (.75, .97, 1), 2.6); EEI = glow('eeyi', (.05, .55, .9), 2.0); EL = empty('EL')
EP = [(34, .02, .02), (33, .3, .32), (30, .56, .6), (24, .8, .86), (15, .97, 1), (2, 1, 1), (-14, .9, .9), (-34, .7, .72), (-58, .48, .52), (-84, .3, .34), (-112, .16, .2), (-138, .07, .1), (-150, .02, .04)]; WE, HE = 29, 21; rows = []
for a in range(len(EP)*4 - 3):
    i, q = divmod(a, 4); q /= 4; A_0, A_1 = EP[i], EP[min(i + 1, len(EP) - 1)]; y, w, h = (A_0[k] + (A_1[k] - A_0[k])*q for k in range(3)); rows.append([(w*WE*abs(math.cos(b))**.85*(1 if math.cos(b) > 0 else -1), y, h*HE*math.sin(b)*(1 if math.sin(b) > 0 else .8)) for b in [k/40*math.tau for k in range(40)]])
v, f, mi = surf(rows, lambda i, j: False, True); EBO = child(mesh('ebo', v, f, EB, True), EL); EBASE = [q.co.copy() for q in EBO.data.vertices]
def skin_at(x, z):   # the front surface of his head
    best = min((abs(p[0] - x) + abs(p[2] - z), -p[1]) for r in rows[:22] for p in r); return -best[1]
def strip(pts, w, m, par=EL):
    v, f = [], []
    for i, p in enumerate(pts): p = Vector(p); d = (Vector(pts[min(i+1, len(pts)-1)]) - Vector(pts[max(0, i-1)])).normalized(); s = d.cross(Vector((0, 1, 0))).normalized()*w; v += [p - s + Vector((0, -1.2, 0)), p - s*.5 + Vector((0, .9, 0)), p + s*.5 + Vector((0, .9, 0)), p + s + Vector((0, -1.2, 0))]
    f = [(i*4 + j, i*4 + j + 1, i*4 + 5 + j, i*4 + 4 + j) for i in range(len(pts) - 1) for j in range(3)]; return child(mesh('st', v, f, m, True), par)
on = lambda x, z: (x, skin_at(x, z), z)
for sd in (-1, 1):
    strip([on(sd*(3 + 20*u), 12 + 5*math.sin(math.pi*u*.8) - 4*u) for u in [k/14 for k in range(15)]], .55, EG); strip([on(sd*(24 - 3*u), 6 - 16*u) for u in [k/9 for k in range(10)]], .5, EG2); strip([on(sd*(1.5 + 15*u), -9.5 + 2.2*u*u) for u in [k/12 for k in range(13)]], .42, EG)     # brows, cheeks, a quiet mouth
    for k in range(9): child(ball('es', (sd*(WE*(.985 - .012*k*k*.35)), 4 - 9*k, 1.5 + 3*math.sin(k)), 1.1 - .05*k, (EG, EG2)[k % 2], sub=2), EL)
for r_, m in ((4.6, EG), (2.2, EG2)): strip([on(r_*math.sin(a), 13.3 + r_*.62*math.cos(a)) for a in [k/24*math.tau for k in range(25)]], .4, m)
EYES, ELID = [], []
for sd in (-1, 1):
    x, z = sd*13.5, 2.5; e = child(empty('ee', (x, skin_at(x, z) - 1.6, z)), EL); e.rotation_euler = (0, 0, -sd*.18); child(ball('er', (0, -.6, 0), 6.5, EB, (1, .6, 1), 4), e); child(ball('ew', (0, .7, 0), 5.5, EEY, (1, .6, 1), 4), e); p = child(empty('ep'), e); child(ball('ei', (0, 2.3, 0), 3.3, EEI, (1, .6, 1), 4), p); child(ball('ek', (0, 3.2, 0), 2.15, ink, (1, .6, 1), 4), p); child(ball('eg', (-.9, 4.35, 1.0), .6, whitel, (1, .5, 1), 2), p); L = child(empty('lid', (0, .9, 0)), e); hb = ball('lb', (0, 0, 0), 6.1, EB, (1, .66, 1), 4); bm = bmesh.new(); bm.from_mesh(hb.data); bmesh.ops.delete(bm, geom=[q for q in bm.verts if q.co.z < -.2], context='VERTS'); bm.to_mesh(hb.data); bm.free(); child(hb, L); EYES.append(p); ELID.append(L)
EW = []
for sd in (-1, 1):
    e = child(empty('ew', (sd*24, 2, -6)), EL); g = [[(sd*62*s, 9 - 40*s**1.3 - (26*(1 - s**1.6) + 2)*c + 8, 1.6*(1 - s)*math.sin(math.pi*c)*q) for c in [k/6 for k in range(7)]] for q in (1,) for s in [k/12 for k in range(13)]]; v, f, mi = surf(g, lambda i, j: j == 0); o = child(mesh('wg', v, f, EB, True), e); o.data.materials.append(EG); o.data.polygons.foreach_set('material_index', mi); EW.append((e, sd, o, [q.co.copy() for q in o.data.vertices]))
BARB = []
for k in range(8): x = -14 + 4*k; o = child(mesh('ba', [(x + d, 25 - abs(x)*.25, -13 - 2.7*i) for i in range(13) for d in (-.42, .42)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(12)], EB, True), EL); tip = child(ball('bt', (x, 25, -46), 1.15, (EG, EG2)[k % 2], sub=2), EL); BARB.append((o, tip, x, [q.co.copy() for q in o.data.vertices], k))
LEL = lamp_((0, 0, 0), 0, (.35, .85, 1), 6)
def elder(loc, yaw, t, pitch=0.0, look=(0, 0), lid=.12, glow_=1.0, face=1.0):
    """look moves the pupils, lid 0 open .. 1 shut"""
    EL.location = loc; EL.rotation_euler = (pitch, 0, yaw); EBO.data.vertices.foreach_set('co', [c for b in EBASE for c in (b.x + (.0025*(min(0, b.y))**2*.3)*math.sin(t*.9 + b.y*.03), b.y, b.z)]); EBO.data.update()
    for e, sd, o, B in EW: o.data.vertices.foreach_set('co', [c for b in B for c in (b.x, b.y, b.z + 15*(abs(b.x)/62)**1.5*math.sin(t*1.1 - abs(b.x)*.022))]); o.data.update()
    for o, tip, x, B, k in BARB: fn = lambda u: 5*u*math.sin(t*1.3 - u*3 + k); o.data.vertices.foreach_set('co', [c for b in B for c in (b.x + fn((-13 - b.z)/33), b.y + 3*math.sin(t + k)*((-13 - b.z)/33), b.z)]); o.data.update(); tip.location = (x + fn(1), 25 - abs(x)*.25 + 3*math.sin(t + k), -46)
    for p, L in zip(EYES, ELID): p.location = (look[0]*2.0, 0, look[1]*2.0); L.rotation_euler = (.75 - 1.5*lid, 0, 0)
    power(EG, 3.4*glow_); power(EG2, 3.2*glow_); power(EEY, 2.3*face); power(EEI, 1.8*face)
CUR[0] = ALWAYS
