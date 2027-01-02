"""Reads the real Roblox parts handed over by Studio (roblox/out): meshes, pictures, where each part sits."""
import struct
ROUT = next(p for p in (os.path.join(HERE, 'rbxdata'), os.path.join(HERE, '..', 'rbxdata'), os.path.join(HERE, '..', 'roblox', 'out')) if os.path.isdir(p)); RPIC = next(p for p in (os.path.join(HERE, 'rbx'), os.path.join(HERE, '..', 'rbx')) if os.path.isdir(p))
def b_(x, y, z): return Vector((-x, z, y))       # Roblox looks along -Z with Y up; here the boys look along -Y with Z up
def rparts():
    R = {}
    for l in open(os.path.join(ROUT, 'parts.txt'), encoding='utf8'):
        w = l.split(' ')
        if w[0] == 'PART' and len(w) > 12:
            F = lambda s: [float(q) for q in s.split(',')]; R.setdefault(w[1], []).append(dict(name=w[2], acc=w[3], mesh=w[4], img=w[5], cf=F(w[6]), size=F(w[7]), msize=F(w[8]), sc=F(w[9]), col=w[10]))
    return R
def rgeo(key):
    """points, triangles and picture positions, exactly as in Roblox"""
    b = open(os.path.join(ROUT, key + '.bin'), 'rb').read(); nv, nf = struct.unpack_from('<II', b, 0); v = [struct.unpack_from('<fff', b, 8 + 12*i) for i in range(nv)]; o = 8 + 12*nv; f, uv = [], []
    for i in range(nf):
        q = [struct.unpack_from('<Iff', b, o + 36*i + 12*c) for c in range(3)]; f.append(tuple(a[0] for a in q)); uv.append([(a[1], 1 - a[2]) for a in q])
    return v, f, uv
def rmat(name, img=None, col=None, rough=.6, alpha=False, tint=None, gray=False):
    """Roblox look: the picture painted over the part colour; tint recolours it, gray first takes its own colour away"""
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = mat(name, col or (1, 1, 1), rough); nt = m.node_tree; L = nt.links; b = nt.nodes['Principled BSDF']
    if img:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(RPIC, img + '.png'), check_existing=True); c = t.outputs['Color']
        if gray: h = nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = 0; h.inputs['Value'].default_value = gray; L.new(c, h.inputs['Color']); c = h.outputs['Color']
        if tint: x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; L.new(c, x.inputs[6]); x.inputs[7].default_value = (*tint, 1); c = x.outputs[2]
        if alpha: L.new(t.outputs['Alpha'], b.inputs['Alpha'])
        elif col: x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(t.outputs['Alpha'], x.inputs[0]); x.inputs[6].default_value = (*col, 1); L.new(c, x.inputs[7]); c = x.outputs[2]
        L.new(c, b.inputs['Base Color'])
    return m
def hexc(h): return srgb_([int(h[i:i+2], 16) for i in (0, 2, 4)])
def srgb_(c): return tuple((q/255/12.92 if q/255 <= .04045 else ((q/255 + .055)/1.055)**2.4) for q in c)
def rmesh(name, key, mats, scale=(1, 1, 1), off=(0, 0, 0), fix=None, keep=None, mi=None):
    """a Roblox mesh as an object; points are weld-smooth; off is where the part sits (Roblox numbers)"""
    v, f, uv = rgeo(key); P_ = [b_(x*scale[0] + off[0], y*scale[1] + off[1], z*scale[2] + off[2]) for x, y, z in v]
    if fix: P_ = [fix(p) for p in P_]
    k = [i for i in range(len(f)) if len(set(f[i])) == 3 and (keep is None or keep(sum((P_[j] for j in f[i]), Vector())/3))]
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in P_], [], [f[i] for i in k]); L = me.uv_layers.new(name='UVMap'); fl = [c for i in k for t in uv[i] for c in t]; L.data.foreach_set('uv', fl); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('use_smooth', [True]*len(k))
    if mi: me.polygons.foreach_set('material_index', [mi(me.polygons[j].center) for j in range(len(k))])
    me.update(); return link(bpy.data.objects.new(name, me))
