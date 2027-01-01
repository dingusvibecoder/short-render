exec(open('common.py', encoding='utf8').read())
field = noisy(mat('fq', (.2, .2, .07), .95), (.13, .14, .045), (.3, .28, .1), 1.2, bump=.35); dirt = noisy(mat('dq', (.2, .13, .07), .95), (.14, .09, .05), (.27, .18, .1), 5, bump=.5); road = mat('rq', (.06, .06, .065), .85); yl = mat('ylq', (.9, .6, .03), .5); concq = noisy(mat('cq', (.4, .39, .37), .9), (.3, .29, .28), (.48, .47, .45), 3, bump=.2)
wood_ = mat('wdq', (.5, .3, .16), .7); barn = mat('barn', (.45, .03, .025), .6); wht = mat('whq', (.85, .84, .8), .6); roofm = mat('rfq', (.1, .1, .12), .7); wallp = mat('wp', (.55, .62, .6), .8); bark = mat('bark', (.13, .08, .04), .9); dust = mat('dustq', (.25, .22, .19), 1.0); cloth = mat('clq', (.7, .7, .72), .8)
OUT = [box('g', (200, 200, 1), (0, 0, -.5), field)]
OUT.append(box('rd', (4.6, 200, .03), (-1.5, 0, .0), road)); OUT += [box('da', (.13, 1.5, .04), (-1.5, -60 + k*3, .0), yl) for k in range(40)]
for k in range(260):
    x, y = rnd.uniform(-9, 11), rnd.uniform(-4, 14)
    if -4 < x < 1: continue
    h = rnd.uniform(.25, .7); OUT.append(cyl('bl', .025, h, (x, y, h/2), wood_ if k % 3 else leaf, 5, rot=(rnd.uniform(-.2, .2), rnd.uniform(.2, .7), 0), r2=.003))
# the funnel: stacked rings of a noisy sheet that turns, plus flying junk
def funnel_mat():
    m = bpy.data.materials.new('fun'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; K = nt.links.new; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 1
    tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); K(tc.outputs['UV'], mp.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3.0; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = .5; K(mp.outputs[0], n.inputs['Vector'])
    r = N('ShaderNodeValToRGB'); K(n.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e[0].position = .3; e[0].color = (.05, .048, .05, 1); e[1].position = .72; e[1].color = (.36, .34, .33, 1); K(r.outputs[0], b.inputs['Base Color'])
    bp_ = N('ShaderNodeBump'); bp_.inputs['Strength'].default_value = .9; bp_.inputs['Distance'].default_value = .6; K(n.outputs[0], bp_.inputs['Height']); K(bp_.outputs[0], b.inputs['Normal']); return m, mp
FM, FMP = funnel_mat(); NZ, NA = 60, 48
def rad(h): return .9 + 1.1*h*3 + 9*h**3.2
V_ = [(rad(i/NZ)*math.cos(2*math.pi*j/NA), rad(i/NZ)*math.sin(2*math.pi*j/NA), 24*i/NZ) for i in range(NZ+1) for j in range(NA+1)]
F_ = [(i*(NA+1)+j, i*(NA+1)+j+1, (i+1)*(NA+1)+j+1, (i+1)*(NA+1)+j) for i in range(NZ) for j in range(NA)]
FUN = mesh('funnel', V_, F_, FM, True); uv = FUN.data.uv_layers.new(name='u')
for p in FUN.data.polygons:
    for li in p.loop_indices: vi = FUN.data.loops[li].vertex_index; i, j = divmod(vi, NA+1); uv.data[li].uv = (3*j/NA + 3.2*i/NZ, 2.4*i/NZ)
REST = [v.co.copy() for v in FUN.data.vertices]
TOPC = [ball('tc', (rnd.uniform(-34, 34), rnd.uniform(-12, 40), rnd.uniform(23, 27)), rnd.uniform(5, 10), dust, (1.5, 1.3, .45), 3) for _ in range(46)]
DUST = [ball('du', (0, 0, 0), rnd.uniform(.35, .95), dust, sub=4) for _ in range(80)]
for o in DUST + TOPC:
    sd = rnd.uniform(0, 99)
    for v_ in o.data.vertices: c_ = v_.co.normalized(); v_.co *= 1 + .2*math.sin(c_.x*6 + sd)*math.cos(c_.y*7 + sd) + .13*math.sin(c_.z*13 + sd*2) + .1*math.sin(c_.x*19 + c_.y*17 + sd)
DP = [(rnd.uniform(0, 6.28), rnd.uniform(.8, 3.6), rnd.uniform(0, 1.6)) for _ in DUST]
JUNK = [box('jk', (rnd.uniform(.15, 1.5), rnd.uniform(.1, .5), .06), (0, 0, 0), (wood_, barn, wht, roofm)[i % 4], .01) for i in range(80)]; JP = [(rnd.uniform(0, 6.28), rnd.uniform(.1, 9), rnd.uniform(1.2, 5), rnd.uniform(.7, 1.4)) for _ in JUNK]
def tornado(t, x, y):
    FUN.location = (x, y, 0); FMP.inputs['Location'].default_value = (-t*1.5, -t*.12, 0)
    for v, r in zip(FUN.data.vertices, REST): h = r.z/24; v.co.x = r.x + 1.7*math.sin(h*4 + t*1.3)*h; v.co.y = r.y + 1.2*math.cos(h*3.4 + t)*h
    FUN.data.update()
    for o, (a, r, z) in zip(DUST, DP): a += t*(4 - r*.6); o.location = (x + r*math.cos(a), y + r*math.sin(a), z); o.scale = [.7 + .3*math.sin(a*2)]*3
    for o, (a, z, r, sp) in zip(JUNK, JP): a += t*3.2*sp; o.location = (x + (r + z*.25)*math.cos(a), y + (r + z*.25)*math.sin(a), z + .3*math.sin(t*3 + a)); o.rotation_euler = (a*2, a*1.3, a)
# barn, bridge, ditch, room
BARN = [box('bn', (5, 6, 3.2), (8, 11, 1.6), barn, .03), box('bt1', (3.4, 6.4, .15), (6.7, 11, 4.0), roofm, rot=(0, -.62, 0)), box('bt2', (3.4, 6.4, .15), (9.3, 11, 4.0), roofm, rot=(0, .62, 0)), box('bd', (1.8, .1, 2.2), (8, 7.95, 1.1), wht), mesh('gb', [(5.5, 8, 3.15), (10.5, 8, 3.15), (8, 8, 4.9)], [(0, 1, 2)], barn)]
BR = [box('dk', (16, 5, .7), (-1.5, 3.2, 4.3), concq, .05), box('rl1', (16, .25, .8), (-1.5, .8, 5.0), concq, .03)] + [cyl('cp', .42, 4.2, (-1.5 + d, 3.2, 2.1), concq, bevel=.02) for d in (-3.6, 3.6)] + [box('slope', (4, 5, .3), (-1.5 + d*1.75, 3.2, 1.3), concq, rot=(0, -.75*(1 if d > 0 else -1), 0)) for d in (-3.6, 3.6)]
DT = [box('b1', (14, 3, 1.4), (4, 1.6, .05), dirt, .5, seg=5), box('b2', (14, 2, .9), (4, -2.6, .0), dirt, .4, seg=5)]
RM = [box('fl', (2.6, 2.6, .1), (0, .3, -.05), darkwood), box('wb', (2.6, .1, 2.6), (0, 1.5, 1.3), wallp), box('wl', (.1, 2.6, 2.6), (-1.3, .3, 1.3), wallp), box('wr', (.1, 2.6, 2.6), (1.3, .3, 1.3), wallp), box('ce', (2.6, 2.6, .1), (0, .3, 2.65), wht), box('sh', (1.9, .35, .05), (-.2, 1.3, 1.85), wood_, .01)]
RM += [box('bx', (.35, .28, .25), (-.9 + i*.45, 1.3, 2.0), (barn, wht, wood_, cloth)[i], .02) for i in range(4)] + [cyl('bulb', .05, .08, (0, .3, 2.5), mat('bulb', (1, .85, .6), .3, emit=(1, .8, .5), strength=14))]
RD = empty('rdoor', (-.5, -1.0, 0)); RDB = child(box('rdb', (1.0, .06, 2.2), (.5, 0, 1.1), wht, .01), RD)
MAT = box('mattress', (.9, 1.5, .2), (0, 0, 0), cloth, .08, seg=4); CROSS = crosses(.85)
SKC = (((.1, .11, .1), (.2, .22, .18), (.42, .42, .3)), ((.15, .33, .65), (.45, .65, .85), (.8, .85, .85)))
sky(SKC[0][0], SKC[0][1], SKC[0][2], 1.0); BGN = S.world.node_tree.nodes['Background']; EL = next(n for n in S.world.node_tree.nodes if n.type == 'VALTORGB').color_ramp.elements
SUN = sun((math.radians(52), math.radians(-20), math.radians(-25)), 1.7, (1, .93, .75)); area('fl', (-2, -6, 3.5), 210, (.9, .95, 1), 4, (0, 0, 1)); INL = area('inl', (0, .2, 2.5), 26, (1, .82, .6), .5, (0, .3, 0))
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin; room = shot in ('inside2', 'cover'); calm = shot == 'after'
    if shot == 'inside' and since > 1.7: room = True
    for o in CROSS + [MAT]: o.hide_render = True
    for o in OUT + [SUN]: o.hide_render = room
    for o in [FUN] + DUST + JUNK + TOPC: o.hide_render = room or calm
    for o in BARN: o.hide_render = shot not in ('see', 'inside', 'after') or room
    for o in BR: o.hide_render = shot != 'bridge'
    for o in DT: o.hide_render = shot not in ('ditch', 'after')
    for o in RM + [RDB, INL]: o.hide_render = not room
    for el, c_ in zip(EL, (SKC[calm][2], SKC[calm][1], SKC[calm][0])): el.color = (*c_, 1)
    SUN.data.energy = 3.6 if calm else 3.2; BGN.inputs['Strength'].default_value = 1.0 if calm else 2.1; v = dict(blink=1.0 if f % 71 < 3 else 0.0); P = {}; root = (0, 0, 0); rot = (0, 0, 0); RD.rotation_euler = (0, 0, 0)
    if shot == 'see':
        tornado(t, 3.5 - 2.5*u, 24 - 10*u); v.update(wide=1, fear=1, open=.9); root = (-.5, -.4, 0); k = smooth(1.2, 1.6, since)
        rot = (0, 0, math.pi*(1-k) + .2); P = dict(upperarm_l=[(Y, .2), (X, -1.5)], upperarm_r=[(Y, -.2), (X, -1.5)], lowerarm_l=[(X, -1.2)], lowerarm_r=[(X, -1.2)], head=[(X, -.15)]) if k < .5 else running(t); root = (-.5, -.4 - 1.3*max(0, since-1.5), 0)
        shoot((.3, -5.6 - .9*max(0, since-1.5), 1.1), (.2, 1, 2.5 - .5*k), 25, 9, .012, t)
    elif shot == 'bridge':
        tornado(t, 2, 22 - 6*u); b = smooth(1.8, 2.6, since); P = dict(upperarm_l=[(Y, -.3), (X, -1.2 - .8*b)], upperarm_r=[(Y, .3), (X, -1.2 - .8*b)], thigh_l=[(X, -.3*b)], calf_l=[(X, .7*b)]); root = (-3.7 + .5*b, .2 - .5*b, .9*b); rot = (-.9*b, .2*s(t*9)*b, .6); v.update(wide=1, fear=1, open=.9)
        for c_ in CROSS: c_.hide_render = since < 1.0; c_.location = (-1.5, .4, 4.3); c_.scale = [1.7]*3
        shoot((-.9, -7.4, 1.5), (-1.7, 2, 2.6), 27, 9, .012, t)
    elif shot == 'inside' and not room:
        tornado(t, -4, 26); k = since/1.7; root = (2.5 + 4.9*k, -1 + 8*k, 0); rot = (0, 0, heading(4.9, 8)); P = running(t); shoot((1.2, -6.0, 1.9), (5.2, 4, 2.0), 30, 9, .01, t)
    elif room and shot == 'inside':
        q = smooth(1.7, 2.3, since); RD.rotation_euler = (0, 0, -1.7*(1-q)); root = (0, .45, -.48*smooth(2.4, 3.0, since)); k = smooth(2.4, 3.0, since); RDB.hide_render = since > 2.45; rot = (0, 0, .0); P = dict(thigh_l=[(X, -1.5*k)], thigh_r=[(X, -1.5*k)], calf_l=[(X, 2.0*k)], calf_r=[(X, 2.0*k)], **both(lift=.5 + .9*k, bend=.5 + 1.4*k, inn=.3*k)); v.update(fear=.8, wide=.5)
        shoot((.25, -2.75, 1.5), (0, .5, 1.1), 24, 6, .008, t)
    elif shot == 'cover':
        root = (0, .45, -.62); P = dict(thigh_l=[(X, -1.9)], thigh_r=[(X, -1.9)], calf_l=[(X, 2.3)], calf_r=[(X, 2.3)], spine_01=[(X, .5)], head=[(X, .55)], **both(lift=1.7, bend=1.6, inn=.3, fin=.9)); v.update(squint=1); INL.data.energy = 26*(.5 + .5*(s(t*23) > -.2)); RDB.hide_render = True
        for i, o in enumerate(RM[6:10]): a = since - .3 - i*.25; o.location = (-.9 + i*.45, 1.3 - .5*max(0, a) if a < .6 else 1.0, max(.13, 2.0 - 4.9*max(0, a)**2)); o.rotation_euler = (2*min(.6, max(0, a)), a if a > 0 else 0, 0)
        shoot((.7 - .4*u, -2.1, 1.25), (0, .5, .62), 27, 5, .018, t)
    elif shot == 'ditch':
        tornado(t, 1 + 5*u, 20 - 4*u); k = smooth(0, .5, since); root = (4.7, -.6, .16); rot = (math.pi/2, 0, -math.pi/2); P = dict(head=[(Z, .5)], **both(lift=2.7, bend=2.1, inn=.3)); v.update(squint=.8, fear=.7); shoot((3.5, -5.4, 3.4), (3.6, 2, 1.3), 27, 8, .012, t)
    else:
        k = smooth(.5, 1.8, since); root = (3.6, -.75, -.45 + .45*k); rot = (0, 0, .15); P = dict(thigh_l=[(X, -1.5*(1-k))], thigh_r=[(X, -1.5*(1-k))], calf_l=[(X, 1.9*(1-k))], calf_r=[(X, 1.9*(1-k))], head=[(X, -.3*k), (Z, .5*s(since*1.2))], upperarm_r=[(Y, -.55), (X, -.3)]); v.update(open=.3, wide=.3); shoot((3.0, -5.9, 1.7), (3.9, 0, 1.3), 33, 6, t=t)
    body(t, root, rot, **P); face(**v)
run(state)
