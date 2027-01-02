"""PELAGIA cast: Alex, Maya, Jason (episode 2) and city people. Run after core.py and world.py."""
skin = mat('skin', (.9, .6, .4), .5, sheen=.2); skin2 = mat('skinb', (.93, .68, .5), .5, sheen=.2); skin3 = mat('skinc', (.42, .23, .13), .5, sheen=.2)
eyew = mat('eyew', (.96, .96, .98), .22, coat=.8, emit=(1, 1, 1), strength=.05); ink = mat('ink', (.014, .01, .018), .4); glint = mat('glint', (1, 1, 1), .2, emit=(1, 1, 1), strength=1.6); mouthm = mat('mouthm', (.18, .01, .02), .5); tongue = mat('tong', (.85, .2, .22), .4)
browni = mat('browni', (.28, .11, .03), .2, coat=1, emit=(.28, .11, .03), strength=.2); greyi = mat('greyi', (.08, .22, .34), .2, coat=1, emit=(.08, .22, .34), strength=.2)
exec(open('guy.py', encoding='utf8').read())
def cloth(n, c, b=.22): return rough_(mat(n, c, .62, sheen=.3), tuple(q*.86 for q in c), tuple(min(1, q*1.1) for q in c), 55, b)
blue_j = cloth('blue_j', (.02, .13, .5)); blue_d = cloth('blue_d', (.012, .05, .2)); black_t = cloth('black_t', (.02, .021, .026)); white_j = cloth('white_j', (.78, .81, .86), .12); grey_j = cloth('grey_j', (.2, .23, .28)); dark_t = cloth('dark_t', (.035, .04, .06)); red_j = cloth('red_j', (.55, .02, .025)); shoe_w = mat('shoe_w', (.85, .87, .9), .35, coat=.3); shoe_b = mat('shoe_b', (.05, .05, .06), .35, coat=.3); shirt = cloth('shirt', (.5, .54, .6)); zipm = mat('zip', (.7, .74, .8), .2, 1.0)
hair_b = rough_(mat('hair_b', (.085, .035, .014), .55, coat=.2), (.055, .021, .008), (.15, .065, .028), 22, .7); hair_k = rough_(mat('hair_k', (.012, .012, .016), .42, coat=.35), (.006, .006, .009), (.03, .03, .04), 22, .6)
jtrim = glow('jtrim', (.1, .75, 1), 3.0); mtrim = glow('mtrim', (.1, .55, 1), 2.4); rtrim = glow('rtrim', (1, .5, .15), 2.4)
def jacket(g, main, dark, tr, shoes, inner=shirt):
    """futuristic jacket, zip, collar, glowing piping, belt and trainers on the plain rig"""
    h = g.hip; A = lambda o, p: child(o, p)
    A(box('in', (.17, .02, .5), (0, -.168, .36), inner, .008), h)
    for sd in (-1, 1):
        A(box('fl', (.215, .04, .6), (sd*.2, -.168, .32), main, .015, seg=3), h); A(box('pi', (.018, .012, .58), (sd*.1, -.194, .32), tr, .004), h); A(box('pk', (.13, .014, .02), (sd*.21, -.192, .19), dark, .004), h); A(box('co', (.22, .3, .11), (sd*.15, -.03, .63), dark, .035, (0, sd*.2, 0), 3), h); A(box('sh', (.2, .345, .05), (sd*.215, 0, .6), dark, .018), h)
    A(box('bk', (.5, .012, .05), (0, .17, .46), tr, .004), h); A(box('hem', (.645, .355, .07), (0, 0, .03), dark, .02, seg=3), h); A(box('bdg', (.09, .012, .055), (.2, -.194, .47), tr, .006), h)
    for q in 'lr':
        A(box('cuff', (.285, .325, .07), (0, 0, -.385), dark, .02, seg=3), g.sh[q]); A(box('band', (.28, .32, .022), (0, 0, -.13), tr, .006), g.sh[q]); A(box('pad', (.29, .33, .1), (0, 0, .055), dark, .035, seg=3), g.sh[q])
        A(box('shoe', (.32, .43, .16), (0, -.045, -.54), shoes, .05, seg=4), g.leg[q]); A(box('sole', (.33, .45, .045), (0, -.05, -.605), tr if shoes is shoe_w else dark, .015), g.leg[q])
def hair_short(g, m):
    """swept fringe"""
    n = g.neck; child(box('hb', (.6, .54, .2), (0, .02, .49), m, .09, seg=5), n); child(box('hk', (.585, .17, .38), (0, .2, .34), m, .06, seg=4), n)
    for sd in (-1, 1): child(box('hs', (.06, .32, .2), (sd*.285, .05, .37), m, .025, seg=3), n)
    for i in range(6): x = -.25 + .1*i; child(box('fr', (.135, .15, .17 + .035*math.sin(i*2.2)), (x, -.225, .475 + .012*i), m, .05, (.35, .28, .1), 3), n)
    for i in range(7): child(box('tp', (.15, .3, .13), (-.22 + .075*i, -.02 + .03*math.sin(i*2), .585 + .018*math.sin(i*1.7)), m, .05, (-.1, .22, .15*math.sin(i)), 3), n)
def hair_long(g, m):
    """long bob with a side parting"""
    n = g.neck; child(box('hb', (.61, .56, .2), (0, .02, .5), m, .1, seg=6), n); child(box('hk', (.6, .16, .66), (0, .225, .2), m, .07, seg=5), n)
    for sd in (-1, 1): child(box('hs', (.085, .4, .62), (sd*.3, .03, .21), m, .04, (0, sd*-.05, 0), 4), n); child(box('hf', (.085, .1, .46), (sd*.3, -.2, .24), m, .035, (.06, sd*-.06, 0), 4), n)
    child(box('f1', (.36, .1, .15), (.1, -.245, .47), m, .045, (.15, .32, 0), 4), n); child(box('f2', (.22, .1, .13), (-.19, -.243, .485), m, .04, (.15, -.42, 0), 4), n)
def hair_curl(g, m):
    n = g.neck
    for i in range(46): a = i*2.4; q = (i + .5)/46; r = .31*math.sqrt(q); child(ball('c', (r*1.02*math.cos(a), .03 + r*.95*math.sin(a), .6 - .55*r*r*2), .085, m, sub=2), n)
def no_hair(g, m): child(box('hb', (.58, .53, .16), (0, .015, .5), m, .08, seg=5), g.neck); child(box('hk', (.575, .12, .3), (0, .21, .36), m, .05, seg=4), g.neck)
ALEX = Guy(skin2, blue_j, blue_j, black_t, browni); jacket(ALEX, blue_j, blue_d, jtrim, shoe_w); hair_short(ALEX, hair_b)
MAYA = Guy(skin2, white_j, white_j, dark_t, greyi, .96); jacket(MAYA, white_j, grey_j, mtrim, shoe_b, black_t); hair_long(MAYA, hair_k)
for sd in (-1, 1):  # lashes
    child(box('ls', (.05, .012, .016), (sd*.185, -.02, .055), ink, .004, (0, sd*-.5, 0)), MAYA.face)
def jason():
    g = Guy(skin3, red_j, red_j, black_t, browni, 1.02); jacket(g, red_j, black_t, rtrim, shoe_w, black_t); hair_curl(g, hair_k); return g
TAB = empty('tablet'); child(box('tb', (.36, .025, .25), (0, 0, 0), darkm, .012, seg=3), TAB); child(box('ts', (.33, .004, .22), (0, -.014, 0), glow('tabs', (.08, .55, .9), 1.5)), TAB); tabw = glow('tabw', (.75, .95, 1), 3)
for i in range(5): child(box('tl', (.1 + .035*((i*3) % 5), .003, .012), (-.06, -.018, .07 - .033*i), tabw), TAB)
child(torus('tr_', .05, .006, (.1, -.018, 0), tabw, (math.pi/2, 0, 0), 24, 6), TAB)
def crowd(n, seed=2):
    r_ = random.Random(seed); cols = [cloth('p%d_%d' % (seed, i), c) for i, c in enumerate([(.06, .3, .36), (.5, .25, .06), (.3, .08, .3), (.7, .7, .72), (.08, .1, .14), (.1, .3, .12), (.55, .5, .1)])]; out = []
    for i in range(n):
        a = r_.choice(cols); g = Guy(r_.choice((skin, skin2, skin3)), a, a, r_.choice((black_t, dark_t, grey_j)), browni, r_.uniform(.88, 1.04)); r_.choice((hair_short, no_hair, hair_long))(g, r_.choice((hair_b, hair_k)))
        for q in 'lr': child(box('shoe', (.32, .42, .14), (0, -.04, -.545), shoe_b, .04, seg=3), g.leg[q])
        if i % 2 == 0: child(box('bag', (.44, .2, .46), (0, .26, .36), r_.choice(cols), .07, seg=4), g.hip)
        g.ph = r_.uniform(0, 6); out.append(g)
    return out
def blink(t, p=0.0): u = (t + p) % 3.1; return .05 if u < .11 else 1.0
def act(g, t, who=None, f=0, p=0.0, **k):
    """stand alive: breathing, blinking, mouth from the real voice level"""
    d = dict(eyes=blink(t, p), la=(.05 + .03*math.sin(t*1.7 + p), .07), ra=(.05 + .03*math.sin(t*1.5 + p), .07), mouth='flat'); d.update(k); loc = d.pop('loc'); d['drop'] = d.get('drop', 0) + .006*math.sin(t*2.1 + p); hd = d.get('head', (0, 0, 0)); d['head'] = (hd[0] + .015*math.sin(t*1.3 + p), hd[1] + .02*math.sin(t*.9 + p), hd[2])
    if who:
        q = ENV[who][min(f, len(ENV[who]) - 1)]; q = (q + ENV[who][max(0, f - 1)])/2
        if q > .12: d['talk'] = q; d['head'] = (d['head'][0] + .05*q*math.sin(t*9), d['head'][1], d['head'][2])
    g.put(loc, **d)
def walk(g, loc, yaw, t, sp=6.2, am=.5, **k):
    q = math.sin(t*sp); d = dict(ll=am*q, rl=-am*q, la=(-am*.8*q, .06), ra=(am*.8*q, .06), drop=-.02*abs(math.cos(t*sp)), eyes=blink(t, loc[0]), mouth='smile'); d.update(k); g.put(loc, yaw, **d)
def face_to(a, b): return math.atan2(b[0] - a[0], -(b[1] - a[1]))   # yaw so a character at a looks at b
