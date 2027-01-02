"""The three boys of PELAGIA from episode 3 on: classic blocky Roblox characters. Body blocks and hair are Roblox's own
(handed over by Roblox Studio); clothes sheets and faces by clothesr.py and facesr.py (big bold cartoon faces, the look of the user's reels).
Alex blue jacket, Jason red track jacket, Gus yellow hoodie. Run after core.py, world.py and cast.py."""
import numpy as np
exec(open(os.path.join(HERE, 'rbxio.py'), encoding='utf8').read())
RP = rparts(); KS = .33; FLOOR = 3.195                    # one stud in our metres; how far the soles are under the body centre
def part(w, n): return next(p for p in RP[w] if p['name'] == n or p['acc'].startswith(n))
def tob(a): a = np.asarray(a, float); return np.stack([-a[..., 0], a[..., 2], a[..., 1] + FLOOR], -1)*KS
def srgb(c): return srgb_(c)
paper = mat('paper3', (.9, .9, .87), .6)
SEG = ['pel', 'ch', 'hd', 'uaL', 'laL', 'haL', 'uaR', 'laR', 'haR', 'ulL', 'llL', 'foL', 'ulR', 'llR', 'foR']
class Geo:
    """one skinned object: rest points (our metres), how much each body segment moves each point"""
    def __init__(s, name, P, f, uv, mats, W, mi=None, rest=True):
        s.P = P; s.W = W; me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in P], [], f); L = me.uv_layers.new(name='UVMap'); L.data.foreach_set('uv', [c for t in uv for q in t for c in q])
        if rest: L2 = me.uv_layers.new(name='rest'); ix = np.array([q for t in f for q in t]); r = P[ix]/KS; L2.data.foreach_set('uv', np.stack([(r[:, 0] + 1.3)/2.6, (r[:, 2] - FLOOR + 3.2)/4.4], 1).ravel())
        [me.materials.append(m) for m in mats]; me.polygons.foreach_set('use_smooth', [True]*len(f)); me.update()
        if mi is not None: me.polygons.foreach_set('material_index', [mi(p.center/KS, p.normal) for p in me.polygons])
        s.o = link(bpy.data.objects.new(name, me)); s.me = me; s.h = np.c_[P, np.ones(len(P))]; s.d = None
    def pose(s, M):
        h = s.h if s.d is None else np.c_[s.P + s.d, np.ones(len(s.P))]; s.me.vertices.foreach_set('co', np.einsum('vb,bij,vj->vi', s.W, M[:, :3], h).ravel()); s.me.update()
def weld(v, f):
    u, back = {}, [u_ for u_ in ()]
    for p in v: back.append(u.setdefault(tuple(round(q, 3) for q in p), len(u)))
    return np.array(list(u)), [tuple(back[q] for q in t) for t in f]
HDR, HDH, HDC = .65, 1.3, .22; HDZ = 1.1 + HDH/2       # the round head, in studs: radius, height, rounding; its centre
def rim(z): z = min(abs(z), HDH/2 - .0005); c = HDH/2 - HDC; return HDR if z < c else HDR - HDC + math.sqrt(HDC*HDC - (z - c)**2)
def hp(a, z, l=0): r = rim(z) + l; return (-r*math.sin(a), HDZ + z, -r*math.cos(a))        # a point on the head (Roblox numbers), a = angle to his left
def decal(name):
    m = mat(name, (1, 1, 1), .45); nt = m.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(RPIC, name + '.png'), check_existing=True); t.extension = 'CLIP'; nt.links.new(t.outputs[0], b.inputs['Base Color']); nt.links.new(t.outputs['Alpha'], b.inputs['Alpha']); return m
MOOD = {'calm': ('calm', 'smile'), 'hmm': ('hmm', 'flat'), 'smug': ('smug', 'smirk'), 'happy': ('happy', 'grin'), 'annoyed': ('annoyed', 'flat'), 'worried': ('worried', 'wavy'), 'shock': ('shock', 'b3'), 'panic': ('panic', 'b3'), 'angry': ('angry', 'frown'), 'derp': ('derp', 'smile')}
MOUTHS = ('smile', 'flat', 'smirk', 'frown', 'wavy', 'grin', 'gape', 't1', 't2', 't3', 'b2', 'b3', 's3', 'goof')
# the blocks, in studs: middle, half size (each lower piece reaches up inside the one above, so a bent joint never gaps)
BLK = {'UpperTorso': ((0, .15, 0), (1, .95, .5)), 'LowerTorso': ((0, -.83, 0), (.998, .2, .498))}
for a_, x_ in (('Left', -1), ('Right', 1)): BLK.update({a_ + 'UpperArm': ((x_*1.502, .5, 0), (.5, .6, .5)), a_ + 'LowerArm': ((x_*1.502, -.22, 0), (.496, .52, .496)), a_ + 'Hand': ((x_*1.502, -.84, 0), (.492, .19, .492)), a_ + 'UpperLeg': ((x_*.502, -1.45, 0), (.49, .6, .486)), a_ + 'LowerLeg': ((x_*.502, -2.3, 0), (.487, .62, .482)), a_ + 'Foot': ((x_*.502, -3.04, 0), (.494, .155, .492))})
BOX = {'f': (0, 0, 800, 840, 2.0, 1.1, 2.1), 'b': (800, 0, 800, 840, 2.0, 1.1, 2.1), 's': (1600, 0, 400, 840, 1.0, 1.1, 2.1), 'af': (0, 850, 400, 840, 1.0, 1.05, 2.08), 'as': (400, 850, 400, 840, 1.0, 1.05, 2.08), 'lf': (800, 850, 400, 940, 1.0, -.79, 2.41), 'ls': (1200, 850, 400, 940, 1.0, -.79, 2.41)}
class Boy:
    PN = {'UpperTorso': 'ch', 'LowerTorso': 'pel', **{f'{a}{b}': c + a[0] for a in ('Left', 'Right') for b, c in (('UpperArm', 'ua'), ('LowerArm', 'la'), ('Hand', 'ha'), ('UpperLeg', 'ul'), ('LowerLeg', 'll'), ('Foot', 'fo'))}}
    def __init__(s, n, skin, k=1):
        s.n = n; s.k = k; s.root = empty('root'); s.root.scale = (k,)*3; s.hand = {q: child(empty('hd'), s.root) for q in 'lr'}; s.neck = child(empty('nk'), s.root); s.geo = []; J = {}; s.goof = n == 'g'
        for sd, q, x in (('Left', 'L', -1), ('Right', 'R', 1)): J.update({'ua' + q: [x*1.3, .62, 0], 'la' + q: [x*1.47, .1, 0], 'ha' + q: [x*1.47, -.74, 0], 'ul' + q: [x*.5, -.98, 0], 'll' + q: [x*.5, -1.98, 0], 'fo' + q: [x*.5, -2.9, 0]})
        J.update(pel=[0, -.9, 0], ch=[0, -.62, 0], hd=[0, 1.08, 0]); s.J = {q: tob(np.array(p)) for q, p in J.items()}; s.legz = s.J['ulL'][2] - s.J['foL'][2]
        m = mat('wear_' + n, (1, 1, 1), .62); nt = m.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(RPIC, f'wear_{n}.png'), check_existing=True); nt.links.new(t.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])
        for nm, sg in s.PN.items():        # Roblox's blocks, with the clothes sheet laid on each side
            (mx, my, mz), (hx, hy, hz) = BLK[nm]; v = np.array([(mx + i*hx, my + j*hy, mz + l*hz) for i in (-1, 1) for j in (-1, 1) for l in (-1, 1)]); cx = mx; uv = []; f = [t for q in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)) for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3]))]
            for q in f:
                a, b_2, c_ = v[list(q)]; nr = np.cross(b_2 - a, c_ - a); ax = int(np.argmax(np.abs(nr)*[1, .7, 1])); torso = 'Torso' in nm; kd = ('s' if ax == 0 else 'f' if nr[2] < 0 or ax == 1 else 'b') if torso else ('a' if sg[:2] in ('ua', 'la', 'ha') else 'l') + ('s' if ax == 0 else 'f'); X0, Y0, W_, H_, w, top, h = BOX[kd]
                uv.append([((X0 + W_*min(.985, max(.015, (((-(x - cx) if nr[2] < 0 or ax == 1 else x - cx) if ax != 0 else z)/w + .5))))/2400, 1 - (Y0 + H_*min(.99, max(.008, (top - y)/h)))/1800) for x, y, z in v[list(q)]])
            W = np.zeros((len(v), 15)); W[:, SEG.index(sg)] = 1; g_ = Geo(nm, tob(v), f, uv, [m], W, rest=False); g_.me.polygons.foreach_set('use_smooth', [False]*len(f)); s.geo.append(g_)
        N = 72; pr = [-HDH/2 + .0006] + [-HDH/2 + HDC - HDC*math.cos(i/9*math.pi/2) for i in range(1, 10)] + [HDH/2 - HDC + HDC*math.sin(i/9*math.pi/2) for i in range(9)] + [HDH/2 - .0006]; P = [hp(i/N*math.tau, z) for z in pr for i in range(N)] + [(0, HDZ - HDH/2, 0), (0, HDZ + HDH/2, 0)]; L = len(pr)
        f = [q for j in range(L - 1) for i in range(N) for q in ((j*N + i, j*N + (i+1) % N, (j+1)*N + (i+1) % N), (j*N + i, (j+1)*N + (i+1) % N, (j+1)*N + i))] + [(L*N, (i+1) % N, i) for i in range(N)] + [(L*N + 1, (L-1)*N + i, (L-1)*N + (i+1) % N) for i in range(N)]; s.solid('head', P, f, mat('skin_' + n, srgb(skin), .5)); s.eye = {q: s.sticker(f'e_{q}', .004) for q in [v[0] for v in MOOD.values()] + ['shut', 'scream']}; s.mouth = {q: s.sticker('m_' + q, .009) for q in MOUTHS}; s.pup = {q: s.sticker('p_' + q, .0065) for q in s.eye}
    def solid(s, n, P, f, m): g = Geo(n, tob(P), f, [[(0, 0)]*3]*len(f), [m], np.eye(15)[[2]*len(P)], rest=False); s.geo.append(g); return g
    def sticker(s, n, lift):
        nx, nz = 30, 24; P, uv = [], []; z0 = HDH/2*.97
        for j in range(nz + 1):
            for i in range(nx + 1): x = -1 + 2*i/nx; z = -z0 + 2*z0*j/nz; P.append(hp(x*.95, z, lift)); uv.append((.5 + x/2, .5 + z/HDH))
        f = [q for j in range(nz) for i in range(nx) for q in ((j*(nx+1) + i, j*(nx+1) + i + 1, (j+1)*(nx+1) + i + 1), (j*(nx+1) + i, (j+1)*(nx+1) + i + 1, (j+1)*(nx+1) + i))]; g = Geo(n, tob(P), f, [[uv[q] for q in t] for t in f], [decal(n)], np.eye(15)[[2]*len(P)], rest=False); g.o.visible_shadow = False; g.base = np.array(P); s.geo.append(g); return g
    def hair(s, who, acc, m, sc, off, flip=1):
        """Roblox hair moved from the head it was made for onto this one"""
        p = part(who, acc); v, f, uv = rgeo(p['mesh']); v, f = weld(v, f)
        if who.startswith('hair'): q = v*np.array(p['sc'])*1.085 + np.array(off)*1.085 + [0, HDZ, 0]
        else: q = (v + np.array(p['cf'][:3]) - part(who, 'Head')['cf'][:3])*np.array(sc)*[flip, 1, 1]*1.085 + np.array(off)*1.085 + [0, HDZ, 0]
        c = q - [0, HDZ, 0]; d = np.hypot(c[:, 0], c[:, 2]); hi = c[:, 1] > HDH/2 - .02; rr = np.array([rim(float(z)) for z in c[:, 1]]) + .03; k = np.where((d < rr) & ~hi & (d > .25), rr/np.maximum(d, 1e-6), 1); q = np.stack([c[:, 0]*k, c[:, 1], c[:, 2]*k], 1) + [0, HDZ, 0]      # no strand sinks into the head
        cap = (d <= .54) & (np.abs(c[:, 1] - HDH/2) < .12); q[cap, 1] = np.maximum(q[cap, 1], HDZ + HDH/2 + .03)
        g = Geo('hair', tob(q), f, uv, [m], np.eye(15)[[2]*len(q)], rest=False); s.geo.append(g); return g
    def finish(s):
        for g in s.geo: child(g.o, s.root)
        return s
    def mats(s, lean=0, roll=0, la=(0, .05), ra=(0, .05), ll=0, rl=0, head=(0, 0, 0), drop=0, le=None, re=None, spread=0):
        """where every body segment goes"""
        E_ = lambda x, y=0, z=0: np.array(Matrix.Rotation(z, 3, 'Z') @ Matrix.Rotation(y, 3, 'Y') @ Matrix.Rotation(x, 3, 'X')); M = np.zeros((15, 4, 4)); M[:] = np.eye(4)
        def jt(i, par, R, sh=(0, 0, 0)):
            p = s.J[SEG[i]]; L = np.eye(4); L[:3, :3] = R; L[:3, 3] = p - R @ p + np.array(sh); M[i] = L if par is None else M[par] @ L
        bend = math.acos(max(.25, 1 - max(0, drop)/s.legz)) if drop > 0 else 0; jt(0, None, E_(lean*.3, roll*.4), (0, 0, -drop)); jt(1, 0, E_(lean*.7, roll*.6)); jt(2, 1, E_(*head))
        for q, (a, o), e, i, g_ in (('L', la, le, 3, 1), ('R', ra, re, 6, -1)):
            e = (.03 + .2*min(1.6, max(0, a))) if e is None else e; jt(i, 1, E_(-a, -g_*(o - .03))); jt(i + 1, i, E_(-e, 0)); jt(i + 2, i + 1, E_(-.08, 0))
        for q, l, i in (('L', ll, 9), ('R', rl, 12)): kn = max(0, l)*.85 + .25*max(0, -l) + .03; jt(i, 0, E_(-l - bend + lean*.3, -spread*(1 if q == 'L' else -1))); jt(i + 1, i, E_(kn + 2*bend)); jt(i + 2, i + 1, E_(-bend - (kn - max(0, l))*.6))
        return M
    def put(s, loc, yaw=0, lean=0, roll=0, la=(0, .05), ra=(0, .05), ll=0, rl=0, head=(0, 0, 0), look=(0, 0), mood='calm', mouth=None, talk=None, shut=False, drop=0.0, tilt=0.0, sq=0.0, le=None, re=None, **_):
        """arms (lift forward, out), elbows follow by themselves (le, re to set them), legs lift forward, knees follow; look (-1..1) slides the eyes; talk 0..1 opens the mouth"""
        s.root.location = loc; s.root.rotation_euler = (0, tilt, yaw); M = s.mats(lean, roll, la, ra, ll, rl, head, drop, le, re)
        for q, i in (('l', 5), ('r', 8)): p = s.J[SEG[i]] + np.array([0, -.02, -.1]); m = M[i].copy(); m[:3, 3] = m[:3, :3] @ p + m[:3, 3]; s.hand[q].matrix_local = Matrix(m.tolist())
        e, r = MOOD[mood]; r = 'goof' if s.goof and r == 'grin' else r; m = ('s3' if mouth == 'scream' else mouth) or r; m = 'goof' if s.goof and m == 'grin' else m
        if talk is not None and mouth != 'scream': q_ = 'b' if mood in ('worried', 'shock', 'panic', 'annoyed', 'angry') else 't'; m = 't1' if talk < .35 else q_ + ('2' if talk < .7 else '3')
        e = 'scream' if m == 's3' else 'shut' if shut else e
        for D, c in ((s.eye, e), (s.pup, e), (s.mouth, m)):
            for n, g in D.items(): g.o.hide_render = n != c
        g = s.pup[e]; a, u = look[0]*.1, look[1]*.06; b = g.base; x, z = b[:, 0], b[:, 2]; g.h = np.c_[tob(np.stack([x*math.cos(a) + z*math.sin(a), b[:, 1] + u, -x*math.sin(a) + z*math.cos(a)], 1)), np.ones(len(b))]
        for g in s.geo:
            if not g.o.hide_render: g.pose(M)
def alex3():
    """Alex: brown hair, blue jacket over a white tee, jeans"""
    g = Boy('a', (234, 184, 146)); g.hair('riley', 'Hair', rmat('hA', 'img11497446593', None, .45), (1.58, 1.16, 1.56), (0, .25, .02)); return g.finish()
def jason3():
    """Jason: short dark hair, red track jacket, black track pants"""
    g = Boy('j', (164, 108, 72)); g.hair('oliver', 'MSN', rmat('hJ', 'img3869495823', (.02, .012, .01), .5, tint=(.16, .1, .08)), (1.9, 1.62, 1.55), (0, .1, .0)); return g.finish()
def gus3(hair=0):
    """Gus: messy golden hair, yellow hoodie, blue shorts, striped socks"""
    g = Boy('g', (250, 208, 172)); g.hair('hair_brown', 'brown', rmat('hG', 'img81504106', None, .5, tint=(2.6, 2.1, 1.3)), 1, (0, .4, -.2)); return g.finish()
def act3(g, t, who=None, f=0, p=0.0, **k):
    """stand alive: breathing, blinking, swaying; the mouth follows the real voice"""
    d = dict(la=(.03 + .03*math.sin(t*1.7 + p), .05), ra=(.03 + .03*math.sin(t*1.5 + p), .05), shut=((t + p) % 3.3) < .1); d.update(k); loc = d.pop('loc'); d['lean'] = d.get('lean', 0) + .008*math.sin(t*2.1 + p); hd = d.get('head', (0, 0, 0))
    if d.get('mood') in ('panic', 'shock', 'angry'): d['shut'] = False
    hd = (hd[0] + .015*math.sin(t*1.3 + p), hd[1] + .025*math.sin(t*.9 + p), hd[2])
    if who:
        E_ = ENV[who]; q = lambda i: E_[i] if 0 <= i < len(E_) else 0; s_ = (q(f) + q(f - 1) + q(f + 1))/3
        if s_ > .06: d['talk'] = s_
        hd = (hd[0] - .07*s_ + .05*s_*math.sin(t*9), hd[1] + .03*s_*math.sin(t*7), hd[2])
    d['head'] = hd; g.put(loc, **d)
