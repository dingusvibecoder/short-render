exec(open('common.py', encoding='utf8').read())
dirt = noisy(mat('dq', (.3, .2, .11), .95), (.2, .13, .07), (.4, .28, .16), 3, bump=.5); grass = noisy(mat('gq', (.1, .17, .05), .95), (.06, .11, .03), (.16, .23, .08), 2, bump=.4); bark = noisy(mat('bq', (.16, .1, .06), .95), (.09, .055, .03), (.24, .16, .1), 8, bump=.7); rockq = noisy(mat('rq', (.3, .29, .27), .9), (.2, .19, .18), (.4, .39, .36), 3, bump=.5)
def scales():
    m = mat('scl', (.3, .22, .1), .38, coat=.3); nt = m.node_tree; N = nt.nodes.new; K = nt.links.new; b = nt.nodes['Principled BSDF']; uv = N('ShaderNodeTexCoord'); sp = N('ShaderNodeSeparateXYZ'); K(uv.outputs['UV'], sp.inputs[0])
    w = N('ShaderNodeMath'); w.operation = 'PINGPONG'; w.inputs[1].default_value = .5; K(sp.outputs['Y'], w.inputs[0]); w2 = N('ShaderNodeMath'); w2.operation = 'PINGPONG'; w2.inputs[1].default_value = .5; K(sp.outputs['X'], w2.inputs[0]); ad = N('ShaderNodeMath'); ad.operation = 'ADD'; K(w.outputs[0], ad.inputs[0]); K(w2.outputs[0], ad.inputs[1])
    r = N('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements; e[0].color = (.07, .04, .018, 1); e[1].position = .42; e[1].color = (.5, .38, .2, 1); q = e.new(.52); q.color = (.24, .16, .07, 1); K(ad.outputs[0], r.inputs[0]); K(r.outputs[0], b.inputs['Base Color'])
    vo = N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 85; bp_ = N('ShaderNodeBump'); bp_.inputs['Strength'].default_value = .5; bp_.inputs['Distance'].default_value = .01; K(vo.outputs[0], bp_.inputs['Height']); K(bp_.outputs[0], b.inputs['Normal']); return m
SC = scales(); HM = noisy(mat('hdq', (.3, .2, .09), .4, coat=.3), (.16, .1, .04), (.44, .32, .16), 30, bump=.3); eyeq = mat('eyq', (.9, .55, .02), .1, emit=(.9, .5, .02), strength=.5); pink = mat('pkq', (.75, .25, .22), .35, coat=.5); fang = mat('fgq', (.92, .9, .82), .2); tong = mat('tgq', (.05, .01, .02), .4)
glow = mat('glq', (1, .08, .04), .4, emit=(1, .06, .02), strength=3); gold_ = gold; scrn = mat('srq', (.01, .1, .35), .3, emit=(.01, .12, .5), strength=1.0); lit = mat('litq', (1, .9, .7), .3, emit=(1, .85, .6), strength=4); shoe = black
box('g', (80, 80, 1), (0, 0, -.5), grass); mesh('path', [(-1.5 + .3*math.sin(i*.7) + j*2.9, -14 + i, .012) for i in range(40) for j in (0, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(39)], dirt)
for k in range(46):
    x = rnd.choice((-1, 1))*rnd.uniform(3, 15); y = rnd.uniform(0, 26); h = rnd.uniform(5, 9); cyl('tk', rnd.uniform(.16, .34), h, (x, y, h/2), bark, 12, r2=.1); [ball('cr', (x + rnd.uniform(-1, 1), y + rnd.uniform(-.8, .8), h - q*1.1), rnd.uniform(1.1, 2.1), leaf, (1, 1, .8), 3) for q in range(2)]
for k in range(700):
    x, y = rnd.uniform(-6, 6), rnd.uniform(-3.2, 9); h = rnd.uniform(.1, .38)
    if -1.45 < x < 1.45: continue
    cyl('gs', .014, h, (x, y, h/2), leaf, 4, rot=(rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), 0), r2=.002)
for k in range(24): ball('rk', (rnd.choice((-1, 1))*rnd.uniform(1.3, 4), rnd.uniform(-2, 7), .03), rnd.uniform(.06, .3), rockq, (1.2, 1, .7), 2)
LOG = cyl('log', .24, 1.9, (-.1, 1.05, .24), bark, 20, rot=(0, math.pi/2, .06), bevel=.03)
NS_, NC = 150, 14
SNK = mesh('snk', [(0, 0, 0)]*((NS_+1)*(NC+1)), [(i*(NC+1)+j, i*(NC+1)+j+1, (i+1)*(NC+1)+j+1, (i+1)*(NC+1)+j) for i in range(NS_) for j in range(NC)], SC, True); uv_ = SNK.data.uv_layers.new(name='u')
for p in SNK.data.polygons:
    for li in p.loop_indices: i, j = divmod(SNK.data.loops[li].vertex_index, NC+1); uv_.data[li].uv = (2*j/NC, i/NS_*17)
HD = empty('hd'); h_ = lambda o: child(o, HD)
h_(ball('h1', (.05, 0, .018), .07, HM, (1.25, .95, .5), 4)); h_(ball('h1b', (-.01, 0, .01), .075, HM, (.8, 1.05, .5), 4)); JAW = empty('jaw'); h_(JAW); child(ball('j1', (.05, 0, -.012), .062, HM, (1.25, .85, .28), 4), JAW); child(ball('j2', (.045, 0, .002), .055, pink, (1.2, .8, .25), 3), JAW); h_(ball('m1', (.045, 0, .0), .055, pink, (1.2, .8, .3), 3))
for sy in (-1, 1): h_(ball('ey', (.085, sy*.043, .035), .012, eyeq, sub=3)); h_(ball('ep', (.09, sy*.052, .036), .006, black, (.5, .6, 1.3), 2)); h_(cyl('fg', .006, .05, (.11, sy*.024, -.022), fang, 8, rot=(math.pi, 0, 0), r2=.0006))
TON = h_(cyl('tn', .0035, .09, (.17, 0, -.002), tong, 6, rot=(0, math.pi/2, 0)))
RAT = [ball('rt', (0, 0, 0), .024 - .0016*i, fang, (1, 1, .7), 2) for i in range(6)]
def snake(t, base, head, yaw, pitch, jaw, coil=True):
    """coils on the ground at base, then an S up to the head"""
    B, H = Vector(base), Vector(head); d = Vector((math.cos(yaw), math.sin(yaw), 0)); pts = []
    for i in range(NS_+1):
        q = i/NS_
        if q < .68: w = q/.68; a = w*4.4*math.pi + yaw + 2.2; r = .30 - .15*w; pts.append(B + Vector((r*math.cos(a), r*math.sin(a), .035 + .15*w**1.4)))
        else:
            w = (q-.68)/.32; p0 = pts[101]; p1 = p0 - d*.16 + Vector((0, 0, .26)); p2 = H - d*.22 + Vector((0, 0, -.02)); c0 = p0.lerp(p1, w); c1 = p1.lerp(p2, w); c2 = p2.lerp(H, w); pts.append(c0.lerp(c1, w).lerp(c1.lerp(c2, w), w))
    vs = SNK.data.vertices
    for i, p in enumerate(pts):
        q = i/NS_; T_ = (pts[min(NS_, i+1)] - pts[max(0, i-1)]).normalized(); S_ = T_.cross(Vector((0, 0, 1))); S_ = S_.normalized() if S_.length > .01 else Vector((0, 1, 0)); U_ = S_.cross(T_); r = (.012 + .046*min(1, q*5)) * (1 - .42*max(0, (q-.8)/.2))
        for j in range(NC+1): a = 2*math.pi*j/NC; vs[i*(NC+1)+j].co = p + S_*r*math.cos(a) + U_*r*.88*math.sin(a)
    SNK.data.update(); HD.location = H; HD.rotation_euler = (0, -pitch, yaw); HD.scale = [1.25]*3; JAW.rotation_euler = (0, 1.0*jaw, 0); TON.hide_render = (int(t*5) % 3) != 0 or jaw > .3
    for i, o in enumerate(RAT): o.location = B + Vector((.28*math.cos(yaw + 2.2) , .28*math.sin(yaw + 2.2), .06 + i*.026)) + Vector((.02*math.sin(t*70 + i), .02*math.cos(t*63), 0))*(i/3)
SNKALL = [SNK] + list(HD.children) + list(JAW.children) + RAT
WND = [ball('wd', (0, 0, 0), .016, glow, sub=2) for _ in range(2)]; RG = [torus('rg', .12, .008, (0, 0, 0), glow) for _ in range(3)]; RING = torus('rin', .0125, .0035, (0, 0, 0), gold_, seg=24); CROSS = crosses(.5); HAND3 = None; PH = box('pho', (.3, .02, .6), (0, 0, 0), black, .03); PS = child(box('pos', (.27, .022, .55), (0, -.003, 0), scrn, .02), PH); PT = child(text('911', .125, (0, -.02, .07), lit), PH); PT2 = child(text('CALLING', .048, (0, -.02, -.07), lit), PH)
sky((.16, .32, .55), (.5, .64, .66), (.34, .4, .3), .9); sun((math.radians(48), math.radians(24), math.radians(15)), 3.6, (1, .9, .72)); area('fl', (-1, -4.5, 2.5), 90, (.85, .95, 1), 2.5, (0, 0, .8))
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin
    for o in SNKALL: o.hide_render = shot not in ('bite', 'away')
    for o in CROSS + RG + WND + [RING, PH, PS, PT, PT2]: o.hide_render = True
    LOG.hide_render = shot in ('bite',); v = dict(blink=1.0 if f % 71 < 3 else 0.0); rot = (0, 0, 0); root = (0, 0, 0); P = {}
    def wound(p):
        for i, o in enumerate(WND): o.hide_render = False; o.location = (p[0] - .014 + .028*i, p[1], p[2])
        for i, r in enumerate(RG): q = (t*.9 + i/3) % 1; r.hide_render = False; r.location = p; r.rotation_euler = (math.pi/2 - .2, 0, 0); r.scale = [.4 + 1.7*q]*3
    sitp = dict(thigh_l=[(X, -1.15), (Y, -.1)], calf_l=[(X, .35)], thigh_r=[(X, -1.45), (Y, .12)], calf_r=[(X, 1.45)])
    if shot == 'bite':
        k = smooth(.42, .58, since)*(1 - smooth(.85, 1.25, since)); j = smooth(.3, .45, since)*(1 - smooth(1.0, 1.4, since)); st = smooth(.6, .85, since); root = (.05, .55 + .35*st, 0); P = dict(thigh_r=[(X, -.25 - .75*st)], calf_r=[(X, .25 + .9*st)], **both(lift=.3 + .9*st, bend=.5 + .6*st, out=.1 + .8*st), head=[(X, .35)], spine_01=[(X, -.12*st)]); v.update(wide=st, fear=st, open=.9*st)
        tgt = Vector((-.1, .4, .33)); hm = Vector((-.62 + .02*s(t*3), -.42, .47 + .02*s(t*4))); snake(t, (-.95, -.8, 0), hm.lerp(tgt, k), .98, -.1 - .1*k, .25 + .75*j)
        if u < .6: shoot((-1.55, -1.95, .55), (-.38, .05, .48), 30, 5, .012*(.45 < since < 1), t)
        else: shoot((.9, -3.6, 1.35), (-.15, .2, .85), 34, 5, t=t)
    elif shot == 'suck':
        root = (0, .78, -.38); P = dict(thigh_l=[(X, -1.45), (Y, -.12)], calf_l=[(X, 1.45)], thigh_r=[(X, -1.75), (Y, .05)], calf_r=[(X, 1.25)], spine_01=[(X, .75)], head=[(X, .45)], **both(lift=.95, bend=.55, inn=.15)); v.update(open=.5, squint=.4); wound((-.12, .02, .33))
        for c_ in CROSS: c_.hide_render = since < .9; c_.location = (-.05, -.35, .98)
        shoot((-.9, -2.5, 1.15), (-.03, .4, .68), 42, 4, t=t)
    elif shot == 'away':
        q = s(t*7); root = (.35 + .5*u, .3 + 1.9*u, 0); rot = (-.06, 0, -.35); P = dict(thigh_l=[(X, .35*q)], thigh_r=[(X, -.35*q)], calf_l=[(X, .3 + .2*q)], calf_r=[(X, .3 - .2*q)], **both(lift=.9, bend=.7, out=.3), head=[(X, .25)]); v.update(fear=1, wide=.8, open=.6); snake(t, (-.55, -1.1, 0), (-.32 + .04*s(t*3), -.78, .5 + .03*s(t*5)), .95, .0, .55 + .3*s(t*6)); shoot((-1.2, -2.9, .75), (.12, .4, .8), 32, 6, t=t)
    elif shot == 'ring':
        k = smooth(.5, 1.3, since); root = (0, .78, -.38); P = dict(sitp, **arm('l', lift=.15, bend=1.15, inn=.6, fin=.5), **arm('r', lift=.15 + .1*k, bend=1.1, inn=.6 - .4*k, fin=.5 - .3*k), head=[(X, .35)]); v.update(squint=.3, fear=.4); RING.hide_render = False; RING.scale = [3.6]*3; RING.location = (.0 - .16*k, .2 - .12*k, .95 + .1*k); RING.rotation_euler = (1.2, t*2, 0)
        if u < .5: shoot((.25, -1.6, 1.3), (0, .5, 1.02), 42, 3.5, t=t)
        else: wound((.1, -.1, .42)); shoot((1.0, -2.5, 1.1), (.03, .25, .6), 40, 4, t=t)
    elif shot == 'still':
        root = (0, .78, -.38); P = dict(sitp, **both(lift=.15, bend=.3, out=.25), spine_01=[(X, -.12)], head=[(X, .05)]); v.update(blink=smooth(1.2, 1.6, since)*.8, open=.15); wound((.1, -.1, .42)); shoot((-1.5 + .5*u, -3.0, 1.2), (0, .3, .68), 40, 5, t=t)
    else:
        root = (-.2, .78, -.38); P = dict(sitp, **arm('r', lift=.7, bend=2.25, inn=.15, fin=.1), **arm('l', lift=.3, bend=.5), head=[(Z, .15*s(since))]); v.update(open=.2 + .3*abs(s(t*8)), fear=.3)
        for o in (PH, PS, PT, PT2): o.hide_render = False
        PH.location = (.42, .1, 1.18 + .01*s(t*3)); PH.rotation_euler = (0, 0, .12); shoot((.35, -3.3 + .4*u, 1.3), (.06, .4, .88), 42, 5, t=t)
    body(t, root, rot, **P); face(**v)
run(state)
