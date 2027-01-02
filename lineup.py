import sys, json
for f_ in ('core.py', 'world.py', 'cast.py', 'boys.py'): exec(open(f_, encoding='utf8').read())
for r in (ALEX.root, MAYA.root, TAB):
    for o in [r] + list(r.children_recursive): o.hide_render = True
A_, J_, G_ = alex3(), jason3(), gus3(int(os.environ.get("GH", 0))); fogify(); water_(.0001, (.05, .05, .06), (.12, .12, .14), (.3, .33, .4), .8)
box('fl', (40, 40, .1), (0, 0, -.05), rough_(mat('fl', (.1, .1, .11), .85), (.07, .07, .08), (.13, .13, .14), 60, .2)); box('wl', (40, .2, 12), (0, 2.6, 6), mat('wl', (.05, .2, .34), .8)); box('ws', (40, .05, .8), (0, 2.47, .4), mat('ws', (.02, .06, .17), .5)); box('wr', (40, .06, .07), (0, 2.46, .84), mat('wr', (.55, .03, .02), .5))
area('k', (-2.6, -4.2, 4.4), 330, (1, .9, .78), 1.6, (0, 0, 1.2)); area('r', (3.9, .6, 3.4), 90, (.75, .87, 1), 1.5, (0, 0, 1.2)); area('f', (4, -4, 1.6), 45, (.8, .88, 1), 3, (0, 0, 1.2))
sc = [('calm', 'smug', 'happy'), ('hmm', 'angry', 'smug'), ('shock', 'panic', 'smug')]; tk = [(None, None, None), (.3, .2, None), (.6, .95, None)]
os.makedirs('frames', exist_ok=True); S.render.resolution_x, S.render.resolution_y = 1500, 760; S.render.resolution_percentage = int(sys.argv[-1]); cy.samples = int(os.environ.get('SPP', 20))
P3 = [(dict(mood='smug'), dict(mood='panic', la=(2.2, .5), ra=(2.2, .5)), dict(mood='happy')), (dict(mood='panic', mouth='scream'), dict(mood='annoyed'), dict(mood='derp', talk=.2))]
for i in [int(q) for q in sys.argv[-2].split(',')]:
    if i < 3:
        for g, x, m, t_, y in zip((A_, J_, G_), (-1.42, 0, 1.42), sc[i], tk[i], (.22, 0, -.22)): g.put((x, 0, 0), y, mood=m, talk=t_, la=((.05, .07), (.1, .1), (1.5, .35))[i] if g is not G_ else (.1, .1), ra=((.05, .07), (.1, .1), (1.5, .35))[i] if g is not G_ else (.1, (.07, .1, 2.3)[i]), head=(-.04, 0, 0))
        if i == 1: ENV = {'X': [.9]*40}; act3(A_, 1.0, 'X', 9, loc=(-1.5, 0, 0), yaw=.7, mood='panic', mouth='scream', ll=.9, rl=-.6, la=(-.7, .1), ra=(.9, .1), lean=.2); act3(J_, 2.0, 'X', 9, loc=(0, 0, 0), mood='worried', drop=.28, lean=.2, la=(.7, .1), ra=(.7, .1), head=(-.2, 0, 0), look=(.8, .3)); act3(G_, 1.5, loc=(1.5, 0, 0), yaw=-.3, mood='happy', la=(.2, 1.1), ra=(.2, 1.1))
        shoot((0, -3.95, 1.3), (0, 0, 1.06), 42); S.render.resolution_x = 1500
    else:
        k, r = (i - 3) % 3, (i - 3)//3; g = (A_, J_, G_)[k]
        for o, q in zip((A_, J_, G_), (-9, 0, 9)): o.put((q*(o is not g), 0 if o is g else 30, 0))
        g.put((0, 0, 0), (.25, -.1, -.25)[k], **{'la': (.1, .1), 'ra': (.1, .1), 'head': (-.05, .06*(k - 1), 0), **P3[r][k]}); shoot((.1, -1.75, 1.7), (0, 0, 1.64), 32); S.render.resolution_x, S.render.resolution_y = 750, 800
    S.frame_set(1); S.render.filepath = os.path.join(HERE, 'frames', 'abcdefghi'[i] + '.jpg'); bpy.ops.render.render(write_still=True)
