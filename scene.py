import numpy as np
exec(open('common.py', encoding='utf8').read()); S.render.film_transparent = False
S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'; cy.samples = 10; cy.max_bounces = 3
sky((.001, .002, .007), (.002, .004, .014), (.001, .002, .006), 1)
for o in S.objects:
    if o.type == 'LIGHT': o.hide_render = True
ME_ = [o for o in MAN if o.type == 'MESH' and not any(k in (o.name + ' '.join(m.name for m in o.data.materials if m)).lower() for k in ('teeth', 'lash', 'tongue'))]
for o in MAN: o.hide_render = True
R = np.random.default_rng(4); body(0); bpy.context.view_layer.update()
def grab():
    dg = bpy.context.evaluated_depsgraph_get(); out = []
    for o in ME_:
        e = o.evaluated_get(dg); m = e.to_mesh(); c = np.empty(len(m.vertices)*3, np.float32); m.vertices.foreach_get('co', c); M = np.array(e.matrix_world); out.append(c.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]); e.to_mesh_clear()
    return np.concatenate(out)
tr, off = [], 0
for o in ME_:
    dg = bpy.context.evaluated_depsgraph_get(); m = o.evaluated_get(dg).to_mesh(); m.calc_loop_triangles(); t_ = np.empty(len(m.loop_triangles)*3, np.int32); m.loop_triangles.foreach_get('vertices', t_); tr.append(t_.reshape(-1, 3) + off); off += len(m.vertices)
TRI = np.concatenate(tr); P0 = grab()
for o in ME_: q_ = np.array([o.matrix_world @ v.co for v in o.data.vertices]); print('PART', o.name, [m.name for m in o.data.materials if m], q_.min(0).round(3), q_.max(0).round(3))
print('BONES', [(b.name, [round(x, 3) for x in bhead(b.name)]) for b in ARM.data.bones if any(k in b.name.lower() for k in ('head', 'eye', 'neck'))], 'TOP', P0[:, 2].max())
top_ = P0[P0[:, 2] > HEADZ + .05]; HMID = (top_.min(0) + top_.max(0))/2; ZT = P0[:, 2].max(); print('HEAD', top_.min(0), top_.max(0))
def pick(mask_fn, n):
    a, b, c = (P0[TRI[:, i]] for i in range(3)); ar = np.linalg.norm(np.cross(b - a, c - a), axis=1)*mask_fn((a + b + c)/3); i = R.choice(len(TRI), n, p=ar/ar.sum()); u, v = np.sqrt(R.random(n)), R.random(n); return TRI[i], np.stack([1 - u, u*(1 - v), u*v], 1)
NECK = HEADZ + .0; t1, w1 = pick(lambda c: c[:, 2] < NECK + .04, 17000); t2, w2 = pick(lambda c: c[:, 2] >= NECK, 15000); TT, WW = np.concatenate([t1, t2]), np.concatenate([w1, w2]); NB = len(TT); ISH = np.arange(NB) >= 17000
# one cloud holds everything: body, organs, effects
N = NB + 26000; cm = bpy.data.meshes.new('cloud'); cm.from_pydata([(0, 0, 0)]*N, [], []); cm.attributes.new('col', 'FLOAT_COLOR', 'POINT'); cm.attributes.new('rad', 'FLOAT', 'POINT'); CO = link(bpy.data.objects.new('cloud', cm))
pm = bpy.data.materials.new('pt'); pm.use_nodes = True; nt_ = pm.node_tree; nt_.nodes.clear(); at = nt_.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'col'; em = nt_.nodes.new('ShaderNodeEmission'); ot = nt_.nodes.new('ShaderNodeOutputMaterial'); nt_.links.new(at.outputs['Color'], em.inputs['Color']); nt_.links.new(em.outputs[0], ot.inputs['Surface']); cm.materials.append(pm)
try: pm.cycles.emission_sampling = 'NONE'
except Exception: pass
ng = bpy.data.node_groups.new('pts', 'GeometryNodeTree'); ng.interface.new_socket('g', in_out='INPUT', socket_type='NodeSocketGeometry'); ng.interface.new_socket('g', in_out='OUTPUT', socket_type='NodeSocketGeometry'); gi, go = ng.nodes.new('NodeGroupInput'), ng.nodes.new('NodeGroupOutput'); mp = ng.nodes.new('GeometryNodeMeshToPoints'); na = ng.nodes.new('GeometryNodeInputNamedAttribute'); na.data_type = 'FLOAT'; na.inputs['Name'].default_value = 'rad'; sm = ng.nodes.new('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value = pm
ng.links.new(gi.outputs[0], mp.inputs['Mesh']); ng.links.new(next(o for o in na.outputs if o.enabled), mp.inputs['Radius']); ng.links.new(mp.outputs[0], sm.inputs[0]); ng.links.new(sm.outputs[0], go.inputs[0]); CO.modifiers.new('p', 'NODES').node_group = ng
LIE = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float); BEDH = .62
BR = R.normal(size=(6000, 3)); BR /= np.linalg.norm(BR, axis=1)[:, None]; fold = np.sin(BR[:, 0]*19 + 3*np.sin(BR[:, 1]*9))*np.sin(BR[:, 2]*17 + 3*np.cos(BR[:, 0]*8)); BRN = BR*(1 + .07*fold[:, None])*(1 - .1*np.exp(-(BR[:, 0]/.08)**2))[:, None]*(1, 1.25, .92); HC = np.array((HMID[0], HMID[1] + .008, ZT - .088))
HT = R.uniform(0, math.tau, 2600); hv = R.uniform(-1, 1, 2600); HRT = np.stack([16*np.sin(HT)**3*np.sqrt(1 - hv**2), hv*7, (13*np.cos(HT) - 5*np.cos(2*HT) - 2*np.cos(3*HT) - np.cos(4*HT))*np.sqrt(1 - hv**2)], 1)/16
fz = ZT - .125; fb = P0[(np.abs(P0[:, 2] - fz) < .012) & (np.abs(np.abs(P0[:, 0]) - .0315) < .008)]; EZ, EY = 1.683, -.141
EYES = [np.array(bhead(n)) if n in ARM.data.bones else None for n in ('eye_l', 'eye_r')]
DUS = R.uniform(-1, 1, (2200, 3)); ST = R.random((9000, 5)); SP = R.normal(size=(1200, 3)); SP /= np.linalg.norm(SP, axis=1)[:, None]
C = lambda *c: np.array(c, float)
ICE, BLUE, CYAN, RED, ORG, GRN, PUR, YEL = C(.35, .75, 1), C(.05, .25, 1), C(.05, .8, 1), C(1, .05, .03), C(1, .35, .04), C(.1, 1, .35), C(.65, .15, 1), C(1, .75, .08)
def ring(n, c, r, ax='z'):
    a = np.linspace(0, math.tau, n, endpoint=False); q = np.zeros((n, 3)); i, j = {'z': (0, 1), 'y': (0, 2), 'x': (1, 2)}[ax]; q[:, i] = r[0]*np.cos(a); q[:, j] = r[1]*np.sin(a); return q + c
def seg(a, b, n): u = np.linspace(0, 1, n)[:, None]; return np.array(a)*(1 - u) + np.array(b)*u
def rect(c, w, h, n): x, y, z = c; k = [(x - w, y, z - h), (x + w, y, z - h), (x + w, y, z + h), (x - w, y, z + h)]; return np.concatenate([seg(k[i], k[(i + 1) % 4], n) for i in range(4)])
BX, BY0, BY1 = .55, -.12, 1.98; bedl = np.concatenate([seg(a, b, 380) for z in (BEDH - .1, BEDH - .34) for a, b in (((-BX, BY0, z), (BX, BY0, z)), ((BX, BY0, z), (BX, BY1, z)), ((BX, BY1, z), (-BX, BY1, z)), ((-BX, BY1, z), (-BX, BY0, z)))]); PIL = np.stack([.33*np.sign(np.cos(ST[:1600, 0]*math.tau))*np.abs(np.cos(ST[:1600, 0]*math.tau))**.4, 1.72 + .17*np.sign(np.sin(ST[:1600, 0]*math.tau))*np.abs(np.sin(ST[:1600, 0]*math.tau))**.4, BEDH - .07 + .0*ST[:1600, 1]], 1)*1.0; PIL[:, 2] += .05*(ST[:1600, 1] - .5)
GRID = np.concatenate([seg((-4, y, 0), (4, y, 0), 260) for y in np.arange(-3, 6.1, .6)] + [seg((x, -3, 0), (x, 6, 0), 260) for x in np.arange(-3.6, 3.7, .6)])
def zoomto(a, b, u): return tuple(p + (q - p)*u for p, q in zip(a, b))
def state(f):
    t, shot, u, s = shot_at(f); sn = math.sin; E = lambda a, b: smooth(a, b, s); lie = True; br = .008*sn(t*1.5)
    K = dict(); tint = BLUE*.75 + CYAN*.25; hl = None; cam_, mm = (zoomto((.55, -1.25, 2.9), (.35, -.75, 2.75), u), (0, .92, .62)), 36; parts = []; wk = lambda c, *a: parts.append((c, *a)); head = HC; bri = np.ones(NB); base = None; ho = (shot in ('wash', 'replay', 'eyes'))
    if shot == 'act': K = running(t, 9); lie = False
    if shot == 'alarm': lie = s < .9; a_ = E(1.0, 1.5); K = {} if lie else {**arm('l', 2.6*a_, .5), **arm('r', 2.6*a_, .5)}
    if ho: lie = False
    body(t, **K); bpy.context.view_layer.update(); V = grab(); a, b, c = V[TT[:, 0]], V[TT[:, 1]], V[TT[:, 2]]; P = a*WW[:, :1] + b*WW[:, 1:2] + c*WW[:, 2:]; NN = np.cross(b - a, c - a); NN /= np.linalg.norm(NN, axis=1)[:, None] + 1e-9; h = P[:, 2].copy()/1.8
    if not lie and shot == 'act': P[:, 2] += .55 + .05*abs(sn(t*9))
    T = (lambda q: q @ LIE.T + (0, 0, BEDH + .1)) if lie else (lambda q: q)
    if lie: P[:, 1] -= br*np.exp(-((h - .72)/.1)**2)*3
    PB = T(P); NB_ = NN @ LIE.T if lie else NN
    col = np.tile(tint, (NB, 1))
    # ---- what happens in each shot
    heart_at = np.array((.04, -.1, 1.33)); beat = lambda w: max(0, sn(t*w))**6
    def heart(w, c=RED, sc=.075): q = HRT*sc*(1 + .22*beat(w)); parts.append((T(q + heart_at), c, .0035, 1.0)); r_ = (t*w/math.tau % 1); wv = np.exp(-((np.linalg.norm(P - heart_at, axis=1) - r_*1.1)/.06)**2)*(1 - r_); return wv
    if shot in ('sleep', 'loop'): bri *= .8 + .2*sn(t*1.5); cam_ = (zoomto((.75, -.75, 2.35), (.4, -.6, 2.6), smooth(0, 1, u if shot == 'sleep' else .0)), (0, .92, .62))
    elif shot == 'wake': w_ = np.exp(-((h - (1.1 - 1.3*(s*1.1 % 1)))/.05)**2); col = col + w_[:, None]*CYAN*2.5; heart(5)
    elif shot == 'hook':
        k = E(.9, 1.4); col = col*(1 - k) + RED*k*.9
        for i, z in enumerate((.35, .75, 1.1, 1.42)): q = ring(520, (0, z, BEDH + .1), (.36 + .9*(1 - E(.9 + .1*i, 1.3 + .1*i)), .26 + .9*(1 - E(.9 + .1*i, 1.3 + .1*i))), 'y'); parts.append((q, RED*1.6, .005, k > 0 and 1.0))
        cam_ = (zoomto((.3, -.6, 2.5), (.15, -.2, 2.2), u), (0, 1.0, .65)); K['j'] = .01*k
    elif shot == 'heart': w_ = heart(5.2 - 1.6*u); col = col*.6 + w_[:, None]*RED*1.6; cam_ = (zoomto((.5, .2, 2.1), (.25, .55, 1.75), u), (.02, 1.3, .72)); mm = 38
    elif shot == 'cold': k = np.clip((E(.2, 2.0)*1.3 - (1 - h)*1.0)*6, 0, 1)[:, None]; col = ORG*(1 - k) + ICE*.8*k; q = DUS*(1.2, 1.5, .8) + (0, .9, 1.3); q[:, 2] -= (t*.15) % .8; parts.append((q, ICE*.7, .004, 1.0))
    elif shot == 'repair':
        col = col*.6 + GRN*.4*np.exp(-((h - (u*1.2))/.1)**2)[:, None]*2; i = (ST[:5000, 0]*17000).astype(int); q = PB[i].copy(); ph = (ST[:5000, 1] + t*.45) % 1; q[:, 2] += .5*ph; q[:, 0] += .05*np.sin(ph*9 + ST[:5000, 2]*9); parts.append((q, GRN*(1 - ph)[:, None]*1.3, .0035, 1.0)); cam_ = (zoomto((-.9, -.9, 2.3), (-.6, -.5, 2.0), u), (0, .95, .75))
    elif ho:
        cam_ = (zoomto((.34, HC[1] - 1.05, HC[2] + .05), (.16, HC[1] - .86, HC[2] + .02), u), (0, HC[1], HC[2] - .04)); mm = 42; col = col*.55; bc = PUR
        if shot == 'wash':
            bc = PUR*.6 + BLUE*.2; n_ = 3200; ph = (ST[:n_, 0] + t*.35) % 1; an = ST[:n_, 1]*math.tau + ph*3; rr = .066*np.sqrt(np.clip(1 - (2*ph - 1)**2, 0, 1))*(.55 + .6*ST[:n_, 2]) + .012; q = np.stack([rr*np.cos(an), rr*1.2*np.sin(an), .11 - .22*ph], 1) + HC; q[:, 2] -= np.maximum(0, ph - .8)*.5; parts.append((q, CYAN*1.3, .0011, 1.0)); g_ = ST[7000:7500]; ph = (g_[:, 0] + t*.3) % 1; q = np.stack([.03*np.cos(g_[:, 1]*6.3), .03*np.sin(g_[:, 1]*6.3), .05 - .32*ph], 1) + HC; parts.append((q, YEL*.9, .0017, 1.0))
        elif shot == 'replay':
            bc = PUR*(1 + .5*sn(t*7))
            for i in range(7):
                an = i/7*math.tau + t*.5; keep = i % 3 == 0; k = E(1.9 + .12*i, 2.9 + .12*i); rr = (.165 - .14*k) if keep else .165 + .1*k; c_ = HC + np.array((rr*math.cos(an), -.1 + .1*sn(an), .05 + rr*.85*sn(an))); z_ = (1 - .8*k) if keep else 1; q = np.concatenate([rect(c_, .03*z_, .021*z_, 60), c_ + np.stack([(ST[i*300:i*300+300, 0] - .5)*.056*z_, 0*ST[i*300:i*300+300, 0], (ST[i*300:i*300+300, 1]**2 - .5)*.038*z_], 1)]); q = q + (0 if keep else k*.16)*(R.random(q.shape)*0 + SP[:len(q)]); parts.append((q, (YEL if keep else ICE*.6)*(1.1 if keep else 1.1*(1 - k)), .0013, 1.0))
        else:
            bc = YEL*.45 + PUR*.5*(1 + .5*sn(t*11)); hx = .018*sn(t*13)*(1 if sn(t*3.1) > -.3 else .3)
            for sd in (-1, 1): e_ = np.array((sd*.0315, EY + .004, EZ)); parts.append((e_ + SP[:900]*.0125, C(.8, .9, 1)*.5, .0012, 1.0)); d_ = e_ + np.array((hx*.45, -.014, .002)); parts.append((d_ + SP[900:1200]*.0062, YEL*2, .0013, 1.0)); parts.append((ring(140, d_, (.0095, .0095), 'y'), YEL*1.6, .001, 1.0))
            cam_ = (zoomto((.12, HC[1] - .8, HC[2] - .02), (.04, HC[1] - .6, HC[2] - .03), u), (0, HC[1], HC[2] - .05))
        parts.append((HC + BRN*.061, np.clip(.55 + .6*fold, .12, 1.2)[:, None]*bc, .0016, 1.0))
    elif shot == 'off':
        k = E(.5, 1.5); m = np.clip((h - (.86 - .9*k))*-20*0 + ((.86 - h) > 0)*((h > .86 - .9*k)*1.0), 0, 1); col = col*(1 - .93*m[:, None]) + RED*.05*m[:, None]; fr = np.exp(-((h - (.86 - .9*k))/.02)**2)*(k < 1); col += fr[:, None]*RED*3; parts.append((T(HC + BRN*.061), YEL*.8*np.clip(.55 + .6*fold, .12, 1.2)[:, None], .002, 1.0))
    elif shot == 'act': col = YEL*.4 + PUR*.35; cam_ = (zoomto((1.0, -3.6, 1.5), (.7, -3.1, 1.4), u), (0, .1, 1.45)); mm = 36; q = DUS*(1.8, 2, 1.3) + (0, 0, 1.5); q[:, 1] = (q[:, 1] + t*2.4) % 4 - 2; parts.append((q, PUR*.8, .006, 1.0)); parts.append((ring(700, (0, .0, .55), (.6, .6)), PUR*1.4, .006, 1.0))
    elif shot == 'stuck':
        col = RED*.16*np.ones((NB, 1)); col[h > .88] = ICE*.55; ex = E(.1, .3)
        for sd in (-1, 1): e_ = np.array((sd*.0315, EY, EZ)); dx = .004*sn(t*5); parts.append((T(e_ + SP[:900]*.017*ex), C(1, 1, 1)*1.1, .0018, 1.0)); parts.append((T(e_ + (dx, -.018, 0) + SP[900:1200]*.006), RED*2, .0016, 1.0))
        heart(9, RED*1.2)
        for i, z in enumerate((.35, .75, 1.1)): parts.append((ring(520, (0, z, BEDH + .1), (.36, .24), 'y') + (0, 0, .004*sn(t*40 + i)), RED*1.3, .005, 1.0))
        cam_ = (zoomto((.25, .2, 2.35), (.1, .95, 1.75), u), (0, 1.25 + .2*u, .72))
    elif shot == 'warm': k = np.clip((E(.2, 1.9)*1.4 - np.abs(h - .74)*1.6)*5, 0, 1)[:, None]; col = ICE*.6*(1 - k) + ORG*1.1*k; heart(4.5, ORG); cam_ = (zoomto((-.5, -1.1, 2.8), (-.3, -.7, 2.6), u), (0, .92, .62)); q = ring(900, (0, 2.6, .3 + .6*u), (.9, .9), 'y'); parts.append((q, ORG*1.3, .012, 1.0)); parts.append((q*(1, 1, 1) + SP[:900]*.08, YEL*.6, .006, 1.0))
    elif shot == 'alarm':
        col = YEL*.35 + ORG*.3 if lie else CYAN*.5 + YEL*.25
        if lie: cam_ = (zoomto((.35, -.4, 2.3), (.3, -.2, 2.2), u), (0, 1.0, .65))
        else:
            cam_ = (zoomto((.5, -2.6, 1.5), (.35, -2.3, 1.55), u), (0, 0, 1.42)); mm = 34; ex = E(1.5, 3.2)
            for i in range(9): an = i/9*math.tau; c_ = HC + np.array((.34*math.cos(an), -.1, .12 + .3*sn(an))); q = np.concatenate([rect(c_, .06, .045, 60), c_ + np.stack([(ST[i*300:i*300+300, 0] - .5)*.11, 0*ST[i*300:i*300+300, 0], (ST[i*300:i*300+300, 1]**2 - .5)*.08], 1)]); kk = max(0, min(1, ex*9/5 - i*.09)) if i else 0; q = q + SP[:len(q)]*kk*.3 + (0, 0, kk*.25); parts.append((q, (YEL if i == 0 else PUR*.6 + ICE*.4)*(1 - kk), .0035, 1.0))
    elif shot == 'five':
        cam_ = (zoomto((.2, -1.9, 2.5), (.1, -1.6, 2.4), u), (0, .85, 1.0)); bri *= .45; cut = E(.9, 1.5); k2 = E(1.5, 2.1); dr = (.06, .12, .2, .34, .5, .72, .9, 1)
        for i in range(8):
            gone = i >= 5; kk = k2 if gone else 0; x = -.49 + .14*i; n_ = 420; fx = ST[i*420:i*420+420]; q = np.stack([x + (fx[:, 0] - .5)*.11, .6 + 0*fx[:, 0], 1.25 + fx[:, 1]*.5], 1); isd = fx[:, 1] < dr[i]; cc = np.where(isd[:, None], YEL*1.2, BLUE*.8)*(1 - kk); q = q + SP[:420]*kk*.35; parts.append((q, cc, .0055, 1.0)); parts.append((rect((x, .6, 1.5), .06, .262, 70), ICE*.5*(1 - kk), .003, 1.0))
        parts.append((seg((.14, .58, 1.15), (.14, .58, 1.15 + .75*cut + .001), 300), RED*1.8, .006, 1.0))
    bed = not ho and shot not in ('act',) and not (shot == 'alarm' and not lie)
    if bed: parts.append((bedl, BLUE*.55, .0035, 1.0)); parts.append((PIL, BLUE*.45, .004, 1.0))
    if not ho: parts.append((GRID, BLUE*.16, .003, 1.0))
    dq = DUS*(1.6, 2.2, 1.3) + (0, .8, 1.4) + np.stack([.05*np.sin(t*.4 + DUS[:, 1]*9), 0*DUS[:, 0], .05*np.cos(t*.3 + DUS[:, 0]*9)], 1); parts.append((dq[:700] if not ho else dq[:700]*.4 + (0, .5, 1.1), BLUE*.5, .003 if not ho else .0015, 1.0))
    shoot(cam_[0], cam_[1], mm*.95, 22, .004*(shot in ('hook', 'stuck')), t); cam.dof.use_dof = False
    vv = np.array(CAM.location) - PB; vv /= np.linalg.norm(vv, axis=1)[:, None]; nv = np.sum(NB_*vv, 1); fr = .22 + .95*(1 - np.clip(np.abs(nv), 0, 1))**1.6; fr *= np.where(nv > -.05, 1, .18); tw = .75 + .25*np.sin(t*3 + np.arange(NB)*1.7)
    col = np.clip(col*(bri*fr*tw)[:, None]*1.5, 0, 6); rad = np.where(ISH, .0011 if ho else .0019, .0036); 
    if ho: rad = np.where(ISH, .0009, .0015)
    pos = np.full((N, 3), (0, 0, -50.)); cl = np.zeros((N, 4)); rd = np.full(N, 1e-5); pos[:NB] = PB; cl[:NB, :3] = col; rd[:NB] = rad; i = NB
    for q, c_, r_, al in parts:
        n_ = min(len(q), N - i); pos[i:i+n_] = q[:n_]; cl[i:i+n_, :3] = np.broadcast_to(np.asarray(c_)*float(al), (len(q), 3))[:n_]; rd[i:i+n_] = r_; i += n_
    cl[:, 3] = 1; cm.vertices.foreach_set('co', pos.astype(np.float32).ravel()); cm.attributes['col'].data.foreach_set('color', cl.astype(np.float32).ravel()); cm.attributes['rad'].data.foreach_set('value', rd.astype(np.float32)); cm.update()
run(state)
