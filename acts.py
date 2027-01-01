# what happens in every shot; door wall at y=3, everyone faces -y at yaw 0
H_ = (0, 9.0, 0)
def doors(a, j=0.0): DL_.rotation_euler = (0, 0, a + j); DR_.rotation_euler = (0, 0, -a - j)
def dust(t, c, r, k):
    for o, (x, p, q) in zip(DUST, DSD): u = (t*.55 + p) % 1; o.hide_render = k <= 0; o.location = (c[0] + x*r*(.5 + u), c[1] + (q - .8)*r*.6, c[2] + u*1.3*q); o.scale = ((.25 + .9*u)*q*k*(1 - u)**.4,)*3
def embers(t, on=True):
    for o, (x, y_, p, v) in zip(EMB, ESD): o.hide_render = not on; o.location = (x + .3*math.sin(t + p*9), y_, .2 + ((p*6 + t*v*5) % 5))
def pop_(s, a, d=.22): u = max(0, min(1, (s - a)/d)); return 1 + 2.2*(u - 1)**3 + 1.2*(u - 1)**2 if u > 0 else 0.0
def state(f):
    t, shot, u, s = shot_at(f); sn = math.sin; E = ENV[f] if f < len(ENV) else 0; bl = .03 if f % 83 < 3 else 1.0; sh = 0.0; fs = 5.6
    for g in GUYS: g.show(False)
    for e in PROPS: e.parent = None
    for e in PROPS + (CLAW,): vis(e, False)
    for o in DRG + DUST + [SKYR]: o.hide_render = True
    sets('hall'); doors(0); embers(t); ruin = shot in ('walk', 'face', 'sit', 'lock', 'told', 'friend', 'end'); mad = shot in ('eye', 'run', 'midnight')
    for o in [WALLF, CTOP] + CHB + CEIL + CHN.children_recursive[:]: o.hide_render = ruin
    for o in [ARCH] + VO: o.hide_render = ruin and shot != 'told'
    for o in DL_.children_recursive + DR_.children_recursive: o.hide_render = ruin and shot != 'told'
    for o in RUB: o.hide_render = not ruin
    for i, (l, o) in enumerate(zip(TL, TF)): l.data.energy = (150 + 26*sn(t*13 + i*2) + 18*sn(t*23 + i)) * (.25 if ruin else .55 if mad else 1); o.hide_render = ruin and i < 2
    if ruin: TL[0].data.energy = TL[1].data.energy = 0
    L_moon.data.energy = 60 if ruin else 620; L_key.data.energy = 190 if not mad else 70; L_ch.data.energy = 0 if ruin or mad else 130; L_in.data.energy = 0 if ruin else 160 if not mad else 420; L_sun.data.energy = 4.2 if ruin else 0; L_fill.data.energy = 420 if ruin else 0
    sky((.16, .22, .62), (.95, .45, .3), (1, .68, .36), .8) if ruin else sky((.012, .016, .06), (.03, .03, .09), (.03, .025, .06), .7)
    asleep = dict(eyes=0, mouth='flat', head=(.28 + .04*sn(t*1.8), 0, .16), la=(.35, .05), ra=(.35, .05), ll=1.5, rl=1.5, drop=.12)
    if shot == 'fired':
        place(CHAIR, (.72, .95, 0)); k = pop_(s, .5); wake = s > .62
        LEO.put((.72, .92, 0), -.25, **(asleep if not wake else dict(eyes=1.25, pup=.7, bh=.05, brow=-.35, mouth='open', la=(1.05*k, 1.25*k), ra=(1.0*k, 1.25*k), ll=1.5, rl=1.5, drop=.12 - .1*k, look=(-1, 0), head=(-.15, 0, -.5))))
        KING.put((-.62, .35, 0), .75 - .1*sn(t*3), lean=.16 + .05*sn(t*17), ra=(1.5 + .12*sn(t*14), .1), la=(.5, .5), brow=.55, mouth='open', talk=.7 + .3*abs(sn(t*11)), head=(.1, 0, .25 + .06*sn(t*19)), look=(.6, 0)); hold(HELM, KING, 'l', (0, -.1, -.1), (.3, 0, 0), .0001)
        q = smooth(0, 2.2, s); shoot(zoomto((.0, -3.1, 1.1), (.1, -2.6, 1.15), q), (.04, .7, 1.25), 40, fs, .008*(s < 1.5), t)
    elif shot == 'door':
        place(CHAIR, (1.45, 1.7, 0)); LEO.put((1.45, 1.67, 0), -.2, **asleep); doors(0, .012*sn(t*40)*max(0, sn(s*3))); q = smooth(0, 2.4, s); shoot(zoomto((-.5, -6.6, .75), (-.2, -4.4, .9), q), zoomto((0, 3, 2.5), (0, 3, 2.3), q), 30, 8, 0, t)
    elif shot == 'night':
        doors(.56*smooth(.2, 1.3, s), .01*sn(t*33)*(s > 1.4)); dragon(t, H_, (-.56, -2.6, 1.72), (0, 0, .02*sn(t)), jaw=.1, slit=3.4, dil=.5, lid=max(0, 1 - s*1.0) if s < 2 else 0, glow=3.4); L_in.data.energy = 70
        place(CHAIR, (1.75, 1.7, 0)); LEO.put((1.75, 1.67, 0), -.2, **{**asleep, 'eyes': 0 if s < 2 else 1.1, 'look': (-1, .4)}); q = smooth(0, 3.5, s); shoot(zoomto((.15, -3.4, 1.1), (.05, -1.2, 1.35), q), zoomto((.3, 3, 1.7), (.05, 3, 1.9), q), 36, 5, .004*(s > 1.5), t)
    elif shot == 'feed':
        doors(.75); k = smooth(.7, 1.5, s); g_ = smooth(1.5, 2.3, s); by = 1.0 + .25*k + 1.5*g_; place(BOWL, (-.15, by, .01), (0, 0, 0), 1.15)
        vis(CLAW, True); CLAW.location = (-.15, 3.0 - .95*k + .95*g_*1.55, .02 + .1*sn(k*3.14)); CLAW.rotation_euler = (.1*sn(t*3), 0, .05*sn(t*2)); dragon(t, H_, (.1, -2.4, 2.3), (.3, 0, .06*sn(t)), jaw=.15, slit=1.5, dil=.62, lid=.1, glow=2.0); L_in.data.energy = 60
        LEO.put((-1.25, .75, 0), -1.0 + .0, lean=.12, la=(1.0 - .5*k, .1), ra=(.5, .1), drop=0, eyes=bl, mouth='smile', bh=.02, head=(.05, 0, -.4), look=(.8, .2)); shoot(zoomto((1.1, -2.7, 1.25), (.75, -2.2, 1.15), u), (-.25, 1.9, 1.05), 36, 5, 0, t)
    elif shot == 'closet':
        KING.put((-.1, .3, 0), .05, lean=.1 + .05*E, ra=(1.9 + .25*sn(t*15), .2) if s > 1.6 else (1.1, .9), la=(.9 + .2*sn(t*9), .9), brow=.6, talk=E, head=(-.05 + .1*E, 0, .07*sn(t*13)), eyes=1.1 if bl == 1 else bl, pup=.8); shoot(zoomto((.25, -2.0, 1.15), (.1, -1.45, 1.3), u), (-.1, .3, 1.4), 40, 4, .006*E, t)
    elif shot == 'strip':
        n_ = 0 if s < 1.0 else 1 if s < 1.85 else 2; LEO.put((.62, .5, 0), .35, eyes=bl, brow=-.4, mouth='frown' if s < 2 else 'open', bh=.02, look=(-.9, 0), ra=(.35, .1), la=(.1, .1), head=(.08, 0, -.45), talk=None if s < 2 else .4)
        j = pop_(s, (0.25, 1.0, 1.85)[n_], .2); KING.put((-.72, .45, 0), .55, ra=(1.9*j, .15), la=(.9, .25), brow=.5, mouth='flat', eyes=bl, head=(0, 0, .2), look=(.8, 0)); hold((SWORD, HELM, SPOON)[n_], KING, 'r', (0, -.02, -.08), (math.pi + .2, 0, 0) if n_ != 1 else (math.pi, 0, 0), 1.0 if n_ < 2 else 1.25)
        if n_ >= 1: hold(SWORD, KING, 'l', (0, -.05, 0), (1.9, 0, 0))
        shoot((-.05, -2.75, 1.2), (-.05, .5, 1.35), 38 + 5*n_, 5, 0, t)
    elif shot == 'brock':
        d_ = max(0, 1 - s/.75); z_ = 5*d_*d_ if s < .75 else .1*abs(sn((s - .75)*9))*math.exp(-5*(s - .75)); im = math.exp(-4*max(0, s - .75))*(s > .75); k = smooth(1.5, 2.0, s)
        BRO.put((.1, .6, z_), .0, la=(.25 + .5*im, .35 + .5*k), ra=(1.2*k, .35 + .7*k), ll=.1, drop=.16*im, brow=.4, mouth='smile', eyes=bl if s < 2.8 else .3, head=(-.1*k, 0, .1*sn(t*2)))
        KING.put((-1.55, .9, 0), .45, la=(2.4 + .3*sn(t*12), .5), ra=(2.4 + .3*sn(t*12 + 1), .5), mouth='open', talk=.8, brow=-.2, bh=.04, eyes=1.1, look=(.8, .4), head=(-.1, 0, .2)) if s > .9 else None
        dust(s, (.1, .4, 0), 1.2, .8*im*1.2); shoot(zoomto((.5, -3.1, .55), (.3, -2.7, .7), u), (-.15, .6, 1.5), 32, 6, .05*im, t)
    elif shot == 'tip':
        LEO.put((-.72, .3, 0), .75, eyes=bl, mouth='open', talk=E, brow=-.1, bh=.03, ra=(.3, .1), la=(1.5, .1), head=(-.22, 0, .1), look=(.7, .6)); hold(BOWL, LEO, 'l', (.1, -.05, -.02), (1.5, 0, 0), .8)
        BRO.put((.72, .6, 0), -.5, la=(.2, .35), ra=(.2, .3), brow=.15, mouth='flat', eyes=.6 if bl == 1 else bl, head=(.22, 0, -.25), look=(-.9, -.5)); shoot(zoomto((-.1, -3.3, 1.2), (-.1, -2.9, 1.3), u), (.02, .5, 1.35), 38, 5, 0, t)
    elif shot == 'drank':
        k = smooth(.15, .6, s); dn = s > 1.5; BRO.put((0, .6, 0), .1, la=(1.95*k if not dn else 1.0, -.28*k), ra=(1.95*k if not dn else .5, -.28*k if not dn else .2), head=(-.45*k if not dn else 0, 0, 0), eyes=0 if not dn else 1, mouth='open' if not dn else 'smile', brow=0, bh=.03, talk=.6 if not dn else None)
        place(BOWL, (0, -.18, 1.93 + .03*sn(t*20)) if not dn else (.5, -.1, 1.15), (.95*k if not dn else 0, 0, 0), 1.0); shoot((.35, -2.5, 1.35), (0, .5, 1.75), 42, 5, 0, t)
    elif shot == 'midnight':
        b = max(0, sn((s - .8)*9))*(s > .8); doors(.03*b, .02*sn(t*50)*b); BRO.put((.95, 1.3, 0), .1, la=(.2, .3), ra=(.2, .3), head=(0, 0, 1.1*smooth(1.0, 1.35, s)), look=(-1 if s > .95 else 0, .3), eyes=1.2, pup=.75, brow=-.45, bh=.03, mouth='flat'); dust(s, (0, 2.6, 1.5), 1.5, .35*b); shoot(zoomto((-.5, -3.2, .8), (-.2, -2.3, 1.1), u), (.25, 2, 1.9), 32, 6, .03*b, t)
    elif shot == 'eye':
        a = smooth(0, .9, s); doors(.1 + 1.25*a); dragon(t, H_, (0, -5.1 - .9*a, 2.15), (.1, 0, .04*sn(t*2)), jaw=.12 + .4*smooth(.8, 1.3, s), slit=3.6, dil=.42, glow=2.6); L_in.data.energy = 300; L_ch.data.energy = 190
        BRO.put((1.0, -.1, 0), math.pi - .35, la=(.3, .4), ra=(.3, .4), head=(-.35, 0, 0)); shoot(zoomto((-.7, -4.1, .8), (-.6, -3.3, .85), u), (.15, 2.6, 2.05), 33, 8, .02*a, t)
    elif shot == 'run':
        y_ = 1.2 - 1.7*s; q = s*17; doors(1.45); L_key.data.energy = 220; L_ch.data.energy = 260; dragon(t, H_, (.55 + .15*sn(t*3), -6.3 - 1.5*s, 2.65 + .1*sn(t*6)), (-.05, 0, .12*sn(t*4)), jaw=.75, slit=3.8, dil=.35, glow=2.4)
        BRO.put((-.55 + .1*sn(q*.5), y_ - .9, .1*abs(sn(q))), .12*sn(q), la=(2.85 + .2*sn(q), .8), ra=(2.85 - .2*sn(q), .8), ll=.9*sn(q), rl=-.9*sn(q), mouth='open', talk=1.0, eyes=1.35, pup=.5, brow=-.7, bh=.05, lean=.12); dust(s, (0, y_ + .5, 0), .8, .5); shoot((.35, y_ - 4.1, .65), (.05, y_ + .2, 1.75), 32, 8, .03, t)
    elif shot == 'roof':
        sets('castle'); embers(t, False); sky((.2, .1, .34), (.95, .3, .16), (1, .55, .16), 1.25); w_ = .5 + .5*sn(t*6); dragon(t, (CX + .5, 2.3, 4.0), (-1.5 + .4*sn(t), -2.6, 4.9), (-.25, 0, -.35), jaw=.15 + .55*smooth(.2, .6, s), wing=.45*w_ + .1, sc=.98, glow=2); SKYR.hide_render = False; SKYR.location = (CX - 1.2 + 3.2*s, 1, 9.5 + 3*s - 2.3*s*s); SKYR.rotation_euler = (s*2.4, s*1.6, 0)
        for o in TAIL: o.hide_render = True
        shoot(zoomto((CX - 2.6, -14, 1.2), (CX - 1.8, -11.4, 1.5), u), (CX, 1, 5.5), 29, 11, .02*(s > .3), t)
    elif shot in ('beg', 'price', 'spoon'):
        sets('cottage'); embers(t, False); sky((.16, .34, .85), (.6, .68, .85), (1, .8, .58), .8); CDH.rotation_euler = (0, 0, 1.5 if shot != 'beg' else 1.5*smooth(.2, .6, s))
        if shot == 'beg':
            k = smooth(1.15, 1.45, s); KPJ.put((HX - .55, -.75, -.36*k), 2.3 - .9*0, lean=.1*k, la=(.2 + 1.4*k, -.2*k), ra=(.2 + 1.4*k, -.2*k), rl=-1.5*k, ll=-1.5*k, brow=-.5, mouth='open', talk=.5, eyes=1.1, head=(-.3*k, 0, 0)); LEO.put((HX + .25, .45, .05), -.25, eyes=.55 if bl == 1 else bl, mouth='flat', la=(.1, .08), ra=(.1, .08), head=(.1, 0, -.2), look=(-.8, -.5)) if s > .35 else None; shoot(zoomto((HX + 1.5, -3.9, 1.05), (HX + 1.2, -3.5, 1.1), u), (HX - .2, .2, 1.25), 33, 7, 0, t)
        elif shot == 'price':
            KPJ.put((HX - .1, -.5, -.36), .1 + .06*sn(t*9), lean=.12, la=(1.5 + .15*sn(t*16), -.25), ra=(1.5 + .15*sn(t*16), -.25), ll=-1.5, rl=-1.5, brow=-.7, bh=.04, talk=E, eyes=1.25, head=(-.25 - .06*E, 0, .05*sn(t*12)), look=(0, .5)); shoot(zoomto((HX + .2, -2.9, 1.25), (HX + .1, -2.5, 1.2), u), (HX - .1, -.5, 1.0), 42, 5, 0, t)
        else:
            k = pop_(s, .7); LEO.put((HX, .1, .03), 0, eyes=bl, mouth='open' if E > .25 else 'smile', talk=E if E > .25 else None, brow=.3, ra=(.1, .1), la=(1.55*k, .1), head=(0, 0, .05)); shoot(zoomto((HX + .1, -2.6, 1.35), (HX + .05, -1.75, 1.55), u), (HX, .1, 1.45), 42, 4, 0, t)
    elif shot == 'walk':
        q = s*7; y_ = -4.6 + .95*s; LEO.put((0, y_, .03*abs(sn(q))), math.pi, la=(1.45, .05), ra=(1.2, .1), ll=.45*sn(q), rl=-.45*sn(q), head=(-.15, 0, 0)); hold(BOWL, LEO, 'l', (.12, -.08, 0), (1.45, 0, 0), .9); hold(SPOON, LEO, 'r', (0, 0, 0), (2.7, 0, 0), 1.2)
        dragon(t, (0, 7.5, 0), (-.2, -2.6, 5.2), (.3, 0, .1*sn(t)), jaw=.12, slit=3.6, dil=.4, wing=.5, glow=1.3); shoot(zoomto((.9, y_ - 3.1, .85), (.7, y_ - 2.9, .9), u), (0, 3, 2.9), 27, 9, 0, t)
    elif shot == 'face':
        if u < .5: dragon(t, (0, 7.5, 0), (0, -4.6, 2.6), (.12, 0, .03*sn(t)), jaw=.05, slit=3.6, dil=.4, lid=.12, glow=1.2); shoot(zoomto((.15, -2.0, 1.9), (.1, -1.2, 2.1), u*2), (0, 2.6, 2.65), 40, 6, 0, t)
        else: LEO.put((0, -1.5, 0), 0, eyes=bl, mouth='flat', brow=.1, look=(0, .7), head=(-.12, 0, 0), la=(1.05, -.1)); hold(BOWL, LEO, 'l', (-.2, -.1, 0), (1.05, 0, 0), .8); shoot(zoomto((.15, -4.1, 1.35), (.1, -3.5, 1.45), u*2 - 1), (0, -1.5, 1.45), 42, 4, 0, t)
    elif shot == 'sit':
        k = smooth(.3, .65, s); im = math.exp(-5*max(0, s - .6))*(s > .6); dragon(t, (0, 6.4, -.35*k), (-.1, -2.7, 4.5 - .5*k + .12*sn(t*5)), (.22, .32*smooth(1.1, 1.6, s), .05), jaw=.3 + .1*sn(t*11), slit=3.4 - 2.4*k, dil=.42 + .3*k, sit=k, wag=1.0*k, wing=.1, glow=.9); dust(s, (0, 4, 0), 2.6, 1.1*im)
        LEO.put((-1.1, .3, 0), math.pi - .25, la=(1.3, .1), ra=(.2, .1), head=(-.3, 0, 0)); hold(BOWL, LEO, 'l', (.1, -.08, 0), (1.3, 0, 0), .9); shoot(zoomto((1.0, -5.2, 1.0), (.8, -4.6, 1.1), u), (0, 4, 2.5), 28, 9, .06*im, t)
    elif shot == 'lock':
        KPJ.put((-.5, -.8, 0), .05, la=(.8 + .2*sn(t*9), .9), ra=(1.7 + .3*E, .35), talk=E, brow=.35, head=(-.12*E, 0, .05*sn(t*10)), eyes=bl, lean=-.06); dragon(t, (.9, 6.4, -.3), (.1, -2.9, 3.6), (.3, -.15, -.1), jaw=.06, slit=1.3, dil=.66, sit=1, glow=.8); shoot(zoomto((.15, -3.9, 1.1), (.0, -3.3, 1.25), u), (-.1, 0, 1.6), 33, 6, 0, t)
    elif shot == 'told':
        k = smooth(1.1, 2.6, s); doors(.15 + 1.2*k); DL_.location.y = DR_.location.y = 3; LEO.put((.55, .4, 0), .25, eyes=bl, mouth='open', talk=E, brow=.1, ra=(1.5*smooth(1, 1.4, s), .7), la=(.1, .08), head=(0, 0, -.1), look=(-.6, 0)); KPJ.put((-.85, .3, 0), .25 + 2.2*0, eyes=1.25, pup=.7, brow=-.5, bh=.05, mouth='flat' if s < 1.6 else 'open', talk=None if s < 1.6 else .6, head=(0, 0, .9*(s > 1.3)), look=(.8, 0)); shoot(zoomto((-.1, -3.2, 1.25), (-.1, -2.8, 1.3), u), (-.1, .5, 1.45), 36, 7, 0, t)
    elif shot == 'friend':
        n_ = .07*sn(t*3.4); dragon(t, (1.0, 6.5, -.3), (.05, -5.6, 1.25 + n_*.5), (.05, .16 + n_, .2), jaw=.05, slit=1.0, dil=.72, lid=.35 + .12*sn(t*2), sit=1, wag=1, glow=.8); LEO.put((-1.05, .15, 0), -.3, eyes=0, mouth='smile', bh=.04, la=(1.25, .55), ra=(.4, .1), head=(0, .18 + n_, -.15), roll=.08); shoot(zoomto((-.25, -4.6, 1.2), (-.25, -4.0, 1.25), u), (-.3, .6, 1.45), 36, 7, 0, t)
    else:
        k = smooth(1.2, 2.2, s); place(BOWL, (1.3, -1.1, 0), sc=1.0); SP_.scale = (1, 1, 1); KPJ.put((-.35, -1.0, 0), .05, eyes=1.0 + .35*k, pup=1 - .5*k, brow=-.2 - .6*k, bh=.03 + .03*k, mouth='flat' if s < 1.5 else 'frown', look=(.9*sn(t*5)*k, .3), la=(.1 + .9*k, -.1*k), ra=(.1 + .9*k, -.1*k), head=(0, 0, .04*sn(t*38)*k), drop=.02*k)
        LEO.put((1.3, -.3, 0), -.2, eyes=bl, mouth='open' if E > .3 else 'smile', talk=E if E > .3 else None, la=(1.5*(s > 2.6), .1), ra=(.1, .1), head=(0, 0, -.35), look=(-.8, .2)); dragon(t, (-.4, 6.6, -.2), (.1, -4.7 - .7*k, 4.3 - 1.05*k), (.35 + .1*k, .08, .05), jaw=.1 + .4*smooth(2.0, 3.2, s), slit=1.2 + 2.4*k, dil=.68 - .27*k, sit=1, glow=1.0 + k); shoot(zoomto((.3, -4.9, .95), (.0, -4.1, 1.05), u), (.05, 0, 1.95), 31, 8, 0, t)
    shutil_burn(t)
def shutil_burn(t):
    for i, (x, y_, z) in enumerate(TPOS): TF[i].location = (x, y_ - .02, z + .02)
    burn(t, 1.6)
    for o in TF: o.hide_render = o.hide_render or HALL.hide_render
