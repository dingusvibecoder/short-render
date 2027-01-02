"""PELAGIA episode 3: The ocean just went dark. Three boys, one of them Gus.
blender -b --python ep3.py -- part parts          every parts-th frame
blender -b --python ep3.py -- stills d1a:.5,d2a:.3 40        test frames (shot:position, size %)"""
import sys, json, time
T0 = time.time(); ARGS = sys.argv[sys.argv.index('--') + 1:]
for f_ in ('core.py', 'world.py', 'cast.py', 'boys.py'): exec(open(f_, encoding='utf8').read())
T = json.load(open('timeline3.json')); FPS, TOTAL, ENV, SHOTS = T['fps'], T['total'], T['env'], T['shots']; LN = {l['id']: l for l in T['lines']}
_c = coll('castc'); exec(open('sets.py', encoding='utf8').read()); exec(open('sets3.py', encoding='utf8').read()); SETS['cast'] = _c
for r in (ALEX.root, MAYA.root):      # the old cast is not in this one
    for o in [r] + list(r.children_recursive): bpy.data.objects.remove(o, do_unlink=True)
CUR[0] = _c; A, J, G = alex3(), jason3(), gus3()
def into(c, root):
    for o in [root] + list(root.children_recursive):
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
into(_c, TAB); into(_c, SAND); fogify(); print('built', round(time.time() - T0, 1), 's', len(bpy.data.objects), 'objects', flush=True)
PI = math.pi
def lerp(a, b, u): return Vector(a).lerp(Vector(b), u)
def ez(u): u = max(0, min(1, u)); return u*u*(3 - 2*u)
def bump(a, b, c, d, x): return smooth(a, b, x)*(1 - smooth(c, d, x))
def pop(x, a=.0, d=.28): u = (x - a)/d; return 0 if u < 0 else 1 - math.exp(-5*u)*math.cos(9*u)      # snappy cartoon overshoot
def said(k): return LN[k]['start']
# ---------------- light: 1 = a bright blue day, 0 = somebody turned the ocean off
WST = []
for m in WALLS: n = m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].links[0].from_node; WST.append((n, n.inputs[1].default_value))
DAY = dict(low=(.006, .05, .11), mid=(.02, .2, .42), top=(.1, .55, .95)); DARK = dict(low=(.0015, .004, .012), mid=(.003, .011, .032), top=(.006, .026, .07))
def sea_(day, city=None, k=.00095, top=None):
    """the dark falls from above: first the surface light, then the level, then the depths"""
    c = {q: mix3(DARK[q], DAY[q], smooth(a, b, day)) for q, a, b in (('top', .45, 1), ('mid', .2, .8), ('low', 0, .6))}
    if top: c['top'] = top
    water_(k, **c, amb=.16 + .85*day); KEY.data.energy = .05 + 3.0*day; city = (1 - day) if city is None else city
    for b in RAYS: gain(b.data.materials[0], .3*day)
    for n, v in WST: n.inputs[1].default_value = v*(.55 + 1.25*city)
    for m, v in ((trim, 5), (street, 2.4), (warml, 5), (redl, 6)): power(m, v*(.55 + .85*city))
def room(day=0.0, lamp=1.0, blue=0.0, alarm=0.0, sea=None):
    """lounge lights: lamps, window light in the colour of the sea, creature glow, red alarm"""
    show('city', 'lounge', 'cast', *(sea or ())); LW.data.energy = 60 + 620*day + 420*blue; LW.data.color = mix3(mix3((.2, .45, .9), (.55, .85, 1), day), (.32, .6, 1), blue*(1 - day)); LC.data.energy = 210*lamp; LC2.data.energy = 125*lamp; power(LWARM, 1 + 4*lamp); power(LSTRIP, 2.2 + 1.8*lamp); LAL.data.energy = 90*alarm; power(LRED, 12*alarm); LSW.data.energy = 0
    for o in LVB + [LVT, ALB, LEVER] + LVL + list(LEVER.children): o.hide_render = False
def cam_(a, b, mm, fs=None, foc=None, fill=26, shake=0.0, t=0.0, roll=0.0):
    """camera in lounge coordinates with a soft light beside it"""
    a, b = R_(*a), R_(*b); shoot(a, b, mm, fs, R_(*foc) if foc else None, shake, t, roll); LF.data.energy = fill; LF.hide_render = fill <= 0; d = (b - a).normalized(); LF.location = a + Vector((-d.y*.7, d.x*.7, .6)); LF.rotation_euler = (a + d*3 - LF.location).to_track_quat('-Z', 'Y').to_euler()
def pl(g, x, y, yaw, t, f=0, who=None, p=0.0, z=0.0, **k): act3(g, t, who, f, p, loc=R_(x, y, z), yaw=yaw, **k)
def off(*gs):
    for g in gs: g.put(R_(0, 0, -60))
def tab(g=None, side='l', loc=(.0, -.12, -.03), rot=(-1.15, 0, 0), k=1.25):
    for o in TAB.children: o.hide_render = g is None
    if g: TAB.parent = g.hand[side]; TAB.location = loc; TAB.rotation_euler = rot; TAB.scale = (k,)*3
def sand(g=None, side='r', loc=(0, -.16, -.02), rot=(-1.3, 0, 0), k=1.25):
    for o in SAND.children: o.hide_render = g is None
    if g: SAND.parent = g.hand[side]; SAND.location = loc; SAND.rotation_euler = rot; SAND.scale = (k,)*3
def switch(up): SWT.rotation_euler = (.32 if up else -.32, 0, 0); SWL.location.z = .09 if up else -.09
def lever(u): LEVER.rotation_euler = (.55 - 1.1*u, 0, 0)
def step_(t, w, sp=9): q = math.sin(t*sp)*w; return dict(ll=.55*q, rl=-.55*q, drop=.02*w*abs(q))
DUSK = said('a1') + LN['a1']['dur'] - 1.15      # "it turned off"
TR0 = 24.0                                # the creatures start travelling long before we see them
def trav(t): a = span('d5a')[0] + .15; return min(t, a) - TR0 + (.5*(1 - math.exp(-2*max(0, t - a))))
# ---------------- 1 the ocean goes dark
def d1a(u, t, q, f):
    day = 1 - smooth(DUSK, DUSK + .55, t); room(day, .8); sea_(day, smooth(DUSK + .35, DUSK + .6, t)); lanes(t, 1.2); trains(t); tab(); sand(); switch(True); lever(0)
    WH.swim(Vector((-210 + 26*q, -250, 300)), PI + .25, t); WH2.swim(Vector((170 - 16*q, -330, 210)), .2, t); swim_school(FISH, (20, -500, 128), (16, 8, -3), q)
    pl(A, -.9, 3.2, PI - .1, t); pl(J, .5, 3.3, PI + .1, t, p=2); off(G); e = ez(min(1, u*1.08))
    shoot(lerp((150, -880, 310), (4, -446, 102.5), e**1.0), lerp((0, 0, 70), (0, -180, 112), e), 24, roll=.1*(1 - u)); LF.data.energy = 0
def d1b(u, t, q, f):
    day = 1 - smooth(DUSK, DUSK + .55, t); room(day, .25 + .75*(1 - day)); sea_(day, smooth(DUSK + .35, DUSK + .6, t)); lanes(t); trains(t); tab(); sand(); s = smooth(DUSK + .1, DUSK + .4, t)
    pl(A, -.95, 2.9, PI - .1, t, mood='calm' if s < .5 else 'shock', head=(-.12 - .15*s, 0, -.3*s)); pl(J, .75, 3.0, PI + .1, t, p=2, head=(-.1 - .2*s, 0, .2*s), la=(.1 + .9*pop(s, .2), .3*s), ra=(.1 + .9*pop(s, .2), .3*s)); off(G)
    cam_((.1, -1.9 + .5*u, 1.75), (0, 4, 2.15), 21, fill=18); aim_beams(RAYS)
def dark_room(t, lamp=1.0, blue=.15, alarm=0.0, sea=None, **k): room(0, lamp, blue, alarm, sea); sea_(0, 1, **k); lanes(t); trains(t); tab(); sand(); switch(True); lever(0)
def d1c(u, t, q, f):
    dark_room(t); pl(J, .15, 1.9, PI - .05, t, f, 'JASON', 2, mood='panic', la=(.5 + 1.3*pop(q, .05), .5), ra=(.5 + 1.3*pop(q, .05), .5), head=(0, .08*math.sin(q*6), .25*math.sin(q*4)), look=(.5*math.sin(q*9), 0), lean=.06); pl(A, -1.35, 1.2, PI + .5, t, mood='worried', look=(-.6, .1), head=(0, 0, -.1)); off(G)
    cam_((.15, 4.35 - .35*ez(u), 1.6), (.02, 1.9, 1.62), 30, 4, (.1, 2.2, 1.7), 34)
def gus_sw(t, f, q, who, flips, **k):
    """Gus beside the switch on the back wall"""
    n = sum(q > a for a in flips); up = n % 2 == 0; w = max([bump(a - .12, a, a + .06, a + .2, q) for a in flips] + [0]); switch(up); pl(G, SWX + 1.12, BY + .72, PI - .2, t, f, who, 4, **{**dict(ra=(.05, .05), la=(-.12, 1.72 + .2*w), head=(0, .06, .22), mood='smug'), **k}); return up
def d1d(u, t, q, f):
    dark_room(t); off(A, J); gus_sw(t, f, q, 'GUS', (), look=(.1, 0)); cam_((SWX + .5 - .05*u, BY + 4.5 - .5*ez(u), 1.62), (SWX + .72, BY, 1.52), 31, 5, (SWX + 1.1, BY + 1, 1.6), 30)
# ---------------- 2 something is wrong
def d2a(u, t, q, f):
    dark_room(t); off(A, J); up = gus_sw(t, f, q, 'GUS', (.35, .75, 1.15, 1.55), mood='calm' if q < 1.2 else 'smug', look=(-.7 if q < 1.0 else 0, .1), head=(0, .05, .5 - .28*smooth(.9, 1.3, q)))
    k = 1 if up else .12; LC.data.energy *= k; LC2.data.energy *= k; power(LWARM, 5 if up else .1); LSW.data.energy = 60 if up else 6; cam_((SWX + .45, BY + 3.75 - .25*u, 1.66), (SWX + .68, BY, 1.6), 30, 5, (SWX + 1.1, BY + 1, 1.6), 30 if up else 12)
def d2b(u, t, q, f):
    dark_room(t); s = pop(q, .15); pl(A, -.1, .9, .15 + PI, t, f, 'ALEX', mood='annoyed', ra=(.3 + .9*s, .15), la=(.2, .2), head=(.03, -.05, .12), lean=.05*s, look=(-.1, .05)); pl(J, 1.35, 1.9, PI + .55, t, p=2, mood='panic', head=(0, 0, .3*math.sin(q*5)), la=(1.9, .5), ra=(1.9, .5)); off(G)
    cam_((-.35, 3.9 - .35*ez(u), 1.55), (.1, .9, 1.58), 31, 4, (-.1, 1.2, 1.6), 30)
def d2c(u, t, q, f):
    dark_room(t); tab(A, 'l', (.02, -.14, .0), (-1.0, 0, 0)); pl(A, .0, 1.6, .0, t, f, 'ALEX', la=(1.15, -.12), ra=(.95 + .12*math.sin(t*7)*(q < .9), -.3), head=(.2 - .16*smooth(1.1, 1.5, q), 0, .08*math.sin(q*3)), mood='worried', look=(0, -.8 + .9*smooth(1.1, 1.5, q))); pl(J, 1.05, 2.5, -.55, t, p=2, mood='worried', look=(-.7, -.4), head=(.08, 0, -.15), lean=.1); off(G)
    cam_((-.25, -1.9 + .5*ez(u), 1.72), (.2, 3, 1.62), 27, 5, (0, 1.4, 1.6), 30)
def d2d(u, t, q, f):
    dark_room(t); s = pop(q, .1, .35); pl(J, .2, 2.5, .1, t, f, 'JASON', 2, mood='panic', la=(.2, .3 + 1.5*s), ra=(.2, .3 + 1.5*s), head=(-.04, 0, .2*math.sin(q*5)), look=(0, .2)); pl(A, -1.35, 3.0, -.5, t, mood='worried', look=(.7, 0), head=(0, 0, .1)); off(G)
    cam_((.05, -.4 + .4*ez(u), 1.35), (.05, 3, 1.72), 25, 4.5, (.2, 2.3, 1.7), 30)
def d2e(u, t, q, f):
    dark_room(t); pl(G, .1, 2.7, .08, t, f, 'GUS', 4, mood='calm', ra=(1.55, -.45), la=(.1, .05), head=(-.1, -.12, .15), look=(.5, .9)); pl(J, -1.5, 3.3, -.9, t, p=2, mood='annoyed', look=(.9, .1), head=(0, 0, -.1)); off(A)
    cam_((.0, .35 + .55*ez(u), 1.72), (.02, 3, 1.72), 31, 3.5, (.1, 2.4, 1.75), 30)
# ---------------- 3 the giant shadow
SHT = (.035, .16, .36)
def shade(t): E0 = span('d3a')[0]; q = t - E0; elder(R_(-112 + 88*smooth(-.2, 2.4, q) + 5*q, -34 - 5*max(0, q - 2.6), 84 + 3*math.sin(q*.5)), -PI/2 + .06, t, glow_=.2, face=.0)
def trio(t, f, q, **k):
    for g, x, y, yw, p in ((A, -1.3, 1.3, PI - .1, 0), (J, .05, 1.0, PI, 2), (G, 1.45, 1.2, PI + .1, 4)): pl(g, x, y, yw, t, f, p=p, **k)
def d3a(u, t, q, f):
    dark_room(t, .4, .1, 0, ('elder',), top=SHT, k=.0016); shade(t); h = smooth(.0, .5, q); h2 = smooth(.9, 1.4, q); sand(G)
    pl(A, -1.05, 1.6, PI - .1, t, f, 'ALEX', mood='worried', head=(-.35*h, 0, -.05), look=(0, .9*h)); pl(J, .25, 1.3, PI, t, p=2, mood='worried' if h2 < .5 else 'shock', head=(-.35*h2, 0, 0), look=(0, .8*h2)); pl(G, 1.6, 1.5, PI + .2, t, p=4, mood='calm', ra=(1.2 + .35*math.sin(t*7), -.25), head=(-.2*h2, 0, 0), look=(0, .6*h2), mouth='smirk')
    cam_((.1, 4.25 - .2*u, .42), (.12, .4, 3.0 + .6*ez(u)), 15.5, fill=34)
def d3b(u, t, q, f):
    dark_room(t, .45, .1, 0, ('elder',), top=SHT, k=.0016); shade(t); w = .05*math.sin(t*38); pl(J, -.1 + .01*math.sin(t*41), 1.6, PI, t, f, 'JASON', 2, mood='panic', head=(-.18 + .02*math.sin(t*43), w*.4, 0), look=(.1, .8), la=(1.4, .35), ra=(1.4, .35)); pl(A, -1.35, 1.1, PI - .1, t, mood='worried', head=(-.3, 0, 0), look=(0, .8)); off(G)
    cam_((-.05, 3.7 - .35*ez(u), 1.25), (-.02, 1.6, 1.68), 28, 4, (-.1, 1.9, 1.7), 30)
def d3c(u, t, q, f):
    dark_room(t, .45, .1, 0, ('elder',), top=SHT, k=.0016); shade(t); s = pop(q, .1); pl(A, .0, 1.5, PI - .55 + .15*s, t, f, 'ALEX', mood='annoyed', head=(0, 0, .25), look=(.5, 0), la=(.3 + .8*s, .6*s), ra=(.3 + .8*s, .6*s)); pl(J, -1.35, 1.9, PI + .6, t, p=2, mood='shock', look=(-.7, 0), head=(-.05, 0, 0)); off(G)
    cam_((-.35, 4.0 - .25*ez(u), 1.5), (-.15, 1.5, 1.6), 29, 4, (0, 1.8, 1.65), 30)
def d3d(u, t, q, f):
    dark_room(t, .45, .1, 0, ('elder',), top=SHT, k=.0016); shade(t); sand(G); k = smooth(1.35, 1.6, q); pl(G, .55, 1.5, PI, t, f, 'GUS', 4, mood='smug', head=(-.22*(1 - k), -.05, 0), look=(0, .9*(1 - k)), ra=(1.0 + .55*smooth(1.9, 2.2, q), -.3), la=(.05, .05)); pl(J, -.85, 1.5, PI - .1, t, p=2, mood='shock' if q < 1.5 else 'annoyed', head=(0, 0, -.45*k), look=(-.9*k, 0)); off(A)
    cam_((-.15, 4.25, 1.55), (-.15, 1.5, 1.62), 30 + 2*ez(u), 5, (.1, 1.7, 1.7), 30)
# ---------------- 4 thousands of them
def seas(t, lamp=.5, blue=.9, alarm=0.0, **k): dark_room(t, lamp, blue, alarm, ('swarm',), k=.00085); swarm(t, trav(t), **k)
def d4a(u, t, q, f):
    w = 1 - smooth(.5, .9, q); e = ez(min(1, q/2.6)); seas(t, .35, .3 + .7*e, glow_=.1 + 1.1*smooth(.35, 1.7, q)); sand(G)
    for g, x, p in ((A, -1.3, 0), (J, .05, 2), (G, 1.45, 4)): r_ = pop(q, .9 + .1*p, .4); pl(g, x, 1.3 + 1.7*smooth(-.3, .9, q) - .15*(g is J), PI, t, p=p, head=(-.3*smooth(.7, 1.2, q), 0, .1*math.sin(p + q)), **{**step_(t + p, w), **(dict(la=(.1 + .5*r_, .5*r_), ra=(.1 + .5*r_, .5*r_)) if g is not G else dict(ra=(.9, -.1), la=(.1, .1)))})
    cam_((.1, .6 - 4.6*e, 1.7 + .4*e), (0, 5, 2.0 + 2.3*e), 27 - 8*e, fill=14)
def d4b(u, t, q, f):
    seas(t, .45, 1.0); off(G); pl(A, -.5, 1.9, PI - .05, t, f, 'ALEX', mood='shock' if q > .15 else 'worried', head=(-.16, 0, .2*math.sin(q*2)), look=(.4*math.sin(q*3), .5), la=(.4, .3), ra=(.4, .3)); pl(J, .95, 1.5, PI + .1, t, p=2, mood='shock', head=(-.2, 0, .2), look=(-.4, .6)); cam_((-.1, 4.2 - .3*ez(u), 1.35), (.05, 1.7, 1.7), 28, 5, (-.4, 2.1, 1.7), 24)
def d4w(u, t, q, f):
    show('city', 'swarm', 'lounge'); sea_(0, 1, k=.00062); lanes(t, 1.2); trains(t); tab(); sand(); off(A, J, G); swarm(t, trav(t), glow_=1.35); LF.data.energy = 0; shoot(lerp((-420, -900, 210), (-330, -800, 165), u), lerp((10, -60, 215), (20, -40, 232), u), 20)
def d4c(u, t, q, f):
    seas(t, .6, .8); off(A); pl(G, .15, 2.9, -.05, t, f, 'GUS', 4, mood='happy', la=(.1, 2.5 + .35*math.sin(t*11)), ra=(.05, .1), head=(0, .1*math.sin(t*5.5), .1), look=(0, 0)); pl(J, -1.4, 3.1, -.5, t, p=2, mood='annoyed', look=(.9, 0), head=(0, 0, .3)); cam_((.0, -.35 + .35*ez(u), 1.35), (.0, 3.2, 1.95), 25, 5, (.1, 2.6, 1.7), 30)
def d4d(u, t, q, f):
    seas(t, .6, .8); off(A, G); h = smooth(1.2, 1.7, q); pl(J, .1, 2.7, .05, t, f, 'JASON', 2, mood='annoyed', la=(.3 + .8*pop(q, .1), .5), ra=(.3 + .8*pop(q, .1), .5), head=(.0 + .25*h, .1*math.sin(q*5)*(1 - h), 0), look=(0, .1)); cam_((.1, .4 + .5*ez(u), 1.68), (.05, 3.2, 1.72), 30, 4, (.1, 2.4, 1.7), 30)
# ---------------- 5 they stopped
def turn(t): a = span('d5a')[0]; return smooth(a + .9, a + 3.1, t)
def d5a(u, t, q, f):
    sy = smooth(.2, 1.2, q); show('city', 'lounge', 'swarm', 'cast'); seas(t, .3, .7, stop=smooth(.1, .8, q), turn=turn(t), sync=sy, glow_=1.25); sand(G)
    for g, x, p in ((A, -1.3, 0), (J, .05, 2), (G, 1.45, 4)): pl(g, x, 2.9, PI, t, p=p, head=(-.25, 0, .08*math.sin(p)), **(dict(ra=(.9, -.1)) if g is G else {}))
    cam_((.15, -2.6 + .7*ez(u), 1.9), (0, 5, 3.75), 20, fill=10)
def d5b(u, t, q, f):
    jl = said('j6') - t; seas(t, .4, .55 + .45*abs(math.sin(t*1.95)), stop=1, turn=turn(t), sync=1); off(G); b = smooth(1.0, 2.6, q); w = bump(.9, 1.2, 2.4, 2.7, q)
    pl(A, -.75, 2.4 - .9*b, PI, t, f, 'ALEX', mood='worried' if jl > 0 else 'shock', head=(-.12, 0, .12*math.sin(q*2)), look=(.3*math.sin(q*4), .3), **step_(t, w*.7)); pl(J, .65, 2.2 - .9*b, PI, t, f, 'JASON', 2, mood='worried' if jl > .1 else 'panic', head=(-.1, 0, .25*math.sin(q*3)), look=(.7*math.sin(q*5), .3), **step_(t + .5, w*.7), la=(.2 + 1.3*pop(-jl, 0), .3), ra=(.2 + 1.3*pop(-jl, 0), .3)); cam_((-.05, 4.3, 1.4), (-.05, 1.9, 1.64), 28 + 3*ez(u), 5, (0, 2.0, 1.7), 24)
def d5c(u, t, q, f):
    seas(t, .5, .5 + .4*abs(math.sin(t*1.95)), stop=1, turn=1, sync=1); off(A, J); sand(G, 'r', (0, -.17, -.02), (-2.3, 0, 0), 1.45); m = 1 - smooth(.2, .45, q); m2 = smooth(1.75, 2.0, q); pl(G, .0, 2.3, PI, t, f, 'GUS', 4, mood='smug' if q > .25 else 'calm', ra=(1.5 + .55*max(m, m2), -.42), la=(.1, .05), head=(.02, .05*math.sin(t*12)*max(m, m2), .0), look=(.2, .2), mouth='grin' if m2 > .5 else 'smirk'); cam_((.16, 4.75 - .5*ez(u), 1.6), (.26, 2.3, 1.68), 29, 4, (0, 2.6, 1.7), 22)
def d5d(u, t, q, f):
    seas(t, .5, .5, stop=1, turn=1, sync=1); sand(G, 'r', (0, -.17, -.02), (-2.3, 0, 0), 1.45); off(A); s = pop(q, .05); v = .012*math.sin(t*47); pl(J, -.72 + v, 2.3, PI - .85, t, f, 'JASON', 2, mood='angry', head=(-.05, 0, .25), look=(.5, .1), la=(1.0*s, .5*s), ra=(1.2*s + .1*math.sin(t*20), -.2), lean=.1*s); k = smooth(.9, 1.3, q); pl(G, .72, 2.3, PI + .3, t, p=4, mood='calm', head=(.16*k, 0, -.1), look=(-.5*(1 - k) + .2*k, -.9*k), ra=(1.15, -.2), la=(.05, .05), mouth='flat'); cam_((-.05, 4.6 - .15*u, 1.5), (-.05, 2.3, 1.55), 22, 6, (0, 2.5, 1.7), 30)
def d5e(u, t, q, f):
    dark_room(t, .22, .8, 0, ('swarm', 'elder'), k=.00085); swarm(t, trav(t), stop=1, turn=1, sync=1, dim=.5); e = 1 - math.exp(-1.6*q); k = smooth(.75, 1.1, q); h = smooth(1.1, 1.45, q)
    elder(R_(2 - 4*u, 250 - 197*e, 4.0 + 7*(1 - e)), PI, t, look=(.35*k, -1.0*k + .15), lid=.06 + .3*k, glow_=1.15); EL.scale = (1, 1, 1); sand(G, 'r', (0, -.17, 0), (-1.9, 0, 0), 1.45)
    pl(G, .6, 2.6, PI, t, p=4, head=(-.1, 0, 0), ra=(1.15 - 1.75*h, -.25*(1 - h)), la=(.05, .05)); pl(A, -1.5, 1.4 - .6*e, PI - .1, t, head=(-.15, 0, 0), la=(.5, .6), ra=(.5, .6)); pl(J, 2.1, .9 - .6*e, PI + .1, t, p=2, head=(-.15, 0, 0), la=(1.8, .5), ra=(1.8, .5)); cam_((.15, -2.2 + .5*ez(u), 1.75), (.05, 5, 2.35), 21, fill=12, shake=.012*e, t=t)
# ---------------- 6 the warning
def sg(t): a = span('d6a')[0]; return smooth(a - .35, a + 1.5, t)
def d6a(u, t, q, f):
    dark_room(t, .25, .8, 0, ('swarm',), k=.0006); swarm(t, trav(t), stop=1, turn=1, sym=sg(t), sync=.55, glow_=1.5); hide_far(t)
    for g, x, p in ((A, -1.3, 0), (J, .05, 2), (G, 1.45, 4)): pl(g, x, 2.9, PI, t, p=p, head=(-.35, 0, 0))
    cam_((.0, -2.5 + .8*ez(u), 2.5), (0, 5, 4.35), 21, fill=10)
def hide_far(t):      # the ones outside the sign go dark so it reads at once
    for i, w in enumerate(SW):
        if i not in SYMO: w['o'].hide_render = w['o'].hide_render or sg(t) > .25 + .6*w['d']
def d6b(u, t, q, f):
    dark_room(t, .5, .7, 0, ('swarm',), k=.0006); swarm(t, trav(t), stop=1, turn=1, sym=1, sync=.4, glow_=1.3); hide_far(t); tab(J, 'l', (.02, -.14, 0), (-1.0, 0, 0)); off(G); k = smooth(1.0, 1.25, q); pl(J, .15, 1.9, .0, t, f, 'JASON', 2, mood='worried' if q < .95 else 'panic', la=(1.2, -.12), ra=(1.1, -.3), head=(.2 - .2*k, 0, .1*math.sin(q*4)*(1 - k)), look=(0, -.9 + .9*k)); pl(A, -1.1, 2.6, -.6, t, mood='worried', look=(.7, -.4 + .4*k), head=(.08, 0, .15), lean=.1)
    cam_((.1, -1.6 + .45*ez(u), 1.72), (.02, 3, 1.68), 27, 5, (.1, 1.7, 1.65), 30)
def d6c(u, t, q, f):
    dark_room(t, .6, .5); off(G); k = smooth(.95, 1.35, q); pl(A, -.05, 1.5, PI + .1 - .3*k, t, f, 'ALEX', mood='worried' if k < .5 else 'shock', head=(.0, .1*(1 - k), -.1 + .5*k), look=(.1 + .6*k, .05)); pl(J, 1.25, 1.0, PI + .3, t, p=2, mood='worried' if k < .5 else 'shock', look=(-.5, 0), head=(0, 0, .2)); cam_((-.1, 3.9 - .5*ez(u), 1.6), (.05, 1.5, 1.64), 31, 4, (-.05, 1.8, 1.65), 28)
def d6d(u, t, q, f):
    p_ = said('g7') + LN['g7']['dur'] - .12; k = smooth(p_, p_ + .16, t); dark_room(t, .7*(1 - .7*k), .15, k); off(A, J); lever(k); pl(G, LVX + .95, BY + 1.25, PI - .3, t, f, 'GUS', 4, mood='smug' if k < .5 else 'happy', la=(.15, 1.75 - .75*k), ra=(.05, .1), head=(0, .08, .12), look=(.1, 0), lean=-.03, mouth='grin' if k > .5 else None); cam_((LVX + .1, BY + 4.6 - .45*ez(u), 1.72), (LVX + .22, BY, 1.86), 28, 6, (LVX + .9, BY + 1.5, 1.7), 30)
def d6e(u, t, q, f):
    fl = .55 + .45*math.sin(t*7); dark_room(t, .12, .1, fl); LC.data.energy = 300*fl; LC.data.color = (1, .1, .04); LC2.data.energy = 120*fl; LC2.data.color = (1, .1, .04); off(G); v = lambda p: .014*math.sin(t*45 + p)
    pl(A, -.72 + v(0), 1.7, PI - .1, t, mood='angry', mouth='scream', head=(-.1, 0, -.1), sq=.07, la=(2.95, .12), ra=(2.95, .12), look=(0, .1)); pl(J, .72 + v(2), 1.7, PI + .1, t, f, 'JASON', 2, mood='panic', head=(-.1, 0, .1), sq=.05, la=(2.95, .12), ra=(2.95, .12)); cam_((0, 4.35 - .6*ez(u*1.4), 1.5), (0, 1.7, 1.74), 22, 6, (0, 2, 1.7), 34, shake=.02, t=t)
def end(u, t, q, f): show('deck'); water_(.001, (0, 0, 0), (0, 0, 0), (0, 0, 0), 0); tab(); sand(); shoot((0, 0, 900), (0, 50, 2000), 30)
def span(n): i = next(k for k, s in enumerate(SHOTS) if s['shot'] == n); return SHOTS[i]['start'], (SHOTS[i+1]['start'] if i + 1 < len(SHOTS) else TOTAL/FPS)
LCOL = (LC.data.color[:], LC2.data.color[:])
def state(f):
    t = f/FPS; s = [x for x in SHOTS if x['start'] <= t + 1e-6][-1]['shot']; a, b = span(s); LC.data.color, LC2.data.color = LCOL; globals()[s]((t - a)/(b - a), t, t - a, f); aim_beams(RAYS); SPOT = s in ('d1a', 'd4w')
    for o in TF: o.hide_render = (o.location - CAM.location).length < 34
    for o, *_ in SPK: o.hide_render = not SPOT
    if SPOT: drift(SPK, t)
os.makedirs('frames', exist_ok=True)
if ARGS[0] == 'stills':
    todo = [int((span(a.split(':')[0])[0] + (span(a.split(':')[0])[1] - span(a.split(':')[0])[0])*float(a.split(':')[1]))*FPS) for a in ARGS[1].split(',')]; S.render.resolution_percentage = int(ARGS[2]); cy.samples = int(ARGS[3]) if len(ARGS) > 3 else 14
else:
    only = os.environ.get('ONLY', '').split(','); every = [f for f in range(TOTAL) if only == [''] or [x for x in SHOTS if x['start'] <= f/FPS + 1e-6][-1]['shot'] in only]
    todo = every[int(ARGS[0])::int(ARGS[1])]; S.render.resolution_percentage = int(os.environ.get('PCT', 100)); cy.samples = int(os.environ.get('SPP', 22))
for f in todo:
    a = time.time(); state(f); S.frame_set(1); S.render.filepath = os.path.join(HERE, 'frames', '%05d.jpg' % f); bpy.ops.render.render(write_still=True); print('frame', f, round(time.time() - a, 1), 's', flush=True)
