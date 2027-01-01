FPS=24
BED='none'; CAP='two'; TRIM=14
LINES=[
('a','N','open','In my village, everybody charges their phone.'),
('b','N','fight','But nobody agrees how.'),
('c','N','hundred','The blue guy said, always charge to one hundred.'),
('d','N','drain','The green guy said, let it die first.'),
('e','N','pillow','The red guy said, just sleep on it.'),
('f','N','try','So I did all three.'),
('g','N','dead','One year later, my phone died at thirty percent.'),
('h','N','blame','They all blamed each other.'),
('i','N','walk','So I went to the house nobody visits.'),
('j','W','witch','Put it on the table, little one.'),
('k','N','openb','Then the battery witch opened my battery.'),
('l','N','guys','Inside, there were tiny workers.'),
('m','N','right','When you charge, they all run to the right.'),
('n','N','left','When you use it, they all run back.'),
('o','N','full','At one hundred, they are squeezed so tight, they damage the walls.'),
('p','N','empty','Going all the way to zero wears it out too.'),
('q','N','heat','And heat makes everything worse. That was the pillow.'),
('r','W','middle','Keep them in the middle. Twenty to eighty.'),
('s','N','after','So I did. And my phone stayed strong.'),
('t','N','which','So which house are you from?'),
]
MOOD=[('open','happy'),('dead','calm'),('walk','quiet'),('openb','calm'),('full','fight'),('middle','happy')]
HOT={'PHONE':'y','HOW':'r','HUNDRED':'b','FIRST':'g','IT':'r','THREE':'y','PERCENT':'r','OTHER':'r','VISITS':'r','ONE':'p','BATTERY':'p','WORKERS':'y','RIGHT':'g','BACK':'b','TIGHT':'r','WALLS':'r','TOO':'r','WORSE':'r','PILLOW':'r','MIDDLE':'g','EIGHTY':'g','STRONG':'g','FROM':'y'}
SFX=[('open',.2,'ding',.25,0),('fight',.1,'gasp',.3,0),('hundred',.2,'ding',.35,0),('drain',.2,'thud',.3,0),('pillow',.2,'thud',.4,0),('try',.3,'click',.9,0),('dead',1.3,'thud',.7,0),('dead',1.5,'alarm_',.25,0),('walk',.2,'step',1,.42),('walk',1.2,'creak',.5,0),('witch',.3,'thud',.6,0),('openb',.5,'creak',.9,0),('openb',1.3,'riser',.5,0),('guys',.2,'pop',.5,.2),('right',.3,'step',.7,.1),('left',.3,'step',.7,.1),('full',.4,'riser',.6,0),('full',1.8,'crack',.9,.35),('empty',.5,'thud',.6,0),('heat',.1,'fireb',.9,0),('middle',.3,'ding',.4,0),('after',.3,'ding',.3,0),('which',.2,'pop',.5,0)]
