"""PELAGIA episode 1: Our town is 10,000 metres underwater.
blender -b --python ep1.py -- part parts          every parts-th frame
blender -b --python ep1.py -- stills s1:.5,s2a:.3 40        test frames (shot:position, size %)"""
import sys, json, time
T0 = time.time(); ARGS = sys.argv[sys.argv.index('--') + 1:]
for f_ in ('core.py', 'world.py', 'cast.py'): exec(open(f_, encoding='utf8').read())
T = json.load(open('timeline.json')); FPS, TOTAL, ENV, SHOTS = T['fps'], T['total'], T['env'], T['shots']; ACT = {l['id']: l for l in T['lines']}
_c = coll('castc')
for o in list(S.collection.all_objects):
    if o.name.startswith('cam'): continue
exec(open('sets.py', encoding='utf8').read())
SETS['cast'] = _c
for g in (ALEX, MAYA): g.show(True)
def into(c, root):
    for o in [root] + list(root.children_recursive):
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
for r in (ALEX.root, MAYA.root, TAB): into(_c, r)
fogify(); print('built', round(time.time() - T0, 1), 's', len(bpy.data.objects), 'objects', flush=True)
def lerp(a, b, u): return Vector(a).lerp(Vector(b), u)
def ez(u): return u*u*(3 - 2*u)
def hold_tab(g, side='l', loc=(.16, -.06, -.02), rot=(-1.0, 0, 0)): TAB.parent = g.hand[side]; TAB.location = loc; TAB.rotation_euler = rot
OCEAN = dict(low=(.004, .03, .07), mid=(.012, .11, .25), top=(.05, .36, .68))
def ocean(k=.0011, amb=.6, sun=1.5, **c): water_(k, **{**OCEAN, **c}, amb=amb); KEY.data.energy = sun
def reset(): aim_beams(RAYS)
# ---------------- shots: (progress 0..1, seconds in the whole episode, seconds in this shot, frame)
def s1(u, t, q, f):
    show('city', 'hsub'); ocean(.00085, .9, 3.0); e = u**.75; lanes(t, 1.2); trains(t); c = lerp((-85, -800, 190), (8, -430, 110), e); g = lerp((0, 0, 96), (0, 40, 104), e); shoot(c, g, 25, roll=.03*(1 - u))
    d = (Vector(g) - c).normalized(); sd = d.cross(Vector((0, 0, 1))); WH.swim(c + d*250 + sd*(66 - 27*q) + Vector((0, 0, 92 - 3*q)), math.radians(4), t, -.04); WH2.swim(c + d*420 + sd*(-190 + 22*q) + Vector((0, 0, 150)), math.pi + .15, t); swim_school(FISH, c + d*170 + Vector((-62, 0, -6)), (16, 30, 3), q); HSUB.location = c + d*(66 + 10*q) + sd*(-17 + 15*q) + Vector((0, 0, -29 + 1.5*q)); HSUB.rotation_euler = (.05, -.03, math.atan2(sd.y, sd.x) + .5)
def deck_people(t, f, sp=None, **kw):
    pass
def s2a(u, t, q, f):
    show('city', 'deck', 'cast'); ocean(.0021, .75, 1.3, low=(.01, .05, .1), mid=(.03, .17, .33), top=(.06, .32, .6)); lanes(t); trains(t); hold_tab(MAYA)
    for c in CARS: c.scale = (1, 1, 1)
    for i, c in enumerate(CARS): c.location = DK + Vector((-60 + ((i*37 + q*(15 + i*2)) % 130), 26 + 9*i, -6 + 4.2*((i*3) % 5))); c.rotation_euler = (0, 0, 0)
    w = .5*math.sin(t*1.2); act(ALEX, t, 'ALEX', f, loc=DK + Vector((-.52, .25, 0)), yaw=.45, la=(.25, .12), ra=(.5 + 1.0*smooth(.35, 1.1, q)*(1 - smooth(1.9, 2.6, q)), .35), head=(-.08, 0, -.35 + .5*smooth(1.2, 2.2, q)), look=(-.5 + smooth(1.2, 2.2, q), .5), bh=.03, mouth='smile'); act(MAYA, t, None, f, 1.4, loc=DK + Vector((.55, .3, 0)), yaw=-.35, la=(.95, .0), head=(.1 - .1*smooth(1, 1.8, q), 0, -.1 - .35*smooth(1, 1.8, q)), look=(-.6*smooth(1, 1.8, q), -.4), mouth='flat')
    shoot(DK + lerp((-1.75, -4.5, 1.55), (-.45, -4.25, 1.72), ez(u)), DK + lerp((.12, 0, 1.36), (.0, 0, 1.36), u), 37, 2.2, DK + Vector((-.2, .2, 1.5)))
def s2b(u, t, q, f):
    s2a(0, t, q + 3, f); k = smooth(2.5, 3.0, q)
    act(MAYA, t, 'MAYA', f, 1.4, loc=DK + Vector((.55, .3, 0)), yaw=-.3, la=(.95, .0), ra=(.1 + .75*smooth(.5, .9, q)*(1 - smooth(2.2, 2.8, q)), .3), head=(0, .1*smooth(.3, .7, q), -.35 + .5*k), look=(-.7 + .5*k, 0), bh=.035*smooth(.3, .6, q), mouth='smile', lean=0); act(ALEX, t, None, f, loc=DK + Vector((-.52, .25, 0)), yaw=.75, head=(0, 0, .25), look=(.6, 0), mouth='smile')
    shoot(DK + lerp((-.55, -3.05, 1.7), (-.2, -2.75, 1.68), ez(u)), DK + Vector((.28, .2, 1.5)), 36, 1.8, DK + Vector((.5, .1, 1.55)))
def s2c(u, t, q, f):
    s2a(0, t, q + 7, f); act(ALEX, t, None, f, loc=DK + Vector((-.5, 2.6, 0)), yaw=math.pi, mouth='flat'); act(MAYA, t, None, f, loc=DK + Vector((.5, 2.7, 0)), yaw=math.pi + .1, la=(.9, 0), mouth='flat'); shoot(DK + lerp((0, -5.2, 2.2), (0, 1.2, 8.5), ez(u)), DK + lerp((0, 30, 2), (0, 60, 2), u), 20)
    for c in CARS: c.scale = (0, 0, 0) if (c.location - CAM.location).length < 24 else (1, 1, 1)   # none in the lens
def s31(u, t, q, f):
    show('city', 'school'); ocean(.0022, .9, 1.4, mid=(.03, .17, .33), top=(.06, .32, .6)); lanes(t); p = Vector(PZ)
    for i, g in enumerate(KIDS): walk(g, (p.x + (-2.6, 1.9, -.6, 3.0, -1.7, .7, 2.5)[i], p.y - 7.5 + i*2.5 + 2.1*q, .35), math.pi, t + g.ph, 7.5, .6)
    shoot((p.x - .6 + .8*u, p.y - 12 + 3*u, 3.3 + .6*u), (p.x, SY - 2, 4.0), 27)
def s32(u, t, q, f):
    show('mall'); ocean(.004, .9, 0); HOLOF.rotation_euler = (0, 0, t); HOLOF.location.z = 9.5 + .3*math.sin(t*2); WHM.swim(MX + Vector((15 - 6*q, 18, 24)), .2, t)
    for i, g in enumerate(SHOP):
        up = i > 8; sd = 1 if i % 2 else -1; y = (-5 + i*3.1) if not up else -2 + (i - 9)*6; walk(g, MX + Vector(((sd*(1 + (i*1.7) % 4.2)) if not up else sd*7.4, y + sd*1.5*q, 4.6 if up else 0)), math.pi if sd > 0 else 0, t + g.ph, 6.5)
    shoot(MX + lerp((-1.4, -12.5, 2.3), (1.0, -8.2, 5.4), ez(u)), MX + lerp((0, 20, 5.4), (0, 20, 5.8), u), 20)
def s33(u, t, q, f):
    show('city'); ocean(.0017, .6, 1.5); lanes(t); T_, L = TUBES[4]; tr_ = TR[0]; tr_.parent = T_; tr_.location = (46 + 46*q, 0, -.4); R_ = T_.matrix_world if T_.matrix_world.translation.length > 1 else Matrix.Translation(T_.location) @ T_.rotation_euler.to_matrix().to_4x4()
    shoot(R_ @ lerp((L*.68, -30, 9), (L*.78, -24, 6), u), R_ @ lerp((L*.3, 2, 6), (L*.36, 2, 5), u), 24); WH2.swim(R_ @ Vector((40 - 12*q, 60, 42)), math.radians(140), t); swim_school(FISH, R_ @ Vector((70, 26, 14)), (-8, 4, 0), q)
def s34(u, t, q, f):
    show('city', 'homes'); ocean(.0015, 1.0, .4, low=(.2, .16, .1), mid=(.62, .42, .24), top=(.16, .42, .66)); lanes(t); p = Vector(PZ); aim_beams(HALO)
    for i, r in enumerate(SUNR): r.rotation_euler = (1.3 + .2*i + t*.25, .3*i + t*.3, 0)
    for i, g in enumerate(RES): walk(g, ((-2.5, 2.4, -2.2, 2.7, 2.3)[i], p.y - 14 + i*5 + (1.3 if i % 2 else -1.3)*q, .48), math.pi if i % 2 else 0, t + g.ph, 6)
    shoot((1.2 - 1.2*u, p.y - 27 + 4*u, 3.0 + 2.2*u), (0, -95, 33 + 6*u), 21)
def s35(u, t, q, f):
    show('farm'); ocean(.006, .55, 0); d = FX + Vector((.5*math.sin(t*1.6), 2.6 + 2.6*q, 3.1 + .12*math.sin(t*4))); DRONE.location = d; DRONE.rotation_euler = (.12, 0, .2*math.sin(t)); DB['a'] = tuple(d + Vector((0, 0, -.1))); DB['b'] = tuple(d + Vector((.9*math.sin(t*3), .4, -2.5))); FWH.swim(FX + Vector((34 - 9*q, 30, 17)), .15, t)
    for i, g in enumerate(FARMER): act(g, t, None, f, g.ph, loc=FX + Vector(((-1.1, 1.15, -.9)[i], (2.5, 8, 14)[i], 0)), yaw=(math.pi/2, -math.pi/2, math.pi/2)[i]*-1, ra=(1.2 + .3*math.sin(t*4 + i), .1), la=(1.1 + .3*math.cos(t*4 + i), .1), head=(.1, 0, 0))
    shoot(FX + lerp((0, -7.5, 2.2), (0, -3.6, 2.6), u), FX + lerp((0, 12, 3.0), (0, 14, 2.9), u), 21); aim_beams([DB])
def s36(u, t, q, f):
    show('city', 'dock'); ocean(.0015, .7, 1.7); lanes(t)
    for i, s in enumerate(SUB): s.location = DX + Vector(((-10, 24, 74)[i], (-34 + 11*q, 10 + 9*q, -60 + 8*q)[i], (0, 1, 10)[i])); s.rotation_euler = (0, 0, math.pi/2)
    swim_school(FISH, DX + Vector((-30, 0, 18)), (14, 5, 0), q); shoot(DX + lerp((-44, -80, 13), (-32, -66, 9), u), DX + Vector((12, 30, 9)), 28)
def room(t, f, sig=1, alert=0.0, hot=0.0, msg=False, mt=0.0, at=None, scr=0.0):
    show('station', 'cast'); water_(.012, (.002, .006, .012), (.004, .012, .024), (.004, .012, .024), .4); MAP.rotation_euler = (0, 0, t*.12); MAP.scale = (1.12,)*3; HBM['a'] = tuple(RX + Vector((0, 0, .46))); HBM['b'] = tuple(RX + Vector((0, 0, 1.75)))
    for b, p in BARS: q = .25 + .75*abs(math.sin(t*1.7 + p)*math.sin(t*.9 + p*2)); b.scale.z = q; b.location.z = -.6 + .25*q
    # lights pulse slowly and gently, never strobe
    fl = 1 - .05*hot*(.5 + .5*math.sin(t*7));  gain(HM, (.42 - .15*hot)*fl); gain(HU, .0 + .8*hot); gain(HL, .45 + .5*hot); MAPL.data.energy = 22*fl; MAPL.data.color = (.3 + .6*hot, .75 - .25*hot, 1 - .75*hot); ALERT.data.energy = 26*alert*(.6 + .4*math.sin(t*9)) + 60*hot
    a = t*.75; SIG.hide_render = not sig; p = Vector((.52*math.cos(a), .4*math.sin(a*1.3), -.4 + .03*math.sin(t*2))); p = p if at is None else Vector((at[0] + .22*math.sin(t*.9), at[1] + .08*math.cos(t*1.2), -.4)); p = Matrix.Rotation(-t*.12 if at else 0, 3, 'Z') @ p; SIG.location = p; SIG.scale = (1 + .35*math.sin(t*8),)*3
    for i, o in enumerate(PING): w = (t*.8 + i/3) % 1; o.hide_render = not sig; o.location = p; o.scale = (.3 + 2.6*w,)*3
    if BIGS: BIGS.hide_render = scr <= 0; BIGS.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = scr*fl
    for o in BIGE: o.hide_render = scr < .5
    gain(HC, 2.2*hot*fl)
    for i, o in enumerate(HCP): w = (t*.9 + i/5) % 1; o.location = (0, 0, -.95 + w*1.0)
    o = MSG
    for c in o.children_recursive: c.hide_render = not msg
    MSG.scale = (min(1, mt*6), 1, min(1, mt*9)) if msg else (1, 1, 1)
AP, MP = RX + Vector((-.68, 1.72, 0)), RX + Vector((.68, 1.72, 0))
def s4a(u, t, q, f):
    sp = smooth(1.0, 1.5, q); room(t, f, sig=q > .9); hold_tab(MAYA); wk = 1 - smooth(0, .75, q)
    act(ALEX, t, 'ALEX', f, loc=AP + Vector((-.9*wk, .8*wk, 0)), yaw=.1 - .5*wk, head=(.12 + .12*sp, 0, .25 - .1*sp), look=(.3*sp, -.7), bh=.03*sp, ll=.4*wk*math.sin(t*9), rl=-.4*wk*math.sin(t*9), la=(.3, .1), ra=(.2 + .3*sp, .1), lean=.1*sp)
    act(MAYA, t, 'MAYA', f, 1.4, loc=MP + Vector((.9*wk, .8*wk, 0)), yaw=-.2 + .5*wk - .35*smooth(2.5, 2.9, q), la=(.95, 0), ll=-.4*wk*math.sin(t*9), rl=.4*wk*math.sin(t*9), head=(.18 - .15*smooth(2.3, 2.7, q), 0, -.35*smooth(2.4, 2.8, q)), look=(-.6*smooth(2.4, 2.8, q), -.6 + .6*smooth(2.4, 2.8, q)))
    shoot(RX + lerp((.9, -4.6, 2.25), (.15, -3.1, 1.95), ez(u)), RX + lerp((0, .4, 1.28), (0, .6, 1.25), u), 28, 5, RX + Vector((0, 1.2, 1.4))); aim_beams([HBM])
def s4b(u, t, q, f):
    room(t, f, at=(.0, -.55)); hold_tab(MAYA); act(ALEX, t, 'ALEX', f, loc=AP + Vector((.1, .0, 0)), yaw=.15, lean=.1, head=(.2, 0, .1), look=(.35, -.8), bh=.02, brow=-.12, ra=(.5 + .9*smooth(.1, .6, q) + .08*math.sin(t*3), -.05), la=(.3, .1)); act(MAYA, t, None, f, 1.4, loc=MP + Vector((.1, 0, 0)), yaw=-.3, la=(.95, 0), head=(.2, 0, -.15*smooth(.2, .8, q)), look=(-.5, -.4))
    shoot(RX + lerp((.1, 3.75, 3.5), (.05, 3.0, 3.25), ez(u)), RX + lerp((0, .25, .95), (0, .0, .85), ez(u)), 27, 6, RX + Vector((0, -.2, .8))); aim_beams([HBM])
def s4c(u, t, q, f):
    room(t, f); hold_tab(MAYA, loc=(.16, -.06, .02)); k = smooth(1.2, 1.7, q); act(MAYA, t, 'MAYA', f, 1.4, loc=MP, yaw=-.1, la=(1.25, -.1), ra=(1.1 + .12*math.sin(t*11)*(1 - k), -.25), head=(.26*(1 - k), .0, -.3*k + .12*math.sin(q*7)*smooth(.2, .5, q)*(1 - smooth(1.0, 1.4, q))), look=(-.5*k, -.8*(1 - k)), brow=.18); act(ALEX, t, None, f, loc=AP, yaw=.5, head=(.1, 0, .15), look=(.5, -.2), brow=-.15)
    shoot(RX + lerp((.05, -1.7, 1.75), (.25, -1.25, 1.68), ez(u)), MP + Vector((-.18, 0, 1.42)), 33, 2.0, MP + Vector((0, -.2, 1.5))); aim_beams([HBM])
def s4d(u, t, q, f):
    k = smooth(2.1, 2.9, q); room(t, f, alert=smooth(.6, 1.4, q), at=(.0, -.5)); hold_tab(MAYA); w = smooth(.1, .6, q)
    act(ALEX, t, 'ALEX', f, loc=AP + Vector((.2, -.1, 0)), yaw=.2, lean=.1, head=(.16, 0, .08), look=(.3, -.8), brow=-.25, bh=.035, la=(.3, .1), ra=(.9*w, .0)); act(MAYA, t, None, f, 1.4, loc=MP + Vector((-.2, -.1, 0)), yaw=-.2, lean=.1*w, la=(.8, 0), head=(.18*w, 0, -.05), look=(-.3*w, -.8*w), brow=-.3*w, bh=.04*w, mouth='open' if k > .5 else 'flat')
    shoot(RX + lerp((-.2, -2.7, 2.05), (0, -1.95, 1.85), ez(u)), RX + lerp((0, .6, 1.2), (0, .6, 1.12), u), 29, 6, RX + Vector((0, .9, 1.2))); aim_beams([HBM])
def s5p(u, t, q, f):
    show('city', 'hole'); ocean(.0012, .8, 2.2); lanes(t); trains(t); e = u**1.7; WH2.swim(HO + Vector((-120 + 20*q, 150, 120)), .2, t); swim_school(FISH, HO + Vector((-40, 60, 60)), (14, 6, 2), q)
    shoot(HO + lerp((26, -150, 150), (1, -3, 14), e), HO + lerp((-20, 60, 24), (0, 0, 0), min(1, e*1.9)), 20, shake=.5*u, t=t); aim_beams(HOB)
def s5a(u, t, q, f):
    show('shaft'); water_(.0055, (.5, .19, .04) if u > .5 else (.01, .05, .11), (.03, .04, .06), (.02, .08, .15), .8); e = u*u*(1.6 - .6*u); z = -8 - 880*e; c = Vector((3.2*math.sin(z*.011), 3.2*math.cos(z*.014), z)); SHL.location = SX + c + Vector((0, 0, 7)); SHL.data.energy = 60000; shoot(SX + c, SX + c + Vector((4*math.sin(t*1.3), 4*math.cos(t*1.1), -34)), 17, shake=.06 + .1*u, t=t, roll=.9*u); aim_beams(SHB)
def sea(q):   # big animals swim between the towers
    UWH.swim((230 - 26*q, -330 - 6*q, 470 + 4*q), .2, q + 3, -.03); UW2.swim((-330 + 24*q, -420, 560), math.pi - .25, q); swim_school(UFI, (-150, -560, 330), (17, 6, 1), q)
UC = dict(low=(.07, .02, .05), mid=(.34, .1, .09), top=(.06, .02, .1))
def s5b(u, t, q, f):
    show('under'); water_(.00125, **UC, amb=.6); e = ez(u); shoot(lerp((60, -960, 715), (-40, -790, 360), e), lerp((0, -380, 110), (0, 0, 290), e), 19); bpy.context.view_layer.update(); under_move(t); sea(q); aim_beams(UB)
def s5c(u, t, q, f):
    show('under'); water_(.0011, **UC, amb=.65); k = smooth(.4, 1.6, q); e = ez(u); CORE.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.5 + 2.5*k; shoot(lerp((-360, -690, 150), (180, -1180, 330), e), lerp((0, 0, 300), (0, 60, 340), e), 20); bpy.context.view_layer.update(); under_move(t); sea(q + 4); aim_beams(UB)
def s6a(u, t, q, f):
    h = smooth(.35, .8, q); m = q > 1.0; room(t, f, hot=h*(1 if q > .6 or int(t*18) % 2 else .3), alert=.3, msg=m, mt=q - 1.0, scr=.16*h); hold_tab(MAYA); act(ALEX, t, None, f, loc=AP + Vector((-.1, .1, 0)), yaw=.15, head=(.1 - .2*h, 0, .05), look=(.2, -.5 + .7*m), bh=.05*h, brow=-.3*h, mouth='open' if h > .5 else 'flat', lean=-.06*h, la=(.3 + .3*h, .2), ra=(.3 + .3*h, .2)); act(MAYA, t, None, f, 1.4, loc=MP + Vector((.1, .1, 0)), yaw=-.15, la=(.8, 0), head=(.1 - .2*h, 0, -.05), look=(-.2, -.5 + .7*m), bh=.05*h, brow=-.3*h, lean=-.06*h)
    shoot(RX + lerp((0, -3.5, 1.5), (0, -3.0, 1.62), ez(u)), RX + lerp((0, .4, 1.25), (0, .4, 1.5), ez(min(1, u*1.6))), 27, 4.0, RX + Vector((0, .3, 1.5)), shake=.012*h*(1 - smooth(1.0, 1.8, q)), t=t); aim_beams([HBM])
def s6b(u, t, q, f):
    room(t, f, hot=1, scr=1.1); hold_tab(MAYA); k = smooth(.0, 1.0, q); act(ALEX, t, 'ALEX', f, loc=AP, yaw=.1 + .35*k, head=(0, 0, .1 + .4*k), look=(.1 + .7*k, .1), bh=.04, brow=-.3, la=(.3, .12), ra=(.3 + .5*smooth(.3, .8, q), .2)); act(MAYA, t, None, f, 1.4, loc=MP, yaw=-.05, la=(.8, 0), head=(-.02, 0, 0), look=(-.1, .2), bh=.05, brow=-.3, mouth='open')
    shoot(RX + lerp((-.15, -1.0, 1.55), (-.25, -.75, 1.56), ez(u)), AP + lerp((.3, 0, 1.45), (.22, 0, 1.46), u), 30, 2.0, AP + Vector((0, -.2, 1.5))); aim_beams([HBM])
def s6c(u, t, q, f):
    room(t, f, hot=1, scr=1.1); hold_tab(MAYA); k = smooth(.1, .8, q); act(MAYA, t, 'MAYA', f, 1.4, loc=MP, yaw=-.05 - .2*k, la=(.8, 0), ra=(.3, .1), head=(0, 0, -.25*k + .2*smooth(1.5, 2.2, q)), look=(-.5*k + .3*smooth(1.5, 2.2, q), .1), bh=.05, brow=-.35); act(ALEX, t, None, f, loc=AP + Vector((.1, .1, 0)), yaw=.9, head=(0, 0, .3), look=(.5, 0), bh=.04, brow=-.3)
    shoot(RX + lerp((.35, -1.15, 1.52), (.55, -.35, 1.5), u**1.3), MP + lerp((-.1, 0, 1.44), (0, 0, 1.47), u), 32, 1.9, MP + Vector((0, -.2, 1.5))); aim_beams([HBM])
def end(u, t, q, f): s5c(.75 + .25*u, t, 3 + q, f)
FN = dict(s1=s1, s2a=s2a, s2b=s2b, s2c=s2c, s31=s31, s32=s32, s33=s33, s34=s34, s35=s35, s36=s36, s4a=s4a, s4b=s4b, s4c=s4c, s4d=s4d, s5p=s5p, s5a=s5a, s5b=s5b, s5c=s5c, s6a=s6a, s6b=s6b, s6c=s6c, end=end); WET = ('s1', 's33', 's36', 's5p')
def span(n): i = next(k for k, s in enumerate(SHOTS) if s['shot'] == n); return SHOTS[i]['start'], (SHOTS[i+1]['start'] if i + 1 < len(SHOTS) else TOTAL/FPS)
def state(f):
    t = f/FPS; s = [x for x in SHOTS if x['start'] <= t + 1e-6][-1]['shot']; a, b = span(s); FN[s]((t - a)/(b - a), t, t - a, f); aim_beams(RAYS)
    for o in TF: o.hide_render = (o.location - CAM.location).length < 34   # city traffic never fills the lens
    for o, *_ in SPK: o.hide_render = s not in WET
    if s in WET: drift(SPK, t)
os.makedirs('frames', exist_ok=True)
if ARGS[0] == 'stills':
    todo = [int((span(a.split(':')[0])[0] + (span(a.split(':')[0])[1] - span(a.split(':')[0])[0])*float(a.split(':')[1]))*FPS) for a in ARGS[1].split(',')]; S.render.resolution_percentage = int(ARGS[2]); S.render.resolution_x, S.render.resolution_y = map(int, os.environ.get('SIZE', '1080x1920').split('x')); cy.samples = int(ARGS[3]) if len(ARGS) > 3 else 14
else:
    only = os.environ.get('ONLY', '').split(','); every = [f for f in range(TOTAL) if only == [''] or [x for x in SHOTS if x['start'] <= f/FPS + 1e-6][-1]['shot'] in only]   # ONLY=s6a,s6b redoes just those shots
    todo = every[int(ARGS[0])::int(ARGS[1])]; S.render.resolution_percentage = int(os.environ.get('PCT', 100)); cy.samples = int(os.environ.get('SPP', 22))
for f in todo:
    a = time.time(); state(f); S.frame_set(1); S.render.filepath = os.path.join(HERE, 'frames', '%05d.jpg' % f); bpy.ops.render.render(write_still=True); print('frame', f, round(time.time() - a, 1), 's', flush=True)
