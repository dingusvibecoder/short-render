exec(open('common.py', encoding='utf8').read())
from mathutils import Matrix
grass = noisy(mat('gr', (.12, .2, .06), .95), (.08, .14, .035), (.19, .27, .1), 1.3, bump=.35); road = noisy(mat('rd', (.06, .06, .065), .85), (.045, .045, .05), (.085, .085, .09), 9, bump=.15); rockq = noisy(mat('rk', (.3, .25, .2), .95), (.17, .14, .11), (.42, .36, .3), .9, bump=.9); stone = noisy(mat('stn', (.5, .45, .37), .95), (.33, .29, .23), (.64, .58, .48), 7, bump=1.0)
yl = mat('ylq', (.95, .62, .03), .5); wht = mat('wht', (.85, .85, .82), .5); rail = mat('rlq', (.55, .56, .58), .35, .8); bark = mat('bark', (.14, .08, .04), .9); pine = noisy(mat('pine', (.02, .1, .05), .8), (.01, .06, .03), (.05, .16, .08), 7); redl = mat('redl', (1, .03, .01), .3, emit=(1, .03, .01), strength=5); ylw = mat('ylw', (1, .75, .03), .45, emit=(1, .7, .02), strength=.4); rub = mat('rubq', (.02, .02, .022), .6); smoke = mat('smq', (.6, .6, .6), 1.0); scrn = mat('scrq', (.01, .05, .02), .3, emit=(.1, .9, .3), strength=1.3)
SL = math.radians(9); W = empty('world')                # the world moves past; the car stays near the origin heading +X, downhill
def w(o): return child(o, W)
L_ = 120.0
ROAD = w(box('r', (700, 7, .2), (0, 0, -.1), road)); w(box('g1', (700, 60, .4), (0, 33.4, -.25), grass)); w(box('g2', (700, 30, .4), (0, -18.4, -.25), grass))
MOV = []
def mv(o, x): w(o); o.location.x = x; MOV.append((o, x)); return o
for k in range(40): mv(box('d', (1.5, .13, .012), (0, 0, .006), yl), k*3.0)
for y in (-3.2, 3.2): w(box('e', (700, .1, .012), (0, y, .006), wht))
for k in range(60): mv(box('po', (.1, .1, .75), (0, -3.75, .37), rail), k*2.0)
w(box('gr1', (700, .05, .28), (0, -3.68, .6), rail, .02))
for k in range(46):
    h = rnd.uniform(3, 7); y = rnd.choice((rnd.uniform(5.2, 13), rnd.uniform(-15, -6))); x = rnd.uniform(0, L_)
    for q in range(3): mv(cyl('pn', h*(.3 - .07*q), h*.44, (0, y, h*(.28 + .25*q)), pine, 9, r2=.02), x)
for k in range(30): o = mv(ball('cl', (0, rnd.uniform(15, 24), rnd.uniform(0, 3)), rnd.uniform(3, 7), rockq, (1.2, .8, 1.3), 3), k*4.0)
MT = [ball('mt', (rnd.uniform(60, 240), rnd.uniform(-90, 90), -30), rnd.uniform(25, 45), rockq, (1.2, 1.1, 1.1), 3) for _ in range(12)]
for k in range(3):
    mv(cyl('sp', .05, 2.2, (0, 4.1, 1.1), rail), 20 + k*40); s_ = mv(box('sg', (.04, 1.0, 1.0), (0, 4.1, 2.3), ylw, .05, (math.pi/4, 0, 0)), 20 + k*40)
CAR, DOOR = make_car((.6, .03, .025)); TILT = empty('tilt'); W.parent = TILT; CAR.parent = TILT; TILT.rotation_euler = (0, SL, 0)
# pedals, gear stick, hand brake, key
PED = child(box('pd', (.03, .13, .09), (0, 0, 0), rub, .012), CAR); PST = child(box('ps', (.02, .03, .3), (0, 0, 0), chrome, .005), CAR); PED2 = child(box('pd2', (.03, .07, .15), (.6, -.52, .5), rub, .01), CAR)
GS = empty('gs'); GS.parent = CAR; GS.location = (.22, 0, .55); [child(o, GS) for o in (cyl('g1', .012, .3, (0, 0, .15), chrome, 12), ball('g2', (0, 0, .31), .042, rub, sub=3))]; child(box('gb', (.5, .2, .2), (.15, 0, .5), rub, .04), CAR)
HB = empty('hb'); HB.parent = CAR; HB.location = (-.35, 0, .62); [child(o, HB) for o in (box('h1', (.3, .035, .04), (.15, 0, 0), rub, .015), box('h2', (.05, .04, .045), (.3, 0, 0), chrome, .01))]
KEY_ = empty('key'); KEY_.parent = CAR; KEY_.location = (.5, -.52, .93); [child(o, KEY_) for o in (cyl('k1', .03, .02, (0, 0, 0), chrome, 24, rot=(0, math.pi/2, 0)), box('k2', (.06, .012, .05), (-.04, 0, 0), rub, .008))]
GT = [child(text(s_, .13, (0, 0, 0), ylw), CAR) for s_ in ('D', '2', '1')]
CROSS = crosses(.5); SM = [ball('sm', (0, 0, 0), .34, smoke, sub=4) for _ in range(40)]
for o in SM:
    sd = rnd.uniform(0, 99)
    for v_ in o.data.vertices: c_ = v_.co.normalized(); v_.co *= 1 + .2*math.sin(c_.x*6 + sd)*math.cos(c_.y*7 + sd) + .13*math.sin(c_.z*13 + sd*2) + .08*math.sin(c_.x*19 + c_.y*17 + sd)
SPN = [(rnd.uniform(-1, 1), rnd.uniform(0, 1), rnd.random()) for _ in SM]
RAMP = [box('rp', (46, 5.4, 1.2), (0, 0, 0), stone, .1)]; ST = [ball('so', (0, 0, 0), rnd.uniform(.05, .17), stone, (1.2, 1, .8), 2) for _ in range(150)]; SPOS = [(rnd.uniform(-20, 20), rnd.uniform(-2.6, 2.6)) for _ in ST]; RS = [box('rs', (.06, 2.9, 1.1), (0, 0, 0), ylw, .03), text('RUNAWAY\nRAMP', .42, (0, 0, 0), rub), cyl('rsp', .06, 2.4, (0, 0, 0), rail)]
for o in RAMP + ST + RS: o.parent = TILT
BRL = [child(box('bl', (.05, .3, .12), (-2.0, y, .75), redl, .02), CAR) for y in (-.55, .55)]
sky((.12, .32, .72), (.5, .7, .92), (.8, .85, .86), 1.0); sun((math.radians(46), math.radians(-18), math.radians(-25)), 3.6, (1, .93, .8)); area('fl', (.5, -4, 2.5), 70, (.9, .95, 1), 2, (0, 0, 1)); area('in', (.3, -1.6, 1.5), 9, (1, .95, .88), .5, (-.2, -.3, .9))
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin
    for o in CROSS + SM + RAMP + ST + RS + GT + BRL: o.hide_render = True
    trav = t*17.0; slow = 1.0
    if shot == 'ramp': trav = LINES[5]['start']*17 + 12*(1 - math.exp(-since*1.3))
    for o, x in MOV: o.location.x = ((x - trav + 30) % L_) - 30
    for o, x in MOV:
        if o.name.startswith('pn') and o.location.y < -4: o.hide_render = shot == 'hand' and u > .6      # never let a tree cross the lens
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); sway = .03*s(t*7) + .02*s(t*13); CAR.location = (0, -1.6 + .15*s(t*1.7), .02*abs(s(t*16))); CAR.rotation_euler = (.5*sway, .01*s(t*15), sway); DOOR.hide_render = False; dr = [o for o in DOOR.children]
    near = shot in ('pump', 'gear', 'hand', 'off'); 
    for o in dr: o.hide_render = near and not (shot == 'hand' and u > .6)
    st = .25*s(t*5); P = sitting(upperarm_l=[(Y, .7), (X, -.95 + .12*st)], upperarm_r=[(Y, -.7), (X, -.95 - .12*st)]); press = .5 + .5*s(t*18); pd = press if shot in ('fail', 'pump') else .2
    PED.location = (.62 + .05*pd, -.3, .5 - .03*pd); PED.rotation_euler = (0, -.5, 0); PST.location = (.66 + .03*pd, -.3, .63); PST.rotation_euler = (0, -.15, 0); GS.rotation_euler = (0, .1, 0); HB.rotation_euler = (0, -.05, 0); KEY_.rotation_euler = (0, 0, 0)
    base = CAR.location; off = Vector((-.28, -.3, -.33)); q = lambda x, y, z: TILT.matrix_basis @ (CAR.matrix_basis @ Vector((x, y, z)))
    if shot == 'fail':
        v.update(wide=1, fear=1, open=.9); P['head'] = [(Z, -.75 if u < .28 else -.1)]; P['thigh_r'] = [(X, -1.4 - .1*press)]; P['calf_r'] = [(X, .55 - .2*press)]
        if u < .5: cam_ = (q(1.15, -1.9, 1.55), q(-.25, -.3, 1.05), 34, 4, .014)
        else: cam_ = (q(-6.2, -.6, 2.5), q(5, .9, .6), 30, 9, .016)
    elif shot == 'pump':
        v.update(angry=.6, fear=.6, open=.4); P['thigh_r'] = [(X, -1.42 - .12*press)]; P['calf_r'] = [(X, .6 - .25*press)]
        cam_ = (q(.25, -1.55, .85), q(.5, -.28, .55), 32, 3, .008) if u < .6 else (q(.9, -2.0, 1.4), q(-.15, -.3, .9), 34, 4, .01)
    elif shot == 'gear':
        k = smooth(.7, 1.1, since) + smooth(1.6, 2.0, since); GS.rotation_euler = (0, .25 - .25*k, 0); P.update(**arm('l', lift=.0, bend=.0)); P['upperarm_l'] = [(Y, .7), (X, -.95)]; P.update(arm('l', lift=.88 - .05*k, bend=-.15, inn=.05)); v.update(squint=.4); g = GT[min(2, int(k + .3))]; g.hide_render = False; g.location = (.2, -.5, 1.22); g.scale = [1.6]*3; g.rotation_euler = (math.pi/2, 0, 0)
        cam_ = (q(.15, -1.85, 1.35), q(.1, -.1, .85), 34, 3.5, .007)
    elif shot == 'hand':
        bad = u > .6; k = smooth(.5, 2.0, since); HB.rotation_euler = (0, -.05 - .55*k, 0); P.update(arm('l', lift=.3 + .05*k, bend=.1 + .4*k, inn=.0)); v.update(squint=.4)
        if not bad: cam_ = (q(.35, -1.75, 1.2), q(-.1, -.1, .78), 34, 3.5, .007)
        else:
            a = (u-.6)/.4; CAR.rotation_euler = (0, 0, 3.6*a); CAR.location = (0, -1.4 + 1.6*a, .02); cam_ = ((-1.0, -9.0, 4.2), (.2, -.8, .5), 32, 8, .02); v.update(wide=1, fear=1, open=1)
            for c_ in CROSS: c_.hide_render = False; c_.location = (.3, -2.4, 2.9); c_.scale = [2.2]*3
            for o, (x, y, p) in zip(SM, SPN): zq = (t*1.4 + p) % 1; o.hide_render = False; o.location = (-1.4 - 3.2*zq + x*.6, CAR.location.y + x*1.1, .2 + zq*.9*y); o.scale = [.5 + 1.5*zq]*3
    elif shot == 'off':
        k = smooth(.3, .7, since); KEY_.rotation_euler = (-1.3*k, 0, 0); P.update(arm('r', lift=.75, bend=.5, inn=.15)); v.update(wide=.5, fear=.5)
        for c_ in CROSS: c_.hide_render = since < .8; c_.location = q(.38, -.75, 1.28); c_.scale = [.62]*3
        cam_ = (q(.1, -2.0, 1.35), q(.18, -.35, .98), 34, 3.5, .007)
    else:
        sp = math.exp(-since*1.3); xr = 10 + 12*sp - 4; up = -.26
        for o in RAMP + ST + RS: o.hide_render = False
        gx = lambda x: max(0, x - (xr - 9))*math.tan(.24); RAMP[0].location = (xr + 13.4, 1.9, -.6 + 22.6*math.tan(.24) - .05); RAMP[0].rotation_euler = (0, -.24, 0)
        k = smooth(.2, 1.3, since); cx = 0 + 3.4*k; CAR.location = (cx, -1.6 + 3.5*k, gx(cx) - .09*k + .03*abs(s(t*17))*sp); CAR.rotation_euler = (0, -.24*smooth(-1, 1.5, cx - (xr - 9)), .5*s(k*math.pi)*.5)
        for o, (x, y) in zip(ST, SPOS): px = xr + 11 + x; o.location = (px, 1.9 + y, gx(px) + .03)
        RS[2].location = (xr - 6.5, 5.2, 1.2); RS[0].location = (xr - 6.5, 5.2, 2.7); RS[1].location = (xr - 6.56, 5.2, 2.72); RS[1].rotation_euler = (math.pi/2, 0, -math.pi/2)
        for o, (x, y, p) in zip(SM, SPN):
            zq = (t*1.5 + p) % 1; o.hide_render = sp < .12; o.location = (cx - 1.6 - 2.2*zq, CAR.location.y + x*1.1, CAR.location.z + .2 + zq*.8*y); o.scale = [(.4 + 1.3*zq)*min(1, sp*2)]*3
        v.update(open=.4, fear=.3*sp); cam_ = ((-4.6, -4.8 + 1.5*k, 3.2), (4.2, 1.1, 1.0), 31, 9, .012*sp)
    for o in BRL: o.hide_render = not (shot == 'ramp')
    bpy.context.view_layer.update(); M = TILT.matrix_basis @ CAR.matrix_basis; root = M @ off; e = (M @ Matrix.Rotation(math.pi/2, 4, 'Z')).to_euler('XYZ'); body(t, root, tuple(e), **P); face(**v); a_, b_, mm, fs, sh_ = cam_; shoot(a_, b_, mm, fs, sh_, t)
run(state)
