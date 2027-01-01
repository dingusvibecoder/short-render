exec(open('common.py', encoding='utf8').read())
wallq = mat('wq', (.2, .34, .36), .85); trim = mat('trq', (.8, .78, .72), .5); rug = noisy(mat('rgq', (.5, .12, .08), .95), (.38, .08, .05), (.6, .2, .12), 14, bump=.3); tabl = mat('tbq', (.36, .19, .09), .4, coat=.4); plate = mat('plq', (.86, .86, .84), .15, coat=.5); meat = noisy(mat('mtq', (.3, .11, .04), .5), (.2, .06, .02), (.42, .18, .08), 9, bump=.5); greenf = mat('gfq', (.12, .4, .06), .5); drink = mat('dkq', (.8, .35, .03), .05, trans=.5)
glow = mat('glq', (1, .1, .05), .4, emit=(1, .07, .03), strength=3); lampq = mat('lpq', (1, .8, .5), .4, emit=(1, .75, .42), strength=5); scr = mat('scq', (.01, .1, .35), .3, emit=(.01, .12, .5), strength=1.0); nightq = mat('ngq', (.02, .05, .14), .1, emit=(.03, .07, .2), strength=1.0)
box('fl', (12, 12, .1), (0, 0, -.05), darkwood); box('bk', (12, .1, 3.2), (0, 2.6, 1.6), wallq); box('sk', (12, .06, .16), (0, 2.53, .08), trim); box('rug', (3.6, 2.6, .03), (0, .2, .015), rug, .01)
box('win', (1.5, .05, 1.2), (-1.7, 2.54, 1.75), nightq); [box('wf', s_, p_, trim, .01) for s_, p_ in (((1.66, .09, .09), (-1.7, 2.5, 1.12)), ((1.66, .09, .09), (-1.7, 2.5, 2.38)), ((.09, .09, 1.3), (-2.5, 2.5, 1.75)), ((.09, .09, 1.3), (-.9, 2.5, 1.75)), ((.05, .08, 1.2), (-1.7, 2.5, 1.75)))]
box('pic', (.9, .04, .65), (1.4, 2.53, 1.8), trim, .01); box('pi2', (.78, .05, .53), (1.4, 2.52, 1.8), meat); cyl('lps', .025, 1.5, (2.7, 2.0, .75), black); cyl('lpsh', .26, .32, (2.7, 2.0, 1.6), lampq, r2=.17)
TB = [box('tt', (1.5, .85, .05), (0, -.05, .74), tabl, .015)] + [box('tl', (.06, .06, .72), (sx*.68, -.05 + sy*.36, .36), tabl, .008) for sx in (-1, 1) for sy in (-1, 1)]
TB += [cyl('pl', .16, .018, (0, -.1, .775), plate, 48, bevel=.006), ball('st', (.03, -.1, .8), .075, meat, (1.25, .85, .4), 4), cyl('gl', .035, .12, (.38, .05, .83), drink, 24)] + [ball('pe', (-.08 + .02*(i % 4), -.13 + .022*(i//4), .795), .011, greenf, sub=2) for i in range(14)] + [box('fk', (.014, .17, .006), (-.24, -.1, .772), chrome, .002)]
def chair(loc, yaw=0):
    e = empty('ch', loc); e.rotation_euler = (0, 0, yaw); c = lambda o: child(o, e); c(box('cs', (.44, .44, .045), (0, 0, .46), tabl, .012))
    for sx in (-1, 1):
        c(box('cl', (.04, .04, .46), (sx*.19, -.19, .23), tabl, .006)); c(box('cb', (.04, .04, .98), (sx*.19, .2, .49), tabl, .006))
    for z in (.66, .8, .94): c(box('cr', (.42, .03, .075), (0, .2, z), tabl, .01))
    return e
CH1 = chair((0, .62, 0)); CH2 = chair((1.15, .1, 0))
FOOD = ball('food', (0, 0, 0), .024, meat, (1.2, 1, .9), 3); TH = ball('th', (0, 0, 0), .035, glow, sub=3); RG = [torus('rg', .09, .008, (0, 0, 0), glow, (math.pi/2, 0, 0)) for _ in range(2)]; PHONE = box('pho', (.36, .02, .72), (0, 0, 0), black, .03); PSC = box('psc', (.33, .022, .67), (0, -.003, 0), scr, .02); child(PSC, PHONE); PT = text('911', .15, (0, -.02, .1), lampq); child(PT, PHONE); PT2 = text('CALLING', .058, (0, -.02, -.08), lampq); child(PT2, PHONE)
ARR = empty('arr'); child(box('a1', (.05, .05, .2), (0, 0, 0), glow, .01), ARR); [child(box('a2', (.05, .05, .13), (sx*.04, 0, .09), glow, .01, (0, -sx*.75, 0)), ARR) for sx in (-1, 1)]
sky((.05, .06, .1), (.1, .09, .1), (.08, .07, .07), .8); area('key', (-1.8, -3.2, 2.9), 170, (1, .9, .78), 1.6, (0, .3, 1.1)); area('rim', (2.6, 1.6, 2.2), 70, (1, .68, .4), .8, (0, .4, 1.1)); area('fill', (2.4, -3, 1.4), 45, (.6, .78, 1), 2, (0, .3, 1))
def state(f):
    t, shot, u, since = shot_at(f); s = math.sin
    for o in [FOOD, TH, PSC, PHONE, PT, PT2] + RG + list(ARR.children): o.hide_render = True
    v = dict(blink=1.0 if f % 71 < 3 else 0.0); CH1.location = (0, .62, 0); CH1.rotation_euler = (0, 0, 0); tab = shot in ('choke', 'cough')
    for o in TB: o.hide_render = not tab
    rot = (0, 0, 0); root = (0, .62, -.42); sit = dict(thigh_l=[(X, -1.5)], thigh_r=[(X, -1.5)], calf_l=[(X, 1.5)], calf_r=[(X, 1.5)]); jerk = max(0, s(since*9))**3
    def throat(z_, y_, on=True):
        TH.hide_render = not on; TH.location = (root[0], y_, z_); TH.scale = [1 + .3*s(t*10)]*3
        for i, r in enumerate(RG): q = (t*1.3 + i/2) % 1; r.hide_render = not on; r.location = (root[0], y_ - .03, z_); r.scale = [.5 + 1.3*q]*3
    clutch = {**arm('l', lift=.36, bend=1.62, inn=.75, fin=.55), **arm('r', lift=.42, bend=1.58, inn=.75, fin=.5)}
    if shot == 'choke':
        P = {**sit, **clutch, 'head': [(X, -.15 + .12*s(t*11)), (Z, .15*s(t*7))], 'spine_01': [(X, .08*s(t*9))]}; v.update(wide=1, fear=1, open=.9); 
        if u < .55: shoot((.12, -1.35 + .2*u, 1.28), (0, .55, 1.1), 40, 3.5, .007, t)
        else: shoot((-1.5, -2.3, 1.5), (0, .4, .95), 40, 5, .005, t)
    elif shot == 'cough':
        P = {**sit, **arm('r', lift=.5, bend=1.75, inn=.75, fin=.5), **arm('l', lift=.75, bend=.75, inn=.1), 'spine_01': [(X, .15 + .35*jerk)], 'head': [(X, .1 + .2*jerk)]}; v.update(squint=.8, open=.3 + .7*jerk, angry=.3); shoot((1.1, -2.0, 1.35), (0, .4, 1.0), 42, 4, .01*jerk, t)
    elif shot == 'call':
        root = (-.25, .2, 0); P = {**arm('r', lift=.95, bend=1.2, inn=.25), **arm('l', lift=.38, bend=1.6, inn=.75, fin=.55), 'head': [(X, .2)]}; v.update(wide=.8, fear=1, open=.7)
        for o in (PHONE, PSC, PT, PT2): o.hide_render = False
        PHONE.location = (.48, -.5, 1.42 + .01*s(t*3)); PHONE.rotation_euler = (0, 0, .1 + .03*s(t*24)*(since % 1 < .5)); shoot((.15, -3.0 + .3*u, 1.5), (.08, 0, 1.25), 42, 5, t=t)
    elif shot == 'fist':
        k = max(0, s((since - .8)*7.5)) if since > .8 else 0; root = (0, .2, 0); P = {**arm('l', lift=-.12 + .1*k, bend=.72 + .15*k, inn=.4, fin=.75), **arm('r', lift=-.1 + .1*k, bend=.68 + .15*k, inn=.4, fin=.7), 'spine_01': [(X, .12 + .22*k)], 'head': [(X, .15*k)], 'thigh_l': [(Y, -.1)], 'thigh_r': [(Y, .1)]}; v.update(angry=.7, squint=.7*k, open=.4 + .5*k)
        for o in ARR.children: o.hide_render = since < .8
        ARR.location = (.0, -.32, 1.02 + .1*k); ARR.rotation_euler = (-.5, 0, 0)
        if u < .5: shoot((.5, -2.7, 1.35), (0, .1, 1.2), 42, 4, t=t)
        else: shoot((-.95, -1.5, 1.15), (0, .1, 1.13), 42, 3.5, .006*k, t)
    elif shot == 'chair':
        k = smooth(0, .5, abs(s(since*4.2)))*(since > .35); CH1.location = (0, .3, 0); CH1.rotation_euler = (0, 0, -math.pi/2); root = (.62, .3, 0); rot = (.22 + .42*k, 0, -math.pi/2); root = (.92 + .08*k, .3, -.02); P = {**both(lift=1.05 - .2*k, bend=.25, out=-.05), 'spine_01': [(X, .25 + .45*k)], 'head': [(X, -.3)], 'thigh_l': [(X, -.1)], 'thigh_r': [(X, .15)]}; v.update(squint=.8, open=.5 + .5*k)
        shoot((.1, -3.3 + .3*u, 1.25), (.15, .3, .85), 42, 5, .012*k, t)
    else:
        a = since - .45; root = (.1, .2, 0); rot = (0, 0, .3*(1 - smooth(.8, 1.2, since))); P = {**both(lift=.5*(1 - smooth(.8, 1.4, since)), bend=.8 - .6*smooth(.8, 1.4, since)), 'spine_01': [(X, .3*(1 - smooth(.5, 1.2, since)))], 'head': [(X, -.1 - .15*smooth(.9, 1.4, since))]}; v.update(open=1 if a < .25 else .45, wide=.6 if a < .3 else .1, squint=0)
        if 0 < a < 1.1: FOOD.hide_render = False; FOOD.location = (.22 + .55*a, -.05 - 2.3*a, 1.55 + .6*a - 2.2*a*a); FOOD.scale = [1.6]*3
        if u < .35: shoot((.75, -1.9, 1.6), (.12, .1, 1.52), 44, 4, t=t)
        else: shoot((-.3, -3.3 + .4*u, 1.4), (.1, .2, 1.15), 42, 5, t=t)
    if shot == 'choke': throat(1.02, .47, u > .55)
    body(t, root, rot, **P); face(**v)
run(state)
