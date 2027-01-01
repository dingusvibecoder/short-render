FPS=24
BED='none'; CAP='top'; TRIM=16; HUD=[]; TAGS=[]
LINES=[
('a','N','open','My grandma teleports to me every time I skip a meal.'),
('b','N','mon','On Monday, I skipped breakfast.'),
('c','G','eat','Eat.'),
('d','N','tue','On Tuesday, I skipped lunch, and hid in my locker.'),
('e','G','soup','Soup?'),
('f','N','wed','On Wednesday, I flew to the moon.'),
('g','G','skinny','You look skinny.'),
('h','N','thu','So on Thursday, I ate everything.'),
('i','N','gone','And she stopped coming.'),
('j','N','days','One day. Two days. Three days.'),
('k','N','quiet','It was really quiet.'),
('l','N','push','So I pushed my plate away.'),
('m','G','dessert','I brought dessert.'),
('n','N','end','And that is why I skip one meal every Sunday.'),
]
MOOD=[('open','happy'),('gone','quiet'),('push','calm'),('dessert','happy')]
HOT={'GRANDMA':'p','TELEPORTS':'y','EAT':'p','SOUP':'p','YOU':'','SKINNY':'p','LOOK':'p','MOON':'y','EVERYTHING':'y','QUIET':'b','DESSERT':'p','I':'','SUNDAY':'y','MEAL':'y'}
SFX=[('open',.3,'whoosh',.6,0),('open',.5,'pop',1,0),('open',.55,'ding',.4,0),('mon',.9,'growl',.35,0),('mon',1.35,'pop',1,0),('mon',1.4,'ding',.4,0),('eat',.1,'thud',.7,0),('tue',.5,'clank',.5,0),('tue',2.2,'clank',.5,0),('soup',0,'pop',1,0),('soup',.05,'ding',.4,0),('wed',.3,'fireb',.5,0),('wed',1.6,'thud',.5,0),('skinny',0,'pop',1,0),('skinny',.05,'ding',.4,0),('thu',.3,'slurp',.8,.5),('gone',.3,'heart',.4,0),('days',.1,'click',1,.75),('push',.7,'scrape',.9,0),('dessert',0,'pop',1,0),('dessert',.05,'ding',.5,0),('end',1.2,'ding',.3,0)]
