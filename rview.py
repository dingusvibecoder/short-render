import sys, json
for f_ in ('core.py', 'world.py', 'rbxio.py'): exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[sys.argv.index('--python') + 1] if '--python' in sys.argv else __file__)), f_) if 'os' in globals() else f_, encoding='utf8').read())
R = rparts(); who = sys.argv[-2].split(','); back = sys.argv[-1] == 'back'
for i, w in enumerate(who):
    x = (i - (len(who) - 1)/2)*4.2
    for p in R[w]:
        if p['mesh'] in ('NO', '-'): continue
        col = hexc(p['col']); acc = p['acc'] != '-'; al = p['name'] == 'Handle' and ('rows' in p['acc'] or 'ashes' in p['acc'])
        m = rmat(f"{p['img']}_{p['col']}_{al}", p['img'] if p['img'] not in ('NO', '-') else None, None if al else (col if not acc else (.4, .4, .4)), alpha=al)
        v, _, _ = rgeo(p['mesh']); ms = [max(q[k] for q in v) - min(q[k] for q in v) for k in range(3)]; s = [a/b if b else 1 for a, b in zip(p['size'], ms)]
        o = rmesh(p['name'], p['mesh'], [m], s, p['cf'][:3]); o.location = (x, 0, 4.3)
water_(.0001, (.05, .05, .06), (.12, .12, .14), (.3, .33, .4), .9) if 0 else None
box('fl', (60, 60, .1), (0, 0, -.05), mat('fl', (.3, .32, .35), .8)); box('wl', (60, .2, 30), (0, 8, 10), mat('wl', (.42, .46, .52), .8))
sg = -1 if not back else 1
area('k', (-8, sg*14, 14), 2600, (1, .95, .88), 5, (0, 0, 3.5)); area('r', (10, sg*8, 9), 900, (.8, .9, 1), 5, (0, 0, 3.5)); area('f', (0, sg*16, 5), 500, (.9, .95, 1), 8, (0, 0, 3.5))
os.makedirs('frames', exist_ok=True); S.render.resolution_x, S.render.resolution_y = 1500, 850; S.render.resolution_percentage = 80; cy.samples = 16
shoot((0, sg*17, 4.6), (0, 0, 3.2), 38); S.frame_set(1); S.render.filepath = os.path.join(HERE, 'frames', 'rview' + ('_b' if back else '') + '.jpg'); bpy.ops.render.render(write_still=True)
