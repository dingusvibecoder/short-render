exec(open('common.py', encoding='utf8').read())
grey = noisy(mat('sgrey', (0.14, 0.19, 0.24), 0.35), (0.1, 0.14, 0.18), (0.18, 0.23, 0.28), 5, bump=0.12); belly = mat('belly', (0.75, 0.78, 0.78), 0.4); gum = mat('gum', (0.18, 0.02, 0.02), 0.5); tooth = mat('toothq', (0.9, 0.88, 0.8), 0.3); eye = mat('eyeq', (0.004, 0.004, 0.005), 0.05, coat=1)
red = mat('redx', (0.8, 0.02, 0.02), 0.35, emit=(0.8, 0.02, 0.02), strength=1.8); bub = mat('bubq', (0.75, 0.9, 1), 0.02, trans=0.85); sandm = noisy(mat('sandq', (0.28, 0.33, 0.3), 0.95), (0.2, 0.25, 0.24), (0.34, 0.4, 0.36), 1.6, bump=0.4); hull = mat('hullq', (0.75, 0.77, 0.78), 0.3, coat=0.5); stripe = mat('stripeq', (0.85, 0.2, 0.03), 0.4)
PROF = [(-2.05, .05, 0), (-1.8, .1, 0), (-1.3, .2, 0), (-.7, .36, 0), (0, .5, 0), (.6, .53, 0), (1.1, .48, .0), (1.5, .37, .03), (1.8, .24, .07), (2.0, .12, .1), (2.1, .02, .11)]
def prof(x):
    for (a, r1, z1), (b, r2, z2) in zip(PROF, PROF[1:]):
        if a <= x <= b: q = (x-a)/(b-a); q = q*q*(3-2*q) if r1 > r2 and a > 1 else q; return r1+(r2-r1)*q, z1+(z2-z1)*q
    return PROF[-1][1:]
NR, NS = 64, 32; VV, FF = [], []
for i in range(NR+1):
    x = -2.05 + 4.15*i/NR; r, z = prof(x)
    for j in range(NS): a = 2*math.pi*j/NS; VV.append((x, r*0.78*math.cos(a), z + r*(0.95 if math.sin(a) > 0 else 0.85)*math.sin(a)))
for i in range(NR):
    for j in range(NS): a = i*NS+j; b = i*NS+(j+1) % NS; FF.append((a, a+NS, b+NS, b)[::-1])
SHK = mesh('shark', VV, FF, grey, True); SHK.data.materials.append(belly)
for p in SHK.data.polygons:
    c_ = p.center; r, z = prof(max(-2.0, min(2.05, c_.x))); p.material_index = 1 if c_.z < z - 0.3*r else 0
def fin(name, pts, th=0.03):
    n = len(pts); v = [(x, y-th/2, z) for x, y, z in pts] + [(x, y+th/2, z) for x, y, z in pts]
    f = [tuple(range(n)), tuple(range(2*n-1, n-1, -1))] + [(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)]
    o = mesh(name, v, f, grey); b = o.modifiers.new('b', 'BEVEL'); b.width = 0.012; b.segments = 2; return o
FINS = [fin('dorsal', [(.55, 0, .42), (.05, 0, .95), (-.18, 0, .98), (-.22, 0, .44)], .05), fin('tail', [(-1.85, 0, .03), (-2.5, 0, .85), (-2.7, 0, .86), (-2.3, 0, .05), (-2.52, 0, -.5), (-2.38, 0, -.5)], .04), fin('d2', [(-1.15, 0, .2), (-1.4, 0, .36), (-1.45, 0, .18)], .03)]
for s_ in (-1, 1):
    o = fin('pec', [(.95, 0, 0), (.3, 0, .95), (.12, 0, .93), (.4, 0, 0)], .04); o.rotation_euler = (math.radians(-s_*112), 0, 0); o.location = (0, s_*.3, -.16); FINS.append(o)
ROOTS = empty('sroot'); child(SHK, ROOTS)
for o in FINS: child(o, ROOTS)
for s_ in (-1, 1):
    child(ball('se', (1.62, s_*.215, .13), .04, eye, sub=3), ROOTS)
    for k in range(5): child(box('gill', (.014, .012, .24), (1.02 - k*.075, s_*(.374 + k*.006), .02), eye, .004, (0, -.25, 0)), ROOTS)
MOUTH = child(ball('mouth', (1.56, 0, -.15), .2, gum, (1.15, .92, .55), 4), ROOTS); TEETH = []
for k in range(26):
    a = math.pi*(k % 13 - 6)/13; up = k < 13; o = child(cyl('tooth', .018, .07, (1.57 + .225*math.cos(a), .175*math.sin(a), -.085 if up else -.235), tooth, 8, rot=(math.pi if up else 0, 0, 0), r2=.001), ROOTS); TEETH.append(o)
REST = [v.co.copy() for v in SHK.data.vertices]
def swim(t, pos, yaw, pitch=0.0, amp=0.16, sp=5.0, jaw=0.5):
    ROOTS.location = pos; ROOTS.rotation_euler = (0, pitch, yaw)
    off = lambda x: amp*max(0, (1.0 - x)/3)**1.6*math.sin(t*sp + x*1.3)*2.2
    for v, c_ in zip(SHK.data.vertices, REST): v.co.y = c_.y + off(c_.x)
    SHK.data.update(); FINS[1].location.y = off(-2.2); FINS[1].rotation_euler.z = -0.5*amp*4*math.cos(t*sp - 2.8)*.5; FINS[2].location.y = off(-1.3); FINS[0].location.y = off(0)
    MOUTH.scale = (1.15, .92, .25 + .75*jaw); 
    for k, o in enumerate(TEETH): o.location.z = (-.1 if k < 13 else -.14 - .17*jaw)
# the sea: seabed, surface above, light shafts, bubbles
mesh('bed', [(-60+120*i/60, -60+120*j/60, -8 + .5*math.sin(i*1.7)*math.cos(j*1.3)) for i in range(61) for j in range(61)], [(i*61+j, (i+1)*61+j, (i+1)*61+j+1, i*61+j+1) for i in range(60) for j in range(60)], sandm, True)
SURF = water('surf', 40, 3.2, (0.1, 0.45, 0.6), amp=0.09, res=110)
for k in range(26): ball('rock', (rnd.uniform(-14, 14), rnd.uniform(4, 20), -8), rnd.uniform(.5, 1.8), sandm, (1.3, 1, .9), 3)
BUBS = [ball('bub', (0, 0, 0), rnd.uniform(.012, .05), bub, sub=2) for _ in range(70)]; BP = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.random()) for _ in BUBS]
BOAT = empty('boat', (3.2, .6, 3.15))
def b_(o): return child(o, BOAT)
b_(ball('hull', (0, 0, .1), 1, hull, (2.2, .85, .55), 4)); b_(box('deck', (3.4, 1.3, .1), (0, 0, .58), hull, .04)); b_(box('str', (3.9, 1.6, .09), (0, 0, .42), stripe, .04))
for i in range(4): b_(cyl('rung', .02, .45, (-1.3, -.92, -.55 + i*.3), chrome, rot=(0, math.pi/2, 0)))
for x in (-1.52, -1.08): b_(cyl('rl', .022, 1.5, (x, -.92, 0), chrome))
CROSS = [box('x', (.8, .03, .11), (0, 0, 0), red, .02, (0, a, 0)) for a in (math.radians(45), math.radians(-45))]
UNDER = ((.01, .11, .2), (.012, .15, .26), (.2, .62, .78)); ABOVE = ((.62, .76, .88), (.36, .6, .88), (.1, .3, .7)); sky(UNDER[2], UNDER[1], UNDER[0], 1.0)
EL = next(n for n in S.world.node_tree.nodes if n.type == 'VALTORGB').color_ramp.elements; FOG = []; sun((math.radians(18), math.radians(12), 0), 3.0, (.65, .92, 1)); area('fillq', (0, -6, 2), 620, (.62, .9, 1), 5, (0, 0, 0))
def fogmix():
    """distance haze for every material: fade to sea blue"""
    for m in bpy.data.materials:
        if not m.use_nodes or m.name.startswith(('surf', 'redx', 'bubq')): continue
        nt = m.node_tree; out = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL' and n.inputs[0].links), None)
        if not out: continue
        src = out.inputs[0].links[0].from_socket; cd = nt.nodes.new('ShaderNodeCameraData'); mr_ = nt.nodes.new('ShaderNodeMapRange'); mr_.inputs['From Min'].default_value = 4.5; mr_.inputs['From Max'].default_value = 17; mr_.inputs['To Max'].default_value = .97; FOG.append(mr_)
        nt.links.new(cd.outputs['View Distance'], mr_.inputs['Value']); em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (.012, .15, .26, 1); mx = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(mr_.outputs[0], mx.inputs[0]); nt.links.new(src, mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
fogmix()
R = math.pi/2
def tread(t, k=1): s = math.sin; return dict(thigh_l=[(X, -.35 + .3*k*s(t*4))], thigh_r=[(X, -.35 - .3*k*s(t*4))], calf_l=[(X, .6)], calf_r=[(X, .6)], upperarm_l=[(Y, .05 + .25*k*s(t*3)), (X, -.3)], upperarm_r=[(Y, -.05 - .25*k*s(t*3)), (X, -.3)])
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin
    for o in CROSS: o.hide_render = True
    wave_(SURF, t); v = dict(blink=1.0 if f % 71 < 3 else 0.0); rot = (0, 0, 0); root = (0, 0, -.9 + .05*s(t*1.7)); P = tread(t); bc = root; above = False
    if shot == 'close':
        x = -3.9 + 2.75*u; swim(t, (x, .2, 0), 0, 0, .15, 6, .55 + .45*u); rot = (0, 0, -R); root = (1.6, .2, -1.2 + .04*s(t*2)); v.update(wide=1, fear=1, open=.6); bc = root
        if u < .5: shoot((1.35, -.35, .55), (x + 1, .15, 0), 30, 6, .006, t)
        else: shoot((.3, -5.3, .6), (.55, 0, .0), 30, 6, t=t)
    elif shot == 'splash':
        rot = (.9, 0, R); root = (-.9 + 1.0*u, 0, -.1); q = t*13; P = dict(upperarm_l=[(Y, .3), (X, -1.6 + 1.4*s(q))], upperarm_r=[(Y, -.3), (X, -1.6 - 1.4*s(q))], thigh_l=[(X, .5*s(q))], thigh_r=[(X, -.5*s(q))]); v.update(fear=1, open=.7); swim(t, (-4.0 + 1.6*u, .8, -.5), .1, 0, .16, 7, .5); bc = root
        for c_ in CROSS: c_.hide_render = since < 1.1; c_.location = (root[0] + .9, -1.0, 1.35)
        shoot((.2, -6.4, .6), (-.45, 0, .2), 30, 6, t=t)
    elif shot == 'stare':
        rot = (0, 0, -R); root = (1.5, 0, -1.1 + .05*s(t*2)); a = t*.5; swim(t, (-2.6 + .25*s(t), .1, .05), 0, 0, .12, 3.5, .25); v.update(angry=.6, squint=.5); P['head'] = [(X, .05)]; bc = root
        if u < .5: shoot((.3, -5.8, .7), (.25, 0, .1), 30, 6, t=t)
        else: shoot((.05, -.9, .6), (1.5, 0, .5), 40, 3, t=t)
    elif shot == 'back':
        rot = (-.15, 0, -R); root = (.9 + 1.0*u, 0, -.7 + .5*u); P = tread(t, 1.5); P['upperarm_l'] = [(Y, .2), (X, -1.2)]; swim(t, (-3.0 + .6*u, .3, -.3), 0, -.06, .13, 3.5, .2); v.update(squint=.3); bc = root
        shoot((.2, -6.2, -.2), (.6, 0, 1.15), 27, 7, t=t)
    elif shot == 'hit':
        h = max(0, s(since*7)) if since > .6 else 0; rot = (.15, 0, -R); root = (1.1, 0, -1.15); swim(t, (-1.3 - .25*smooth(.95, 1.2, since) - 1.6*smooth(2.3, 3.4, since), .05, .1 + .06*h), .05*h, 0, .2, 9, .9); v.update(angry=1, open=.5)
        P = dict(upperarm_r=[(Y, -.35), (X, -1.1 - .5*h)], lowerarm_r=[(X, -1.2 + 1.1*h)], upperarm_l=[(Y, .35), (X, -1.35)], lowerarm_l=[(X, -.3)], thigh_l=[(X, -.6)], calf_l=[(X, .7)]); bc = (.5, 0, 0)
        if u < .55: shoot((.5, -2.9, .75), (.45, 0, .2), 36, 4, .02*h, t)
        else: shoot((1.4, -3.2, .9), (.2, 0, .15), 32, 4, .015*h, t)
    else:
        k = smooth(0, 1.6, since); root = (2.0, -.6, 1.2 + 2.35*k); rot = (0, 0, math.pi) if k < .98 else (0, 0, .2); q = s(t*8)*(k < .98)
        if k < .98: P = dict(upperarm_l=[(Y, -.1), (X, -2.3 + .4*q)], upperarm_r=[(Y, .1), (X, -2.3 - .4*q)], thigh_l=[(X, -.6 - .5*q)], thigh_r=[(X, -.6 + .5*q)], calf_l=[(X, 1.0)], calf_r=[(X, 1.0)])
        else: root = (2.6, .3, 3.78); P = dict(thigh_l=[(X, 0)], upperarm_r=[(Y, -.25), (X, -.75)], lowerarm_r=[(X, -1.3), (Z, -.9)], head=[(X, .2)])
        swim(t, (-3.5, 3, -1), .6, 0, .13, 3.5, .1); bc = (root[0], root[1], 1); above = True; shoot((1.0, -6.0, 5.0), (2.6, .2, 4.0), 32, 7, t=t)
    for o, (x, y, p) in zip(BUBS, BP):
        q = (t*.6 + p) % 1; o.location = (bc[0] + x*.5, bc[1] + y*.4, bc[2] + .4 + q*2.4); o.hide_render = above or o.location.z > 3
    for el, c_ in zip(EL, ABOVE if above else UNDER): el.color = (*c_, 1)
    for m_ in FOG: m_.inputs['To Max'].default_value = .97*(not above)
    body(t, root, rot, **P); face(**v)
run(state)
