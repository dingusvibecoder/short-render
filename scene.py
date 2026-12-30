"""Kinetic countdown: one cloud of fur strands that becomes each number and each thing."""
import bpy, bmesh, sys, os, json, math
import numpy as np
from mathutils import Vector, Matrix
HERE = os.getcwd(); ARGS = sys.argv[sys.argv.index('--') + 1:]
T = json.load(open('timeline.json')); FPS, TOTAL, LINES = T['fps'], T['total'], T['lines']
rng = np.random.default_rng(5)
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
S = bpy.context.scene
def link(o): S.collection.objects.link(o); return o
def mat(name, color, rough=0.5, emit=0.12):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (*color, 1); p.inputs['Roughness'].default_value = rough
    p.inputs['Emission Color'].default_value = (*color, 1); p.inputs['Emission Strength'].default_value = emit
    return m
# ---------------- target shapes: each is a bag of (point, outward normal)
N = 16000
def tris_of(me, mw):
    me.calc_loop_triangles()
    co = np.array([tuple(mw @ v.co) for v in me.vertices])
    return co[np.array([t.vertices for t in me.loop_triangles])]
def text_tris(body, size, loc=(0, 0, 0)):
    c = bpy.data.curves.new('t', 'FONT'); c.body = body; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'
    c.extrude = 0.16; c.offset = size * 0.022; c.bevel_depth = 0.04
    o = link(bpy.data.objects.new('t', c)); o.location = loc; o.rotation_euler = (math.pi / 2, 0, 0); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    t = tris_of(me, o.matrix_world); bpy.data.objects.remove(o); return t
def prim(kind, M, **kw):
    bm = bmesh.new()
    if kind == 'ball': bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1)
    elif kind == 'cyl': bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=1, radius2=1, depth=1)
    else:
        bmesh.ops.create_cube(bm, size=1); bmesh.ops.bevel(bm, geom=list(bm.edges), offset=0.22, segments=5, affect='EDGES', profile=0.5)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    me = bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free()
    t = tris_of(me, M); bpy.data.meshes.remove(me); return t
def M(loc, scale, rot=(0, 0, 0)):
    from mathutils import Euler
    return Matrix.LocRotScale(Vector(loc), Euler(rot), Vector(scale))
def sample(groups, n=N):
    """groups: [(triangles, weight)]"""
    out_p, out_n = [], []; tot = sum(w for _, w in groups); left = n
    for k, (tr, w) in enumerate(groups):
        m = left if k == len(groups) - 1 else int(n * w / tot); left -= m
        cr = np.cross(tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]); ar = np.linalg.norm(cr, axis=1); ok = ar > 1e-12
        tr, cr, ar = tr[ok], cr[ok], ar[ok]
        i = rng.choice(len(tr), m, p=ar / ar.sum()); a = np.sqrt(rng.random(m)); b = rng.random(m)
        p = tr[i, 0] * (1 - a)[:, None] + tr[i, 1] * (a * (1 - b))[:, None] + tr[i, 2] * (a * b)[:, None]
        out_p.append(p); out_n.append(cr[i] / ar[i][:, None])
    p, nn = np.concatenate(out_p), np.concatenate(out_n)
    o = np.lexsort((p[:, 0], np.round(p[:, 2] * 3)))   # sweep order, so morphs travel as ribbons
    return p[o], nn[o]
def digit(d): return sample([(text_tris(d, 3.3), 1)])
def goose():
    g = [(prim('cyl', M((0, 0, -0.1), (0.62, 0.62, 2.7), (0, math.radians(72), 0))), 5)]
    ax = Vector((math.sin(math.radians(72)), 0, math.cos(math.radians(72)))); side = Vector((-ax.z, 0, ax.x))
    for i in range(7):
        for j in range(5):
            u = -1.15 + i * 0.38 + (j % 2) * 0.17; a = -1.0 + j * 0.5
            p = Vector((0, 0, -0.1)) + ax * u + side * math.sin(a) * 0.64 + Vector((0, -math.cos(a) * 0.64, 0))
            g.append((prim('ball', M(p, (0.11, 0.11, 0.11))), 0.14))
    return sample(g)
def freeze():
    return sample([(prim('box', M((0, 0, 0.35), (1.35, 0.6, 2.1))), 7), (prim('cyl', M((0, 0, -1.05), (0.13, 0.13, 0.85))), 1),
                   (prim('ball', M((0.55, -0.32, 1.3), (0.3, 0.3, 0.3))), 0.7)])
def hic(): return sample([(text_tris('HIC!', 1.35), 1)])
def jolt():
    g = []
    for k in range(60):
        a = math.radians(50 + k * 260 / 59); w = 0.06 + 0.34 * math.sin(math.pi * k / 59)
        g.append((prim('ball', M((math.cos(a) * 1.0 - 0.15 + (0.34 - w) * 0.5 * -math.cos(a), 0, math.sin(a) * 1.0 - 0.2), (w, w, w))), w))
    g.append((text_tris('z', 0.9, (0.75, 0, 0.55)), 2.5)); g.append((text_tris('Z', 1.0, (1.05, 0, 1.25)), 3))
    return sample(g)
def finger():
    g = [(prim('box', M((0, 0, -0.75), (1.35, 0.55, 1.15))), 5)]
    for x, h, lean in ((-0.52, 1.05, -0.12), (-0.17, 1.35, -0.04), (0.19, 1.28, 0.05), (0.53, 0.95, 0.15)):
        base = Vector((x, 0, -0.28)); d = Vector((math.sin(lean), 0, math.cos(lean))); tip = base + d * h
        g.append((prim('cyl', M(base + d * h / 2, (0.16, 0.16, h), (0, lean, 0))), h * 1.3))
        g.append((prim('ball', M(tip, (0.165, 0.165, 0.165))), 0.3))
        for k in range(3):   # the wrinkles
            g.append((prim('cyl', M(tip - d * (0.12 + k * 0.15), (0.2, 0.2, 0.035), (0, lean, 0))), 0.25))
    g.append((prim('cyl', M((-0.86, 0, -0.62), (0.19, 0.19, 0.95), (0, -0.85, 0))), 1.2)); g.append((prim('ball', M((-1.22, 0, -0.3), (0.19, 0.19, 0.19))), 0.3))
    return sample(g)
SH = {k: digit(k) for k in '54321'}
SH.update(goose=goose(), freeze=freeze(), hic=hic(), jolt=jolt(), finger=finger(), ask=sample([(text_tris('?', 3.4), 1)]))
cloud = rng.normal(0, 1.0, (N, 3)) * (2.2, 0.8, 2.6); SH['cloud'] = (cloud, cloud / np.linalg.norm(cloud, axis=1)[:, None])
COL = dict(white=(0.8, 0.8, 0.82), goose=(0.85, 0.42, 0.28), freeze=(0.1, 0.55, 0.9), hic=(0.95, 0.7, 0.05), jolt=(0.45, 0.25, 0.95), finger=(0.95, 0.45, 0.35), ask=(0.2, 0.85, 0.4))
# keyframes: (time the morph starts, shape, colour)
KEY = [(-9, 'cloud', 'white'), (0.0, '5', 'white')]
NUM = dict(goose='5', freeze='4', hic='3', jolt='2', finger='1')
for l in LINES:
    s, k = l['start'], l['shot']
    if k in NUM:
        KEY += [(s - 0.25, NUM[k], 'white'), (s + min(1.25, l['dur'] * 0.28), k, k)]
    if k == 'end': KEY.append((s - 0.2, 'ask', 'ask'))
KEY.sort()
# ---------------- the strands
jit = rng.normal(0, 1, (N, 3)); length = 0.075 * (0.55 + rng.random(N) * 0.9); delay = np.linspace(0, 0.3, N) + rng.random(N) * 0.12
phase = rng.random(N) * 6.28; swirl = rng.normal(0, 1, (N, 3))
me = bpy.data.meshes.new('fur'); faces = []
for i in range(N):
    a = i * 4; faces += [(a, a + 1, a + 3), (a + 1, a + 2, a + 3), (a + 2, a, a + 3)]
me.from_pydata(np.zeros((N * 4, 3)).tolist(), [], faces)
FUR = mat('fur', COL['white'], 0.55, 0.1); me.materials.append(FUR); furo = link(bpy.data.objects.new('fur', me))
def ease(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def cloud_at(t):
    i = max(k for k in range(len(KEY)) if KEY[k][0] <= t)
    t0, b, cb = KEY[i]; _, a, ca = KEY[max(0, i - 1)]
    D = 0.62
    q = ease((t - t0 - delay) / D)[:, None]
    p = SH[a][0] * (1 - q) + SH[b][0] * q; n = SH[a][1] * (1 - q) + SH[b][1] * q
    bump = np.sin(np.pi * q)
    ang = bump[:, 0] * 1.6; c_, s_ = np.cos(ang), np.sin(ang)
    x, y = p[:, 0].copy(), p[:, 1].copy(); p[:, 0] = x * c_ - y * s_; p[:, 1] = x * s_ + y * c_
    p = p + swirl * bump * 0.32
    k = float(ease((t - t0) / (D + 0.3)))
    FUR.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = col = tuple(np.array(COL[ca]) * (1 - k) + np.array(COL[cb]) * k) + (1.0,)
    FUR.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = col
    return p, n, bump
def strands(t):
    p, n, bump = cloud_at(t)
    d = n + jit * 0.45 + np.stack([np.sin(t * 3.1 + phase), np.zeros(N), np.cos(t * 2.3 + phase)], 1) * 0.22
    d[:, 2] -= 0.25; d /= np.linalg.norm(d, axis=1)[:, None]
    ln = (length * (1 + bump[:, 0] * 2.2))[:, None]
    u = np.cross(d, [0.3, 0.9, 0.2]); u /= np.linalg.norm(u, axis=1)[:, None] + 1e-9; v = np.cross(d, u)
    w = 0.0085
    V = np.stack([p + u * w, p - u * w * 0.5 + v * w * 0.87, p - u * w * 0.5 - v * w * 0.87, p + d * ln], 1)
    me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.update()
# ---------------- our own little mascot: a round guy in a yellow beanie
skin = mat('skin', (0.85, 0.5, 0.33), 0.5, 0.05); hat = mat('hat', (0.95, 0.66, 0.02), 0.6, 0.12); dark = mat('dark', (0.01, 0.01, 0.012), 0.3, 0)
white = mat('eyew', (0.9, 0.9, 0.9), 0.3, 0.25); shirt = mat('shirt', (0.9, 0.22, 0.02), 0.6, 0.05)
BUD = link(bpy.data.objects.new('bud', None))
def part(kind, loc, scale, m, parent=BUD):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1)
    if kind == 'cap':
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.02], context='VERTS')
    me_ = bpy.data.meshes.new('b'); bm.to_mesh(me_); bm.free(); me_.materials.append(m)
    for q in me_.polygons: q.use_smooth = True
    o = link(bpy.data.objects.new('b', me_)); o.location = loc; o.scale = scale; o.parent = parent; return o
part('ball', (0, 0, 0), (0.3, 0.27, 0.3), skin); part('cap', (0, 0, 0.07), (0.315, 0.285, 0.29), hat); part('ball', (0, 0, 0.385), (0.07, 0.07, 0.07), hat)
part('ball', (0, 0, -0.34), (0.22, 0.18, 0.17), shirt)
EYES = []
for x in (-0.1, 0.1):
    EYES.append(part('ball', (x, -0.25, 0.0), (0.075, 0.045, 0.085), white)); EYES.append(part('ball', (x, -0.295, 0.0), (0.035, 0.02, 0.04), dark))
MOUTH = part('ball', (0, -0.26, -0.13), (0.06, 0.02, 0.022), dark)
for x in (-0.27, 0.27): part('ball', (x, -0.02, -0.3), (0.07, 0.07, 0.07), skin)
# ---------------- camera, lights, render
cam = bpy.data.cameras.new('c'); CAM = link(bpy.data.objects.new('c', cam)); S.camera = CAM; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36; cam.lens = 62
def area(loc, energy, color, size):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = energy; l.color = color; l.size = size
    o = link(bpy.data.objects.new('a', l)); o.location = loc; o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
area((-4, -4, 3.5), 320, (1, 0.95, 0.9), 3); area((4.5, -2, 0), 90, (0.6, 0.75, 1), 3); area((1, 3, 3), 260, (1, 0.85, 0.7), 2)
wd = bpy.data.worlds.new('w'); S.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes['Background']
bg.inputs['Color'].default_value = (0.006, 0.006, 0.008, 1); bg.inputs['Strength'].default_value = 1
S.render.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.samples = 40; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.03
cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 4
S.render.resolution_x, S.render.resolution_y = 720, 1280; S.render.image_settings.file_format = 'PNG'; S.view_settings.view_transform = 'Standard'
def state(f):
    t = f / FPS; strands(t)
    furo.rotation_euler = (0, 0, 0.22 * math.sin(t * 1.3))
    i = 0
    for k, l in enumerate(LINES):
        if t >= l['start'] - 0.25: i = k
    since = t - (LINES[i]['start'] - 0.25)
    z = -13.0 + 0.3 * math.exp(-since * 4) * 3
    CAM.location = (math.sin(t * 0.7) * 0.25, -13.0 + 1.2 * math.exp(-since * 5) * -0.6, 0.15)
    CAM.rotation_euler = (Vector((0, 0, 0.0)) - CAM.location).to_track_quat('-Z', 'Y').to_euler()
    hop = abs(math.sin(since * 9)) * 0.28 * math.exp(-since * 2.5)
    BUD.location = (1.02, -0.6, -2.35 + hop + 0.025 * math.sin(t * 3)); BUD.rotation_euler = (0, 0.12 * math.sin(t * 2), -0.25 + 0.15 * math.sin(t * 1.4))
    talk = T['env'][min(f, len(T['env']) - 1)]
    MOUTH.scale = (0.055, 0.02, 0.012 + 0.055 * talk)
    blink = 0.12 if f % 67 < 3 else 1.0
    for k, e in enumerate(EYES): e.scale.z = (0.085 if k % 2 == 0 else 0.04) * blink
os.makedirs('frames', exist_ok=True)
if ARGS[0] == 'stills':
    todo = [int(x) for x in ARGS[1].split(',')]
    if len(ARGS) > 2: S.render.resolution_percentage = int(ARGS[2]); cy.samples = 12
else:
    part_, parts = int(ARGS[0]), int(ARGS[1]); todo = range(part_, TOTAL, parts)
for f in todo:
    state(f); S.render.filepath = os.path.join(HERE, 'frames', '%05d.png' % f)
    bpy.ops.render.render(write_still=True); print('frame', f, flush=True)
