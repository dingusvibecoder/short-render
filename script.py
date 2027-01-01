FPS=24
BED='none'; CAP='two'; TRIM=14; HUD=[]; TAGS=[]
LINES=[
('a','L','crash','In this town, a star fell on my farm.'),
('b','L','phone','Nobody is going to believe this.'),
('c','W','back','Stay back!'),
('d','L','girl','Wait. You are the star?'),
('e','W','fell','I fell. If I stay down here too long, I go out.'),
('f','L','out','Go out where?'),
('g','W','dim','Like a candle.'),
('h','K','army','Nobody move!'),
('i','K','lamp','That thing can light up my whole army.'),
('j','L','nolamp','She is not a lamp!'),
('k','L','run','Run!'),
('l','W','high','Just get me high enough.'),
('m','L','howhigh','How high?'),
('n','W','space','Space.'),
('o','L','tramp','I have a trampoline.'),
('p','W','jump','Higher! Higher!'),
('q','L','fail','It is not working.'),
('r','L','who','Does anyone know you are down here?'),
('s','W','mom','Only my mom.'),
('t','K','haha','Ha! And who is your mom?'),
('u','S','sun','Where is my daughter?'),
('v','K','ohno','Oh no.'),
('w','L','here','Right here, ma\'am.'),
('x','L','end','And that is why it never rains in this town.'),
]
MOOD=[('crash','fight'),('phone','quiet'),('girl','calm'),('dim','quiet'),('army','fight'),('high','calm'),('tramp','happy'),('fail','quiet'),('haha','calm'),('sun','fight'),('here','happy')]
HOT={'STAR':'y','FARM':'y','THIS':'y','BACK':'p','OUT':'r','WHERE':'y','CANDLE':'p','MOVE':'r','ARMY':'r','LAMP':'y','RUN':'y','ENOUGH':'p','HIGH':'y','SPACE':'p','TRAMPOLINE':'y','HIGHER':'p','WORKING':'r','HERE':'y','MOM':'p','DAUGHTER':'r','NO':'r','MAAM':'y','TOWN':'y'}
SFX=[('crash',.1,'riser',.9,0),('crash',1.05,'thud',1.3,0),('crash',1.08,'fireb',1.2,0),('crash',1.12,'crack',.9,0),('phone',.2,'click',.6,0),('back',0,'gasp',.6,0),('girl',.3,'ding',.25,0),('fell',.2,'ding',.2,0),('dim',.4,'heart',.5,0),('army',0,'thud',.9,0),('army',.1,'step',1,.12),('lamp',.2,'clank',.5,0),('nolamp',0,'whoosh',.5,0),('run',.1,'step',1.1,.14),('run',.1,'whoosh',.6,0),('space',.1,'ding',.5,0),('tramp',.2,'pop',.5,0),('jump',.1,'pop',1,.62),('jump',.15,'whoosh',.5,.62),('fail',.2,'thud',.5,0),('mom',.2,'ding',.25,0),('haha',.5,'clank',.4,0),('sun',0,'riser',1,0),('sun',.2,'roar',.8,0),('sun',.3,'gong',.7,0),('ohno',0,'clank',.9,0),('here',.2,'ding',.4,0),('end',.3,'ding',.4,0)]
