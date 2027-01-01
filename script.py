FPS=24
BED='none'; CAP='pill'; TRIM=14
LINES=[
('a','N','sleep','You fall asleep at eleven.'),
('b','N','wake','But your body stays awake.'),
('c','N','hook','And at four in the morning, it paralyzes you.'),
('d','N','heart','First, your heart slows down.'),
('e','N','cold','Then you get colder.'),
('f','N','repair','At midnight, your body starts fixing itself.'),
('g','N','wash','At one, fluid flows through your brain. Scientists think it washes out waste.'),
('h','N','replay','At two, your brain replays your day, and picks what to keep.'),
('i','N','eyes','At four, your eyes start racing. You are dreaming.'),
('j','N','off','So your brain switches your muscles off.'),
('k','N','act','Without that, you would act out the dream.'),
('l','N','stuck','But if you wake up too early, you cannot move. That is sleep paralysis.'),
('m','N','warm','At six, your body warms you back up.'),
('n','N','alarm','At seven, the alarm rings, and you forget almost every dream.'),
('o','N','five','Sleep only five hours, and you miss a lot of them.'),
('p','N','loop','So what happens tonight?'),
]
MOOD=[('sleep','pad')]
W_='WHILE YOU SLEEP'
HUD=[('sleep',0,W_,'11:00 PM','b'),('hook',.1,W_,'4:00 AM','r'),('heart',0,W_,'11:20 PM','b'),('cold',.2,W_,'11:45 PM','b'),('repair',.1,W_,'12:00 AM','g'),('wash',.1,W_,'1:00 AM','b'),('replay',.1,W_,'2:00 AM','p'),('eyes',.1,W_,'4:00 AM','y'),('stuck',.2,W_,'4:30 AM','r'),('warm',.1,W_,'6:00 AM','y'),('alarm',.1,W_,'7:00 AM','y'),('five',.1,W_,'4:00 AM','r'),('loop',0,W_,'11:00 PM','b')]
TAGS=[('heart',.6,1.6,540,1150,'HEART: SLOWER'),('cold',.5,1.3,540,1150,'COOLING DOWN'),('repair',1.1,1.9,540,1150,'REPAIR MODE'),('wash',1.2,3.2,540,1150,'BRAIN FLUID'),('off',.8,1.8,540,1150,'MUSCLES: OFF'),('warm',.6,1.6,540,1150,'WARMING UP')]
HOT={}
SFX=[('wake',.3,'whoosh',.4,0),('hook',.1,'riser',.8,0),('hook',1.4,'thud',1,0),('heart',.2,'heart',1.1,1.1),('cold',.2,'whoosh',.4,0),('repair',.3,'ding',.25,0),('wash',.3,'splash',.3,0),('replay',.3,'pop',.35,.35),('eyes',.4,'click',.8,.16),('off',.5,'scratch',.4,0),('off',.9,'thud',.9,0),('act',.3,'step',.9,.2),('stuck',.3,'gasp',.7,0),('stuck',1.0,'heart',1.2,.5),('warm',.2,'riser',.4,0),('alarm',.9,'alarm_',.5,0),('alarm',1.9,'alarm_',.35,0),('five',.9,'thud',.6,0),('five',1.5,'whoosh',.5,0),('loop',.1,'whoosh',.4,0)]
