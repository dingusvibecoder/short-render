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
ALWAYS = coll('always')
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

bpy.context.view_layer.update(); ARM0 = ARM.matrix_world.copy()   # rest orientation: poses must not depend on the previous frame
def pose(name, *turns):
    """turns: (world axis, angle) applied in the bone's rest frame"""
    pb = ARM.pose.bones[name]; R = (ARM0 @ ARM.data.bones[name].matrix_local).to_quaternion()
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



def ball(name, p, r, m, sc=(1, 1, 1), sub=4):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    for q_ in me.polygons: q_.use_smooth = True
    o = link(bpy.data.objects.new(name, me)); o.location = p; o.scale = sc; return o
def empty(name, loc=(0, 0, 0)):
    o = link(bpy.data.objects.new(name, None)); o.location = loc; return o
def child(o, p): o.parent = p; return o
def water(name, size, z, deep, amp=0.035, res=150):
    m = mat(name, deep, 0.04, trans=0.55, coat=0.3)
    m.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.33
    v, f = [], []; n = res
    for i in range(n + 1):
        for j in range(n + 1): v.append((-size/2 + size*i/n, -size/2 + size*j/n, 0))
    for i in range(n):
        for j in range(n):
            a_ = i*(n+1)+j; f.append((a_, a_+n+1, a_+n+2, a_+1))
    o = mesh(name, v, f, m, True); o.location.z = z; o['amp'] = amp; return o
def wave_(o, t):
    amp = o['amp']
    for v in o.data.vertices:
        x, y, _ = v.co
        v.co.z = amp*(math.sin(x*2.3+t*2.1)+math.sin(y*3.1-t*1.7)+0.5*math.sin((x+y)*5.2+t*3.3))
    o.data.update()
def sky(top, mid, low, strength=1.0):
    wd = S.world; nt = wd.node_tree; e = next(n for n in nt.nodes if n.type == 'VALTORGB').color_ramp.elements
    while len(e) > 3: e.remove(e[-1])
    for el, pos, col in zip(e, (0.1, 0.3, 0.9), (low, mid, top)): el.position = pos; el.color = (*col, 1)
    nt.nodes['Background'].inputs['Strength'].default_value = strength
def sun(rot, energy, color=(1, 0.95, 0.85), angle=0.05):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = energy; l.color = color; l.angle = angle
    o = link(bpy.data.objects.new('sun', l)); o.rotation_euler = rot; return o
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
cy = S.cycles; cy.device = 'CPU'; cy.samples = 22; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.06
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


def shot_at(f):
    t = f / FPS; i = 0
    for k, l in enumerate(LINES):
        if t >= l['start'] - 0.22: i = k
    l = LINES[i]; nxt = LINES[i+1]['start'] - 0.22 if i+1 < len(LINES) else TOTAL / FPS
    a = l['start'] - 0.22 if i else 0.0
    return t, l['shot'], max(0.0, min(1.0, (t-a)/(nxt-a))), t-a
def body(t, root=(0, 0, 0), rot=(0, 0, 0), **p):
    """pose the man: keys are bone names, values are lists of (axis, angle); arms hang by default"""
    base = dict(upperarm_l=[(Y, 0.66), (X, -0.05)], upperarm_r=[(Y, -0.66), (X, -0.05)], lowerarm_l=[(X, -0.15)], lowerarm_r=[(X, -0.15)],
                thigh_l=[(X, 0)], thigh_r=[(X, 0)], calf_l=[(X, 0)], calf_r=[(X, 0)], head=[(X, 0.02*math.sin(t*2.1)), (Y, 0.03*math.sin(t*1.3))], spine_01=[(X, 0)])
    base.update(p)
    for k, v in base.items():
        if k in ARM.pose.bones: pose(k, *v)
    for side in 'lr':
        for fg in ('index', 'middle', 'ring', 'pinky'):
            for seg in ('01', '02', '03'):
                if f'{fg}_{seg}_{side}' in ARM.pose.bones: pose(f'{fg}_{seg}_{side}', (Y, 0.25 if side == 'l' else -0.25))
    ARM.location = root; ARM.rotation_mode = 'XYZ'; ARM.rotation_euler = rot
def shoot(cp, tg, mm=50, fs=4.0, shake=0.0, t=0.0, focus=None):
    p, q = Vector(cp), Vector(tg)
    CAM.location = p + Vector((math.sin(t*3.1)*0.012 + math.sin(t*31)*shake, 0, math.cos(t*2.6)*0.012 + math.cos(t*27)*shake))
    CAM.rotation_euler = (q - p).to_track_quat('-Z', 'Y').to_euler()
    cam.lens = mm; cam.dof.use_dof = True; cam.dof.aperture_fstop = fs
    cam.dof.focus_distance = (Vector(focus or tg) - p).length
def run(state):
    os.makedirs('frames', exist_ok=True)
    if ARGS[0] == 'stills':
        todo = [int(x) for x in ARGS[1].split(',')] if ARGS[1] != 'mid' else [int((l['start'] + l['dur']*0.6)*FPS) for l in LINES]
        if len(ARGS) > 2: S.render.resolution_percentage = int(ARGS[2]); cy.samples = 16
    else:
        part, parts = int(ARGS[0]), int(ARGS[1]); todo = range(part, TOTAL, parts)
        if os.environ.get('SHOT'): todo = [f for f in range(TOTAL) if shot_at(f)[1] == os.environ['SHOT'] or str(f % 20) in os.environ.get('BAD', '').split(',')][part::parts]
    for f in todo:
        state(f); S.frame_set(1)
        S.render.filepath = os.path.join(HERE, 'frames', '%05d.png' % f)
        bpy.ops.render.render(write_still=True); print('frame', f, flush=True)
# ---------------- fire: camera-facing sheets with a moving procedural flame
FLAMES = []
def flame_mat(name, seed, gain=5.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; K = nt.links.new
    def math_(op, a, b=None):
        n = N('ShaderNodeMath'); n.operation = op
        for i, q in enumerate((a, b)):
            if q is None: continue
            if isinstance(q, (int, float)): n.inputs[i].default_value = q
            else: K(q, n.inputs[i])
        return n.outputs[0]
    tc = N('ShaderNodeTexCoord'); sp = N('ShaderNodeSeparateXYZ'); K(tc.outputs['Object'], sp.inputs[0])
    mp = N('ShaderNodeMapping'); K(tc.outputs['Object'], mp.inputs['Vector']); mp.inputs['Scale'].default_value = (2.6, 1, 1.15)
    n1 = N('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 2.2; n1.inputs['Detail'].default_value = 5; n1.inputs['Distortion'].default_value = 0.9; K(mp.outputs[0], n1.inputs['Vector'])
    h = sp.outputs['Z']; w = math_('MULTIPLY', math_('ABSOLUTE', sp.outputs['X']), 2.0)            # h 0..1, w 0..1
    wid = math_('ADD', math_('MULTIPLY', h, 0.75), 0.0)
    body_ = math_('SUBTRACT', math_('SUBTRACT', 1.25, math_('MULTIPLY', math_('POWER', math_('ADD', w, 0.001), 1.6), 1.5)), math_('MULTIPLY', h, 1.45))
    v = math_('ADD', body_, math_('MULTIPLY', math_('SUBTRACT', n1.outputs[0], 0.5), 2.6))
    foot = math_('MINIMUM', math_('MULTIPLY', h, 9.0), 1.0); v = math_('MULTIPLY', v, foot)
    rp = N('ShaderNodeValToRGB'); K(v, rp.inputs[0]); e = rp.color_ramp.elements
    e[0].position = 0.16; e[0].color = (0.25, 0.01, 0.0, 1); e[1].position = 1.0; e[1].color = (1, 0.78, 0.32, 1)
    for p_, c_ in ((0.36, (0.9, 0.09, 0.005, 1)), (0.66, (1, 0.33, 0.02, 1))): q = e.new(p_); q.color = c_
    em = N('ShaderNodeEmission'); K(rp.outputs[0], em.inputs[0]); em.inputs[1].default_value = gain
    tr = N('ShaderNodeBsdfTransparent'); mx = N('ShaderNodeMixShader'); al = N('ShaderNodeMapRange'); al.inputs['From Min'].default_value = 0.16; al.inputs['From Max'].default_value = 0.42; al.inputs['To Max'].default_value = 0.94
    K(v, al.inputs['Value']); K(al.outputs[0], mx.inputs[0]); K(tr.outputs[0], mx.inputs[1]); K(em.outputs[0], mx.inputs[2])
    out = N('ShaderNodeOutputMaterial'); K(mx.outputs[0], out.inputs[0]); m['seed'] = seed; return m, mp
def flame(name, seed, gain=5.0):
    m, mp = flame_mat(name, seed, gain); o = mesh(name, [(-.5, 0, 0), (.5, 0, 0), (.5, 0, 1), (-.5, 0, 1)], [(0, 1, 2, 3)], m); o.visible_shadow = False; FLAMES.append((o, mp, seed)); return o
def burn(t, speed=1.5):
    """call after shoot(): moves the flames and turns them to the camera"""
    for o, mp, sd in FLAMES:
        mp.inputs['Location'].default_value = (sd*3.7, sd*1.9 + t*0.35, -t*speed*(1 + 0.13*(sd % 3)))
        d = CAM.location - o.location; o.rotation_euler = (0, 0, math.atan2(d.x, -d.y))
# ---------------- reusable car (front is +X, seats at y=-0.3, man root when seated: (-0.28,-0.3,-0.33))
def make_car(col, loc=(0, 0, 0)):
    paint = mat('paint', col, 0.18, 0.55, coat=1.0); tyre = mat('tyre', (0.015, 0.015, 0.016), 0.7); pane = mat('pane', (0.75, 0.85, 0.9), 0.02, trans=0.95); dash = mat('dash', (0.03, 0.03, 0.035), 0.45)
    lamp = mat('lamp', (1, 0.9, 0.7), 0.1, emit=(1, 0.9, 0.7), strength=1.5); tail = mat('tailq', (0.8, 0.02, 0.02), 0.35, emit=(0.8, 0.02, 0.02), strength=1.5); C = empty('car', loc); c = lambda o: child(o, C)
    c(box('floor', (3.5, 1.55, 0.14), (0, 0, 0.3), dash, 0.05)); c(box('hood', (1.15, 1.62, 0.5), (1.45, 0, 0.62), paint, 0.2, seg=5)); c(box('boot', (0.85, 1.62, 0.55), (-1.55, 0, 0.64), paint, 0.2, seg=5)); c(box('roof', (1.55, 1.52, 0.1), (-0.3, 0, 1.6), paint, 0.05, seg=4))
    c(box('far', (2.0, 0.09, 0.55), (-0.1, 0.77, 0.62), paint, 0.04)); C['x'] = 0; door = empty('door', (0.9, -0.77, 0)); c(door); child(box('dr', (2.0, 0.09, 0.55), (-1.0, 0, 0.62), paint, 0.04), door); child(box('dh', (0.18, 0.04, 0.045), (-1.45, -0.06, 0.74), chrome, 0.015), door)
    for y in (-0.74, 0.74):
        c(box('ap', (0.09, 0.08, 0.94), (0.68, y, 1.24), paint, 0.02, (0, math.radians(-42), 0))); c(box('cp', (0.14, 0.08, 0.76), (-1.06, y, 1.24), paint, 0.03, (0, math.radians(14), 0)))
    c(box('fg', (1.6, 0.012, 0.62), (-0.22, 0.74, 1.23), pane)); c(box('ws', (0.012, 1.45, 0.9), (0.66, 0, 1.25), pane, rot=(0, math.radians(-42), 0)))
    for x in (-1.25, 1.3):
        for y in (-0.8, 0.8): c(cyl('wh', 0.36, 0.24, (x, y, 0.36), tyre, rot=(math.pi/2, 0, 0), bevel=0.07)); c(cyl('rim', 0.2, 0.26, (x, y, 0.36), chrome, rot=(math.pi/2, 0, 0), bevel=0.02))
    for y in (-0.55, 0.55): c(box('hd', (0.04, 0.3, 0.13), (2.03, y, 0.7), lamp, 0.02)); c(box('tl', (0.04, 0.3, 0.12), (-1.98, y, 0.75), tail, 0.02))
    c(box('sb', (0.5, 0.55, 0.14), (-0.28, -0.3, 0.55), leather, 0.06)); c(box('sk', (0.14, 0.55, 0.75), (-0.6, -0.3, 0.95), leather, 0.07, (0, math.radians(-10), 0))); c(box('db', (0.3, 1.45, 0.25), (0.72, 0, 0.88), dash, 0.09)); c(torus('sw', 0.17, 0.025, (0.42, -0.3, 0.98), black, (0, math.radians(70), 0)))
    return C, door
def sitting(**k): return dict(dict(thigh_l=[(X, -1.5)], thigh_r=[(X, -1.5)], calf_l=[(X, 0.7)], calf_r=[(X, 0.7)], upperarm_l=[(Y, 0.7), (X, -0.9)], upperarm_r=[(Y, -0.7), (X, -0.9)], lowerarm_l=[(X, -0.5)], lowerarm_r=[(X, -0.5)]), **k)
def running(t, sp=11.0):
    q = math.sin(t*sp); return dict(thigh_l=[(X, -0.25 + 0.75*q)], thigh_r=[(X, -0.25 - 0.75*q)], calf_l=[(X, 0.6 + 0.5*q)], calf_r=[(X, 0.6 - 0.5*q)], upperarm_l=[(Y, 0.55), (X, 0.7*q)], upperarm_r=[(Y, -0.55), (X, -0.7*q)], lowerarm_l=[(X, -1.3)], lowerarm_r=[(X, -1.3)], spine_01=[(X, 0.12)])
def crosses(size=0.8):
    r_ = mat('redx', (0.8, 0.02, 0.02), 0.35, emit=(0.8, 0.02, 0.02), strength=1.7); return [box('x', (size, 0.03, size*0.14), (0, 0, 0), r_, 0.02, (0, a, 0)) for a in (math.radians(45), math.radians(-45))]
def heading(dx, dy): return math.atan2(dx, -dy)   # yaw so the man faces (dx, dy)
def arm(side, lift=0.0, bend=0.15, inn=0.0, out=0.0, fin=0.0):
    """natural arm: lift = swing the hanging arm forward/up, bend = elbow, inn = elbow toward the middle, fin = forearm across the body"""
    k = 1 if side == 'l' else -1; h = 0.66*k
    ax = (math.cos(h), 0, math.sin(h)); az = (-math.sin(h), 0, math.cos(h))      # X and Z as the hanging arm sees them
    return {f'upperarm_{side}': [(Y, h - out*k), (X, -lift), (Z, -inn*k)], f'lowerarm_{side}': [(ax, -bend), (az, -fin*k)]}
def both(**k): return {**arm('l', **k), **arm('r', **k)}
