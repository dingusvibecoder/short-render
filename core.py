"""PELAGIA core: small building blocks (boxes, tubes, materials). Used by every episode."""
import bpy, bmesh, sys, os, json, math, random
from mathutils import Vector, Quaternion, Matrix
HERE = os.getcwd()
rnd = random.Random(7)
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
S = bpy.context.scene
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)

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

def ball(name, p, r, m, sc=(1, 1, 1), sub=4):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    for q_ in me.polygons: q_.use_smooth = True
    o = link(bpy.data.objects.new(name, me)); o.location = p; o.scale = sc; return o
def empty(name, loc=(0, 0, 0)):
    o = link(bpy.data.objects.new(name, None)); o.location = loc; return o
def child(o, p): o.parent = p; return o
def smooth(a, b, x):
    u = max(0.0, min(1.0, (x - a) / (b - a))); return u * u * (3 - 2 * u)
def rough_(m, c1, c2, sc, b=.3): return noisy(m, c1, c2, sc, 8, .4, bump=b)
