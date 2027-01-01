exec(open('common.py', encoding='utf8').read())
grass = noisy(mat('gr', (.1, .16, .05), .95), (.07, .11, .03), (.17, .21, .08), 1.5, bump=.3); road = noisy(mat('rd', (.06, .06, .065), .85), (.045, .045, .05), (.085, .085, .09), 12, bump=.15); stone = noisy(mat('stn', (.3, .28, .26), .95), (.16, .15, .14), (.42, .4, .37), 9, bump=.8); tie = mat('tie', (.12, .07, .04), .85); rail = mat('railq', (.45, .42, .4), .25, .9); wht = mat('wht', (.85, .85, .82), .5); yl = mat('ylq', (.9, .6, .03), .5); redp = mat('redp', (.65, .03, .02), .45); blue = mat('blueq', (.02, .12, .6), .4, emit=(.02, .12, .6), strength=.4); bark = mat('bark', (.14, .08, .04), .9)
TP = mat('tp', (.8, .25, .02), .3, .3, coat=.6); TD = mat('td', (.03, .035, .045), .4, .4); LM = mat('lm', (1, .95, .8), .1, emit=(1, .93, .75), strength=22); RL = [mat('rl%d' % i, (1, .02, .02), .2, emit=(1, .02, .01), strength=8) for i in (0, 1)]
box('g', (160, 160, 1), (0, 0, -.56), grass); box('r', (5.5, 160, .1), (0, 0, -.05), road)
for k in range(40): box('dash', (.14, 1.6, .012), (0, -60 + k*3.2, .003), yl) if abs(-60 + k*3.2) > 2.4 else None
# rails run along X; the road crosses at the origin along Y
box('bed', (200, 3.6, .2), (0, 0, -.08), stone)
for k in range(150):
    if abs(-60 + k*.8) > 2.7: box('tie', (.24, 2.5, .1), (-60 + k*.8, 0, .04), tie, .01)
box('plank', (5.5, 2.5, .09), (0, 0, .02), road)
for y in (-.72, .72): box('rl', (200, .08, .13), (0, y, .09), rail, .015)
for k in range(90):
    x, y = rnd.uniform(-45, 45), rnd.choice((-1, 1))*rnd.uniform(6, 36)
    if y < 0 and abs(x) < 16: continue
    h = rnd.uniform(2, 4.5)
    if abs(x) > 4: cyl('tk', .14, h, (x, y, h/2), bark, 8); ball('tc', (x, y, h + .5), rnd.uniform(1, 2), leaf, (1, 1, .9), 3)
LAMPS = []
for sx, sy in ((3.4, -2.6), (-3.4, 2.6)):
    cyl('pole', .07, 3.4, (sx, sy, 1.7), wht)
    for a in (.7, -.7): box('xb', (1.3, .04, .17), (sx, sy - .08, 3.1), wht, .01, (0, a, 0))
    box('bar', (.9, .06, .08), (sx, sy - .05, 2.3), black)
    for i, d in enumerate((-.36, .36)): cyl('hood', .19, .05, (sx + d, sy - .1, 2.3), black, rot=(math.pi/2, 0, 0)); LAMPS.append((cyl('lp', .13, .04, (sx + d, sy - .14, 2.3), RL[i], rot=(math.pi/2, 0, 0)), i))
SIGN = box('sg', (.62, .03, .42), (3.4, -2.72, 1.45), blue, .02); text('EMERGENCY\nCALL', .1, (3.4, -2.75, 1.47), wht)
CAR, DOOR = make_car((.02, .2, .55)); 
TR = empty('tr'); c = lambda o: child(o, TR)        # engine front at x=0, heading -X
c(box('body', (9, 2.5, 2.3), (4.9, 0, 1.95), TP, .12, seg=4)); c(box('cabt', (2.2, 2.6, .9), (1.9, 0, 3.4), TD, .12, seg=4)); c(box('nose', (1.1, 2.2, 1.5), (.25, 0, 1.55), TP, .25, seg=5)); c(box('str', (9.06, 2.54, .28), (4.9, 0, 1.6), wht, .02)); c(box('fr', (9.6, 2.3, .35), (4.8, 0, .7), TD, .05)); c(box('plow', (.35, 2.5, .6), (-.35, 0, .42), TD, .08, (0, .35, 0)))
for y in (-.55, .55): c(box('win', (.05, .85, .5), (.79, y, 3.42), black, .02)); c(cyl('hl', .15, .08, (-.31, y, 1.35), LM, rot=(0, math.pi/2, 0)))
c(cyl('hl2', .17, .08, (-.31, 0, 2.05), LM, rot=(0, math.pi/2, 0)))
for k in range(8): c(cyl('tw', .42, .18, (.9 + k*1.1, -.95, .5), TD, rot=(math.pi/2, 0, 0), bevel=.03))
for j in range(3):
    c(box('wag', (11, 2.5, 2.9), (15.8 + j*11.8, 0, 2.2), (redp, TD, wht)[j], .06)); 
    for k in range(9): c(box('rib', (.08, 2.58, 2.7), (11 + k*1.2 + j*11.8, 0, 2.2), (redp, TD, wht)[j], .01))
    c(box('wf', (11, 2, .4), (15.8 + j*11.8, 0, .6), TD))
BITS = [box('bt', (rnd.uniform(.05, .3), rnd.uniform(.05, .25), .04), (0, 0, 0), (chrome, blue, black)[i % 3], .01) for i in range(50)]; BV = [(rnd.uniform(-9, -3), rnd.uniform(-2.6, 2.6), rnd.uniform(1.5, 5)) for _ in BITS]
CROSS = crosses(.9); ARW = [box('aw', s_, p_, yl, .02, (0, 0, a_)) for s_, p_, a_ in (((1.9, .16, .05), (0, 0, .1), 0), ((.7, .16, .05), (.75, .21, .1), -.8), ((.7, .16, .05), (.75, -.21, .1), .8))]; AR = empty('ar'); [child(o, AR) for o in ARW]
PH = box('ph', (.075, .012, .15), (0, 0, 0), black, .01)
sky((.12, .22, .5), (.75, .5, .35), (.95, .68, .42), .9); sun((math.radians(66), math.radians(8), math.radians(48)), 3.4, (1, .8, .58)); area('fl', (-2, -7, 4), 300, (.8, .88, 1), 4, (0, 0, 1))
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin
    for o in CROSS + BITS + ARW + [PH]: o.hide_render = True
    for o, i in LAMPS: o.hide_render = (int(t*2.4) % 2) != i
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); CAR.location = (0, 0, .1); CAR.rotation_euler = (0, 0, math.pi/2); DOOR.rotation_euler = (0, 0, 0); tx = 40.0
    seat = Vector((.3, -.28, -.23)); root = seat; rot = (0, 0, math.pi); P = sitting(); ys = lambda y: y   # car points +Y; driver sits at x=+.3
    if shot == 'stuck':
        tx = 15 - 8*u; v.update(wide=1, fear=1, open=.8); P = sitting(upperarm_r=[(Y, -.7), (X, -.9 + .25*s(t*14))], upperarm_l=[(Y, .7), (X, -.9 - .25*s(t*14))], head=[(Z, -1.1 if since > .9 else .5*s(t*5))])
        if u < .55: shoot((-5.4, -2.2, 1.9), (2.5, .1, 1.55), 30, 9, .008, t)
        else: shoot((1.9, 1.9, 1.35), (.28, -.15, 1.0), 42, 4, .008, t)
    elif shot == 'stop':
        tx = 27 - 20*u; shoot((4.3, -3.6, .95), (tx + 1.5, -.1, 1.9 + .5*u), 30, 9, .01 + .03*u, t); root = (0, 90, -9)
    elif shot == 'out':
        k = smooth(.2, .6, since); DOOR.rotation_euler = (0, 0, 1.15*k); m = smooth(.7, 1.3, since); r_ = smooth(1.3, 3.2, since); tx = 60
        root = seat.lerp(Vector((1.5, -.35, .05)), m) + Vector((2.2, -2.9, 0))*r_; rot = (0, 0, math.pi - m*(math.pi - heading(2.2, -2.9))); v.update(fear=.7, open=.5)
        P = sitting() if m < .5 else running(t) if r_ > 0 else {}
        if m >= .5: root.z = 0
        shoot((4.6, -5.6, 1.9), (1.2, -.7, .95), 32, 6, t=t)
    elif shot == 'run':
        good = u > .38
        for o in ARW: o.hide_render = not good
        if not good: k = u/.38; root = (-2.5 - 3.5*k, 0, .1); rot = (0, 0, heading(-1, 0)); tx = 9 - 4*k
        else: k = (u-.38)/.62; root = (2.2 + 4.5*k, -3.0 - 3.4*k, 0); rot = (0, 0, heading(4.5, -3.4)); tx = 13 - 3.5*k; AR.location = (4.6, -5.0, .05); AR.rotation_euler = (0, 0, math.atan2(-3.4, 4.5))
        P = running(t); v.update(fear=.8, open=.6)
        for c_ in CROSS: c_.hide_render = good or since < .5; c_.location = (root[0] - .1, -.9, 2.35); c_.rotation_euler = (0, c_.rotation_euler[1], -.5)
        if not good: shoot((-9.2, -4.4, 1.8), (-3.2, 0, 1.5), 32, 8, t=t)
        else: shoot((.5, -15.5, 5.6), (5.6, -2.2, 1.0), 32, 9, t=t)
    elif shot == 'why':
        a = since - 1.0; tx = 1.0 - 11.5*a; 
        if a > 0: CAR.location = (-.2 - 12.0*a, .9*a, .1 + max(0, 3.4*a - 3.6*a*a)); CAR.rotation_euler = (2.2*a, -1.6*a, math.pi/2 + 2.4*a); DOOR.rotation_euler = (0, 0, .9)
        for o, (x, y, z) in zip(BITS, BV):
            if 0 < a < 2: o.hide_render = False; o.location = (x*a, y*a, max(.05, .9 + z*a - 4*a*a)); o.rotation_euler = (x*a*2, z*a*3, y*a*2)
        root = (6.5, -6.2, 0); rot = (0, 0, heading(-1, 1)); P = dict(upperarm_l=[(Y, .2), (X, -2.2)], upperarm_r=[(Y, -.2), (X, -2.2)], lowerarm_l=[(X, -1.5)], lowerarm_r=[(X, -1.5)]); v.update(wide=1, fear=1)
        shoot((8.6, -10.5, 2.6), (1.6, 0, 1.2), 30, 9, .035*(0 < a < .7), t)
    else:
        tx = -60 - 10*since; CAR.location = (0, 60, 0); root = (4.35, -3.3, 0); rot = (0, 0, -.25); P = dict(upperarm_r=[(Y, -.5), (X, -.9)], lowerarm_r=[(X, -2.1), (Z, .35)], head=[(Z, .3*s(since*.9))]); v.update(open=.15 + .2*abs(s(t*8))); PH.hide_render = True
        shoot((3.3, -7.2 + .5*u, 1.55), (3.85, -3, 1.55), 38, 5, t=t)
    TR.location = (tx + .6, 0, .12); body(t, root, rot, **P); face(**v)
run(state)
