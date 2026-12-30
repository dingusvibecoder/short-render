"""Photoreal-leaning parody: a fake-rich course seller. Cycles on GitHub runners.
blender -b --python scene.py -- part parts        (or: -- stills f1,f2,...)"""
import bpy, bmesh, sys, os, json, math, random
from mathutils import Vector, Quaternion, Matrix
HERE = os.getcwd()
ARGS = sys.argv[sys.argv.index('--') + 1:]
T = json.load(open('timeline.json'))
FPS, TOTAL, ENV, LINES = T['fps'], T['total'], T['env'], T['lines']
rnd = random.Random(7)

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
S = bpy.context.scene

def coll(name):
    c = bpy.data.collections.new(name); S.collection.children.link(c); return c
LUX, GARAGE, ALWAYS = coll('lux'), coll('garage'), coll('always')
CUR = [ALWAYS]

def mat(name, color, rough=0.5, metal=0.0, emit=None, strength=0.0, coat=0.0, trans=0.0, sheen=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    def s(k, v):
        if k in p.inputs: p.inputs[k].default_value = v
    s('Base Color', (*color, 1)); s('Roughness', rough); s('Metallic', metal)
    s('Coat Weight', coat); s('Coat Roughness', 0.03); s('Transmission Weight', trans); s('Sheen Weight', sheen)
    if emit: s('Emission Color', (*emit, 1)); s('Emission Strength', strength)
    return m

def noisy(m, c1, c2, scale, detail=8, distort=0.0, bump=0.0):
    nt = m.node_tree; p = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise'); r = nt.nodes.new('ShaderNodeValToRGB')
    n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail; n.inputs['Distortion'].default_value = distort
    r.color_ramp.elements[0].position = 0.4; r.color_ramp.elements[0].color = (*c1, 1)
    r.color_ramp.elements[1].position = 0.62; r.color_ramp.elements[1].color = (*c2, 1)
    nt.links.new(tc.outputs['Object'], n.inputs['Vector']); nt.links.new(n.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], p.inputs['Base Color'])
    if bump:
        b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = 0.02
        nt.links.new(n.outputs['Fac'], b.inputs['Height']); nt.links.new(b.outputs['Normal'], p.inputs['Normal'])
    return m

def link(o):
    CUR[0].objects.link(o); return o

def mesh(name, verts, faces, m, smooth=False):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    if m: me.materials.append(m)
    for p in me.polygons: p.use_smooth = smooth
    return link(bpy.data.objects.new(name, me))

def box(name, size, loc, m, bevel=0.0, rot=(0, 0, 0), seg=2):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    if bevel: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=min(bevel, min(size) * 0.45), segments=seg, affect='EDGES', profile=0.5)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.materials.append(m)
    for p in me.polygons: p.use_smooth = bevel > 0
    o = link(bpy.data.objects.new(name, me)); o.location = loc; o.rotation_euler = rot; return o

def cyl(name, r, h, loc, m, seg=40, rot=(0, 0, 0), r2=None, bevel=0.0):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    if bevel: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > 0.6], offset=bevel, segments=3, affect='EDGES')
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    try: me.set_sharp_from_angle(angle=0.7)
    except Exception: pass
    o = link(bpy.data.objects.new(name, me)); o.location = loc; o.rotation_euler = rot; return o

def torus(name, R, r, loc, m, rot=(0, 0, 0), seg=48, rs=12, sq=(1, 1, 1)):
    v, f = [], []
    for i in range(seg):
        a = i / seg * math.tau
        for j in range(rs):
            b = j / rs * math.tau
            v.append(((R + r * math.cos(b)) * math.cos(a) * sq[0], (R + r * math.cos(b)) * math.sin(a) * sq[1], r * math.sin(b) * sq[2]))
    for i in range(seg):
        for j in range(rs):
            f.append((i * rs + j, ((i + 1) % seg) * rs + j, ((i + 1) % seg) * rs + (j + 1) % rs, i * rs + (j + 1) % rs))
    o = mesh(name, v, f, m, True); o.location = loc; o.rotation_euler = rot; return o

def text(body, size, loc, m, rot=(math.pi / 2, 0, 0), extrude=0.003):
    c = bpy.data.curves.new('t', 'FONT'); c.body = body; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = extrude
    o = link(bpy.data.objects.new('txt', c)); o.location = loc; o.rotation_euler = rot; c.materials.append(m); return o

def area(name, loc, energy, color, size, aim):
    l = bpy.data.lights.new(name, 'AREA'); l.energy = energy; l.color = color; l.size = size
    o = link(bpy.data.objects.new(name, l)); o.location = loc
    o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o

# ---------------- materials
gold = mat('gold', (0.83, 0.56, 0.18), 0.22, 1.0)
chrome = mat('chrome', (0.8, 0.8, 0.82), 0.08, 1.0)
black = mat('black', (0.012, 0.012, 0.014), 0.25, 0.0, coat=0.6)
lens = mat('lens', (0.01, 0.012, 0.015), 0.04, 0.9)
marble = noisy(mat('marble', (0.8, 0.8, 0.78), 0.07, coat=0.5), (0.62, 0.6, 0.57), (0.86, 0.85, 0.82), 1.1, 14, 2.6)
darkwood = noisy(mat('wood', (0.08, 0.035, 0.015), 0.22, coat=0.7), (0.035, 0.014, 0.006), (0.11, 0.048, 0.018), 3.0, 6, 3.0)
leather = noisy(mat('leather', (0.06, 0.028, 0.016), 0.38), (0.05, 0.022, 0.012), (0.075, 0.034, 0.019), 60, 4, bump=0.25)
wall = noisy(mat('wall', (0.2, 0.18, 0.16), 0.8), (0.19, 0.17, 0.15), (0.22, 0.2, 0.18), 25, 5, bump=0.06)
cashm = noisy(mat('cash', (0.2, 0.36, 0.2), 0.65), (0.14, 0.27, 0.15), (0.34, 0.5, 0.3), 45, 5)
band = mat('band', (0.85, 0.82, 0.7), 0.6)
glass = mat('glass', (0.9, 0.95, 0.93), 0.02, trans=1.0)
champ = mat('champ', (0.02, 0.09, 0.04), 0.08, coat=1.0)
leaf = noisy(mat('leaf', (0.03, 0.12, 0.03), 0.45), (0.015, 0.07, 0.015), (0.05, 0.17, 0.04), 9)
white = mat('white', (0.8, 0.8, 0.8), 0.45)
card = noisy(mat('cardboard', (0.36, 0.22, 0.11), 0.9), (0.31, 0.19, 0.095), (0.4, 0.255, 0.13), 35, 6, bump=0.15)
concrete = noisy(mat('concrete', (0.25, 0.25, 0.24), 0.85), (0.19, 0.19, 0.18), (0.3, 0.29, 0.28), 3, 12, bump=0.1)
tape = mat('tape', (0.55, 0.45, 0.22), 0.25)

# ---------------- the man
bpy.ops.import_scene.gltf(filepath=os.path.join(HERE, 'suit.glb'))
MAN = list(bpy.context.selected_objects) or list(S.collection.objects)
for o in list(MAN):
    for c in o.users_collection: c.objects.unlink(o)
    ALWAYS.objects.link(o)
ARM = next(o for o in MAN if o.type == 'ARMATURE')
ARM.animation_data_clear()
for m in bpy.data.materials:
    if not m.use_nodes: continue
    p = m.node_tree.nodes.get('Principled BSDF')
    if not p: continue
    n = m.name.lower()
    if 'young' in n or 'skin' in n or 'body' in n:
        p.inputs['Roughness'].default_value = 0.46
        p.inputs['Subsurface Weight'].default_value = 0.35; p.inputs['Subsurface Scale'].default_value = 0.008
        tx = m.node_tree.nodes.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value = 420
        b = m.node_tree.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = 0.18; b.inputs['Distance'].default_value = 0.004
        m.node_tree.links.new(tx.outputs['Fac'], b.inputs['Height']); m.node_tree.links.new(b.outputs['Normal'], p.inputs['Normal'])
    if 'suit' in n: p.inputs['Roughness'].default_value = 0.62; p.inputs['Sheen Weight'].default_value = 0.25
    if 'shoes' in n or 'teeth' in n:
        for lk in list(p.inputs['Base Color'].links): m.node_tree.links.remove(lk)
        p.inputs['Base Color'].default_value = (0.015, 0.012, 0.01, 1) if 'shoes' in n else (0.62, 0.55, 0.45, 1)
        p.inputs['Roughness'].default_value = 0.18 if 'shoes' in n else 0.3
bpy.context.view_layer.update()

def bhead(name, tail=False):
    b = ARM.data.bones[name]; return ARM.matrix_world @ (b.tail_local if tail else b.head_local)
HEADZ = bhead('head').z
HEAD_C = bhead('head') + Vector((0, -0.01, 0.075))

def pose(name, *turns):
    """turns: (world axis, angle) applied in the bone's rest frame"""
    pb = ARM.pose.bones[name]; R = (ARM.matrix_world @ ARM.data.bones[name].matrix_local).to_quaternion()
    q = Quaternion()
    for ax, a in turns: q = Quaternion(ax, a) @ q
    pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = R.inverted() @ q @ R

X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)

def attach(o, bone):
    """keep the object where it is now, then follow the bone"""
    bpy.context.view_layer.update()
    w = o.matrix_world.copy()
    o.parent = ARM; o.parent_type = 'BONE'; o.parent_bone = bone
    bpy.context.view_layer.update()
    o.matrix_world = w

CUR[0] = ALWAYS
# where the eyes are, measured from the eyeball mesh
eyes = next(o for o in MAN if o.type == 'MESH' and 'low-poly' in o.name)
pts = [eyes.matrix_world @ v.co for v in eyes.data.vertices]
EZ = sum(p.z for p in pts) / len(pts); EY = min(p.y for p in pts)
acc = []
for sx in (-1, 1):
    ex = sum(p.x for p in pts if p.x * sx > 0) / max(1, sum(1 for p in pts if p.x * sx > 0))
    fy = EY - 0.022
    lz = EZ - 0.002
    v = [(ex + math.cos(a) * 0.027 * (1 + 0.06 * math.cos(2 * a)), fy + abs(math.cos(a)) * 0.004, lz + math.sin(a) * 0.019) for a in [i / 24 * math.tau for i in range(24)]]
    acc.append(mesh('lens', v, [tuple(range(24))], lens))
    rim = torus('rim', 0.027, 0.0016, (ex, fy - 0.001, lz), gold, (math.pi / 2, 0, 0), sq=(1.03, 0.72, 1)); acc.append(rim)
    ear = sx * 0.078
    acc.append(box('temple', (0.004, 0.11, 0.004), ((ex + sx * 0.027 + ear) / 2, fy + 0.055, lz + 0.006), gold, rot=(0, 0, -math.atan2(ear - (ex + sx * 0.027), 0.11))))
acc.append(box('bridge', (0.022, 0.003, 0.003), (0, EY - 0.024, EZ + 0.006), gold))
for o in acc: attach(o, 'head')
# chain
nk = bhead('neck_01')
chain = []
for i in range(64):
    a = i / 64 * math.tau
    front = (1 - math.cos(a)) / 2  # a = pi is the front
    px = math.sin(a) * 0.085
    py = nk.y + 0.012 + math.cos(a) * 0.075 - 0.055 * front ** 3
    pz = nk.z + 0.03 - 0.19 * front ** 2.2
    py = py - 0.045 * front ** 2
    l = torus('link', 0.0065, 0.0022, (px, py, pz), gold, (math.pi / 2 if i % 2 else 0, 0, a), 12, 6); chain.append(l)
for o in chain: attach(o, 'spine_03')
# watch
wp = bhead('lowerarm_l').lerp(bhead('hand_l'), 1.04); axis = (bhead('hand_l') - bhead('lowerarm_l')).normalized()
q = axis.to_track_quat('Z', 'Y')
w1 = torus('watchband', 0.036, 0.011, wp, gold, q.to_euler(), sq=(1, 0.85, 1.4))
out = Vector((0, -1, 0)); out = (out - axis * out.dot(axis)).normalized()
w2 = cyl('dial', 0.033, 0.012, wp + out * 0.04, gold, rot=out.to_track_quat('Z', 'Y').to_euler(), bevel=0.003)
w3 = cyl('face', 0.027, 0.004, wp + out * 0.047, mat('dialface', (0.02, 0.03, 0.08), 0.05, 0.6), rot=out.to_track_quat('Z', 'Y').to_euler())
for o in (w1, w2, w3): attach(o, 'lowerarm_l')

# ---------------- penthouse
CUR[0] = LUX
box('floor', (9, 9, 0.1), (0, 0.5, -0.05), marble)
for x in (-3.0, -1.0, 1.0, 3.0):
    box('mullion', (0.06, 0.08, 3.4), (x, 2.6, 1.7), black, 0.008)
for z in (0.06, 3.1):
    box('rail', (8, 0.1, 0.12), (0, 2.6, z), black, 0.01)
box('sidewall', (0.2, 6, 3.6), (-3.4, -0.4, 1.8), wall); box('sidewall2', (0.2, 6, 3.6), (3.4, -0.4, 1.8), wall)
for k in range(9):
    box('slat', (0.05, 0.09, 3.0), (-3.27, -1.5 + k * 0.45, 1.6), darkwood, 0.01)
# city at dusk, far below
tower = mat('tower', (0.02, 0.025, 0.04), 0.35, 0.3)
lit = [mat('win%d' % i, (0, 0, 0), 0.5, emit=c, strength=s) for i, (c, s) in enumerate([((1.0, 0.72, 0.36), 5), ((0.55, 0.75, 1.0), 3.5), ((1.0, 0.9, 0.7), 2)])]
CITY = []
def build_city():
    for i in range(150):
        x = rnd.uniform(-38, 38); y = rnd.uniform(14, 62); h = rnd.uniform(1.5, 8) + (y - 14) * 0.08; w = rnd.uniform(1.2, 3.2); base = -9.0
        CITY.append(box('bld', (w, w, h + 9), (x, y, base + (h + 9) / 2), tower))
        verts, faces, mats = [], [], []
        z = 0.2
        while z < h - 0.2:
            u = -w / 2 + 0.15
            while u < w / 2 - 0.2:
                if rnd.random() < 0.36:
                    n = len(verts); yy = y - w / 2 - 0.02
                    verts += [(x + u, yy, z), (x + u + 0.13, yy, z), (x + u + 0.13, yy, z + 0.2), (x + u, yy, z + 0.2)]
                    faces.append((n, n + 1, n + 2, n + 3)); mats.append(0 if rnd.random() < 0.6 else 1 if rnd.random() < 0.5 else 2)
                u += 0.3
            z += 0.45
        if faces:
            o = mesh('wins', verts, faces, lit[0]); o.data.materials.append(lit[1]); o.data.materials.append(lit[2])
            for p, mi in zip(o.data.polygons, mats): p.material_index = mi
            CITY.append(o)
build_city()
# sofa chair, desk, props
def chair(x, y, rz):
    R = Matrix.Rotation(rz, 4, 'Z')
    for n, s, p in [('seat', (0.8, 0.72, 0.2), (0, 0, 0.4)), ('back', (0.82, 0.2, 0.85), (0, 0.34, 0.8)), ('armL', (0.18, 0.74, 0.34), (-0.46, 0, 0.56)), ('armR', (0.18, 0.74, 0.34), (0.46, 0, 0.56))]:
        box(n, s, Vector((x, y, 0)) + R @ Vector(p), leather, 0.07, (0, 0, rz), 4)
    for dx in (-0.36, 0.36):
        for dy in (-0.3, 0.3):
            cyl('leg', 0.025, 0.3, Vector((x, y, 0.15)) + R @ Vector((dx, dy, 0)), gold)
chair(1.45, 1.1, -0.5)
def plant(x, y, s=1.0):
    cyl('pot', 0.2 * s, 0.45 * s, (x, y, 0.22 * s), black, r2=0.26 * s, bevel=0.01)
    for i in range(130):
        a = rnd.uniform(0, math.tau); r = rnd.uniform(0.03, 0.42) * s; z = rnd.uniform(0.5, 1.55) * s
        c = Vector((x + math.cos(a) * r, y + math.sin(a) * r, z))
        d = Vector((math.cos(a), math.sin(a), rnd.uniform(-0.4, 0.5))).normalized() * 0.19 * s
        side = d.cross(Vector((0, 0, 1))).normalized() * 0.05 * s
        mesh('leaf', [c, c + d * 0.5 + side, c + d, c + d * 0.5 - side], [(0, 1, 2, 3)], leaf)
plant(-2.3, 1.9, 1.2); plant(2.6, 1.6, 0.9)
def stack(x, y, z, n, rz=0.0):
    for i in range(n):
        j = (rnd.uniform(-0.004, 0.004), rnd.uniform(-0.004, 0.004))
        a = rz + rnd.uniform(-0.06, 0.06)
        box('bill', (0.16, 0.072, 0.022), (x + j[0], y + j[1], z + 0.012 + i * 0.023), cashm, 0.003, (0, 0, a))
        box('wrap', (0.035, 0.074, 0.0235), (x + j[0], y + j[1], z + 0.012 + i * 0.023), band, 0.002, (0, 0, a))
def bottle(x, y, z):
    cyl('bot', 0.048, 0.22, (x, y, z + 0.11), champ, bevel=0.012); cyl('shoulder', 0.048, 0.06, (x, y, z + 0.25), champ, r2=0.016)
    cyl('neck', 0.016, 0.07, (x, y, z + 0.31), champ); cyl('foil', 0.019, 0.05, (x, y, z + 0.355), gold, bevel=0.004)
    cyl('label', 0.0488, 0.08, (x, y, z + 0.11), gold)
def flute(x, y, z):
    cyl('foot', 0.032, 0.006, (x, y, z + 0.003), glass); cyl('stem', 0.004, 0.09, (x, y, z + 0.05), glass); cyl('bowl', 0.012, 0.13, (x, y, z + 0.16), glass, r2=0.03)
# side table with the loot, to the man's left of frame
box('tabletop', (1.2, 0.55, 0.05), (-0.95, 0.05, 0.86), darkwood, 0.012)
for dx in (-0.54, 0.54):
    box('tleg', (0.05, 0.45, 0.84), (-0.95 + dx, 0.05, 0.42), gold, 0.008)
for i, (dx, dy, n) in enumerate([(-0.38, -0.1, 6), (-0.2, -0.13, 9), (-0.02, -0.09, 4), (-0.3, 0.08, 7), (-0.11, 0.09, 11), (0.3, -0.12, 3)]):
    stack(-0.95 + dx, 0.05 + dy, 0.885, n, rnd.uniform(-0.2, 0.2))
bottle(-0.6, 0.14, 0.885); flute(-0.47, 0.0, 0.885)
# a trophy and framed quote
cyl('plinth', 0.2, 0.9, (2.0, 2.1, 0.45), marble, bevel=0.015)
torus('loop', 0.17, 0.05, (2.0, 2.1, 1.16), gold, (math.pi / 2.3, 0.4, 0)); cyl('base', 0.1, 0.05, (2.0, 2.1, 0.93), gold, bevel=0.008)
area('key', (-1.6, -2.0, 2.5), 75, (1.0, 0.82, 0.62), 1.2, (0, 0, 1.45))
area('fill', (2.2, -1.6, 1.6), 22, (0.62, 0.75, 1.0), 1.8, (0, 0, 1.3))
area('rim', (1.3, 1.5, 2.6), 90, (1.0, 0.55, 0.3), 0.7, (0, 0, 1.55))
area('ceil', (0, 0.4, 3.2), 40, (1.0, 0.86, 0.68), 2.5, (0, 0.4, 0))

# ---------------- the supercar (his "car")
paint = mat('paint', (0.75, 0.42, 0.01), 0.16, 0.55, coat=1.0)
tyre = mat('tyre', (0.012, 0.012, 0.012), 0.75)
def loft(name, sections, m, sub=2):
    v, f = [], []
    n = len(sections[0][1])
    for x, ring in sections:
        v += [(x, y, z) for y, z in ring]
    for i in range(len(sections) - 1):
        for j in range(n):
            f.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    f.append(tuple(range(n))[::-1]); f.append(tuple(range((len(sections) - 1) * n, len(sections) * n)))
    o = mesh(name, v, f, m, True)
    md = o.modifiers.new('s', 'SUBSURF'); md.levels = sub; md.render_levels = sub
    return o
def ring(w, z0, z1, top=0.72):
    return [(-w * 0.82, z0), (-w, z0 + 0.1), (-w, (z0 + z1) * 0.52), (-w * top, z1), (-w * 0.3, z1 + 0.015), (w * 0.3, z1 + 0.015), (w * top, z1), (w, (z0 + z1) * 0.52), (w, z0 + 0.1), (w * 0.82, z0)]
def car(cx, cy, rz):
    parts = []
    before = set(CUR[0].objects)
    parts.append(loft('body', [(-2.2, ring(0.55, 0.24, 0.42)), (-2.05, ring(0.86, 0.17, 0.52)), (-1.35, ring(0.99, 0.19, 0.7)), (-0.6, ring(0.94, 0.2, 0.74)), (0.55, ring(0.96, 0.2, 0.82)), (1.4, ring(1.01, 0.22, 0.9)), (2.05, ring(0.93, 0.28, 0.86)), (2.18, ring(0.75, 0.36, 0.74))], paint))
    parts.append(loft('canopy', [(-0.85, ring(0.62, 0.68, 0.74, 0.6)), (-0.25, ring(0.7, 0.68, 1.04, 0.55)), (0.45, ring(0.68, 0.7, 1.13, 0.55)), (1.15, ring(0.62, 0.74, 1.0, 0.55)), (1.75, ring(0.5, 0.78, 0.86, 0.6))], mat('tint', (0.004, 0.006, 0.01), 0.14, 0.6)))
    for x in (-1.38, 1.42):
        for y in (-0.9, 0.9):
            sgn = 1 if y > 0 else -1
            parts.append(cyl('arch', 0.43, 0.12, (x, y + sgn * 0.045, 0.36), black, rot=(math.pi / 2, 0, 0)))
            parts.append(torus('tyre', 0.27, 0.095, (x, y + sgn * 0.12, 0.36), tyre, (math.pi / 2, 0, 0), 56, 16, (1, 1, 1.15)))
            parts.append(cyl('disc', 0.2, 0.03, (x, y + sgn * 0.12, 0.36), black, rot=(math.pi / 2, 0, 0)))
            parts.append(torus('rimr', 0.215, 0.016, (x, y + sgn * 0.19, 0.36), chrome, (math.pi / 2, 0, 0)))
            for k in range(7):
                a = k / 7 * math.tau
                parts.append(box('spoke', (0.21, 0.025, 0.035), (x + math.cos(a) * 0.105, y + sgn * 0.185, 0.36 + math.sin(a) * 0.105), chrome, 0.008, (0, -a, 0)))
            parts.append(cyl('hub', 0.05, 0.05, (x, y + sgn * 0.195, 0.36), gold, rot=(math.pi / 2, 0, 0), bevel=0.008))
    hl = mat('headlight', (1, 1, 1), 0.1, emit=(0.85, 0.92, 1.0), strength=14)
    tl = mat('tail', (0.3, 0, 0), 0.2, emit=(1.0, 0.03, 0.02), strength=8)
    for y in (-0.56, 0.56):
        parts.append(box('lamp', (0.16, 0.3, 0.035), (-2.05, y, 0.505), hl, 0.012, (0, -0.25, -0.35 if y > 0 else 0.35)))
        parts.append(box('tl', (0.05, 0.42, 0.05), (2.17, y, 0.66), tl, 0.015))
        parts.append(box('mirror', (0.14, 0.2, 0.08), (-0.5, y * 1.95, 0.9), paint, 0.03))
        parts.append(box('intake', (0.55, 0.05, 0.17), (0.7, y * 1.73, 0.5), black, 0.02, (0, -0.2, 0)))
    parts.append(box('splitter', (0.5, 1.6, 0.04), (-2.0, 0, 0.17), black, 0.012))
    parts.append(box('wing', (0.3, 1.7, 0.035), (2.05, 0, 1.03), black, 0.012, (0, -0.1, 0)))
    for y in (-0.55, 0.55):
        parts.append(box('strut', (0.08, 0.035, 0.2), (2.02, y, 0.93), black, 0.008))
    root = link(bpy.data.objects.new('carroot', None))
    for p in set(CUR[0].objects) - before - {root}:
        p.parent = root
    root.location = (cx, cy, 0); root.rotation_euler = (0, 0, rz)
    return root
# the showroom stage sits far to one side so it never shows in the other shots
CARSHOW = coll('carshow'); CUR[0] = CARSHOW
OX = 40.0
box('cfloor', (16, 14, 0.1), (OX, 0, -0.05), mat('gloss', (0.015, 0.015, 0.018), 0.06, 0.4, coat=1.0))
car(OX + 0.35, 0.85, math.radians(24))
for x in (-3.5, -1.2, 1.2, 3.5):
    box('tube', (0.07, 0.07, 3.6), (OX + x, 4.2, 1.8), mat('neon', (0, 0, 0), 0.5, emit=(0.6, 0.2, 1.0) if x < 0 else (0.1, 0.7, 1.0), strength=9), 0.02)
box('cwall', (14, 0.2, 5), (OX, 4.5, 2.5), mat('cw', (0.012, 0.012, 0.018), 0.4))
area('c1', (OX - 2.5, -2.5, 3.0), 260, (1.0, 0.92, 0.82), 2.0, (OX, 0, 0.8))
area('c2', (OX + 3.0, -0.5, 2.2), 130, (0.55, 0.7, 1.0), 1.2, (OX, 0.5, 0.7))
area('c3', (OX, 2.8, 3.2), 200, (0.9, 0.5, 1.0), 2.5, (OX, 0.5, 0.5))

# ---------------- the truth: dad's garage
CUR[0] = GARAGE
box('gfloor', (9, 9, 0.1), (0, 0.5, -0.05), concrete)
box('gwall', (9, 0.2, 4), (0, 2.75, 2), concrete)
box('gside', (0.2, 6, 4), (-3.4, -0.4, 2), concrete); box('gside2', (0.2, 6, 4), (3.4, -0.4, 2), concrete)
# the "penthouse view" is a printed sheet on the wall
sheet = mat('print', (0.05, 0.02, 0.09), 0.5, emit=(0.16, 0.07, 0.2), strength=0.7)
box('banner', (1.9, 0.02, 2.0), (0, 2.6, 1.45), sheet)
for i in range(22):
    w = rnd.uniform(0.07, 0.16); h = rnd.uniform(0.3, 1.25); x = rnd.uniform(-0.85, 0.85)
    box('pb', (w, 0.012, h), (x, 2.585 - rnd.uniform(0, 0.01), 0.47 + h / 2), tower)
    for k in range(int(h * 14)):
        if rnd.random() < 0.45:
            box('pw', (0.018, 0.006, 0.022), (x + rnd.uniform(-w / 2.6, w / 2.6), 2.57, 0.5 + rnd.uniform(0, h - 0.06)), lit[0])
for dx in (-0.95, 0.95):
    for z in (2.42, 0.5):
        box('tp', (0.18, 0.008, 0.055), (dx, 2.57, z), tape, rot=(0, math.radians(45 if dx * (z - 1) > 0 else -45), 0))
def carton(x, y, z, s, rz):
    box('carton', s, (x, y, z + s[2] / 2), card, 0.012, (0, 0, rz))
    box('ctape', (s[0] * 0.16, s[1] * 1.005, 0.004), (x, y, z + s[2] + 0.001), tape, rot=(0, 0, rz))
carton(1.55, 1.9, 0, (0.7, 0.55, 0.5), 0.2); carton(1.6, 1.95, 0.5, (0.55, 0.45, 0.4), -0.3); carton(-1.9, 2.0, 0, (0.8, 0.6, 0.55), -0.15)
text("DAD'S TOOLS", 0.085, (-1.9, 1.67, 0.32), black, (math.pi / 2, 0, -0.15))
# washing machine
box('washer', (0.7, 0.65, 0.95), (1.05, 2.25, 0.475), white, 0.04, seg=3)
torus('door', 0.2, 0.035, (1.05, 1.9, 0.47), chrome, (math.pi / 2, 0, 0)); cyl('wglass', 0.19, 0.02, (1.05, 1.915, 0.47), lens, rot=(math.pi / 2, 0, 0))
# shelves and a bike wheel
for z in (1.6, 2.1):
    box('shelf', (1.2, 0.3, 0.04), (-1.8, 2.5, z), darkwood, 0.008)
    for k in range(5):
        cyl('can', 0.07, rnd.uniform(0.14, 0.24), (-2.3 + k * 0.24, 2.48, z + 0.12), mat('can%d%d' % (k, int(z * 10)), (rnd.random() * 0.6, rnd.random() * 0.4, rnd.random() * 0.5), 0.35, 0.4), bevel=0.008)
torus('bikew', 0.34, 0.025, (2.3, 2.6, 1.9), tyre, (math.pi / 2, 0, 0)); torus('bikerim', 0.31, 0.01, (2.3, 2.6, 1.9), chrome, (math.pi / 2, 0, 0))
for k in range(10):
    box('bspoke', (0.62, 0.004, 0.004), (2.3, 2.6, 1.9), chrome, rot=(0, k / 10 * math.pi, 0))
# cardboard "supercar" standee: flat side view, crayon wheels
prof = [(-0.85, 0.1), (-0.86, 0.24), (-0.5, 0.33), (-0.2, 0.36), (0.05, 0.53), (0.35, 0.53), (0.6, 0.4), (0.86, 0.43), (0.85, 0.1)]
v = [(x - 1.35, 1.35, z) for x, z in prof]
o = mesh('standee', v, [tuple(range(len(v)))], mat('yellowcard', (0.6, 0.38, 0.02), 0.85))
sd = o.modifiers.new('t', 'SOLIDIFY'); sd.thickness = 0.02
for dx in (-0.52, 0.55):
    cyl('cw', 0.14, 0.02, (-1.35 + dx, 1.32, 0.14), black, rot=(math.pi / 2, 0, 0)); torus('cwr', 0.07, 0.012, (-1.35 + dx, 1.3, 0.14), chrome, (math.pi / 2, 0, 0))
text('LAMBO (real)', 0.11, (-1.35, 1.32, 0.29), black)
# same table, fake money
box('gtable', (1.2, 0.55, 0.05), (-0.8, 0.05, 0.86), card, 0.012)
for dx in (-0.54, 0.54):
    box('gtl', (0.05, 0.45, 0.84), (-0.8 + dx, 0.05, 0.42), darkwood, 0.008)
stack(-1.15, -0.05, 0.885, 2); stack(-0.9, 0.0, 0.885, 1)
box('sign', (0.62, 0.015, 0.2), (-0.62, -0.235, 0.72), white, 0.004)
text('PLAY MONEY', 0.085, (-0.62, -0.245, 0.72), mat('red', (0.45, 0.01, 0.01), 0.6))
# apple juice instead of champagne
cyl('juice', 0.06, 0.2, (-0.58, 0.1, 0.985), mat('juice', (0.75, 0.38, 0.02), 0.1, trans=0.7), bevel=0.02); cyl('cap', 0.028, 0.03, (-0.58, 0.1, 1.1), mat('cap', (0.02, 0.2, 0.6), 0.4))
cyl('bulb', 0.05, 0.08, (0.6, 1.2, 2.75), mat('bulb', (0, 0, 0), 0.5, emit=(1.0, 0.8, 0.5), strength=25))
area('g1', (0.4, -0.3, 3.0), 90, (1.0, 0.9, 0.75), 0.5, (0, 0.8, 0.8))
area('g2', (-1.8, -2.2, 2.0), 35, (0.8, 0.86, 1.0), 1.5, (0, 0.5, 1.0))
# Mom is off screen. Her slipper is not.
rubber = mat('slipper', (0.05, 0.16, 0.5), 0.55)
SLIP = link(bpy.data.objects.new('slip', None))
for o in (box('sole', (0.27, 0.11, 0.028), (0, 0, 0), rubber, 0.014, seg=4), torus('strap', 0.05, 0.011, (0.055, 0, 0.018), mat('strap', (0.7, 0.45, 0.02), 0.4), (0, math.pi / 2, 0), sq=(0.75, 1, 1))):
    o.parent = SLIP
area('door', (2.6, 1.6, 2.0), 60, (1.0, 0.75, 0.5), 0.6, (0.6, 0.6, 1.2))

# ---------------- camera, render
cam = bpy.data.cameras.new('cam'); CAM = bpy.data.objects.new('cam', cam); S.collection.objects.link(CAM); S.camera = CAM
cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36
wd = bpy.data.worlds.new('w'); S.world = wd; wd.use_nodes = True
nt = wd.node_tree; bg = nt.nodes['Background']
tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); ramp = nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], mr.inputs['Value'])
mr.inputs['From Min'].default_value = -0.1; mr.inputs['From Max'].default_value = 0.5
e = ramp.color_ramp.elements
e[0].position = 0.0; e[0].color = (0.25, 0.08, 0.09, 1); e[1].position = 1.0; e[1].color = (0.012, 0.022, 0.07, 1)
for pos, col in ((0.22, (1.0, 0.33, 0.09, 1)), (0.4, (0.65, 0.2, 0.22, 1)), (0.65, (0.09, 0.08, 0.2, 1))):
    el = ramp.color_ramp.elements.new(pos); el.color = col
nt.links.new(mr.outputs['Result'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 1.1
S.render.engine = 'CYCLES'
cy = S.cycles; cy.device = 'CPU'; cy.samples = 40; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.03
cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 6; cy.transparent_max_bounces = 8
cy.caustics_reflective = False; cy.caustics_refractive = False; cy.sample_clamp_indirect = 8
S.render.resolution_x, S.render.resolution_y = 720, 1280
S.render.image_settings.file_format = 'PNG'
S.render.use_persistent_data = True
S.view_settings.view_transform = 'AgX'
try: S.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass

KEYS = [o.data.shape_keys.key_blocks for o in MAN if o.type == 'MESH' and o.data.shape_keys]
def face(**v):
    for kb in KEYS:
        for k in kb:
            if k.name != 'Basis': k.value = v.get(k.name, 0.0)

def smooth(a, b, x):
    u = max(0.0, min(1.0, (x - a) / (b - a))); return u * u * (3 - 2 * u)

def state(f):
    t = f / FPS
    i = 0
    for k, l in enumerate(LINES):
        if t >= l['start'] - 0.22: i = k
    l = LINES[i]; shot = l['shot']; nxt = LINES[i + 1]['start'] - 0.22 if i + 1 < len(LINES) else TOTAL / FPS
    a = l['start'] - 0.22 if i else 0.0
    u = max(0.0, min(1.0, (t - a) / (nxt - a))); since = t - a
    talking = l['who'] == 'B'
    m = ENV[min(f, len(ENV) - 1)] if talking else 0.0
    if 0 < f < len(ENV) - 1 and talking: m = (ENV[f - 1] + 2 * ENV[f] + ENV[f + 1]) / 4
    garage = shot.startswith('reveal'); carshot = shot == 'car'
    LUX.hide_render = garage or carshot; GARAGE.hide_render = not garage; CARSHOW.hide_render = not carshot
    # body
    sway = math.sin(t * 1.7) * 0.018
    ARM.location = (OX - 0.85, -1.35, 0) if carshot else (0, 0, 0)
    ARM.rotation_euler = (0, 0, sway * 0.6 + (0.2 if carshot else 0))
    g = math.sin(t * 5.3) * 0.12 * m
    la = [(Y, 0.66), (X, -0.05)]; lf = [(X, -0.15)]; ra = [(Y, -0.66), (X, -0.05)]; rf = [(X, -0.15)]; lh = []; rh = []
    head = [(X, 0.035 * math.sin(t * 6.1) * m + 0.012 * math.sin(t * 1.3)), (Z, 0.07 * math.sin(t * 2.2) * (0.4 + m)), (Y, 0.03 * math.sin(t * 1.1))]
    if shot == 'close':
        ra = [(Y, -0.6), (X, -0.45)]; rf = [(X, -1.55 + g), (Y, -0.15)]
    elif shot == 'window':
        ra = [(Y, -0.45), (X, -0.3)]; rf = [(X, -1.1 + g), (Z, -0.25)]; la = [(Y, 0.45), (X, -0.3)]; lf = [(X, -1.1 - g), (Z, 0.25)]
    elif shot == 'desk':
        k = smooth(0.2, 0.9, since); ra = [(Y, -0.62), (X, -0.25 * k)]; rf = [(X, -0.9 * k + g)]; head += [(X, 0.16 * smooth(1.6, 2.1, since) * (1 - smooth(2.7, 3.2, since)))]
    elif shot == 'car':
        la = [(Y, 0.3), (X, -0.1), (Z, 0.2)]; lf = [(X, -0.35), (Y, -0.35 + g)]
        ra = [(Y, -0.7)]
    elif shot == 'watch':
        k = smooth(0.0, 0.5, since); la = [(Y, 0.66 - 0.16 * k), (X, -0.65 * k)]; lf = [(X, -1.75 * k), (Z, -0.9 * k)]
        head += [(Z, 0.12)]
    elif shot == 'push':
        ra = [(Y, -0.5), (X, -0.5)]; rf = [(X, -1.5 + g)]; la = [(Y, 0.5), (X, -0.5)]; lf = [(X, -1.5 - g)]
    elif shot == 'reveal':
        k = smooth(0.0, 0.35, since); ra = [(Y, -0.66 + 0.2 * k)]; la = [(Y, 0.66 - 0.2 * k)]; rf = [(X, -0.3 * k)]; lf = [(X, -0.3 * k)]
        head += [(Z, -0.4 * k)]
    else:
        ra = [(Y, -0.3), (X, -0.6)]; rf = [(X, -1.3 + g * 2), (Z, -0.2)]; head += [(Z, -0.4 * (1 - smooth(0.4, 0.9, since)))]
    pose('upperarm_r', *ra); pose('lowerarm_r', *rf); pose('upperarm_l', *la); pose('lowerarm_l', *lf)
    pose('head', *head); pose('spine_02', (X, 0.012 * math.sin(t * 2.4)), (Z, sway))
    curl = 0.25
    for side in 'lr':
        for fg in ('index', 'middle', 'ring', 'pinky'):
            for seg in ('01', '02', '03'):
                c = curl
                if shot in ('close', 'push') and side == 'r' and fg == 'index': c = 0.0
                elif shot in ('close', 'push') and side == 'r': c = 0.75
                pose(f'{fg}_{seg}_{side}', (Y, c if side == 'l' else -c))
    blink = 1.0 if (f % 83) in (0, 1, 2) or (f % 217) in (40, 41) else 0.0
    v = dict(open=min(0.42, m * 0.42), blink=blink)
    if shot == 'reveal': v.update(wide=0.8 * smooth(0, 0.3, since), open=0.28, fear=0.5)
    elif shot == 'reveal2': v.update(sad=0.45)
    elif shot == 'push': v.update(wide=0.25 * m)
    elif shot == 'desk': v.update(squint=0.35)
    else: v.update(squint=0.2 * m)
    face(**v)
    hit = 0.0
    if garage:
        hits = next(x for x in LINES if x['shot'] == 'reveal')
        ht = hits['start'] + hits['dur'] - 0.25
        k = (t - ht + 0.45) / 0.45
        SLIP.hide_render = False
        for o in SLIP.children: o.hide_render = k < 0
        if k < 1: SLIP.location = Vector((2.3, -0.5, 1.9)).lerp(Vector((0.13, -0.1, HEADZ + 0.08)), max(0, k)) + Vector((0, 0, math.sin(max(0, k) * math.pi) * 0.25))
        else:
            d = t - ht; SLIP.location = Vector((0.13 + d * 0.9, -0.2, max(0.03, HEADZ + 0.08 + d * 1.6 - d * d * 5.5)))
            hit = math.exp(-d * 6) * math.cos(d * 14)
        SLIP.rotation_euler = (t * 3, t * 17 if t < ht + 0.6 else 0, t * 5 if t < ht + 0.6 else 0.4)
        if hit: pose('head', (Y, -0.42 * hit), (Z, -0.25 * hit))
    else:
        for o in SLIP.children: o.hide_render = True
    # camera: position, target, focal length, f-stop
    hz = HEADZ + 0.06
    C = {
        'close': ((0.14 - 0.1 * u, -1.55 + 0.22 * u, hz - 0.03), (0, 0, hz - 0.1), 62, 2.0),
        'window': ((-0.75 + 0.45 * u, -3.0, hz - 0.2), (-0.1, 0, hz - 0.43), 55, 2.4),
        'desk': ((0.6 - 0.2 * u, -2.75, hz + 0.18), (-0.45, 0, hz - 0.62), 48, 3.2),
        'car': ((OX - 1.9 + 0.7 * u, -4.5 + 0.3 * u, 1.45), (OX - 0.25, 0.3, 1.02), 46, 3.5),
        'watch': ((0.55 - 0.08 * u, -1.35 + 0.15 * u, hz - 0.18), (0.14, -0.05, hz - 0.3), 70, 1.8),
        'push': ((0.02, -2.0 + 0.75 * smooth(0, 1, u), hz - 0.05), (0, 0, hz - 0.13), 66, 1.8),
        'reveal': ((0.1, -2.7 - 1.2 * smooth(0, 0.35, u), 1.55), (-0.05, 0.3, 1.05), 44, 5.0),
        'reveal2': ((-0.1, -3.9 + 1.7 * smooth(0.55, 1, u), 1.55), (-0.02, 0.2, 1.08 + 0.3 * smooth(0.55, 1, u)), 44, 3.5),
    }[shot]
    p, tg, lensmm, fstop = C
    p, tg = Vector(p), Vector(tg)
    wrist = None
    if shot == 'watch':
        bpy.context.view_layer.update()
        wrist = ARM.matrix_world @ ARM.pose.bones['hand_l'].head
        face_pt = Vector((0, -0.08, HEADZ + 0.03))
        tg = wrist.lerp(face_pt, 0.42)
        p = tg + Vector((0.25 - 0.1 * u, -1.55 + 0.2 * u, 0.02))
    hand = Vector((math.sin(t * 2.9) * 0.006 + math.sin(t * 7.1) * 0.0025, 0, math.cos(t * 2.3) * 0.006))  # hand-held
    if shot == 'reveal' and since < 0.4: hand += Vector((math.sin(f * 9) * 0.03, 0, math.cos(f * 7) * 0.03)) * (1 - since / 0.4)
    CAM.location = p + hand
    CAM.rotation_euler = (tg - p).to_track_quat('-Z', 'Y').to_euler()
    cam.lens = lensmm
    cam.dof.use_dof = True; cam.dof.aperture_fstop = fstop
    hw = Vector((ARM.location.x, ARM.location.y - 0.09, HEADZ + 0.06))
    cam.dof.focus_distance = (hw - p).length if wrist is None else (wrist - p).length

os.makedirs('frames', exist_ok=True)
if ARGS[0] == 'stills':
    todo = [int(x) for x in ARGS[1].split(',')]
    if len(ARGS) > 2: S.render.resolution_percentage = int(ARGS[2]); cy.samples = 16
else:
    part, parts = int(ARGS[0]), int(ARGS[1])
    todo = range(part, TOTAL, parts)   # interleaved so every machine gets an equal share of the slow shots
for f in todo:
    state(f); S.frame_set(1)
    S.render.filepath = os.path.join(HERE, 'frames', '%05d.png' % f)
    bpy.ops.render.render(write_still=True)
    print('frame', f, flush=True)
