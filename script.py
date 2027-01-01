FPS=24
BED='none'; CAP='word'; TRIM=16
LINES=[
('a','N','wheels','Every Friday, my town spins two wheels.'),
('b','N','rules','Blue picks your protector. Red picks your nightmare.'),
('c','N','dave','Last week, Dave got a knight against a mouse.'),
('d','N','turn','This week, it was my turn.'),
('e','N','red','My nightmare? A dragon.'),
('f','N','blue','And my protector was... a goose.'),
('g','K','mayor','You have to last until sunrise. Good luck!'),
('h','N','land','The dragon landed on my street.'),
('i','N','hide','So I hid behind a lamp post. The goose did not.'),
('j','N','walkup','It walked right up to the dragon.'),
('k','N','honk','And it honked.'),
('l','N','back','The dragon took one step back.'),
('m','N','fire','Then it breathed fire on him.'),
('n','N','blink','The goose did not even blink.'),
('o','N','bite','He bit the dragon on the nose.'),
('p','N','cry','The dragon started crying. And it flew home to its mom.'),
('q','N','won','We won. I turned around to thank the goose.'),
('r','N','stare','The goose was already looking at me.'),
('s','N','next','And next Friday, there was a new face on the red wheel.'),
]
MOOD=[('wheels','happy'),('turn','calm'),('mayor','calm'),('land','fight'),('walkup','quiet'),('fire','fight'),('blink','quiet'),('bite','fight'),('cry','happy'),('stare','quiet')]
M_='MY SURVIVAL CHANCE'
HUD=[('dave',.2,"DAVE'S SURVIVAL CHANCE",'100%','g'),('turn',0,'','',''),('red',1.2,M_,'9%','r'),('blue',1.5,M_,'0.2%','r'),('honk',.6,M_,'3%','r'),('back',.6,M_,'25%','y'),('fire',.3,M_,'2%','r'),('blink',.6,M_,'50%','y'),('bite',.6,M_,'88%','g'),('cry',.8,M_,'100%','g'),('stare',.4,M_,'0.1%','r')]
HOT={'FRIDAY':'y','WHEELS':'y','BLUE':'b','PROTECTOR':'b','RED':'r','NIGHTMARE':'r','KNIGHT':'b','MOUSE':'r','TURN':'y','DRAGON':'r','GOOSE':'y','SUNRISE':'y','NOT':'r','HONKED':'y','BACK':'g','FIRE':'r','BLINK':'y','BIT':'y','CRYING':'b','MOM':'p','WON':'g','ME':'r','NEW':'r'}
SFX=[('wheels',.1,'spin',.9,0),('rules',.1,'spin',.6,0),('dave',.5,'clank',.5,0),('dave',1.6,'pop',.7,0),('turn',.1,'spin',.9,0),('red',.9,'thud',1,0),('red',1.0,'roar',.7,0),('blue',0,'riser',.6,0),('blue',1.6,'honk',1,0),('mayor',.2,'pop',.4,0),('land',.4,'thud',1,0),('land',.6,'roar',.9,0),('hide',.1,'gasp',.6,0),('walkup',.2,'step',.8,.24),('honk',.35,'honk',1.3,0),('back',.6,'thud',.9,0),('fire',.2,'fireb',1.2,0),('fire',.9,'fireb',1,0),('bite',.5,'crack',.9,0),('bite',.7,'growl',.8,0),('bite',1.0,'honk',.6,0),('cry',.5,'splash',.3,.9),('won',.3,'ding',.4,0),('stare',.3,'thud',.7,0),('stare',1.3,'honk',.5,0),('next',.2,'spin',.7,0),('next',2.2,'honk',1.1,0)]
