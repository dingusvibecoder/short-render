"""PELAGIA episode 2: Nobody has ever reached level 100.
blender -b --python ep2.py -- part parts          every parts-th frame
blender -b --python ep2.py -- stills c1a:.5,c2a:.3 40        test frames (shot:position, size %)"""
import sys, json, time
T0 = time.time(); ARGS = sys.argv[sys.argv.index('--') + 1:]
for f_ in ('core.py', 'world.py', 'cast.py'): exec(open(f_, encoding='utf8').read())
T = json.load(open('timeline2.json')); FPS, TOTAL, ENV, SHOTS = T['fps'], T['total'], T['env'], T['shots']
JASON = jason(); _c = coll('castc')
exec(open('sets.py', encoding='utf8').read()); exec(open('sets2.py', encoding='utf8').read())
SETS['cast'] = _c; TRIO = (ALEX, MAYA, JASON)
def into(c, root):
    for o in [root] + list(root.children_recursive):
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
CUR[0] = _c; TM = empty('TM'); TMM = additive('tmm', (.08, .5, 1), .5, 'holo'); TMR = additive('tmr', (.35, .85, 1), 1.0, 'rim'); holo_city((.00115, .00115, .0011), TMM, TM)
for k in range(3): o = child(torus('tmr', .34 - .03*k, .004, (0, 0, -.02 - .05*k), TMR, seg=64, rs=5), TM); o.visible_shadow = False
for r in (ALEX.root, MAYA.root, JASON.root, TAB, TM): into(_c, r)
_fl = bpy.data.lights.new('hfill', 'AREA'); _fl.size = 1.3; _fl.color = (.86, .94, 1); HFILL = bpy.data.objects.new('hfill', _fl); SETS['hall'].objects.link(HFILL); HFILL.visible_glossy = False
FILL = dict(c1b=60, c1c=60, c2a=32, c2b=52, c2c=60)   # a soft light beside the camera so faces read in the old corridor
def fill(s):
    e = FILL.get(s, 0); _fl.energy = e; HFILL.hide_render = e == 0; d = CAM.matrix_basis.to_quaternion() @ Vector((0, 0, -1)); HFILL.location = CAM.location + Vector((-.7, 0, .75)); HFILL.rotation_euler = (CAM.location + d*3.2 + Vector((0, 0, -.1)) - HFILL.location).to_track_quat('-Z', 'Y').to_euler()
fogify(); print('built', round(time.time() - T0, 1), 's', len(bpy.data.objects), 'objects', flush=True)
def lerp(a, b, u): return Vector(a).lerp(Vector(b), u)
def ez(u): return u*u*(3 - 2*u)
def hold_tab(loc=(.16, -.06, -.02), rot=(-1.0, 0, 0)): TAB.parent = MAYA.hand['l']; TAB.location = loc; TAB.rotation_euler = rot
def mini(loc=None, t=0, k=1.0):
    for o in TM.children_recursive: o.hide_render = loc is None
    if loc is not None: TM.location = loc; TM.rotation_euler = (0, 0, t*.5); gain(TMM, .5*k); gain(TMR, k)
OCEAN = dict(low=(.004, .03, .07), mid=(.012, .11, .25), top=(.05, .36, .68))
def ocean(k=.0011, amb=.6, sun=1.5, **c): water_(k, **{**OCEAN, **c}, amb=amb); KEY.data.energy = sun
def flick(t, a, b, d=.15):   # a few slow dips, never strobing
    return 1 - (1 - d)*max((smooth(a + i*(b - a)/3, a + i*(b - a)/3 + .07, t)*(1 - smooth(a + i*(b - a)/3 + .1, a + (i + .8)*(b - a)/3, t))) for i in range(3))
PI = math.pi; NOLEG = dict(ll=0, rl=0)
def go(g, t, f, who, loc, yaw, w, p=0.0, **k):
    """walk (w = 1) that settles into standing (w = 0)"""
    q = math.sin(t*8.5 + p)*w; d = dict(ll=.5*q, rl=-.5*q, drop=.02*w*abs(q)); d.setdefault('la', (.08 - .4*q, .07)); d.setdefault('ra', (.08 + .4*q, .07)); d.update(k); act(g, t, who, f, p, loc=loc, yaw=yaw, **d)
E_ = EX
# ---------------- scene 1: the city, the corridor, the elevator wakes up
def c1a(u, t, q, f):
    show('city', 'hsub'); ocean(.00085, .9, 3.0); lanes(t, 1.2); trains(t); e = u**1.25; c = lerp((210, -560, 300), (30, -338, 34), e); g = lerp((0, 0, 60), (0, -150, 24), e); shoot(c, g, 22, roll=.12*(1 - u)); WH.swim(Vector((-150 - 20*q, -300, 250)), .5, t); WH2.swim(Vector((120 - 16*q, -420, 120)), .2, t); swim_school(FISH, (60, -440, 120), (14, 10, -4), q); HSUB.location = (150 - 26*q, -380, 92); HSUB.rotation_euler = (0, .05, PI)
def c1b(u, t, q, f):
    on = smooth(.55, .75, q)*(.55 + .45*(1 - .8*(.85 < q < .95))); hall(t, flick(t, 2.15, 3.0, .12), on); hold_tab(); mini(); s = 1 - smooth(.35, .95, q); y = -6.0 + 2.0*(1 - (1 - min(1, q/.95))**2); k = smooth(.5, .9, q)
    go(ALEX, t, f, 'ALEX', E_ + Vector((-.15, y + .5, 0)), PI, s, bh=.04*k, look=(.0, .25*k), head=(-.1*k, 0, 0), ra=(.08 + .9*smooth(1.1, 1.5, q)*(1 - smooth(2.3, 2.7, q)), .2), lean=0); go(MAYA, t, f, None, E_ + Vector((1.3, y - .2, 0)), PI + .05, s, 1.4, la=(.9, 0), head=(.2*(1 - k), 0, 0), look=(0, -.5 + .6*k), bh=.03*k); go(JASON, t, f, None, E_ + Vector((-1.5, y - .45, 0)), PI - .05, s, 2.6, look=(0, .2*k), mouth='smile' if k < .5 else 'flat')
    shoot(E_ + lerp((.75, .6, 1.3), (.2, -.9, 1.5), ez(u)), E_ + lerp((0, -6, 1.6), (-.05, -5, 1.62), u), 27, 4, E_ + Vector((0, y + .5, 1.5)))
def c1c(u, t, q, f):
    hall(t, 1 - .25*smooth(0, .5, q), 1); hold_tab(); mini(); act(ALEX, t, None, f, loc=E_ + Vector((-1.2, 1.3, 0)), yaw=PI - .25, head=(-.12, 0, .05)); act(MAYA, t, None, f, 1.4, loc=E_ + Vector((-.95, -1.5, 0)), yaw=PI - .3, la=(.9, 0), head=(-.1, 0, 0))
    act(JASON, t, 'JASON', f, 2.6, loc=E_ + Vector((1.0, .7, 0)), yaw=-.42 + .1*math.sin(q*2), head=(-.02, .05, .15 - .5*smooth(1.1, 1.5, q)*(1 - smooth(1.9, 2.3, q))), look=(-.35, 0), brow=-.1, bh=.02, mouth='smile', la=(.2 + .7*smooth(.9, 1.2, q)*(1 - smooth(2.1, 2.5, q)), .5*smooth(.9, 1.2, q)), ra=(.15, .1))
    shoot(E_ + lerp((.15, -4.0, 1.75), (.4, -2.7, 1.8), ez(u)), E_ + lerp((.15, 4, 1.95), (.35, 4, 2.05), u), 27, 4.5, E_ + Vector((1.1, .6, 1.5)))
# ---------------- scene 2: the map says it does not exist
MPp, APp, JPp = Vector((.35, 2.2, 0)), Vector((-1.15, 3.0, 0)), Vector((1.55, 3.2, 0))
def c2a(u, t, q, f):
    hall(t, .8, 1); hold_tab(); k = smooth(.0, .5, q); mini(E_ + MPp + Vector((.34, -.98, 1.2 + .03*math.sin(t*2))), t, k); s = smooth(1.0, 1.3, q)*(1 - smooth(2.9, 3.3, q))
    act(MAYA, t, 'MAYA', f, 1.4, loc=E_ + MPp, yaw=0, la=(1.1, -.05), ra=(.5 + .55*s + .06*math.sin(t*6)*s, -.1), head=(.16 - .16*smooth(2.6, 3.0, q), 0, .1*math.sin(q*6)*smooth(.1, .3, q)*(1 - smooth(.9, 1.2, q))), look=(.15, -.7 + .7*smooth(2.6, 3.0, q)), brow=-.05, bh=.02); act(ALEX, t, None, f, loc=E_ + Vector((-.85, 2.75, 0)), yaw=.55, head=(.16, 0, .1), look=(.6, -.5), lean=.08); act(JASON, t, None, f, 2.6, loc=E_ + Vector((1.5, 2.95, 0)), yaw=-.5, head=(.12, 0, -.1), look=(-.6, -.4), lean=.06)
    shoot(E_ + lerp((.55, -1.0, 1.75), (.3, -.35, 1.66), ez(u)), E_ + lerp((.25, 2, 1.5), (.25, 2, 1.52), u), 29, 2.8, E_ + MPp + Vector((0, -.25, 1.5)))
def c2b(u, t, q, f):
    hall(t, .75, 1); hold_tab(); mini(); p = smooth(.35, .7, q); act(ALEX, t, 'ALEX', f, loc=E_ + Vector((-.65, 3.4, 0)), yaw=-.25 + .25*p, ra=(.1, .1), la=(.25*p, 2.25*p), head=(-.06*p, 0, .5*p*(1 - smooth(1.1, 1.5, q))), look=(.5*p*(1 - smooth(1.1, 1.5, q)), .3*p), brow=-.2, bh=.04); act(MAYA, t, None, f, 1.4, loc=E_ + Vector((1.2, 1.3, 0)), yaw=PI - .45, la=(.9, 0), head=(-.1*p, 0, 0))
    shoot(E_ + lerp((-.35, .1, 1.3), (-.2, .55, 1.28), ez(u)), E_ + lerp((-.2, 4.4, 2.0), (-.15, 4.4, 2.06), u), 26, 3.5, E_ + Vector((-.6, 3.2, 1.5)))
def c2c(u, t, q, f):
    o = smooth(2.55, 3.35, q); hall(t, .75*(1 - .5*o), 1, o*.45); hold_tab(); mini(); sh = smooth(.2, .5, q)*(1 - smooth(1.9, 2.3, q)); k = smooth(2.45, 2.75, q)
    act(JASON, t, 'JASON', f, 2.6, loc=E_ + Vector((.45, 2.9, 0)), yaw=-.1 + .45*k, la=(.75*sh, .55*sh), ra=(.75*sh, .55*sh), head=(0, .12*sh*math.sin(q*3), .4*k), look=(.2 + .6*k, .1), bh=.02 + .03*k, mouth='smile' if k < .4 else 'open', brow=-.1 - .2*k); act(ALEX, t, None, f, loc=E_ + Vector((-1.0, 3.9, 0)), yaw=.5 + 1.9*k, head=(0, 0, .1), look=(.4, 0), brow=.15); act(MAYA, t, None, f, 1.4, loc=E_ + Vector((-1.05, 1.9, 0)), yaw=PI - .5, la=(.9, 0))
    shoot(E_ + lerp((.9, -.6, 1.7), (.75, -.1, 1.72), ez(u)), E_ + lerp((.2, 4, 1.62), (.15, 4, 1.72), u), 28, 3.2, E_ + Vector((.45, 2.7, 1.5)))
# ---------------- scene 3: in, and down
def c3a(u, t, q, f):
    o = .45 + .55*smooth(0, .7, q); hall(t, .5, 1, o); hold_tab(); mini(); w = smooth(.5, .8, q)*(1 - smooth(2.1, 2.5, q)); y = 4.0 + 2.75*smooth(.5, 2.5, q)
    go(ALEX, t, f, 'ALEX', E_ + Vector((-.25 - .1*smooth(1.6, 2.8, q), y, 0)), PI, w, head=(-.05*math.sin(q*3), 0, .25*math.sin(q*2.2)), look=(.4*math.sin(q*2.2), .25), bh=.03, brow=-.1); act(MAYA, t, None, f, 1.4, loc=E_ + Vector((.85, 3.3, 0)), yaw=PI, la=(.9, 0), look=(-.2, .1), brow=-.3); act(JASON, t, None, f, 2.6, loc=E_ + Vector((-1.25, 2.6, 0)), yaw=PI, look=(.1, .2), brow=-.3, bh=.03)
    shoot(E_ + lerp((.55, 9.35, 1.25), (.75, 9.45, 1.5), ez(u)), E_ + lerp((.0, 5, 1.62), (-.1, 6, 1.5), u), 22, 4, E_ + Vector((-.2, y, 1.5)))
def c3b(u, t, q, f):
    hall(t, .5, 1, 1); hold_tab(); mini(); s = smooth(2.35, 3.0, q); w = smooth(2.3, 2.45, q)*(1 - smooth(2.9, 3.1, q)); go(MAYA, t, f, 'MAYA', E_ + Vector((.1, 5.45 + .95*s, 0)), PI, w, 1.4, la=(1.0, -.02), ra=(.35 + .5*smooth(.3, .6, q)*(1 - s), -.05), head=(.2 - .2*smooth(.9, 1.2, q), 0, .08*math.sin(q*3)), look=(.2*math.sin(q*3), -.7 + .75*smooth(.9, 1.2, q)), brow=-.3, bh=.03); act(ALEX, t, None, f, loc=E_ + Vector((-1.25, 7.5, 0)), yaw=.6, head=(0, 0, .15), look=(.5, 0)); act(JASON, t, None, f, 2.6, loc=E_ + Vector((1.1, 4.2, 0)), yaw=PI - .1, head=(0, .08, 0), look=(-.3, .1))
    shoot(E_ + lerp((.75, 8.6, 1.7), (.5, 8.15, 1.62), ez(u)), E_ + lerp((.0, 5.2, 1.5), (.05, 5.4, 1.5), u), 27, 3, E_ + Vector((.1, 5.7, 1.5)))
def c3c(u, t, q, f):
    d = 1 - smooth(1.35, 2.2, q); hall(t, .5*max(.3, d), 1, d); hold_tab(); mini(); w = 1 - smooth(.35, .7, q); y = 5.5 + 1.35*smooth(-.4, .7, q); k = smooth(1.5, 1.8, q)
    go(JASON, t, f, 'JASON', E_ + Vector((.1, y, 0)), PI + .1 + .0*k, w, 2.6, head=(0, 0, .45*k*(1 - smooth(2.2, 2.5, q))), look=(.5*k, .1), brow=-.4, bh=.05, la=(.3 + .3*smooth(.1, .4, q), .25), ra=(.3 + .3*smooth(.1, .4, q), .25)); act(ALEX, t, None, f, loc=E_ + Vector((-1.35, 7.7, 0)), yaw=.75, head=(0, 0, .1), look=(.5, 0), mouth='smile'); act(MAYA, t, None, f, 1.4, loc=E_ + Vector((1.45, 7.6, 0)), yaw=-.55, la=(.9, 0), head=(.1, 0, -.1), look=(-.3, -.4))
    shoot(E_ + lerp((.1, 9.3, 1.62), (.15, 8.95, 1.6), ez(u)), E_ + lerp((.05, 6, 1.62), (.05, 6, 1.58), u), 24, 3.5, E_ + Vector((.1, 6.8, 1.5)))
def c3d(u, t, q, f):
    fl = flick(t, 27.05, 27.8, .18); hall(t, .1, 1, 0, smooth(0, .4, q) + .6, fl); hold_tab(); mini(); inner('99' if q < .5 else '100' if q < 1.1 else 'sym'); sh = .006 + .016*smooth(1.0, 1.3, q)
    for g, x, y, p in ((ALEX, -1.05, 7.7, 0), (MAYA, .15, 7.35, 1.4), (JASON, 1.2, 7.8, 2.6)): act(g, t, None, f, p, loc=E_ + Vector((x, y, .008*math.sin(t*31 + p)*smooth(1, 1.3, q))), yaw=.06*math.sin(p), head=(-.28, 0, .1*math.sin(p*2)), la=(.9, 0) if g is MAYA else (.1, .1))
    shoot(E_ + lerp((-.35, 9.5, 1.85), (-.3, 8.95, 2.15), ez(u)), E_ + lerp((.0, 6.3, 2.2), (.0, 6.3, 2.72), ez(min(1, u*1.3))), 23, 6, E_ + Vector((0, 6.4, 3.1)), shake=sh, t=t)
# ---------------- scene 4: a place that is on no map
def V(x, y, z=0): return CX + Vector((x, y, z))
def c4a(u, t, q, f):
    o = smooth(.75, 1.7, q); ctrl(t, wake=.35 + .65*smooth(1.0, 2.4, q), at=(0, -31, 1.4), frm=(-1, -26, 4)); doors(o); cabin(t, .35 + .3*o, 0, 1); inner('sym'); hold_tab(); mini()
    for g, x, y, p in ((ALEX, -1.45, -32.1, 0), (MAYA, 1.45, -31.6, 1.4), (JASON, -.5, -31.3, 2.6)): act(g, t, None, f, p, loc=V(x, y), yaw=PI, head=(-.12*o, 0, .1*math.sin(p*2 + q)), la=(.9, 0) if g is MAYA else (.1, .1))
    e = smooth(1.0, 3.6, q); shoot(V(.55, -33.5, 1.75).lerp(V(.6, -26.5, 3.4), e), V(0, -20, 1.9).lerp(V(0, 0, 3.4), smooth(.9, 2.6, q)), 24 - 4*e)
def c4b(u, t, q, f):
    ctrl(t, at=(.3, -27.4, 1.5), frm=(-1.8, -23, 3.2)); doors(1); cabin(t, .5, 0, 1); inner('sym'); hold_tab(); mini(); k = smooth(.3, 1.4, q); w = 1 - smooth(.2, .6, q); go(JASON, t, f, 'JASON', V(.25, -27.9 + .5*smooth(-.5, .6, q)), PI, w, 2.6, head=(-.22*k, .05, .35*math.sin(q*1.5)), look=(.5*math.sin(q*1.5), .5), bh=.06, brow=-.25, mouth='open', la=(.3, .2), ra=(.3, .2)); act(ALEX, t, None, f, loc=V(-1.25, -28.9), yaw=PI + .1, head=(-.25, 0, -.2), look=(-.3, .5), bh=.05, mouth='open'); act(MAYA, t, None, f, 1.4, loc=V(1.6, -29.0), yaw=PI - .2, la=(.8, 0), head=(-.15, 0, .2), look=(.3, .4), bh=.04)
    shoot(V(1.0, -24.4, 1.15).lerp(V(.55, -25.0, 1.3), ez(u)), V(.15, -28, 1.75).lerp(V(.2, -28, 1.68), u), 28, 6, V(.25, -27.5, 1.5))
def c4c(u, t, q, f):
    ctrl(t, at=(.5, -14, 1.5), frm=(-2.6, -19.5, 3.6)); doors(1); cabin(t, .5); hold_tab(); mini(); w = 1 - smooth(1.5, 1.9, q)*.9; y = -15.2 + 1.5*q; go(MAYA, t, f, 'MAYA', V(.55, y), -.35 + PI*0 + .0 if False else .55, 0, 1.4, la=(.95, 0), head=(-.02, 0, .12*math.sin(q*2)), look=(-.2 + .3*math.sin(q*2), .05), brow=-.15, bh=.02, ra=(.15 + .3*smooth(.4, .7, q)*(1 - smooth(1.5, 1.9, q)), .3))
    act(ALEX, t, None, f, loc=V(-1.2, -11.6), yaw=PI, head=(-.3, 0, .1*math.sin(q))); act(JASON, t, None, f, 2.6, loc=V(-.1, -12.3), yaw=PI - .2, head=(-.3, 0, -.2))
    MAYA.root.location = V(.75, -14.3); shoot(V(.1, -17.3, 1.25).lerp(V(-.25, -17.0, 1.3), ez(u)), V(.6, -12, 2.4).lerp(V(.5, -12, 2.55), u), 24, 5, V(.75, -14.5, 1.5))
def c4d(u, t, q, f):
    ctrl(t, at=(0, -13, 1.5), frm=(-2.2, -9.5, 3.5)); doors(1); cabin(t, .5); hold_tab(); mini(); act(ALEX, t, 'ALEX', f, loc=V(-.1, -12.7), yaw=PI, head=(-.25, 0, .2*math.sin(q*1.6)), look=(.3*math.sin(q*1.6), .5), bh=.05, brow=-.2); act(MAYA, t, None, f, 1.4, loc=V(1.25, -13.2), yaw=PI + .1, la=(.9, 0), head=(-.25, 0, 0), look=(0, .5)); act(JASON, t, None, f, 2.6, loc=V(-1.4, -13.3), yaw=PI - .1, head=(-.25, 0, .1), look=(0, .5), mouth='open')
    e = smooth(.36, 1.0, u); gain(HC1, .2 + .25*e); shoot(V(.15, -10.3, 1.5).lerp(V(14.5, -23.0, 7.5), e), V(-.05, -13, 1.55).lerp(V(-.2, -6, 3.2), e), 27 - 7*e)
# ---------------- scene 5: it is connected to everything
MC = V(.3, -11.25)
def duo(t, f, q, **k): act(ALEX, t, k.get('a'), f, loc=V(-1.15, -11.75), yaw=k.get('ay', PI - .5), **k.get('ak', {})); act(JASON, t, None, f, 2.6, loc=V(1.75, -12.0), yaw=k.get('jy', PI + .4), **k.get('jk', {}))
def c5a(u, t, q, f):
    s = smooth(.75, 1.2, q); ctrl(t, surge=s, at=(.3, -11.3, 1.3), frm=(-2.4, -8.5, 3.4), rip=(q - .7) if q > .7 else None, rim=.3); power(HAND, 2 + 7*s); hold_tab(); mini(); r = smooth(.15, .65, q); act(MAYA, t, None, f, 1.4, loc=MC, yaw=PI, la=(.5, .1), ra=(1.18*r, -.22*r), head=(.3 - .3*smooth(1.1, 1.6, q), 0, .1), look=(0, -.7 + 1.1*smooth(1.1, 1.6, q)), bh=.05*s, mouth='flat' if s < .5 else 'open', lean=.1*r); duo(t, f, q, ak=dict(head=(.1 - .25*s, 0, .1), look=(.3, -.3 + .6*s), bh=.04*s), jk=dict(head=(.1 - .25*s, 0, -.1), look=(-.3, -.3 + .6*s), bh=.04*s))
    shoot(V(.95, -8.95, 1.95).lerp(V(.55, -8.35, 2.15), ez(u)), V(.3, -11.2, 1.4).lerp(V(.25, -11.3, 1.62), ez(u)), 26, 4.5, V(.3, -10.8, 1.2))
def c5b(u, t, q, f):
    ctrl(t, surge=1, at=(.3, -11.3, 1.5), frm=(-2.2, -14.5, 3.4)); hold_tab(); mini(); k = smooth(.5, 1.0, q); act(MAYA, t, 'MAYA', f, 1.4, loc=V(.75, -12.0), yaw=.5 - .25*k, la=(.8, 0), ra=(.2 + .15*smooth(.9, 1.3, q)*(1 - smooth(2.7, 3.1, q)), .2 + .9*smooth(.9, 1.3, q)*(1 - smooth(2.7, 3.1, q))), head=(-.05, 0, .35*(1 - k)), look=(.4*(1 - k), .1), bh=.05, brow=-.25); act(ALEX, t, None, f, loc=V(-.95, -12.9), yaw=PI - .2, head=(-.25, 0, -.1)); act(JASON, t, None, f, 2.6, loc=V(-3.0, -10.2), yaw=PI - .3, head=(-.3, 0, 0))
    shoot(V(.35, -15.3, 1.15).lerp(V(.15, -14.9, 1.2), ez(u)), V(.55, -10, 2.45).lerp(V(.5, -10, 2.65), u), 24, 5, V(.75, -12.2, 1.5))
def c5c(u, t, q, f):
    ctrl(t, surge=1, at=(-.5, -12, 1.5), frm=(-2.4, -14.8, 3.2)); hold_tab(); mini(); act(ALEX, t, 'ALEX', f, loc=V(-.5, -12.2), yaw=.35, head=(0, .06, .1), look=(.5, 0), brow=-.25, bh=.03, la=(.3 + .3*smooth(.2, .5, q), .3), ra=(.3, .15)); act(JASON, t, None, f, 2.6, loc=V(-1.95, -10.6), yaw=PI - .3, head=(-.2, 0, 0)); act(MAYA, t, None, f, 1.4, loc=V(.85, -13.6), yaw=PI - .9, la=(.8, 0))
    shoot(V(-.05, -14.7, 1.55).lerp(V(-.15, -14.35, 1.55), ez(u)), V(-.35, -12, 1.58), 29, 3, V(-.5, -12.4, 1.5))
def c5d(u, t, q, f):
    w = smooth(1.9, 3.0, q); ctrl(t, surge=1, warn=w, at=(.2, -12, 1.5), frm=(-2.0, -14.8, 3.2)); hold_tab(); mini(); k = smooth(2.6, 3.0, q); act(MAYA, t, 'MAYA', f, 1.4, loc=V(.25, -12.0), yaw=.12, la=(.8, 0), ra=(.3, .1), head=(-.02 - .1*k, 0, .15*math.sin(q*1.4)), look=(.1, .1 + .3*k), bh=.03 + .03*k, brow=-.3); act(ALEX, t, None, f, loc=V(-1.5, -11.2), yaw=PI - .4 + .0*k, head=(-.2, 0, .2)); act(JASON, t, None, f, 2.6, loc=V(1.9, -11.0), yaw=PI + .3, head=(-.2, 0, -.2))
    shoot(V(.1, -14.9, 1.6).lerp(V(.15, -13.95, 1.56), ez(u)), V(.2, -12, 1.72).lerp(V(.22, -12, 1.58), u), 28, 3.5, V(.25, -12.2, 1.5))
# ---------------- scene 6: something answers
def c6a(u, t, q, f):
    a = smooth(0, .25, q); ctrl(t, surge=.5, warn=1, k=1 - .5*(1 - flick(t, 50.5, 51.3, .3)), at=(0, -13.5, 1.5), frm=(-2.4, -17, 3.6)); hold_tab(); mini(); j = lambda p: Vector((.02*math.sin(t*33 + p), .02*math.cos(t*29 + p), 0))*a
    act(ALEX, t, None, f, loc=V(-.1, -13.6) + j(0), yaw=.25, drop=.1*a, lean=-.08*a, la=(.5, .7*a), ra=(.5, .7*a), head=(.05, 0, .3*math.sin(q*3)), look=(.4*math.sin(q*3), -.2), bh=.05, brow=-.4, mouth='open', ll=.15*a, rl=-.15*a); act(MAYA, t, None, f, 1.4, loc=V(1.25, -12.7) + j(2), yaw=-.2, drop=.1*a, lean=.1*a, la=(.8, .1), ra=(.6, .6*a), bh=.05, brow=-.4, head=(0, 0, -.2*math.sin(q*4))); act(JASON, t, None, f, 2.6, loc=V(-1.45, -12.6) + j(4), yaw=.45, drop=.14*a, lean=-.1*a, la=(.9*a, .8*a), ra=(.9*a, .8*a), bh=.06, brow=-.5, mouth='open', ll=-.2*a, rl=.2*a)
    shoot(V(.5, -19.2, 1.0).lerp(V(.2, -18.0, 1.15), ez(u)), V(0, -12, 2.9).lerp(V(0, -12, 2.75), u), 23, shake=.045*a*(1 - .4*u), t=t, roll=.03*math.sin(t*5)*a)
def c6b(u, t, q, f):
    show('deep'); water_(.0011, (.004, .006, .014), (.004, .012, .03), (.006, .022, .05), .3); gain(HC1, .5); gain(HC2, .9); gain(QG, .42); QR.rotation_euler = (0, 0, .25*q); e = smooth(.0, .72, u); s = smooth(.35, .6, u)
    for i, o in enumerate(DASH): o.hide_render = i/19 > e*1.15; o.scale = (2.6, 2.6, 1.25)
    QSIG.hide_render = s <= 0; QSIG.scale = (s*(1 + .25*math.sin(t*9)),)*3
    for i, o in enumerate(QP): w = (t*.7 + i/5) % 1; o.hide_render = s < .5; o.scale = (1 + 13*w,)*3
    gain(QS, 2.4*s); shoot(QX + lerp((6, -24, 9), (8, -98, 6), ez(e)), QX + lerp((0, 0, 1), (0, 0, -31), ez(e)), 27, shake=.02, t=t)
def c6c(u, t, q, f):
    k = (1 - .75*(1 - flick(t, 54.25, 55.0, .15)))*(1 - smooth(3.55, 3.9, q)); ctrl(t, surge=.4, warn=1, k=max(.02, k), at=(-.1, -12.3, 1.5), frm=(-1.7, -14.9, 2.9)); hold_tab(); mini(); act(ALEX, t, 'ALEX', f, loc=V(-.1, -12.3), yaw=.06, head=(.02, 0, -.12 + .15*smooth(.2, .8, q)), look=(-.3 + .35*smooth(.2, .8, q), -.1 + .1*smooth(.2, .8, q)), bh=.055, brow=-.38, la=(.2, .1), ra=(.2, .1)); act(MAYA, t, None, f, 1.4, loc=V(1.3, -11.3), yaw=.1, la=(.7, 0), bh=.05, brow=-.4, look=(-.4, 0), mouth='open'); act(JASON, t, None, f, 2.6, loc=V(-1.6, -11.2), yaw=.1, bh=.05, brow=-.4, look=(.4, 0))
    shoot(V(.15, -15.3, 1.5).lerp(V(0, -13.85, 1.52), ez(u)), V(-.05, -12.3, 1.56), 30, 2.4, V(-.1, -12.55, 1.5), shake=.006, t=t)
def end(u, t, q, f):   # black: the card is drawn by Remotion
    show('deep'); water_(.0011, (0, 0, 0), (0, 0, 0), (0, 0, 0), 0); shoot(QX + Vector((0, 0, 900)), QX + Vector((0, 50, 2000)), 30)
FN = {k: v for k, v in globals().items() if k in [s['shot'] for s in SHOTS]}
def span(n): i = next(k for k, s in enumerate(SHOTS) if s['shot'] == n); return SHOTS[i]['start'], (SHOTS[i+1]['start'] if i + 1 < len(SHOTS) else TOTAL/FPS)
def state(f):
    t = f/FPS; s = [x for x in SHOTS if x['start'] <= t + 1e-6][-1]['shot']; a, b = span(s); inner('99'); FN[s]((t - a)/(b - a), t, t - a, f); fill(s); aim_beams(RAYS)
    if s[:2] in ('c4', 'c5', 'c6'): aim_beams([PBM]); 
    if s in ('c4d', 'c5a'): CUP.data.energy *= .4; CHL.data.energy *= .5; CKEY.data.energy *= .7   # they face the hologram: keep the skin from going white
    if s in ('c4b', 'c4c', 'c4d'): inner('sym')
    for o in TF: o.hide_render = s != 'c1a' or (o.location - CAM.location).length < 34
    for o, *_ in SPK: o.hide_render = s != 'c1a'
    if s == 'c1a': drift(SPK, t)
os.makedirs('frames', exist_ok=True)
if ARGS[0] == 'stills':
    todo = [int((span(a.split(':')[0])[0] + (span(a.split(':')[0])[1] - span(a.split(':')[0])[0])*float(a.split(':')[1]))*FPS) for a in ARGS[1].split(',')]; S.render.resolution_percentage = int(ARGS[2]); cy.samples = int(ARGS[3]) if len(ARGS) > 3 else 14
else:
    only = os.environ.get('ONLY', '').split(','); every = [f for f in range(TOTAL) if only == [''] or [x for x in SHOTS if x['start'] <= f/FPS + 1e-6][-1]['shot'] in only]
    todo = every[int(ARGS[0])::int(ARGS[1])]; S.render.resolution_percentage = int(os.environ.get('PCT', 100)); cy.samples = int(os.environ.get('SPP', 22))
for f in todo:
    a = time.time(); state(f); S.frame_set(1); S.render.filepath = os.path.join(HERE, 'frames', '%05d.jpg' % f); bpy.ops.render.render(write_still=True); print('frame', f, round(time.time() - a, 1), 's', flush=True)
