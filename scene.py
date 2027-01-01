exec(open('common.py', encoding='utf8').read())
snowm = noisy(mat('snq', (.86, .9, .96), .7), (.74, .8, .9), (.96, .97, .99), 1.6, bump=.35); chunk = noisy(mat('chq', (.9, .93, .97), .85), (.78, .84, .92), (.98, .98, 1), 4, bump=.5); rock = noisy(mat('rkq', (.16, .16, .17), .9), (.08, .08, .09), (.26, .26, .27), 2.5, bump=.6); pine = noisy(mat('pnq', (.02, .1, .05), .8), (.01, .06, .03), (.05, .16, .09), 7); bark = mat('bkq', (.1, .06, .04), .9)
coat = mat('ctq', (.9, .25, .02), .6); ski = mat('skq', (.05, .5, .8), .25, coat=.5); dark = mat('dkq', (.5, .6, .74), .9); glow = mat('glq', (.1, 1, .4), .4, emit=(.1, 1, .4), strength=2); shov = mat('shq', (.85, .1, .03), .4)
SL = math.radians(24)          # the slope rises toward +Y
def gz(x, y): return y*math.tan(SL) + .35*math.sin(x*.5 + y*.3) + .2*math.sin(y*.9 - x*.2)
n = 90; HILL = mesh('hill', [(-45 + 90*i/n, -30 + 110*j/n, gz(-45 + 90*i/n, -30 + 110*j/n)) for i in range(n+1) for j in range(n+1)], [(i*(n+1)+j, (i+1)*(n+1)+j, (i+1)*(n+1)+j+1, i*(n+1)+j+1) for i in range(n) for j in range(n)], snowm, True)
PEAK = [ball('pk', (rnd.uniform(-60, 60), rnd.uniform(85, 120), 38), rnd.uniform(10, 20), rock if k % 3 == 0 else snowm, (1.1, 1, 1.5), 2) for k in range(16)]
TREES = []
for k in range(70):
    x, y = rnd.choice((-1, 1))*rnd.uniform(7, 30), rnd.uniform(-8, 55); h = rnd.uniform(3, 6); z = gz(x, y)
    for q in range(3): TREES.append(cyl('pn', h*(.28 - .065*q), h*.42, (x, y, z + h*(.3 + .25*q)), pine, 9, r2=.02))
NB = 520; BL = [ball('bl', (0, 0, 0), rnd.uniform(.12, .62), chunk, (1, 1, .85), 3) for _ in range(NB)]; RAW = [[v.co.copy() for v in o.data.vertices] for o in BL[:0]]
for o in BL:
    sd = rnd.uniform(0, 99)
    for v in o.data.vertices: c_ = v.co.normalized(); v.co *= 1 + .22*math.sin(c_.x*5 + sd) * math.cos(c_.y*6 + sd*2) + .16*math.sin(c_.z*9 + sd*3) + rnd.uniform(-.05, .05)
BP = [(rnd.uniform(-13, 13), rnd.uniform(0, 17), rnd.random(), rnd.uniform(.7, 1.3)) for _ in BL]
PW = [ball('pw', (0, 0, 0), rnd.uniform(.7, 1.7), chunk, sub=3) for _ in range(110)]
for o in PW:
    sd = rnd.uniform(0, 99)
    for v in o.data.vertices: c_ = v.co.normalized(); v.co *= 1 + .16*math.sin(c_.x*6 + sd)*math.cos(c_.y*7 + sd) + .1*math.sin(c_.z*13 + sd*2) + .07*math.sin(c_.x*17 + c_.y*15 + sd)
PP = [(rnd.uniform(-15, 15), rnd.uniform(3, 20), rnd.random()) for _ in PW]
def wall_(t, front, mid=0.0, hgt=3.2):
    """rolling front of snow: front = y of the leading edge"""
    for o, (x, d, p, sp) in zip(BL, BP):
        q = (t*1.3*sp + p) % 1; y = front + d*.8 + .8*math.sin(6.28*q); x_ = mid + x; lift = hgt*min(1, .25 + d/6)*(.35 + .65*abs(math.sin(3.14*q))); o.location = (x_ + .3*math.sin(t*3 + p*9), y, gz(x_, y) + lift*(.3 + p*.7)); o.rotation_euler = (-t*4*sp + p*6, p*5, 0); o.hide_render = False
    for o, (x, d, p) in zip(PW, PP): y = front + d; o.location = (mid + x + .4*math.sin(t*1.4 + p*8), y, gz(mid + x, y) + hgt*(.55 + .7*p) + .3*math.sin(t*2 + p*7)); o.hide_render = False
SKI = [box('sk', (.11, 1.7, .03), (0, 0, 0), ski, .012) for _ in range(2)]; pass
CROSS = crosses(.9)
# under the snow: a cut-away block with an air pocket
UB = [box('ub', (9, 1.2, 5), (0, 1.0, -1.1), dark, .05), box('ut', (9, 5, .3), (0, 1.9, 1.52), snowm, .1)]; POCK = ball('po', (0, .46, .28), .42, mat('poq', (.28, .36, .5), .9), (1.1, .4, 1), 4)
CH2 = [ball('c2', (rnd.choice((-1, 1))*rnd.uniform(.45, 2.6), rnd.uniform(.05, .5), rnd.uniform(-2.6, 1.3)), rnd.uniform(.12, .42), dark, sub=2) for _ in range(70)]
for o in CH2:
    sd = rnd.uniform(0, 99)
    for v in o.data.vertices: c_ = v.co.normalized(); v.co *= 1 + .2*math.sin(c_.x*5 + sd)*math.cos(c_.y*6 + sd) + .12*math.sin(c_.z*9 + sd)
GL = torus('gl', .34, .022, (0, 0, 0), glow, (math.pi/2, 0, 0)); SHV = empty('shv'); child(cyl('s1', .02, 1.1, (0, 0, .55), bark, 10), SHV); child(box('s2', (.26, .03, .34), (0, 0, -.1), shov, .012), SHV)
MOUND = ball('mo', (0, .3, 0), 1, snowm, (1.7, 1.2, .45), 4)
sky((.08, .25, .68), (.38, .62, .92), (.72, .84, .95), 1.0); SUN = sun((math.radians(50), math.radians(26), math.radians(28)), 3.5); area('fl', (-1, -6, 4), 180, (.85, .92, 1), 4, (0, 0, 1))
for m in bpy.data.materials:
    if 'suit' in m.name.lower() or 'shirt' in m.name.lower(): pass
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin; under = shot in ('air', 'up')
    for o in CROSS + SKI + [GL, MOUND] + list(SHV.children): o.hide_render = True
    for o in BL + PW: o.hide_render = True
    for o in [HILL] + PEAK + TREES: o.hide_render = under
    for o in UB + CH2 + [POCK]: o.hide_render = not under
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); P = {}; root = (0, 0, 0); rot = (0, 0, 0)
    squat = dict(thigh_l=[(X, -.75), (Y, -.12)], thigh_r=[(X, -.75), (Y, .12)], calf_l=[(X, 1.15)], calf_r=[(X, 1.15)], spine_01=[(X, .35)], **both(lift=.7, bend=1.0, out=.35))
    def skis(x, y, z, yaw):
        for i, o in enumerate(SKI): o.hide_render = False; d = (-.13, .13)[i]; px, py = x + d*math.cos(yaw), y + d*s(yaw) - .12; o.location = (px, py, gz(px, py) + .03); o.rotation_euler = (SL*math.cos(yaw), 0, yaw)
    if shot == 'slide':
        y = 2 - 3*since; root = (.3*s(t*2), y, gz(.3*s(t*2), y) - .2); rot = (.1, 0, .15*s(t*2)); P = dict(squat); P['head'] = [(Z, .9*(s(since*2.5) > 0)), (X, -.3)]; v.update(wide=1, fear=1, open=.9); skis(*root, rot[2]); wall_(t, y + 3.9 - 1.9*u, 0, 4.9)
        shoot((.9, y - 4.6, gz(0, y) + .3), (.0, y + 2, gz(0, y) + 2.0), 27, 9, .015, t)
    elif shot == 'side':
        k = since; x = -2 + 3.4*k; y = -1.0*k; yaw = heading(3.4, -1.0); root = (x, y, gz(x, y) - .2); rot = (0, .1, yaw); P = dict(squat); v.update(fear=.7, squint=.4); skis(*root, yaw); wall_(t, 5.5 - 1.6*k, -11, 3.2)
        shoot((x*.75 + 1.5, y - 8.0, gz(x, y) + 2.2), (x*.9 - .6, y + 1.5, gz(x, y) + 1.3), 30, 9, .01, t)
    elif shot == 'swim':
        y = -5*since; root = (0, y, gz(0, y) + .5 + .25*s(t*5)); rot = (-.45 + .2*s(t*4), .3*s(t*3), .3); q = t*10; P = dict(upperarm_l=[(Y, .2), (X, -1.9 + 1.2*s(q))], upperarm_r=[(Y, -.2), (X, -1.9 - 1.2*s(q))], thigh_l=[(X, .5*s(q))], thigh_r=[(X, -.5*s(q))]); v.update(wide=.7, fear=1, open=.9); wall_(t, y - 1.1, 0, 1.3)
        for o, (x, d, p) in zip(PW, PP): o.location.y += 3; o.location.z -= .3
        shoot((.8, y - 5.4, gz(0, y) + 1.5), (0, y + .5, gz(0, y) + 1.75), 32, 7, .02, t)
    elif under:
        a = shot == 'up'; k = smooth(.4, 1.5, since); rot = (0, .35, .0); root = (-.45, .3, -.85 if a else -1.25); POCK.location.z = .68 if a else .28; P = dict(**arm('r', lift=.75*(1 if a else k), bend=.2 + 2.1*(1 if a else k), inn=.35, fin=.35), thigh_l=[(X, -.9), (Y, -.2)], calf_l=[(X, 1.2)], thigh_r=[(X, -.3)], calf_r=[(X, .8)], upperarm_l=[(Y, .66 - 2.9*k)] if a else [(Y, .3), (X, -.3)], lowerarm_l=[(X, -.3*(1-k))]); v.update(squint=.7, fear=.5)
        GL.hide_render = not (a and since > 1.5); GL.location = (.42, -.25, 1.35); GL.scale = [1 + .15*s(t*9)]*3
        if a: shoot((.3, -5.4, .7), (.0, .3, .35), 34, 6, t=t)
        else: shoot((.35, -3.0 + .4*u, .45), (.05, .3, .15), 38, 4, t=t)
    else:
        z = gz(0, 0); MOUND.hide_render = False; MOUND.location = (0, .5, z + .02); rot = (0, 0, .5); q = s(t*5); root = (-.75, -.35, gz(-.75, -.35)); P = dict(spine_01=[(X, .5 + .2*q)], **arm('l', lift=.95 + .25*q, bend=.35, inn=.35), **arm('r', lift=.55 + .25*q, bend=1.1, inn=.1), thigh_l=[(X, -.3)], calf_l=[(X, .4)], thigh_r=[(X, .1)], head=[(X, .2)]); v.update(squint=.3)
        for o in SHV.children: o.hide_render = False
        SHV.location = (-.12, -.95 + .1*q, z + .22 + .22*max(0, -q)); SHV.rotation_euler = (.5 - .35*q, -.5, 0)
        shoot((1.0, -5.6 + .6*u, z + .9), (-.2, 0, z + 1.0), 34, 6, t=t)
    body(t, root, rot, **P); face(**v)
run(state)
