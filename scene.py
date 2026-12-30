"""Body what-if: swallowed gum. Cycles on GitHub runners.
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
ROOM, BODY, ALWAYS = coll('room'), coll('body'), coll('always')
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
bpy.ops.import_scene.gltf(filepath=os.path.join(HERE, 'man.glb'))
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


# ---------------- the room
CUR[0] = ROOM
wallm = mat('paintwall', (0.09, 0.2, 0.27), 0.75)
box('floor', (9, 9, 0.1), (0, 0.5, -0.05), darkwood)
box('back', (9, 0.2, 4), (0, 2.6, 2), wallm)
box('frame', (0.8, 0.05, 0.6), (-1.15, 2.47, 1.75), white, 0.01); box('art', (0.66, 0.02, 0.46), (-1.15, 2.44, 1.75), mat('art', (0.55, 0.2, 0.08), 0.6))
box('door', (0.95, 0.08, 2.15), (1.25, 2.45, 1.07), darkwood, 0.02); cyl('knob', 0.035, 0.05, (0.9, 2.38, 1.05), gold, rot=(math.pi / 2, 0, 0))
text('WC', 0.2, (1.25, 2.39, 1.7), white)
for x in (-1.9, -1.6):
    cyl('book', 0.09, 0.3, (x, 2.3, 0.15), mat('bk%d' % int(x * -10), (0.3, 0.05 - x * 0.02, 0.1), 0.5), bevel=0.01)
area('key', (-1.5, -2.0, 2.6), 80, (1.0, 0.9, 0.78), 1.4, (0, 0, 1.4))
area('fill', (2.0, -1.6, 1.6), 25, (0.7, 0.8, 1.0), 1.8, (0, 0, 1.3))
area('rim', (1.2, 1.4, 2.6), 80, (0.5, 0.75, 1.0), 0.7, (0, 0, 1.5))
# a gum bubble that grows out of his mouth and pops
CUR[0] = ALWAYS
pink = mat('gum', (0.95, 0.12, 0.38), 0.28, coat=0.6)
def ball(name, p, r, m, sc=(1, 1, 1), sub=4):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    for q_ in me.polygons: q_.use_smooth = True
    o = link(bpy.data.objects.new(name, me)); o.location = p; o.scale = sc; return o
eyes = next(o for o in MAN if o.type == 'MESH' and 'low-poly' in o.name)
pts = [eyes.matrix_world @ v.co for v in eyes.data.vertices]
EZ = sum(p.z for p in pts) / len(pts); EY = min(p.y for p in pts)
MOUTH = Vector((0, EY - 0.012, EZ - 0.07))
bubble = ball('bubble', MOUTH, 1.0, pink)

# ---------------- inside the body (built far to one side)
CUR[0] = BODY
OX = 40.0
def noisemat(name, c1, c2, scale, rough, bump, emit=0.0):
    m = noisy(mat(name, c1, rough, coat=0.4), c1, c2, scale, 6, 0.6, bump)
    if emit:
        p = m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = (*c2, 1); p.inputs['Emission Strength'].default_value = emit
    return m
flesh = noisemat('flesh', (0.42, 0.05, 0.05), (0.72, 0.17, 0.13), 6, 0.3, 0.7)
flesh2 = noisemat('flesh2', (0.5, 0.11, 0.13), (0.82, 0.3, 0.27), 9, 0.32, 0.6)
acid = noisemat('acid', (0.35, 0.5, 0.02), (0.75, 0.85, 0.08), 3, 0.08, 0.4, 0.25)
foodm = noisemat('food', (0.4, 0.2, 0.04), (0.65, 0.45, 0.1), 12, 0.5, 0.8)

def tube(name, path, radius, m, seg=48, rings=200, ridge=0.08, freq=40, opening=0.34):
    """a ribbed tube with the camera side cut away so we can see inside"""
    def at(u):
        n = len(path) - 1; i = min(int(u * n), n - 1); t = u * n - i
        p0, p1, p2, p3 = path[max(i - 1, 0)], path[i], path[i + 1], path[min(i + 2, n)]
        return 0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)
    v, f = [], []
    for k in range(rings + 1):
        u = k / rings; c = at(u); d = (at(min(1, u + 0.004)) - at(max(0, u - 0.004))).normalized()
        a1 = d.orthogonal().normalized() if abs(d.y) > 0.99 else d.cross(Vector((0, 1, 0))).normalized(); a2 = d.cross(a1).normalized()
        if a2.y > 0: a2 = -a2
        r = radius * (1 + ridge * math.sin(u * freq * math.tau))
        for j in range(seg + 1):
            ang = opening * math.pi + j / seg * (math.tau - 2 * opening * math.pi)
            v.append(c + (a2 * math.cos(ang) + a1 * math.sin(ang)) * r)
    for k in range(rings):
        for j in range(seg):
            a = k * (seg + 1) + j
            f.append((a, a + 1, a + seg + 2, a + seg + 1))
    o = mesh(name, v, f, m, True); sd = o.modifiers.new('t', 'SOLIDIFY'); sd.thickness = radius * 0.14; sd.offset = 0
    return o, at

THROAT = coll('throat'); CUR[0] = THROAT
_, throat_at = tube('oeso', [Vector((OX + x, 0, z)) for x, z in ((0.0, 2.6), (0.08, 1.6), (-0.07, 0.6), (0.05, -0.4), (0.0, -1.4))], 0.34, flesh, freq=18)
STOM = coll('stom'); CUR[0] = STOM
sx = OX + 10
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=40, radius=1.0)
bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -0.25], context='VERTS')
for v in bm.verts:
    x, y, z = v.co; v.co = (x * 1.15 + 0.25 * z * z - 0.1, y * 0.8, z * 1.05 - 0.18 * x)
me = bpy.data.meshes.new('stomach'); bm.to_mesh(me); bm.free(); me.materials.append(flesh2)
for q_ in me.polygons: q_.use_smooth = True
so = link(bpy.data.objects.new('stomach', me)); so.location = (sx, 0.2, 1.0)
sd = so.modifiers.new('t', 'SOLIDIFY'); sd.thickness = 0.09
for k in range(7):
    torus('fold', 0.62 - k * 0.02, 0.05, (sx - 0.15 + 0.05 * math.sin(k), 0.62, 0.35 + k * 0.2), flesh, (math.pi / 2, 0, k * 0.2), sq=(1.1, 0.18, 1))
pool = ball('pool', (sx - 0.05, 0.18, 0.55), 0.86, acid, (1.05, 0.62, 0.42))
BUBBLES = [ball('acidbub', (sx + rnd.uniform(-0.6, 0.6), -0.2 + rnd.uniform(-0.1, 0.1), 0.6), rnd.uniform(0.02, 0.06), acid, sub=2) for _ in range(34)]
FOOD = [ball('food', (sx + rnd.uniform(-0.55, 0.55), -0.45, 0.86 + rnd.uniform(-0.1, 0.1)), rnd.uniform(0.07, 0.13), foodm, (1, 0.8, 0.8), 2) for _ in range(9)]
GUT = coll('gut'); CUR[0] = GUT
gx = OX + 20
path = [Vector((gx + x, 0, z)) for x, z in ((-0.9, 2.5), (0.7, 2.25), (0.75, 1.75), (-0.7, 1.55), (-0.75, 1.0), (0.7, 0.85), (0.7, 0.3), (-0.6, 0.1), (-0.6, -0.5))]
_, gut_at = tube('gut', path, 0.25, flesh2, rings=420, ridge=0.1, freq=60)
for c in (THROAT, STOM, GUT):
    BODY.children.link(c); S.collection.children.unlink(c)
CUR[0] = BODY
box('bodyback', (60, 0.2, 14), (OX + 12, 2.0, 1.0), noisemat('deep', (0.045, 0.004, 0.012), (0.12, 0.012, 0.025), 2.5, 0.7, 0.3))
def lamps(x, coll_):
    CUR[0] = coll_
    area('l1', (x - 1.6, -2.2, 2.4), 70, (1.0, 0.82, 0.72), 1.2, (x, 0, 1.0))
    area('l2', (x + 1.8, -1.4, 0.6), 35, (1.0, 0.4, 0.45), 1.0, (x, 0, 1.0))
    area('l3', (x, 0.9, 2.6), 40, (1.0, 0.55, 0.4), 0.8, (x, 0.2, 1.0))
lamps(OX, THROAT); lamps(sx, STOM); lamps(gx, GUT)
CUR[0] = GUT
gum = None
CUR[0] = ALWAYS
gum = ball('gumwad', (0, 0, 0), 0.16, pink, (1.0, 0.9, 0.85), 5)
tx = gum.modifiers.new('d', 'DISPLACE'); tex = bpy.data.textures.new('lump', 'CLOUDS'); tex.noise_scale = 0.12; tx.texture = tex; tx.strength = 0.07; tx.mid_level = 0.5
# extra wads for the clump shot
WADS = [ball('wad', (0, 0, 0), 0.085, pink, sub=4) for _ in range(12)]
for w in WADS:
    md = w.modifiers.new('d', 'DISPLACE'); md.texture = tex; md.strength = 0.05
# seven years: calendar pages and a big red cross
CUR[0] = ROOM
YEARS = []
for i in range(7):
    o = box('page', (0.34, 0.012, 0.4), (0, 0, 0), white, 0.004)
    t_ = text('YEAR %d' % (i + 1), 0.075, (0, -0.009, 0), black); t_.parent = o
    YEARS.append((o, t_))
red = mat('redx', (0.8, 0.02, 0.02), 0.35, emit=(0.8, 0.02, 0.02), strength=1.2)
CROSS = [box('x', (1.0, 0.03, 0.11), (0, -0.62, 1.45), red, 0.02, (0, a, 0)) for a in (math.radians(45), math.radians(-45))]
# ---------------- camera, render
cam = bpy.data.cameras.new('cam'); CAM = bpy.data.objects.new('cam', cam); S.collection.objects.link(CAM); S.camera = CAM
cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36
wd = bpy.data.worlds.new('w'); S.world = wd; wd.use_nodes = True
nt = wd.node_tree; bg = nt.nodes['Background']
tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); ramp = nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], mr.inputs['Value'])
mr.inputs['From Min'].default_value = -0.1; mr.inputs['From Max'].default_value = 0.5
e = ramp.color_ramp.elements
e[0].position = 0.0; e[0].color = (0.02, 0.02, 0.03, 1); e[1].position = 1.0; e[1].color = (0.012, 0.022, 0.07, 1)
for pos, col in ((0.22, (0.1, 0.16, 0.24, 1)), (0.4, (0.16, 0.24, 0.34, 1)), (0.65, (0.05, 0.08, 0.14, 1))):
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
    inside = shot in ('throat', 'stomach', 'gut', 'clump')
    ROOM.hide_render = inside; BODY.hide_render = not inside
    THROAT.hide_render = shot != 'throat'; STOM.hide_render = shot not in ('stomach', 'clump'); GUT.hide_render = shot != 'gut'
    for o in MAN: o.hide_render = inside
    hz = HEADZ + 0.06
    ARM.location = (0, 0, 0); ARM.rotation_euler = (0, 0, math.sin(t * 1.5) * 0.015)
    la = [(Y, 0.66), (X, -0.05)]; lf = [(X, -0.15)]; ra = [(Y, -0.66), (X, -0.05)]; rf = [(X, -0.15)]
    head = [(X, 0.015 * math.sin(t * 2.1)), (Y, 0.025 * math.sin(t * 1.2))]
    v = dict(blink=1.0 if f % 71 < 3 else 0.0)
    gum.hide_render = True
    for w in WADS: w.hide_render = True
    for o, t_ in YEARS: o.hide_render = True; t_.hide_render = True
    for c in CROSS: c.hide_render = True
    bubble.hide_render = True
    bob = Vector((math.sin(t * 3.1) * 0.02, 0, math.cos(t * 2.6) * 0.02))
    if shot == 'chew':
        chew = max(0.0, math.sin(t * 10)) * 0.22
        grow = smooth(0.35, 1.5, since)
        if since < 1.85:
            r = 0.012 + 0.062 * grow; bubble.hide_render = since < 0.35
            bubble.scale = (r, r, r); bubble.location = MOUTH + Vector((0, -r * 0.85, 0))
            v.update(open=chew if since < 0.35 else 0.12)
        elif since < 2.3: v.update(wide=1.0, open=0.5); head += [(X, -0.1)]
        else:
            k = smooth(2.3, 2.6, since); v.update(wide=0.9, fear=0.7, open=0.0); head += [(X, 0.12 * math.sin((since - 2.3) * 9) * (1 - u))]
            ra = [(Y, -0.6), (X, -0.45 * k)]; rf = [(X, -2.0 * k), (Z, 0.35 * k)]
        cp, tg, mm, fs = (0.12 - 0.08 * u, -1.25 + 0.12 * u, hz - 0.06), (0, 0, hz - 0.09), 62, 2.2
    elif shot == 'throat':
        q = 0.06 + 0.84 * smooth(0, 1, u); p = throat_at(q)
        gum.hide_render = False; gum.location = p; gum.scale = (0.85 + 0.12 * math.sin(t * 11), 0.85, 1.1); gum.rotation_euler = (t * 0.8, 0, 0)
        cp, tg, mm, fs = (OX + 0.2, -3.2, p.z + 0.5), (OX, 0, p.z - 0.15), 55, 2.8
    elif shot == 'stomach':
        fall = smooth(0.0, 0.7, since)
        gum.hide_render = False; gum.location = Vector((sx + 0.05, -0.45, 2.0 - 1.1 * fall)) + Vector((0, 0, math.sin(t * 4) * 0.035 * fall)); gum.scale = (1.25, 1.1, 1.05); gum.rotation_euler = (t * 0.5, t * 0.3, 0)
        for k, o in enumerate(FOOD):
            s = max(0.0, 1 - smooth(1.2 + k * 0.18, 2.6 + k * 0.2, since))
            o.scale = (s, s * 0.8, s * 0.8); o.location.z = 0.82 + 0.07 * math.sin(t * 3 + k)
        for k, o in enumerate(BUBBLES):
            o.location.z = 0.45 + ((t * (0.25 + (k % 5) * 0.06) + k * 0.137) % 0.55)
        pool.scale = (1.05, 0.62, 0.42 + 0.02 * math.sin(t * 5))
        cp, tg, mm, fs = (sx + 0.35 - 0.3 * u, -4.4 + 0.8 * u, 1.55), (sx, 0, 1.0), 55, 3.2
    elif shot == 'gut':
        q = 0.05 + 0.88 * u; p = gut_at(q)
        gum.hide_render = False; gum.location = p; gum.scale = (0.95, 0.9, 0.9); gum.rotation_euler = (0, t * 2.5, 0)
        cp, tg, mm, fs = (gx, -5.4 + 1.4 * smooth(0, 1, u), 1.05), (gx + (p.x - gx) * 0.4, 0, 1.0 + (p.z - 1.0) * 0.4), 52, 3.5
    elif shot == 'years':
        stop = 3.0
        for k, (o, t_) in enumerate(YEARS):
            s0 = 0.15 + k * 0.33
            if since > s0:
                o.hide_render = False; t_.hide_render = False
                d = min(since, stop) - s0
                o.location = (-0.62 + (k % 3) * 0.55 + 0.06 * math.sin(k * 3), -0.35 - k * 0.012, 2.55 - (k // 3) * 0.27 - 0.1 * smooth(0, 0.3, d) - (max(0, since - stop - 0.4) ** 2) * 2.5)
                o.scale = (0.62, 1, 0.62); o.rotation_euler = (0, 0.2 * math.sin(k * 2.3), 0.15 * math.sin(k))
        if since > stop:
            for c in CROSS:
                c.hide_render = False; s = 1.2 - 0.6 * smooth(stop, stop + 0.25, since); c.scale = (s, 1, s); c.location = (0, -0.62, 2.27)
            v.update(squint=0.6); head += [(Z, 0.28 * math.sin((since - stop) * 9) * (1 - smooth(stop + 0.4, stop + 1.6, since)))]
        else: v.update(wide=0.8, fear=0.6)
        cp, tg, mm, fs = (0.1, -3.3 + 0.25 * u, 1.75), (0, 0, 1.7), 50, 4.0
    elif shot == 'door':
        k = smooth(0.2, 1.7, since)
        ARM.location = (1.05 * k, 1.75 * k, abs(math.sin(since * 8)) * 0.02 * (1 if k < 1 else 0)); ARM.rotation_euler = (0, 0, math.radians(148) * smooth(0, 0.35, since) * (1 - smooth(2.6, 3.0, since)))
        if 0 < k < 1:
            sw = math.sin(since * 8) * 0.45
            la = [(Y, 0.66), (X, sw)]; ra = [(Y, -0.66), (X, -sw)]
            pose('thigh_l', (X, -sw)); pose('thigh_r', (X, sw))
        if since > 3.0:
            v.update(sad=0.0, squint=0.55)
            ra = [(Y, -0.5), (X, -0.4)]; rf = [(X, -1.9)]
        cp, tg, mm, fs = (-0.35, -3.6, 1.55), (0.45 * k, 0.6 * k, 1.12), 46, 4.0
    elif shot == 'clump':
        for k, w in enumerate(WADS):
            s0 = 0.2 + k * 0.28
            if since > s0:
                w.hide_render = False; d = smooth(s0, s0 + 0.55, since)
                end = Vector((sx + 0.19 * math.cos(k * 2.4) * (1 - k / 18), -0.52 - 0.02 * (k % 3), 0.86 + 0.17 * math.sin(k * 2.4) + (k % 4) * 0.025))
                w.location = Vector((sx + 0.3 * math.cos(k * 2.4), -0.52, 2.15)).lerp(end, d)
        for o in FOOD: o.scale = (0, 0, 0)
        cp, tg, mm, fs = (sx - 0.3 + 0.25 * u, -4.0 + 1.1 * smooth(0.55, 1, u), 1.4), (sx, 0, 0.95), 55, 3.0
    else:  # spit
        k = smooth(0.1, 0.6, since)
        ra = [(Y, -0.6), (X, -0.4 * k)]; rf = [(X, -1.55 * k), (Z, -0.15)]
        if since < 1.3:
            gum.hide_render = False; d = smooth(0.25, 0.9, since)
            gum.scale = (0.14, 0.14, 0.14); gum.location = MOUTH.lerp(Vector((-0.17, -0.36, HEADZ - 0.3)), d) + Vector((0, 0, math.sin(d * math.pi) * 0.09))
            v.update(open=0.3 if since < 0.5 else 0.05)
        else: v.update(squint=0.45)
        cp, tg, mm, fs = (0.1, -1.95 + 0.2 * smooth(0.5, 1, u), hz - 0.08), (0, 0, hz - 0.2), 58, 2.4
    pose('upperarm_r', *ra); pose('lowerarm_r', *rf); pose('upperarm_l', *la); pose('lowerarm_l', *lf)
    pose('head', *head)
    if shot != 'door' or not (0.2 < since < 1.7): pose('thigh_l', (X, 0)); pose('thigh_r', (X, 0))
    for side in 'lr':
        for fg in ('index', 'middle', 'ring', 'pinky'):
            for seg in ('01', '02', '03'):
                pose(f'{fg}_{seg}_{side}', (Y, 0.25 if side == 'l' else -0.25))
    face(**v)
    p, tg = Vector(cp), Vector(tg)
    CAM.location = p + (bob if inside else bob * 0.3)
    CAM.rotation_euler = (tg - p).to_track_quat('-Z', 'Y').to_euler()
    cam.lens = mm; cam.dof.use_dof = True; cam.dof.aperture_fstop = fs
    focus = gum.location if inside and not gum.hide_render else (Vector((sx, -0.5, 0.95)) if inside else Vector((ARM.location.x, ARM.location.y - 0.09, HEADZ + 0.06)))
    cam.dof.focus_distance = (focus - p).length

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
