"""PELAGIA world kit: deep-water fog, lit cities, glass domes, whale, fish, trains, submarines.
Run after core.py (exec). Everything here is reused by every episode."""
# ================= fog: every normal material fades into the water with distance (no render noise)
def _group_fogcol():
    g = bpy.data.node_groups.new('FogCol', 'ShaderNodeTree'); g.interface.new_socket('Dir', in_out='INPUT', socket_type='NodeSocketVector'); g.interface.new_socket('Color', in_out='OUTPUT', socket_type='NodeSocketColor')
    i = g.nodes.new('NodeGroupInput'); o = g.nodes.new('NodeGroupOutput'); s = g.nodes.new('ShaderNodeSeparateXYZ'); m = g.nodes.new('ShaderNodeMapRange'); r = g.nodes.new('ShaderNodeValToRGB'); r.name = 'ramp'
    m.inputs['From Min'].default_value = -.5; m.inputs['From Max'].default_value = .9; r.color_ramp.elements.new(.4)
    g.links.new(i.outputs[0], s.inputs[0]); g.links.new(s.outputs['Z'], m.inputs['Value']); g.links.new(m.outputs['Result'], r.inputs['Fac']); g.links.new(r.outputs['Color'], o.inputs[0]); return g
FOGC = _group_fogcol()
def _group_fog():
    g = bpy.data.node_groups.new('Fog', 'ShaderNodeTree'); g.interface.new_socket('In', in_out='INPUT', socket_type='NodeSocketShader'); g.interface.new_socket('Out', in_out='OUTPUT', socket_type='NodeSocketShader'); N = g.nodes.new; K = g.links.new
    i = N('NodeGroupInput'); o = N('NodeGroupOutput'); c = N('ShaderNodeCameraData'); k = N('ShaderNodeValue'); k.name = 'k'; k.outputs[0].default_value = .001
    a = N('ShaderNodeMath'); a.operation = 'MULTIPLY'; K(c.outputs['View Distance'], a.inputs[0]); K(k.outputs[0], a.inputs[1]); b = N('ShaderNodeMath'); b.operation = 'MULTIPLY'; b.inputs[1].default_value = -1; K(a.outputs[0], b.inputs[0])
    e = N('ShaderNodeMath'); e.operation = 'EXPONENT'; K(b.outputs[0], e.inputs[0]); f = N('ShaderNodeMath'); f.operation = 'SUBTRACT'; f.inputs[0].default_value = 1; K(e.outputs[0], f.inputs[1])
    lp = N('ShaderNodeLightPath'); q = N('ShaderNodeMath'); q.operation = 'MULTIPLY'; K(f.outputs[0], q.inputs[0]); K(lp.outputs['Is Camera Ray'], q.inputs[1])
    ge = N('ShaderNodeNewGeometry'); v = N('ShaderNodeVectorMath'); v.operation = 'SCALE'; v.inputs['Scale'].default_value = -1; K(ge.outputs['Incoming'], v.inputs[0])
    fc = N('ShaderNodeGroup'); fc.node_tree = FOGC; K(v.outputs[0], fc.inputs[0]); em = N('ShaderNodeEmission'); K(fc.outputs[0], em.inputs[0]); mx = N('ShaderNodeMixShader'); K(q.outputs[0], mx.inputs[0]); K(i.outputs[0], mx.inputs[1]); K(em.outputs[0], mx.inputs[2]); K(mx.outputs[0], o.inputs[0]); return g
FOG = _group_fog(); NOFOG = set()
def fogify():
    """call once after all materials exist"""
    for m in bpy.data.materials:
        if not m.use_nodes or m.name in NOFOG: continue
        nt = m.node_tree; out = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'), None)
        if not out or not out.inputs['Surface'].links: continue
        src = out.inputs['Surface'].links[0].from_socket; g = nt.nodes.new('ShaderNodeGroup'); g.node_tree = FOG; nt.links.new(src, g.inputs[0]); nt.links.new(g.outputs[0], out.inputs['Surface'])
def water_(k, low, mid, top, amb=1.0):
    """fog density per metre, colours looking down / level / up, strength of the ambient light"""
    FOG.nodes['k'].outputs[0].default_value = k; e = FOGC.nodes['ramp'].color_ramp.elements
    for q, p, c in zip(e, (0, .4, 1), (low, mid, top)): q.position = p; q.color = (*c, 1)
    AMB.default_value = amb
wd = bpy.data.worlds.new('w'); S.world = wd; wd.use_nodes = True; nt = wd.node_tree; bg = nt.nodes['Background']
_t = nt.nodes.new('ShaderNodeTexCoord'); _g = nt.nodes.new('ShaderNodeGroup'); _g.node_tree = FOGC; nt.links.new(_t.outputs['Generated'], _g.inputs[0]); nt.links.new(_g.outputs[0], bg.inputs['Color'])
_l = nt.nodes.new('ShaderNodeLightPath'); _m = nt.nodes.new('ShaderNodeMix'); nt.links.new(_l.outputs['Is Camera Ray'], _m.inputs[0]); _m.inputs[3].default_value = 1; AMB = _m.inputs[2]; nt.links.new(_m.outputs[0], bg.inputs['Strength'])
# ================= materials
def quiet(m):
    """glowing things must not be sampled as lamps, it only makes noise"""
    try: m.cycles.emission_sampling = 'NONE'
    except Exception: pass
    return m
def glow(name, c, st=4.0): return quiet(mat(name, c, .4, emit=c, strength=st))
def additive(name, c, st=1.0, mode='flat', fade=None):
    """see-through light: 'flat', 'rim' (bright edges), 'beam' (fades along local z and to the sides)"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; K = nt.links.new; NOFOG.add(m.name)
    em = N('ShaderNodeEmission'); em.name = 'em'; em.inputs[0].default_value = (*c, 1); em.inputs[1].default_value = st; tr = N('ShaderNodeBsdfTransparent'); ad = N('ShaderNodeAddShader'); K(tr.outputs[0], ad.inputs[0]); K(em.outputs[0], ad.inputs[1]); o = N('ShaderNodeOutputMaterial'); K(ad.outputs[0], o.inputs[0])
    gain = N('ShaderNodeValue'); gain.name = 'gain'; gain.outputs[0].default_value = st
    def M(op, a, b=None):
        n = N('ShaderNodeMath'); n.operation = op
        for i, q in enumerate((a, b)):
            if q is None: continue
            if isinstance(q, (int, float)): n.inputs[i].default_value = q
            else: K(q, n.inputs[i])
        return n.outputs[0]
    v = gain.outputs[0]
    if mode == 'rim':
        lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; v = M('MULTIPLY', v, M('ADD', M('POWER', lw.outputs['Facing'], 2.0), .06))
    if mode in ('beam', 'holo'):
        tc = N('ShaderNodeTexCoord'); s = N('ShaderNodeSeparateXYZ')
        if mode == 'beam':
            K(tc.outputs['UV'], s.inputs[0]); x = s.outputs['X']; side = M('MULTIPLY', M('MULTIPLY', x, M('SUBTRACT', 1, x)), 4); v = M('MULTIPLY', M('MULTIPLY', v, M('POWER', side, 2)), M('POWER', s.outputs['Y'], 1.6))
        else:
            K(tc.outputs['Object'], s.inputs[0]); lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .4
            z = s.outputs['Z']; line = M('GREATER_THAN', M('FRACT', M('DIVIDE', z, 5.0)), .62); v = M('MULTIPLY', v, M('ADD', M('MULTIPLY', line, .55), M('ADD', M('MULTIPLY', lw.outputs['Facing'], .5), .05)))
    K(v, em.inputs[1]); return quiet(m)
def gain(m, v): m.node_tree.nodes['gain'].outputs[0].default_value = v
def windows(name, wall, cols, w=3.2, h=4.2, lit=.5, st=3.0, bands=False, metal=.35):
    """a wall with thousands of lit windows, worked out from position so it costs nothing"""
    m = mat(name, wall, .28, metal, coat=.3); nt = m.node_tree; N = nt.nodes.new; K = nt.links.new; p = nt.nodes['Principled BSDF']
    def M(op, a, b=None):
        n = N('ShaderNodeMath'); n.operation = op
        for i, q in enumerate((a, b)):
            if q is None: continue
            if isinstance(q, (int, float)): n.inputs[i].default_value = q
            else: K(q, n.inputs[i])
        return n.outputs[0]
    tc = N('ShaderNodeTexCoord'); s = N('ShaderNodeSeparateXYZ'); K(tc.outputs['Object'], s.inputs[0]); ge = N('ShaderNodeTexCoord'); n = N('ShaderNodeSeparateXYZ'); K(ge.outputs['Normal'], n.inputs[0])
    ax, ay, az = (M('ABSOLUTE', n.outputs[q]) for q in 'XYZ'); xs = M('GREATER_THAN', ay, ax); u = M('ADD', M('MULTIPLY', s.outputs['X'], xs), M('MULTIPLY', s.outputs['Y'], M('SUBTRACT', 1, xs))); d = M('ADD', M('MULTIPLY', s.outputs['Y'], xs), M('MULTIPLY', s.outputs['X'], M('SUBTRACT', 1, xs)))
    uu = M('DIVIDE', u, w); zz = M('DIVIDE', s.outputs['Z'], h); fu = M('FRACT', uu); fz = M('FRACT', zz); cell = N('ShaderNodeCombineXYZ'); K(M('FLOOR', uu) if not bands else M('FLOOR', M('DIVIDE', u, w*6)), cell.inputs[0]); K(M('FLOOR', zz), cell.inputs[1]); K(M('FLOOR', M('DIVIDE', d, 9)), cell.inputs[2])
    wn = N('ShaderNodeTexWhiteNoise'); wn.noise_dimensions = '3D'; K(cell.outputs[0], wn.inputs[0]); on = M('LESS_THAN', wn.outputs['Value'], lit)
    box_ = M('MULTIPLY', M('GREATER_THAN', fz, .3), M('LESS_THAN', fz, .8))
    if not bands: box_ = M('MULTIPLY', box_, M('MULTIPLY', M('GREATER_THAN', fu, .16), M('LESS_THAN', fu, .84)))
    box_ = M('MULTIPLY', box_, M('LESS_THAN', az, .5)); r = N('ShaderNodeValToRGB'); e = r.color_ramp; e.interpolation = 'CONSTANT'
    for i, c in enumerate(cols):
        q = e.elements[i] if i < 2 else e.elements.new(i/len(cols)); q.position = i/len(cols); q.color = (*c, 1)
    sp = N('ShaderNodeSeparateColor'); K(wn.outputs['Color'], sp.inputs[0]); K(sp.outputs[1], r.inputs[0]); K(r.outputs[0], p.inputs['Emission Color'])
    K(M('MULTIPLY', M('MULTIPLY', M('MULTIPLY', box_, on), M('ADD', sp.outputs[2], .35)), st), p.inputs['Emission Strength']); return quiet(m)
WARM, CYAN, WHITE_, BLUE = (1, .62, .28), (.2, .8, 1), (.75, .88, 1), (.15, .4, 1)
WALLS = [windows('wa', (.07, .1, .14), [WARM, WHITE_, CYAN, WARM]), windows('wb', (.16, .2, .25), [WHITE_, CYAN, WHITE_, WARM], 4, 4.4, .42), windows('wc', (.035, .06, .1), [CYAN, BLUE, WHITE_], 2.8, 5, .55, 3.4, True)]
trim = glow('trim', (.15, .75, 1), 5); warml = glow('warml', (1, .62, .28), 5); redl = glow('redl', (1, .12, .05), 6); whitel = glow('whitel', (.8, .93, 1), 6); street = glow('street', (.1, .6, 1), 2.4)
hull = rough_(mat('hull', (.5, .56, .62), .25, .75, coat=.4), (.42, .48, .54), (.58, .64, .7), 2, .04); darkm = rough_(mat('darkm', (.035, .045, .06), .3, .7), (.034, .046, .064), (.046, .06, .08), 3, .03); panel = rough_(mat('panel', (.62, .68, .74), .32, .2, coat=.5), (.56, .62, .68), (.68, .74, .8), 1.5, .03)
sand = rough_(mat('sand', (.05, .085, .11), .95), (.03, .055, .075), (.08, .12, .14), .04, .8); rock = rough_(mat('rock', (.06, .07, .09), .9), (.03, .037, .05), (.11, .12, .14), .5, 1.0)
skinw = rough_(mat('whale', (.05, .1, .16), .42, coat=.35), (.03, .065, .11), (.1, .17, .24), .09, .35); bellyw = rough_(mat('whaleb', (.42, .52, .58), .5, coat=.3), (.34, .44, .5), (.52, .62, .68), .2, .4); spotg = glow('spotg', (.15, .9, 1), 4); plantm = rough_(mat('plant', (.07, .36, .1), .6), (.04, .24, .06), (.13, .5, .15), 3, .3); paneg = None
def clear_glass(name, tint=(.55, .8, 1), a=.07, edge=.5):
    """thin clear glass: see straight through, shiny at the edges"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; K = nt.links.new; NOFOG.add(m.name)
    t = N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (.93, .97, 1, 1); g = N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .03; g.inputs[0].default_value = (*tint, 1); lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .22; r = N('ShaderNodeMapRange'); r.inputs['To Min'].default_value = a*.35; r.inputs['To Max'].default_value = a*7
    K(lw.outputs['Fresnel'], r.inputs['Value']); x = N('ShaderNodeMixShader'); K(r.outputs[0], x.inputs[0]); K(t.outputs[0], x.inputs[1]); K(g.outputs[0], x.inputs[2]); em = N('ShaderNodeEmission'); em.inputs[0].default_value = (*tint, 1); pw = N('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 4; K(lw.outputs['Facing'], pw.inputs[0]); q = N('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = edge; K(pw.outputs[0], q.inputs[0]); K(q.outputs[0], em.inputs[1])
    ad = N('ShaderNodeAddShader'); K(x.outputs[0], ad.inputs[0]); K(em.outputs[0], ad.inputs[1]); o = N('ShaderNodeOutputMaterial'); K(ad.outputs[0], o.inputs[0]); return quiet(m)
domeg = clear_glass('domeg', a=.022, edge=.3); tubeg = clear_glass('tubeg', a=.008, edge=.12); paneg = clear_glass('paneg', (.7, .88, 1), .05)
# ================= many boxes in one mesh
def heap(name, items, mats):
    """items: (size, centre, material index, yaw)"""
    v, f, mi = [], [], []
    for (a, b, c), (x, y, z), m, rz in items:
        n = len(v); cs, sn = math.cos(rz), math.sin(rz)
        for dz in (-c/2, c/2):
            for dx, dy in ((-a/2, -b/2), (a/2, -b/2), (a/2, b/2), (-a/2, b/2)): v.append((x + dx*cs - dy*sn, y + dx*sn + dy*cs, z + dz))
        for q in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): f.append(tuple(n + k for k in q)); mi.append(m)
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index', mi); return link(bpy.data.objects.new(name, me))
def city(name, R=285, step=15, tall=175, keep=None, seed=1):
    """a round city: tall in the middle, towers with setbacks, lit roofs and streets"""
    r_ = random.Random(seed); it = []; M_ = WALLS + [panel, trim, warml, darkm, redl]; n = int(R/step)
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            if i % 4 == 0 or j % 4 == 0: continue
            x, y = i*step + r_.uniform(-1, 1), j*step + r_.uniform(-1, 1); d = math.hypot(x, y)
            if d > R or (keep and keep(x, y)) or d < 20: continue
            q = 1 - d/R; h = 9 + tall*(q**1.7)*r_.uniform(.35, 1.0) + r_.uniform(0, 16); w = step*r_.uniform(.62, .86); dd = step*r_.uniform(.62, .86); m = r_.choice((0, 0, 1, 2)); h1 = h*r_.uniform(.5, .8)
            it.append(((w, dd, h1), (x, y, h1/2), m, 0)); it.append(((w*.72, dd*.72, h - h1), (x, y, h1 + (h - h1)/2), m, 0)); it.append(((w*1.03, dd*1.03, .7), (x, y, h1), 4 if r_.random() < .35 else 3, 0))
            k = r_.random()
            if k < .3: it.append(((.7, .7, h*.22), (x, y, h*1.11), 6, 0)); it.append(((1.2, 1.2, 1.2), (x, y, h*1.22), 7, 0))
            elif k < .6: it.append(((w*.74, .8, 2.6), (x, y - dd*.36, h - 2.5), 5 if r_.random() < .4 else 4, 0))
            elif k < .8: it.append(((w*.3, dd*.3, 4), (x, y, h + 2), 3, 0))
    for a in range(4):  # the centre tower
        w = 30 - 7*a; it.append(((w, w, 52), (0, 0, 26 + 52*a), 2, a*.4)); it.append(((w + 2, w + 2, 2), (0, 0, 52 + 52*a), 4, a*.4))
    it.append(((1.5, 1.5, 34), (0, 0, 224), 4, 0))
    for k in range(-n, n + 1, 4):  # glowing roads
        L = 2*math.sqrt(max(1, R*R - (k*step)**2))
        for s in (-3.2, 3.2): it.append(((.8, L, .3), (k*step + s, 0, .35), 4, 0)); it.append(((L, .8, .3), (0, k*step + s, .36), 5, 0))
    return heap(name, it, M_)
def dome(name, R, sq=.66, sub=3, rib=1.1, g=True):
    """glass shell with a triangle frame of glowing ribs"""
    E = empty(name)
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=R); bmesh.ops.delete(bm, geom=[q for q in bm.verts if q.co.z < -R*.06], context='VERTS'); es = [(e.verts[0].co.copy(), e.verts[1].co.copy()) for e in bm.edges]; bm.free()
    v, f = [], []
    for a, b in es:
        a.z *= sq; b.z *= sq; d = (b - a).normalized(); up = ((a + b)/2).normalized(); sd = d.cross(up).normalized()*rib*.5; up = up*rib*.5; n = len(v)
        for p in (a, b): v += [p + sd + up, p - sd + up, p - sd - up, p + sd - up]
        f += [(n + k, n + (k+1) % 4, n + 4 + (k+1) % 4, n + 4 + k) for k in range(4)]
    child(mesh('ribs', v, f, hull), E)
    if g:
        pr = [(R*math.cos(t), R*sq*math.sin(t)) for t in [i/20*math.pi/2 for i in range(21)]]; n = 72; v = [(r*math.cos(i/n*math.tau), r*math.sin(i/n*math.tau), z) for r, z in pr for i in range(n)]; f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(20) for i in range(n)]
        o = child(mesh('glass', v, f, domeg, True), E); o.visible_shadow = False
    child(torus('base', R, rib*3.2, (0, 0, 0), hull, seg=96), E); child(torus('bl', R + rib*2.6, rib*.8, (0, 0, rib*2.4), trim, seg=96, rs=6), E); return E
def seabed(name, R, hole, z=-5, amp=34, n=90, seed=3):
    from mathutils import noise
    v, f = [], []
    for i in range(n + 1):
        for j in range(n + 1):
            x, y = (i/n*2 - 1)*R, (j/n*2 - 1)*R; d = min((math.hypot(x - hx, y - hy) - hr) for hx, hy, hr in hole); k = smooth(0, 160, d); v.append((x, y, z + k*amp*(noise.noise((x*.006 + seed, y*.006, 0))*1.2 + .5*noise.noise((x*.021, y*.021, seed)) + .35) + k*max(0, math.hypot(x, y) - R*.55)*.16))
    for i in range(n):
        for j in range(n): a = i*(n+1) + j; f.append((a, a+n+1, a+n+2, a+1))
    return mesh(name, v, f, sand, True)
# ================= living things and vehicles
class Whale:
    PR = [(0, .05, .06), (.02, .34, .32), (.06, .62, .56), (.13, .86, .8), (.24, 1, .96), (.36, 1, 1), (.48, .9, .9), (.6, .7, .72), (.7, .5, .54), (.79, .33, .38), (.87, .19, .24), (.915, .17, .16), (.935, .5, .1), (.955, 1.2, .075), (.975, 1.62, .05), (.99, 1.5, .03), (1, 1.0, .01)]
    def __init__(s, L=150, r=17):
        s.L = L; s.r = r; n = 28; v, f = [], []; P = s.PR; s.base = []; K_ = 64
        for a in range(K_ + 1):
            u = a/K_; i = max(k for k in range(len(P) - 1) if P[k][0] <= u) if u < 1 else len(P) - 2; A, B = P[i], P[i+1]; q = (u - A[0])/(B[0] - A[0]); w = A[1] + (B[1] - A[1])*q; h = A[2] + (B[2] - A[2])*q
            for j in range(n): t = j/n*math.tau; v.append((u*L, math.cos(t)*w*r, math.sin(t)*h*r*(1 if math.sin(t) > 0 else .86)))
        f = [(a*n + j, a*n + (j+1) % n, (a+1)*n + (j+1) % n, (a+1)*n + j) for a in range(K_) for j in range(n)]; s.o = mesh('whale', v, f, skinw, True); s.o.data.materials.append(bellyw)
        for p in s.o.data.polygons: p.material_index = 1 if p.center.z < -r*.3 and p.center.x < L*.55 else 0
        s.base = [q.co.copy() for q in s.o.data.vertices]; s.E = empty('whaleE'); child(s.o, s.E); s.fin = []
        for sd in (-1, 1):
            e = child(empty('fin', (L*.27, sd*r*.85, -r*.45)), s.E); F = []
            for k in range(9): u = k/8; w = 8.5*math.sin(math.pi*min(1, .25 + u*.78))*(1 - .35*u); F += [(-w*.5 + u*u*13, sd*u*34, 0), (w*.5 + u*u*13, sd*u*34, 0), (u*u*13, sd*u*34, 1.5*(1 - u) + .1), (u*u*13, sd*u*34, -1.5*(1 - u) - .1)]
            fc = [(k*4 + a, k*4 + b, k*4 + 4 + b, k*4 + 4 + a) for k in range(8) for a, b in ((0, 2), (2, 1), (1, 3), (3, 0))]; child(mesh('f', F, fc, skinw, True), e); s.fin.append((e, sd)); child(ball('eye', (L*.115, sd*r*.79, -r*.1), 1.0, whitel, sub=2), s.E)
            for k in range(13): u = .13 + .05*k; child(ball('sp', (L*u, sd*r*.97*(1 if k < 6 else 1 - .08*(k - 5)), r*(.1 + .1*math.sin(k*1.7))), .8 + .35*math.sin(k*2.3), spotg, sub=2), s.E)
    def swim(s, loc, yaw, t, pitch=0, roll=0):
        s.E.location = loc; s.E.rotation_euler = (roll, pitch, yaw)
        for v, b in zip(s.o.data.vertices, s.base): u = b.x/s.L; v.co.z = b.z + (u*u)*13*math.sin(t*1.7 - u*3.4)
        s.o.data.update()
        for e, sd in s.fin: e.rotation_euler = (sd*(-.3 + .2*math.sin(t*1.3)), 0, 0)
def fish_school(n, spread, size=1.0, seed=1):
    r_ = random.Random(seed); me = None; out = []; sil = mat('fishm%d' % seed, (.45, .62, .72), .25, .6)
    for i in range(n):
        if me is None:
            o = mesh('fish', [(-1, 0, 0), (0, .2, .32), (0, -.2, .32), (0, .2, -.32), (0, -.2, -.32), (.9, 0, 0), (1.5, 0, .4), (1.5, 0, -.4)], [(0, 1, 2), (0, 2, 4), (0, 4, 3), (0, 3, 1), (1, 5, 2), (2, 5, 4), (4, 5, 3), (3, 5, 1), (5, 6, 7)], sil); me = o.data
        else: o = link(bpy.data.objects.new('fish', me))
        o.scale = (size*r_.uniform(.7, 1.2),)*3; out.append((o, r_.uniform(-1, 1)*spread[0], r_.uniform(-1, 1)*spread[1], r_.uniform(-1, 1)*spread[2], r_.uniform(0, 6.3)))
    return out
def swim_school(sc, c, vel, t):
    yaw = math.atan2(vel[1], vel[0]) + math.pi
    for o, x, y, z, p in sc: o.location = (c[0] + vel[0]*t + x + math.sin(t*1.1 + p)*1.2, c[1] + vel[1]*t + y + math.cos(t*.9 + p)*1.2, c[2] + z + math.sin(t*1.4 + p)); o.rotation_euler = (0, 0, yaw + .25*math.sin(t*9 + p))
def specks(n=130, seed=5):
    r_ = random.Random(seed); m = glow('speck', (.45, .75, .95), .9); me = None; out = []
    for i in range(n):
        if me is None: o = ball('sk', (0, 0, 0), 1, m, sub=1); me = o.data
        else: o = link(bpy.data.objects.new('sk', me))
        o.visible_shadow = False; out.append((o, r_.random(), r_.random(), r_.random(), r_.uniform(.5, 1.4)))
    return out
def drift(sp, t, box_=14.0, size=.011):
    """tiny bits in the water, always around the camera"""
    c = CAM.location
    for o, a, b, d, s in sp:
        p = [((q*box_ + v*t) - c0) % box_ - box_/2 + c0 for q, v, c0 in ((a, .22, c.x), (b, .1, c.y), (d, .16, c.z))]; o.location = p; o.scale = (size*s*box_/14,)*3
def hovercar(c=0):
    E = empty('hc'); b = (hull, darkm, panel)[c % 3]; child(box('b', (4.6, 2.0, .8), (0, 0, 0), b, .35, seg=3), E); child(box('c', (2.4, 1.7, .7), (-.2, 0, .6), darkm, .3, seg=3), E); child(box('l', (.1, 1.5, .18), (2.3, 0, 0), whitel), E); child(box('r', (.1, 1.5, .18), (-2.3, 0, 0), redl), E); child(box('u', (3.4, 1.2, .1), (0, 0, -.45), trim), E); return E
def traffic(n, mats, size=(5, 1.6, 1.0)):
    out = []; ms = {}
    for i in range(n):
        m = mats[i % len(mats)]
        if m.name not in ms: o = box('tr', size, (0, 0, 0), m); ms[m.name] = o.data
        else: o = link(bpy.data.objects.new('tr', ms[m.name]))
        out.append(o)
    return out
def train(n=5, L=11):
    E = empty('train')
    for i in range(n):
        x = -i*(L + .5); child(box('car', (L, 3.0, 3.1), (x, 0, 0), panel, .7, seg=5), E); child(box('win', (L*.84, 3.06, .95), (x, 0, .45), warml, .05), E); child(box('st', (L*.98, 3.05, .16), (x, 0, -.55), trim), E); child(box('uc', (L*.9, 2.2, .5), (x, 0, -1.7), darkm, .1), E)
        for q in range(6): child(box('fr', (.22, 3.12, 1.05), (x - L*.42 + q*L*.168, 0, .45), hull), E)
    child(ball('nose', (L/2 - .6, 0, -.1), 1.5, panel, (1.9, 1, .98), 4), E); child(box('ns', (.3, 2.2, .7), (L/2 + 1.15, 0, .5), darkm, .2, (0, -.5, 0)), E)
    for sd in (-1, 1): child(ball('hl', (L/2 + 1.3, sd*.75, -.45), .26, whitel, sub=2), E)
    return E
def submarine():
    E = empty('sub'); child(ball('h', (0, 0, 0), 5, hull, (3.0, 1, .95), 5), E); child(box('t', (6, 2.6, 4), (-1, 0, 5.6), hull, .9, seg=4), E); child(ball('g', (11.2, 0, .6), 3.4, paneg, (1, 1, .95), 4), E); child(torus('gr', 3.5, .35, (11, 0, .6), trim, (0, math.pi/2, 0)), E)
    for sd in (-1, 1):
        child(box('f', (4, 7, .5), (-10.5, sd*3.5, 0), darkm, .15), E); child(cyl('en', 1.2, 6, (-9, sd*5.6, -.8), darkm, rot=(0, math.pi/2, 0), bevel=.2), E); child(cyl('ej', .9, .3, (-12.1, sd*5.6, -.8), trim, rot=(0, math.pi/2, 0)), E)
        for k in range(5): child(ball('w', (4 - 3.2*k, sd*4.75, 1.0), .55, warml, (1, .4, 1), 3), E)
        child(ball('hl', (12.4, sd*2.6, -2.2), .6, whitel, sub=2), E)
    child(box('fv', (4, .5, 6), (-12, 0, 1), darkm, .15), E); return E
def beam(name, a, b, w0, w1, c, st=.5):
    """a soft light ray from a (bright end) to b"""
    a, b = Vector(a), Vector(b); m = additive(name, c, st, 'beam'); o = mesh(name, [(-w1/2, 0, 0), (w1/2, 0, 0), (w0/2, 0, 1), (-w0/2, 0, 1)], [(0, 1, 2, 3)], m); uv = o.data.uv_layers.new(name='UV')
    for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = q
    o.visible_shadow = False; o['a'] = a[:]; o['b'] = b[:]; return o
def aim_beams(bs):
    for o in bs:
        a, b = Vector(o['a']), Vector(o['b']); d = a - b; z = d.normalized(); v = (CAM.location - (a + b)/2); y = (v - z*v.dot(z)).normalized(); x = y.cross(z); M_ = Matrix((x, y, z)).transposed().to_4x4(); M_.translation = b; o.matrix_world = M_ @ Matrix.Diagonal((1, 1, d.length, 1))
def sun_(rot, e, c=(1, 1, 1), ang=.1):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = e; l.color = c; l.angle = ang; o = link(bpy.data.objects.new('sun', l)); o.rotation_euler = rot; return o
# ================= camera and render
cam = bpy.data.cameras.new('cam'); CAM = bpy.data.objects.new('cam', cam); S.collection.objects.link(CAM); S.camera = CAM; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36; cam.clip_end = 6000; cam.clip_start = .05
def shoot(p, q, mm=30, fs=None, focus=None, shake=0.0, t=0.0, roll=0.0):
    p, q = Vector(p), Vector(q); CAM.location = p + Vector((math.sin(t*23.1) + .6*math.sin(t*37), math.cos(t*19.7), math.sin(t*29.3)))*shake; CAM.rotation_euler = ((q - p).to_track_quat('-Z', 'Y') @ Quaternion((0, 0, 1), roll)).to_euler(); cam.lens = mm; cam.dof.use_dof = fs is not None
    if fs: cam.dof.aperture_fstop = fs; cam.dof.focus_distance = (Vector(focus or q) - p).length
S.render.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.samples = 24; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .05; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 5; cy.diffuse_bounces = 2; cy.glossy_bounces = 3; cy.transparent_max_bounces = 14; cy.caustics_reflective = False; cy.caustics_refractive = False; cy.sample_clamp_indirect = 4; cy.sample_clamp_direct = 12
S.render.resolution_x, S.render.resolution_y = 1080, 1920; S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 96; S.render.use_persistent_data = True
S.view_settings.view_transform = 'Khronos PBR Neutral'; S.view_settings.exposure = .35
