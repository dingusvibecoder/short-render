src = open('common.py', encoding='utf8').read()
a_, b_ = src.index('# ---------------- the man'), src.index('def ball(name')
exec(src[:a_] + "\nMAN=[]\nX, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)\n" + src[b_:])
S.render.film_transparent = False
try: S.view_settings.view_transform = 'Khronos PBR Neutral'; S.view_settings.look = 'None'
except Exception as e_: print('view', e_)
S.view_settings.exposure = .08
_shoot = shoot
def shoot(cp, tg, mm=50, fs=4.0, shake=0.0, t=0.0, focus=None): _shoot(cp, tg, mm*.74, fs*.8, shake, t, focus)
# ================= materials
def rough_(m, c1, c2, sc, b=.3): return noisy(m, c1, c2, sc, 8, .4, bump=b)
stone = [rough_(mat('st%d' % i, c, .62, coat=.12), tuple(q*.72 for q in c), tuple(q*1.2 for q in c), 5, .35) for i, c in enumerate([(.16, .15, .2), (.2, .18, .22), (.13, .13, .19), (.22, .19, .2)])]
slab = [rough_(mat('sl%d' % i, c, .2, coat=.55), tuple(q*.7 for q in c), tuple(q*1.15 for q in c), 3, .12) for i, c in enumerate([(.12, .1, .15), (.15, .12, .16), (.1, .09, .14)])]
wood = rough_(mat('wd', (.2, .09, .035), .5, coat=.15), (.11, .045, .018), (.27, .13, .05), 7, .4); wood2 = rough_(mat('wd2', (.3, .15, .06), .5), (.2, .09, .035), (.38, .2, .08), 9, .3)
iron = rough_(mat('iron', (.07, .07, .085), .36, .9), (.045, .045, .055), (.11, .11, .13), 12, .15)
goldm = rough_(mat('goldm', (.95, .6, .14), .2, 1.0), (.8, .46, .09), (1, .7, .2), 9, .06); steel = rough_(mat('steel', (.42, .44, .5), .27, .95), (.3, .32, .37), (.55, .57, .62), 9, .15)
skin = mat('skin', (.95, .66, .42), .5, sheen=.2); skin2 = mat('skin2', (.9, .56, .36), .5); beanie = rough_(mat('beanie', (.95, .6, .03), .85, sheen=.6), (.85, .5, .02), (1, .68, .05), 60, .5)
orange = rough_(mat('orng', (.85, .2, .015), .75), (.8, .18, .012), (.88, .215, .018), 45, .22); jeans = rough_(mat('jeans', (.05, .09, .22), .8), (.035, .065, .18), (.045, .08, .21), 60, .25)
redv = rough_(mat('redv', (.5, .012, .025), .7), (.42, .009, .018), (.5, .012, .024), 45, .2); carpet = rough_(mat('carp', (.25, .006, .03), .92), (.17, .004, .022), (.24, .007, .03), 30, .4); fur = rough_(mat('fur', (.9, .87, .8), .95, sheen=.8), (.8, .76, .7), (.97, .95, .9), 40, .9)
beard = rough_(mat('beard', (.32, .3, .3), .8, sheen=.4), (.22, .2, .2), (.45, .43, .42), 25, .7); pj = rough_(mat('pj', (.16, .4, .8), .8), (.15, .38, .77), (.18, .43, .83), 45, .2); pjs = mat('pjs', (.92, .94, 1), .8)
eyew = mat('eyew', (.96, .96, .98), .22, coat=.8, emit=(1, 1, 1), strength=.06); ink = mat('ink', (.014, .01, .018), .4); bluei = mat('bluei', (.03, .3, .75), .2, coat=1, emit=(.03, .3, .75), strength=.25); browni = mat('browni', (.28, .11, .03), .2, coat=1, emit=(.28, .11, .03), strength=.25); greeni = mat('greeni', (.05, .5, .2), .2, coat=1, emit=(.05, .5, .2), strength=.25)
glint = mat('glint', (1, 1, 1), .2, emit=(1, 1, 1), strength=1.6); mouthm = mat('mouthm', (.18, .01, .02), .5); tongue = mat('tong', (.85, .2, .22), .4); tooth = mat('tooth', (.93, .9, .78), .3, coat=.5)
soupm = mat('soup', (.85, .28, .03), .12, coat=1, emit=(.85, .25, .02), strength=.35); ruby = mat('ruby', (.7, .01, .03), .06, coat=1, emit=(.7, .01, .03), strength=.3)
scale = rough_(mat('scale', (.05, .25, .22), .38, coat=.4), (.02, .12, .12), (.07, .36, .28), 3, .2); belly = rough_(mat('belly', (.72, .58, .3), .5, coat=.2), (.6, .46, .22), (.82, .68, .38), 5, .25); horn = rough_(mat('horn', (.1, .08, .08), .3, coat=.5), (.05, .04, .04), (.25, .2, .16), 6, .3)
def scaly(m, sc=5.5, st=.5):
    nt = m.node_tree; p = nt.nodes['Principled BSDF']; tc = nt.nodes.new('ShaderNodeTexCoord'); v = nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = sc; b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = st; b.inputs['Distance'].default_value = .05; b.invert = True
    nt.links.new(tc.outputs['Object'], v.inputs['Vector']); nt.links.new(v.outputs['Distance'], b.inputs['Height']); nt.links.new(b.outputs['Normal'], p.inputs['Normal'])
scaly(scale)
grass = rough_(mat('grass', (.08, .22, .03), .9, sheen=.3), (.05, .15, .02), (.13, .3, .05), 6, .6); plaster = rough_(mat('plas', (.75, .66, .5), .85), (.66, .57, .42), (.82, .74, .58), 4, .3); thatch = rough_(mat('thatch', (.45, .28, .09), .95), (.3, .18, .05), (.6, .4, .15), 16, .9)
warmw = mat('warmw', (1, .6, .2), .4, emit=(1, .55, .16), strength=5); blackv = mat('blackv', (.003, .002, .006), 1); roofm = rough_(mat('roofm', (.34, .05, .05), .6), (.24, .03, .03), (.42, .08, .07), 7, .5)
moon = mat('moon', (.3, .45, .9), .5, emit=(.3, .48, 1), strength=2.2)
# ================= bricks as real blocks
def blocks(name, items, mats, bev=.03):
    """items: (size, loc, rotz)"""
    bm = bmesh.new()
    for sz, lo, rz in items:
        t_ = bmesh.ops.create_cube(bm, size=1); vs = t_['verts']; M = Matrix.Translation(lo) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Diagonal((*sz, 1)); mi = rnd.randrange(len(mats)); bmesh.ops.transform(bm, matrix=M, verts=vs)
        for f_ in {f_ for v_ in vs for f_ in v_.link_faces}: f_.material_index = mi
    bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bev, segments=2, affect='EDGES', profile=.5)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    try: me.set_sharp_from_angle(angle=.9)
    except Exception: pass
    return link(bpy.data.objects.new(name, me))
def wall_(name, x0, x1, z0, z1, place, hole=None, bw=.72, bh=.36, dep=.4, ragged=0):
    it = []; r = 0; z = z0
    while z < z1 - .01:
        x = x0 - (bw/2 if r % 2 else 0)
        while x < x1:
            a, b = max(x, x0), min(x + bw, x1); cx = (a + b)/2; cz = z + bh/2
            if b - a > .12 and not (hole and hole(cx, cz)) and not (ragged and cz > z1 - ragged*(.5 + .5*math.sin(cx*1.7 + 1)) ):
                p, rz = place(cx, rnd.uniform(-.035, .035), cz); it.append(((b - a - .025, dep, bh - .025), p, rz))
            x += bw
        z += bh; r += 1
    return blocks(name, it, stone)
# ================= the cast
def flat(name, pts, m, par, loc=(0, 0, 0), th=.006):
    n = len(pts); v = [(x, 0, z) for x, z in pts] + [(x, th, z) for x, z in pts]
    f = [tuple(range(n))[::-1], tuple(range(n, 2*n))] + [(i, (i+1) % n, n + (i+1) % n, n + i) for i in range(n)]
    o = mesh(name, v, f, m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.location = loc; return child(o, par)
def oval(w, h, n=28): return [(w*math.cos(i/n*math.tau), h*math.sin(i/n*math.tau)) for i in range(n)]
def stroke(fn, w, n=14):
    P_ = [fn(i/(n-1)) for i in range(n)]; up = []; dn = []
    for i, (x, z) in enumerate(P_):
        a, b = P_[max(0, i-1)], P_[min(n-1, i+1)]; d = math.atan2(b[1]-a[1], b[0]-a[0]); q = w*(.45 + .55*math.sin(math.pi*i/(n-1))); up.append((x - q*math.sin(d), z + q*math.cos(d))); dn.append((x + q*math.sin(d), z - q*math.cos(d)))
    return up + dn[::-1]
class Guy:
    def __init__(s, skinm, torso, arm_, leg, iris, k=1.0):
        s.k = k; s.root = empty('root'); s.root.scale = (k, k, k); s.hip = child(empty('hip', (0, 0, .62)), s.root); s.all = []
        A = lambda o, p: (child(o, p), s.all.append(o))[0]; s.A = A
        A(box('tor', (.62, .33, .64), (0, 0, .32), torso, .045, seg=3), s.hip); s.neck = child(empty('nk', (0, 0, .64)), s.hip)
        s.headb = A(box('head', (.56, .5, .5), (0, 0, .27), skinm, .15, seg=6), s.neck)
        s.sh = {}; s.hand = {}; s.leg = {}
        for q, sd in (('r', -1), ('l', 1)):
            e = child(empty('sh', (sd*.455, 0, .56)), s.hip); s.sh[q] = e
            A(box('arm', (.27, .31, .5), (0, 0, -.17), arm_, .05, seg=3), e); A(box('hnd', (.265, .3, .2), (0, 0, -.5), skinm, .06, seg=3), e); s.hand[q] = child(empty('hd', (0, 0, -.58)), e)
            l = child(empty('lg', (sd*.16, 0, .0)), s.hip); s.leg[q] = l; A(box('leg', (.3, .32, .6), (0, 0, -.31), leg, .045, seg=3), l)
        F = child(empty('face', (0, -.252, .27)), s.neck); s.face = F; s.eye = []; s.brow = []; s.lid = []
        for sd in (-1, 1):
            e = child(empty('ey', (sd*.118, 0, .0)), F); A(flat('w', oval(.072, .092), eyew, e), e); ir = child(empty('ir', (0, -.007, -.008)), e)
            A(flat('i', oval(.052, .072), iris, ir), ir); A(flat('p', oval(.027, .04), ink, ir, (0, -.006, .004)), ir); A(flat('g', oval(.017, .021), glint, ir, (-.018, -.012, .03)), ir); A(flat('g2', oval(.008, .01), glint, ir, (.02, -.012, -.03)), ir)
            A(flat('lash', stroke(lambda u, sd=sd: (-.088 + .176*u, .062 + .045*math.sin(math.pi*u)), .017), ink, e, (0, -.022, 0)), e)
            c_ = A(flat('cl', stroke(lambda u: (-.08 + .16*u, -.03*math.sin(math.pi*u)), .012), ink, F, (sd*.118, -.004, -.02)), F)
            b = child(empty('br', (sd*.12, -.012, .145)), F); A(flat('b', stroke(lambda u, sd=sd: (-.085 + .17*u, .018*math.sin(math.pi*u)), .016), ink, b), b); s.eye.append((e, ir)); s.lid.append(c_); s.brow.append(b)
        s.mouth = {}
        for nm, pts, m in (('smile', stroke(lambda u: (-.075 + .15*u, -.04*math.sin(math.pi*u)), .011), ink), ('frown', stroke(lambda u: (-.065 + .13*u, .034*math.sin(math.pi*u)), .011), ink), ('flat', stroke(lambda u: (-.05 + .1*u, 0), .01), ink), ('open', oval(.06, .062), mouthm)):
            s.mouth[nm] = A(flat(nm, pts, m, F, (0, -.006, -.145)), F)
        s.tg = A(flat('tg', oval(.04, .024), tongue, F, (0, -.012, -.178)), F); s.extra = []
    def put(s, loc, yaw=0, lean=0, la=(0, .06), ra=(0, .06), ll=0, rl=0, head=(0, 0, 0), eyes=1.0, look=(0, 0), brow=0.0, bh=0.0, mouth='flat', talk=None, drop=0.0, roll=0.0, pup=1.0):
        """arms: (lift forward, out) ; legs: lift forward ; brow + = angry, - = worried"""
        s.show(True); s.root.location = loc; s.root.rotation_euler = (0, 0, yaw); s.hip.location = (0, 0, .62 - drop); s.hip.rotation_euler = (lean, roll, 0)
        s.sh['l'].rotation_euler = (-la[0], -la[1], 0); s.sh['r'].rotation_euler = (-ra[0], ra[1], 0); s.leg['l'].rotation_euler = (-ll, 0, 0); s.leg['r'].rotation_euler = (-rl, 0, 0); s.neck.rotation_euler = head
        for (e, ir), c_, b, sd in zip(s.eye, s.lid, s.brow, (-1, 1)):
            e.scale = (1, 1, max(.02, eyes)); hid = eyes < .12
            for o in e.children_recursive: o.hide_render = hid
            c_.hide_render = not hid; ir.location = (look[0]*.022, -.007, -.008 + look[1]*.022); ir.scale = (pup, 1, pup); b.rotation_euler = (0, sd*-brow*-1, 0); b.location.z = .145 + bh - abs(brow)*.02
        if talk is not None: mouth = 'open'
        for k_, o in s.mouth.items(): o.hide_render = k_ != mouth
        s.tg.hide_render = mouth != 'open'; q = .35 + .9*(talk if talk is not None else .8); s.mouth['open'].scale = (1 + .1*q, 1, q); s.tg.location.z = -.145 - .034*q; s.tg.scale = (1, 1, q)
    def show(s, v):
        for o in s.root.children_recursive:
            if o.type in ('MESH', 'FONT'): o.hide_render = not v
def crown(par, z, r=.27):
    its = [torus('cr', r, .03, (0, 0, z), goldm, seg=40), torus('cr', r*1.03, .02, (0, 0, z + .11), goldm, seg=40), cyl('cb', r*.99, .12, (0, 0, z + .055), goldm, 40)]
    for i in range(8):
        a = i/8*math.tau + math.pi/8*0 - math.pi/2; hh = .19 if i % 2 == 0 else .12; its += [cyl('sp', .065, hh, (r*.97*math.cos(a), r*.97*math.sin(a), z + .11 + hh/2), goldm, 4, r2=.012, rot=(0, 0, a)), ball('bb', (r*.97*math.cos(a), r*.97*math.sin(a), z + .12 + hh), .026, goldm, sub=2)]
        if i % 2 == 0: its.append(ball('ru', (r*1.03*math.cos(a), r*1.03*math.sin(a), z + .055), .034, ruby, (1, 1, 1.2), 3))
    for o in its: child(o, par)
    return its
# Leo
LEO = Guy(skin, orange, orange, jeans, bluei)
child(box('bn', (.6, .545, .34), (0, .005, .47), beanie, .165, seg=7), LEO.neck); child(box('bn2', (.63, .575, .13), (0, .003, .375), beanie, .05, seg=4), LEO.neck); child(ball('pom', (0, 0, .68), .075, beanie, sub=3), LEO.neck)
for i in range(11): child(box('rib', (.016, .585, .115), (-.25 + .05*i, .003, .375), beanie, .007), LEO.neck)
child(box('belt', (.635, .345, .07), (0, 0, .05), wood, .02), LEO.hip); child(box('bk', (.1, .36, .08), (0, 0, .05), goldm, .015), LEO.hip)
# the king, robe and pajamas
def royal(body_, pj_=False):
    g = Guy(skin2, body_, body_, body_, browni); crown(g.neck, .47)
    child(box('bd', (.5, .15, .25), (0, -.2, .05), beard, .07, seg=5), g.neck); child(box('bd2', (.34, .13, .2), (0, -.2, -.1), beard, .06, seg=5), g.neck)
    for sd in (-1, 1): child(box('ms', (.19, .09, .075), (sd*.085, -.275, .165), beard, .035, (0, sd*.3, 0), 4), g.neck); child(box('hs', (.07, .36, .3), (sd*.28, .04, .28), beard, .03, seg=4), g.neck)
    child(box('hb', (.5, .12, .45), (0, .23, .22), beard, .05, seg=4), g.neck)
    for k_, o in g.mouth.items(): o.location.z = -.2; o.location.y = -.082
    g.tg.location.y = -.09; g.ty = True
    if pj_:
        for i in range(5): child(box('stp', (.03, .345, .65), (-.24 + .12*i, 0, .32), pjs, .01), g.hip)
        for q in 'lr':
            for x in (-.08, .0, .08): child(box('stp', (.022, .325, .5), (x, 0, -.17), pjs, .01), g.sh[q]); child(box('stp', (.022, .335, .6), (x, 0, -.31), pjs, .01), g.leg[q])
    else:
        child(torus('fc', .3, .1, (0, 0, .6), fur, sq=(1.15, .72, .8)), g.hip); child(box('cape', (.8, .07, 1.15), (0, .24, .02), redv, .03, (-.07, 0, 0), 3), g.hip); child(box('cf', (.86, .1, .12), (0, .285, -.55), fur, .045, seg=4), g.hip)
        child(box('fr', (.12, .03, .62), (0, -.17, .3), fur, .012), g.hip); child(box('belt', (.64, .35, .07), (0, 0, .06), goldm, .02), g.hip)
        for q in 'lr': child(box('cuff', (.31, .35, .1), (0, 0, -.38), fur, .04, seg=4), g.sh[q])
    return g
KING = royal(redv); KPJ = royal(pj, True)
# Sir Brock
BRO = Guy(skin2, goldm, steel, steel, greeni, 1.32)
child(box('hm', (.63, .57, .3), (0, .01, .5), steel, .13, seg=6), BRO.neck); child(box('hm2', (.65, .59, .07), (0, .01, .41), goldm, .02), BRO.neck); child(box('nose', (.06, .05, .2), (0, -.285, .33), goldm, .015), BRO.neck)
for sd in (-1, 1):
    child(box('hs', (.07, .5, .36), (sd*.3, .03, .3), steel, .03), BRO.neck); child(cyl('hn', .07, .4, (sd*.4, 0, .68), horn, 20, (0, sd*.6, 0), .01), BRO.neck)
for i in range(7): child(box('pl', (.09, .17, .24 - .015*i), (0, -.2 + .08*i, .72 - .012*i*i*.6), redv, .035, (-.25 - .1*i*0, 0, 0)), BRO.neck)
for q, sd in (('r', -1), ('l', 1)):
    child(ball('pd', (sd*.03, 0, .1), .25, goldm, (.95, .95, .8), 4), BRO.sh[q]); child(torus('pr', .235, .025, (sd*.03, 0, .02), steel, sq=(.95, .95, 1)), BRO.sh[q])
    for a in (-.5, .2, .9): child(cyl('sp', .045, .17, (sd*(.1 + .12*a), -.0, .32 - .09*a), steel, 14, (0, sd*(.3 + .5*a), 0), .003), BRO.sh[q])
    child(box('gt', (.31, .35, .16), (0, 0, -.42), goldm, .04), BRO.sh[q]); child(ball('kn', (0, -.13, -.28), .11, goldm, sub=3), BRO.leg[q])
child(box('pt', (.66, .36, .1), (0, 0, .04), wood, .02), BRO.hip); child(flat('em', [(-.11, 0), (0, .15), (.11, 0), (0, -.15)], ruby, BRO.hip, (0, -.185, .38), .03), BRO.hip); child(box('cp', (.8, .05, 1.1), (0, .23, .02), redv, .02, (-.08, 0, 0)), BRO.hip)
# ================= props
def lathe(name, prof, m, loc, n=40):
    v, f = [], []
    for r, z in prof: v += [(r*math.cos(i/n*math.tau), r*math.sin(i/n*math.tau), z) for i in range(n)]
    for j in range(len(prof)-1): f += [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for i in range(n)]
    o = mesh(name, v, f, m, True); o.location = loc; return o
BOWL = empty('bowl'); child(lathe('bw', [(.001, .0), (.14, .0), (.15, .02), (.27, .12), (.33, .25), (.35, .26), (.34, .24), (.27, .13), (.12, .04), (.001, .035)], wood2, (0, 0, 0)), BOWL); SP_ = child(cyl('sf', .315, .01, (0, 0, .215), soupm, 40), BOWL)
CHUNK = [child(ball('ch', (.2*math.cos(i*2.4)*(.4 + .1*(i % 5)), .2*math.sin(i*2.4)*(.4 + .1*(i % 5))*1.1, .225), .035, (ruby, leaf, tooth)[i % 3], (1, 1, .6), 2), BOWL) for i in range(9)]
steamm = mat('steam', (1, 1, 1), 1, emit=(1, .9, .8), strength=.5); SPOON = empty('spoon'); child(cyl('sh', .022, .5, (0, 0, .1), wood2, 14, bevel=.006), SPOON); child(ball('so', (0, 0, -.2), .085, wood2, (1, .45, 1.3), 3), SPOON)
SWORD = empty('sword'); child(box('bl', (.1, .025, .95), (0, 0, .62), steel, .012), SWORD); child(box('gd', (.34, .07, .06), (0, 0, .13), goldm, .02), SWORD); child(cyl('gp', .03, .22, (0, 0, 0), wood, 14), SWORD); child(ball('pm', (0, 0, -.13), .05, goldm, sub=3), SWORD)
HELM = empty('helm'); child(box('h1', (.6, .54, .36), (0, 0, .18), steel, .14, seg=6), HELM); child(box('h2', (.64, .58, .06), (0, 0, .03), goldm, .02), HELM); child(box('h3', (.05, .5, .1), (0, 0, .38), redv, .02), HELM)
CHAIR = empty('chair'); child(box('se', (.75, .6, .08), (0, 0, .5), wood2, .02), CHAIR); child(box('ba', (.75, .08, .5), (0, .3, 1.0), wood2, .02), CHAIR)
for x in (-.32, .32):
    for y in (-.25, .28): child(box('lg', (.09, .09, .5), (x, y, .25), wood2, .015), CHAIR)
    child(box('bp', (.09, .09, .75), (x, .3, .9), wood2, .015), CHAIR)
PROPS = (BOWL, SPOON, SWORD, HELM, CHAIR)
def vis(e, v):
    for o in e.children_recursive: o.hide_render = not v
def place(e, loc, rot=(0, 0, 0), sc=1.0): vis(e, True); e.parent = None; e.location = loc; e.rotation_euler = rot; e.scale = (sc,)*3
def hold(e, g, side, loc=(0, 0, 0), rot=(0, 0, 0), sc=1.0): vis(e, True); e.parent = g.hand[side]; e.location = loc; e.rotation_euler = rot; e.scale = (sc,)*3
# ================= the dungeon hall (door wall at y=3)
HALL = coll('hall'); CUR[0] = HALL
DW, DH = 1.75, 3.1          # half width, height to the spring of the arch
inarch = lambda x, z: abs(x) < DW and z < DH or (z >= DH and x*x + (z - DH)**2 < DW*DW)
WALLF = wall_('wf', -5, 5, 0, 7.2, lambda x, j, z: ((x, 3.2 + j, z), 0), inarch)
for sd in (-1, 1): wall_('ws', -8, 3.2, 0, 7.2, lambda x, j, z, sd=sd: ((sd*(5.1 + j), x, z), math.pi/2))
arch = [((.5, .6, .5), (sd*(DW + .24), 3.1, .26 + .52*i), 0) for sd in (-1, 1) for i in range(6)]; ARCH = blocks('ar', arch, [stone[3], stone[1]], .05); VO = []
for i in range(11):
    a = math.pi*(i + .5)/11; o = box('vo', (.5, .62, .56), ((DW + .25)*math.cos(a), 3.1, DH + (DW + .25)*math.sin(a)), stone[3] if i % 2 else stone[1], .05, (0, math.pi/2 - a, 0), 3); VO.append(o)
its = []; y = -8
while y < 14:
    x = -5.2 + rnd.uniform(-.4, 0)
    while x < 5.2: w_ = rnd.uniform(.8, 1.3); its.append(((w_ - .03, .97, .2), (x + w_/2, y + .5, -.1 + rnd.uniform(-.012, .012)), 0)); x += w_
    y += 1
blocks('fl', its, slab, .03)
CEIL = [box('ce', (10.6, 11.6, .3), (0, -2.4, 7.3), stone[2])] + [box('bm', (10.2, .4, .45), (0, y_, 6.9), wood, .05) for y_ in (-6, -3, 0, 2.4)]
# the chamber behind
CHAM = [wall_('cb', -6, 6, 0, 5.2, lambda x, j, z: ((x, 13.5 + j, z), 0), None, .9, .45, .5, ragged=3.4)] + [wall_('cs', 3.3, 13.5, 0, 5.6, lambda x, j, z, sd=sd: ((sd*(5.8 + j), x, z), math.pi/2), None, .9, .45, .5, ragged=3.0) for sd in (-1, 1)]; CHB = [box('cb', (12, .3, 9), (0, 14, 4), stone[2]), box('cs', (.3, 11, 9), (-6.2, 8.6, 4), stone[2]), box('cs', (.3, 11, 9), (6.2, 8.6, 4), stone[2])]; CTOP = box('ct', (12, 11, .3), (0, 8.7, 8.4), stone[2])
# doors, hinged at the jambs
def leaf_(sd):
    E_ = empty('dl', (sd*DW, 3.0, 0)); bm_w = 2*DW/6
    for i in range(3):
        x = -sd*(bm_w*(i + .5)); xw = sd*DW + x; h_ = DH + math.sqrt(max(0, DW*DW - max(abs(xw) - bm_w/2, 0)**2)) - .04; child(box('pk', (bm_w - .02, .16, h_), (x, 0, h_/2), wood, .025), E_)
    for z in (.6, 1.9, 3.2):
        child(box('bn', (DW*.96, .05, .2), (-sd*DW*.49, -.1, z), iron, .015), E_)
        for i in range(5): child(ball('rv', (-sd*(.17 + .34*i), -.13, z), .045, iron, sub=2), E_)
    child(torus('ring', .17, .03, (-sd*(DW - .3), -.17, 1.4), iron, (math.pi/2, 0, 0)), E_); return E_
DL_, DR_ = leaf_(-1), leaf_(1)
# torches, banners, chandelier
CUR[0] = ALWAYS
TF = [flame('tf%d' % i, i + 1, 3.2) for i in range(4)]; CUR[0] = HALL
TPOS = [(-2.95, 2.72, 2.75), (2.95, 2.72, 2.75), (-4.55, -2.2, 2.75), (4.55, -2.2, 2.75)]; TL = []
for i, (x, y_, z) in enumerate(TPOS):
    box('tq', (.14, .14, .7), (x, y_ + .02, z - .25), wood, .03); torus('tr', .13, .03, (x, y_, z + .1), iron); TF[i].location = (x, y_ - .02, z + .02); TF[i].scale = (.55, 1, .85)
    l = bpy.data.lights.new('tl', 'POINT'); l.energy = 150; l.color = (1, .5, .17); l.shadow_soft_size = .16; o = link(bpy.data.objects.new('tl', l)); o.location = (x*.93, y_ - .42, z + .5); TL.append(o)
for x in (-4.1, 4.1):
    box('bnr', (.95, .04, 2.6), (x, 2.88, 4.7), redv, .012); flat('bt', [(-.475, 0), (0, -.5), (.475, 0)], redv, None or empty('z'), (x, 2.86, 3.42), .04); box('br', (1.15, .07, .07), (x, 2.86, 6.02), goldm, .02)
    flat('be', [(-.26, -.16), (-.3, .16), (-.13, .0), (0, .24), (.13, .0), (.3, .16), (.26, -.16)], goldm, empty('z'), (x, 2.84, 4.9), .03)
RUNNER = box('run', (1.7, 9.5, .02), (0, -3.2, .012), carpet, .006); [box('rt', (.09, 9.5, .024), (x, -3.2, .013), goldm, .004) for x in (-.8, .8)]
CHN = empty('chn', (0, -1.4, 5.1)); child(torus('ct', .85, .05, (0, 0, 0), iron), CHN); child(cyl('cc', .018, 2.2, (0, 0, 1.1), iron, 10), CHN)
for i in range(8): a = i/8*math.tau; child(cyl('cd', .04, .2, (.85*math.cos(a), .85*math.sin(a), .13), tooth, 12), CHN); child(ball('cf', (.85*math.cos(a), .85*math.sin(a), .3), .04, warmw, (1, 1, 2), 2), CHN)
RUB = [box('rb', (rnd.uniform(.3, .7), rnd.uniform(.3, .6), rnd.uniform(.25, .5)), (rnd.choice((-1, 1))*rnd.uniform(1.9, 4.6), rnd.uniform(-3, 4), .2), rnd.choice(stone), .05, (rnd.uniform(-.5, .5), rnd.uniform(-.5, .5), rnd.uniform(0, 3))) for _ in range(34)] + [box('rbw', (.3, 2.6, .25), (sd*3.3, 1 + sd, .5), wood, .04, (.3, .2, sd*.7)) for sd in (-1, 1)]
L_moon = area('moonl', (-3.5, -6.5, 6.3), 260, (.34, .3, 1), 2.5, (0, 1, 1)); L_key = area('key', (2.6, -6, 3.2), 150, (1, .72, .45), 1.6, (0, 0, 1)); L_ch = area('chl', (0, -1.4, 4.8), 130, (1, .66, .32), 1.6, (0, -1.4, 0)); L_in = area('inl', (0, 7.5, 7.5), 300, (.35, .9, .75), 3, (0, 6, 0)); L_sun = sun((math.radians(38), math.radians(20), 0), 0, (1, .84, .6), .03); L_fill = area('fil', (0, -7.5, 4), 0, (.7, .8, 1), 5, (0, 2, 2))
# ================= the dragon
CUR[0] = ALWAYS; DR = empty('dragon'); DRG = []
def d(o, p): DRG.append(o); return child(o, p)
DB = child(empty('db'), DR); DHd = child(empty('dh'), DR); JAW = child(empty('jaw', (0, -.1, -.34)), DHd)
d(box('sk', (1.5, 1.35, 1.05), (0, 0, .1), scale, .42, seg=7), DHd); d(box('sn', (1.1, 1.35, .62), (0, -1.05, -.08), scale, .25, seg=6), DHd); d(box('br', (.34, 1.6, .2), (0, -.75, .3), scale, .09, seg=4), DHd)
d(box('jw', (1.0, 1.75, .26), (0, -.72, -.1), belly, .12, seg=5), JAW); d(box('tn', (.55, 1.3, .1), (0, -.7, .06), tongue, .05, seg=4), JAW); d(box('mi', (.85, 1.5, .05), (0, -.75, .04), mouthm, .02), JAW)
for sd in (-1, 1):
    for i in range(5): d(cyl('to', .055, .2 if i else .3, (sd*(.45 - .03*(i == 0)), -1.6 + .28*i, -.42), tooth, 14, (math.pi, 0, 0), .006), DHd)
    for i in range(4): d(cyl('tb', .05, .17, (sd*.4, -1.42 + .3*i, .1), tooth, 14, r2=.006), JAW)
    d(ball('ns', (sd*.25, -1.72, .08), .11, scale, (1, .7, .8), 3), DHd); d(ball('nh', (sd*.25, -1.8, .08), .05, blackv, (1, .5, .9), 2), DHd)
    for i in range(6): a = i*.28; d(cyl('hr', .2 - .028*i, .36, (sd*(.5 + .16*i), .3 + .26*i, .6 + .2*i - .018*i*i), horn, 20, (-.85, sd*.42, 0), .2 - .028*(i+1)), DHd)
    d(cyl('ear', .16, .5, (sd*.92, .15, .2), scale, 4, (-.3, sd*1.25, 0), .01), DHd)
    for i in range(3): d(cyl('ck', .07, .26, (sd*.76, .35 + .1*i, -.1 - .15*i), horn, 12, (-1.1, sd*.7, 0), .005), DHd)
def eye_mat():
    m = bpy.data.materials.new('deye'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; K = nt.links.new; p = nt.nodes['Principled BSDF']; tc = N('ShaderNodeTexCoord'); sp = N('ShaderNodeSeparateXYZ'); K(tc.outputs['Object'], sp.inputs[0])
    def M(op, a, b=0.0):
        n = N('ShaderNodeMath'); n.operation = op
        for i, q in enumerate((a, b)):
            if isinstance(q, (int, float)): n.inputs[i].default_value = q
            else: K(q, n.inputs[i])
        return n.outputs[0]
    slit = N('ShaderNodeValue'); dil = N('ShaderNodeValue'); x, z = sp.outputs['X'], sp.outputs['Z']
    dp = M('SQRT', M('ADD', M('POWER', M('ABSOLUTE', M('MULTIPLY', x, slit.outputs[0])), 2.0), M('POWER', M('ABSOLUTE', z), 2.0))); di = M('SQRT', M('ADD', M('MULTIPLY', x, x), M('MULTIPLY', z, z)))
    an = M('ARCTAN2', x, z); nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 6; cb = N('ShaderNodeCombineXYZ'); K(M('MULTIPLY', an, 3.5), cb.inputs[0]); K(M('MULTIPLY', di, .8), cb.inputs[1]); K(cb.outputs[0], nz.inputs['Vector'])
    r = N('ShaderNodeValToRGB'); K(M('ADD', di, M('MULTIPLY', M('SUBTRACT', nz.outputs[0], .5), .5)), r.inputs[0]); e = r.color_ramp.elements; e[0].position = .15; e[0].color = (1, .75, .1, 1); e[1].position = .95; e[1].color = (.03, .01, .0, 1)
    for p_, c_ in ((.5, (1, .36, .02, 1)), (.78, (.55, .09, .0, 1))): q = e.new(p_); q.color = c_
    pu = N('ShaderNodeMapRange'); K(dp, pu.inputs['Value']); K(dil.outputs[0], pu.inputs['From Min']); K(M('ADD', dil.outputs[0], .05), pu.inputs['From Max']); mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; K(pu.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = (.002, .001, .002, 1); K(r.outputs[0], mx.inputs[7])
    K(mx.outputs[2], p.inputs['Base Color']); K(mx.outputs[2], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 1.0; p.inputs['Roughness'].default_value = .05; p.inputs['Coat Weight'].default_value = 1; return m, slit, dil, p
deye, SLIT, DIL, DEP = eye_mat(); DE = []; DLID = []
for sd in (-1, 1):
    b_ = ball('de', (0, 0, 0), 1.0, deye, sub=5); E_ = child(empty('dee', (sd*.5, -.52, .32)), DHd); E_.rotation_euler = (-.06, 0, sd*.35); b_.scale = (.3, .2, .3); d(b_, E_); DE.append(E_); d(torus('rim', .31, .07, (0, .0, 0), scale, (math.pi/2, 0, 0)), E_)
    l_ = child(empty('lid'), E_); d(box('ld', (.74, .34, .3), (0, -.03, .17), scale, .1, seg=4), l_); DLID.append(l_); d(ball('gl', (-.1, -.2, .11), .05, glint, (1, .3, 1), 2), E_)
NECK = [d(ball('nk%d' % i, (0, 0, 0), 1, scale, sub=4), DR) for i in range(16)]; NB = [d(ball('nb%d' % i, (0, 0, 0), 1, belly, sub=3), DR) for i in range(16)]; NS = [d(cyl('nsp', .13, .42, (0, 0, 0), horn, 4, r2=.005), DR) for i in range(16)]
d(ball('bod', (0, .5, 1.9), 1, scale, (1.55, 1.9, 1.75), 5), DB); d(ball('bel', (0, .05, 1.75), 1, belly, (1.25, 1.65, 1.55), 5), DB)
for sd in (-1, 1):
    d(ball('th', (sd*1.45, .9, .95), 1, scale, (.7, 1.15, .95), 4), DB); d(ball('sh', (sd*1.15, -.65, 1.65), 1, scale, (.52, .6, .8), 4), DB); d(cyl('fl', .32, 1.5, (sd*1.1, -1.0, .75), scale, 24, (.12, 0, 0), .4), DB)
    for bx, by in ((1.1, -1.25), (1.6, -.15)):
        d(ball('ft', (sd*bx, by, .2), 1, scale, (.46, .55, .25), 4), DB)
        for k_ in (-1, 0, 1): d(cyl('cl', .09, .34, (sd*bx + k_*.25, by - .55, .12), horn, 12, (1.75, 0, 0), .006), DB)
WING = []
for sd in (-1, 1):
    W_ = child(empty('wing', (sd*1.0, .5, 2.9)), DB); WING.append((W_, sd)); tips = [(1.5, .1, 2.3), (3.5, .2, 1.6), (3.9, .25, .3), (3.0, .3, -.7), (1.5, .3, -1.0), (0, .2, -.6)]; root_ = (0, 0, 0)
    v = [root_] + [(sd*x, y_, z) for x, y_, z in tips]; f = []
    for i in range(1, len(tips)): n_ = len(v); a, b = Vector(v[i]), Vector(v[i+1]); c_ = (a + b)/2*.86; v.append(tuple(c_)); f += [(0, i, n_), (0, n_, i+1)]
    wm = d(mesh('wm', v, f, scale), W_); wm.modifiers.new('s', 'SOLIDIFY').thickness = .05
    for i in range(1, 6): p_ = Vector(v[i]); o = d(cyl('wb', .09, p_.length, tuple(p_/2), horn, 12, r2=.03), W_); o.rotation_euler = p_.to_track_quat('Z', 'Y').to_euler()
TAIL = [d(ball('ta%d' % i, (0, 0, 0), 1, scale, sub=3), DB) for i in range(16)]
CLAW = empty('claw'); CL_ = [child(ball('pa', (0, .35, .12), 1, scale, (.5, .7, .3), 4), CLAW), child(cyl('fa', .3, 2.4, (0, 1.7, .3), scale, 24, (math.pi/2 - .1, 0, 0), .36), CLAW)]
for k_ in (-1, 0, 1):
    CL_ += [child(ball('fi', (k_*.3, -.28, .1), 1, scale, (.15, .38, .14), 3), CLAW), child(cyl('cn', .1, .42, (k_*.32, -.78, .07), horn, 14, (1.8, 0, 0), .008), CLAW)]
def bez(p, q): return lambda u: (1-u)**3*p[0] + 3*(1-u)**2*u*p[1] + 3*(1-u)*u*u*p[2] + u**3*p[3]
def dragon(t, at, head, hr=(0, 0, 0), jaw=0.0, slit=3.2, dil=.42, lid=.0, body_=True, yaw=0, sc=1.0, sit=0.0, wing=.0, wag=0.0, glow=1.0):
    """head: position relative to the dragon; lid 0 open .. 1 shut; slit 1 = round pupil"""
    DR.location = at; DR.rotation_euler = (0, 0, yaw); DR.scale = (sc,)*3
    for o in DRG: o.hide_render = False
    DHd.location = head; DHd.rotation_euler = hr; JAW.rotation_euler = (jaw, 0, 0); SLIT.outputs[0].default_value = slit; DIL.outputs[0].default_value = dil; DEP.inputs['Emission Strength'].default_value = glow
    for l_ in DLID: l_.location = (0, 0, .28*(1 - lid) + .02); l_.rotation_euler = (0, 0, 0)
    DB.rotation_euler = (-.3*sit, 0, 0); DB.location = (0, 0, .0); H = Vector(head); R = DHd.rotation_euler.to_matrix(); base = Vector((0, -.5, 2.75 + .2*sit)); en = H + R @ Vector((0, .5, -.05))
    B = bez(None, None) if 0 else None; p = [base, base + Vector((0, -.5, 1.3)), en + R @ Vector((0, 1.3, .1)), en]; fn = bez(p, 0)
    for i in range(16):
        u = i/15; q = fn(u); tg_ = (fn(min(1, u + .03)) - fn(max(0, u - .03))).normalized(); r = .78 - .3*u + .08*(u > .9); ro = tg_.to_track_quat('Y', 'Z').to_euler(); bk_ = (tg_.to_track_quat('Y', 'Z') @ Vector((0, 0, 1)))
        NECK[i].location = q; NECK[i].scale = (r, r*.8, r); NECK[i].rotation_euler = ro; NB[i].location = q - bk_*r*.17; NB[i].scale = (r*.72, r*.62, r*.92); NB[i].rotation_euler = ro; NS[i].location = q + bk_*(r + .12); NS[i].rotation_euler = bk_.to_track_quat('Z', 'X').to_euler()
    for W_, sd in WING: W_.rotation_euler = (0, sd*(.55 - wing), sd*-.35)
    for i, o in enumerate(TAIL): u = i/15; a = u*2.6; w_ = wag*math.sin(t*9 - u*2)*u; o.location = (2.6*math.sin(a) + 1.1*w_, 2.0 + 2.1*(1 - math.cos(a))*.55, .75 - .5*u + .9*u*abs(w_)); o.scale = ((.75*(1 - u) + .12),)*3
# ================= the castle at sunrise (small, far away at x=100)
CAS = coll('castle'); CUR[0] = CAS; CX = 100
def tower(x, y_, r, h, roof=True, rag=0):
    its = []; n = int(math.tau*r/.5); z = 0; k_ = 0
    while z < h:
        for i in range(n):
            if rag and z > h - rag*(1 + math.sin(i*1.3))/2*1.2: continue
            a = (i + .5*(k_ % 2))/n*math.tau; its.append(((math.tau*r/n - .015, .3, .27), (x + r*math.cos(a), y_ + r*math.sin(a), z + .14), a + math.pi/2))
        z += .285; k_ += 1
    blocks('tw', its, stone, .025); cyl('ti', r*.93, h*.8, (x, y_, h*.4), stone[2], 24)
    for i in range(3): a = -math.pi/2 + (i - 1)*.8; box('wi', (.26, .12, .5), (x + r*1.1*math.cos(a), y_ + r*1.1*math.sin(a), h*(.45 + .14*(i % 2))), warmw, .05, (0, 0, a + math.pi/2))
    if roof: cyl('rf', r*1.35, r*2.4, (x, y_, h + r*1.15), roofm, 28, r2=.03); cyl('fp', .03, 1, (x, y_, h + r*2.6), iron, 8); flat('fg', [(0, 0), (.8, -.2), (0, -.45)], redv, empty('z'), (x, y_, h + r*2.6 + .5), .02)
for x, y_, r, h, rf, rg in ((CX-5, 0, 1.25, 6.2, True, 0), (CX+5, 0, 1.25, 6.8, False, 1.6), (CX-2.9, 3, 1.1, 9, False, 1.8), (CX+3.1, 3.5, 1.1, 8.3, True, 0)): tower(x, y_, r, h, rf, rg)
wall_('cw', -4, 4, 0, 4.6, lambda x, j, z: ((CX + x, 0 + j, z), 0), lambda x, z: abs(x) < 1 and z < 2 or (x*x + (z - 2)**2 < 1), .6, .3, .4, ragged=2.2); wall_('cw2', -3.6, 3.6, 0, 6.4, lambda x, j, z: ((CX + x, 3.4 + j, z), 0), None, .6, .3, .4, ragged=3.5)
box('gt', (2.1, .2, 3), (CX, .25, 1.5), wood, .03); mesh('hill', [(CX + 60*math.cos(i/48*math.tau)*q, 60*math.sin(i/48*math.tau)*q, -.05 - 9*q*q) for q in (.0001, .15, .3, .6, 1) for i in range(48)], [(j*48+i, j*48+(i+1) % 48, (j+1)*48+(i+1) % 48, (j+1)*48+i) for j in range(4) for i in range(48)], grass, True)
DEB = [box('db', (rnd.uniform(.2, .6),)*3, (CX + rnd.uniform(-4, 4), rnd.uniform(-3.5, -1), .15), rnd.choice(stone + [roofm]), .04, (rnd.random(), rnd.random(), rnd.random()*3)) for _ in range(40)]
SKYR = cyl('roof', 1.5, 2.7, (0, 0, 0), roofm, 28, r2=.03); HIL2 = [ball('hl', (CX + x, 55, -7), 1, mat('hl%d' % x, c, 1), (26, 8, h), 4) for x, h, c in ((-24, 14, (.2, .09, .16)), (18, 17, (.26, .12, .17)), (2, 11, (.32, .16, .18)))]
CSUN = sun((math.radians(74), 0, math.radians(-38)), 4.2, (1, .55, .28), .02); CF = area('cf', (CX - 6, -16, 9), 2600, (.55, .6, 1), 8, (CX, 0, 4))
# ================= Leo's cottage (x=200)
COT = coll('cottage'); CUR[0] = COT; HX = 200
box('pw', (6, .3, 3.1), (HX, 1.2, 1.55), plaster, .03); mesh('cg', [(HX-30, -30, 0), (HX+30, -30, 0), (HX+30, 30, 0), (HX-30, 30, 0)], [(0, 1, 2, 3)], grass)
for x in (-2.9, -1.05, 1.05, 2.9): box('tb', (.22, .42, 3.1), (HX + x, 1.16, 1.55), wood, .03)
box('tb', (6.1, .42, .22), (HX, 1.16, 3.05), wood, .03); [box('tb', (.16, .36, 2.0), (HX + sd*2, 1.14, 2.0), wood, .03, (0, sd*.95, 0)) for sd in (-1, 1)]
box('hr', (7.4, 3.6, .5), (HX, 2.1, 4.1), thatch, .2, (.62, 0, 0), 4); [blocks('bs', [((.55, .5, .33), (HX - 3 + .57*i, 1.05, .15), 0) for i in range(11) if not 3.4 < i < 6.6], stone, .05)]
CDH = empty('cd', (HX - .8, 1.0, 0)); [child(box('cdp', (.38, .1, 2.3), (.2 + .4*i, 0, 1.15), wood2, .02), CDH) for i in range(4)]; [child(box('cdb', (1.5, .05, .13), (.8, -.07, z), iron, .01), CDH) for z in (.5, 1.8)]; box('dk', (1.62, .25, 2.34), (HX, 1.1, 1.17), blackv)
box('win', (.9, .1, .8), (HX + 2.0, 1.0, 1.75), warmw, .02); [box('wb', s_, (HX + 2.0 + x, .95, 1.75 + z), wood, .015) for s_, x, z in (((1.05, .1, .09), 0, .42), ((1.05, .14, .09), 0, -.42), ((.09, .1, .9), -.48, 0), ((.09, .1, .9), .48, 0), ((.05, .1, .8), 0, 0))]
FLO = [(ball('fl', (HX + rnd.uniform(-4.5, 4.5), rnd.uniform(-3, .7), rnd.uniform(.16, .32)), .06, rnd.choice((ruby, beanie, fur, pj)), (1, 1, .6), 2)) for _ in range(70)]; TUF = [cyl('tf', .05, .28, (HX + rnd.uniform(-5, 5), rnd.uniform(-4, .9), .1), grass, 5, (rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), 0), .004) for _ in range(900)]
for o in TUF + FLO:
    if abs(o.location.x - HX) < .7: o.location.x += 1.5
blocks('pth', [((.75, .5, .08), (HX + rnd.uniform(-.25, .25), .6 - .62*i, .02), rnd.uniform(-.3, .3)) for i in range(9)], [stone[3]], .035)
TRE = [(cyl('tk', .3, 3, (HX + x, 7, 1.5), wood, 14), ball('tl', (HX + x, 7, 4.2), 1.9, leaf, (1, 1, 1.1), 3)) for x in (-6.5, 6.5, -9.5)]
HSUN = sun((math.radians(52), 0, math.radians(-35)), 3.6, (1, .8, .55), .03); HF = area('hf', (HX + 3, -7, 4), 420, (.65, .78, 1), 4, (HX, 0, 1))
CUR[0] = ALWAYS
DUST = [ball('du', (0, 0, 0), .5, rough_(mat('dust', (.45, .38, .34), 1), (.38, .32, .3), (.55, .47, .42), 2, .5), sub=3) for _ in range(14)]; DSD = [(rnd.uniform(-1, 1), rnd.uniform(0, 1), rnd.uniform(.5, 1.2)) for _ in DUST]
EMB = [ball('em', (0, 0, 0), rnd.uniform(.006, .014), mat('emb', (1, .5, .1), .4, emit=(1, .3, .03), strength=2.6) if i == 0 else bpy.data.materials['emb'], sub=1) for i in range(60)]; ESD = [(rnd.uniform(-4, 4), rnd.uniform(-5, 2.5), rnd.random(), rnd.uniform(.05, .13)) for _ in EMB]
for o in EMB: o.visible_shadow = False
GUYS = (LEO, KING, KPJ, BRO)
def sets(which):
    for c_, n_ in ((HALL, 'hall'), (CAS, 'castle'), (COT, 'cottage')): c_.hide_render = n_ != which
def zoomto(a, b, u): return tuple(p + (q - p)*u for p, q in zip(a, b))
exec(open('acts.py', encoding='utf8').read())
run(state)
