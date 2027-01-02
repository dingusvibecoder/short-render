"""PELAGIA blocky character rig."""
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
        F = child(empty('face', (0, -.252, .25)), s.neck); s.face = F; s.eye = []; s.brow = []; s.lid = []
        for sd in (-1, 1):
            e = child(empty('ey', (sd*.118, 0, .0)), F); A(flat('w', oval(.072, .092), eyew, e), e); ir = child(empty('ir', (0, -.007, -.008)), e)
            A(flat('i', oval(.052, .072), iris, ir), ir); A(flat('p', oval(.027, .04), ink, ir, (0, -.006, .004)), ir); A(flat('g', oval(.017, .021), glint, ir, (-.018, -.012, .03)), ir); A(flat('g2', oval(.008, .01), glint, ir, (.02, -.012, -.03)), ir)
            A(flat('lash', stroke(lambda u, sd=sd: (-.077*math.cos(.35 + 2.44*u), .093*math.sin(.35 + 2.44*u)), .011), ink, e, (0, -.022, 0)), e)
            c_ = A(flat('cl', stroke(lambda u: (-.08 + .16*u, -.03*math.sin(math.pi*u)), .012), ink, F, (sd*.118, -.004, -.02)), F)
            b = child(empty('br', (sd*.12, -.03, .138)), F); A(flat('b', stroke(lambda u, sd=sd: (-.07 + .14*u, .014*math.sin(math.pi*u)), .013), ink, b), b); s.eye.append((e, ir)); s.lid.append(c_); s.brow.append(b)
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
            c_.hide_render = not hid; ir.location = (look[0]*.022, -.007, -.008 + look[1]*.022); ir.scale = (pup, 1, pup); brow = brow - .1; b.rotation_euler = (0, sd*-brow, 0); b.location.z = .138 + bh*.6
        if talk is not None: mouth = 'open'
        for k_, o in s.mouth.items(): o.hide_render = k_ != mouth
        s.tg.hide_render = mouth != 'open'; q = .35 + .9*(talk if talk is not None else .8); s.mouth['open'].scale = (1 + .1*q, 1, q); s.tg.location.z = -.145 - .034*q; s.tg.scale = (1, 1, q)
    def show(s, v):
        for o in s.root.children_recursive:
            if o.type in ('MESH', 'FONT'): o.hide_render = not v
