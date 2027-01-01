FPS=24
BED='none'
# N = Leo telling it, K = the king
LINES=[
('a','N','fired','The king fired me for sleeping on the job.'),
('b','N','door','He never asked what was behind the door.'),
('c','N','night','Every night at midnight, something in there wakes up hungry.'),
('d','N','feed','So every night, I feed it soup.'),
('e','K','closet','Soup? You guard a closet! Get out!'),
('f','N','strip','He took my sword, my helmet, and my spoon.'),
('g','N','brock','Then he hired Sir Brock. The strongest knight in the kingdom.'),
('h','N','tip','I gave him one tip. Do not forget the soup.'),
('i','N','drank','Sir Brock drank the soup.'),
('j','N','midnight','Then the clock hit midnight.'),
('k','N','eye','And the door opened.'),
('l','N','run','Sir Brock is still running.'),
('m','N','roof','By sunrise, the castle had no roof.'),
('n','N','beg','The king came to my house in his pajamas.'),
('o','K','price','Please! Name your price!'),
('p','N','spoon','I said, I want my spoon back.'),
('q','N','walk','So I walked in alone. One bowl. One spoon.'),
('r','N','face','She looked at me. I looked at her.'),
('s','N','sit','And she sat down. Like a puppy.'),
('t','K','lock','Ha! Good! Now lock that beast back up!'),
('u','N','told','So I told him the truth. That door never had a lock.'),
('v','N','friend','She was never my prisoner. She was my friend.'),
('w','N','end','Now the bad news. I only brought one bowl. And guess why?'),
]
HOT={'FIRED':'r','DOOR':'y','HUNGRY':'r','SOUP':'y','CLOSET':'r','SPOON':'y','STRONGEST':'y','MIDNIGHT':'r','OPENED':'r','RUNNING':'y','ROOF':'r','PAJAMAS':'y','ALONE':'r','PUPPY':'y','BEAST':'r','LOCK':'y','FRIEND':'y','BAD':'r','ONE':'y'}
SFX=[('fired',.05,'thud',.8,0),('fired',.9,'gasp',.5,0),('door',.6,'growl',.5,0),('night',1.6,'growl',.8,0),('feed',.5,'scrape',.5,0),('feed',1.2,'growl',.25,0),
('closet',.1,'thud',.7,0),('strip',.5,'clank',.6,0),('strip',1.3,'clank',.6,0),('strip',2.1,'ding',.4,0),('brock',.9,'thud',.9,0),('brock',1.5,'clank',.5,0),('tip',1.3,'ding',.25,0),('drank',.5,'slurp',.8,0),
('midnight',.1,'gong',.8,0),('midnight',1.2,'thud',1,0),('eye',0,'creak',.9,0),('eye',.8,'growl',1,0),('run',.1,'roar',1,0),('run',.3,'step',1.2,.16),('roof',.2,'roar',.8,0),('roof',.9,'smash',.5,0),
('beg',.5,'thud',.5,0),('spoon',.6,'ding',.5,0),('walk',.3,'step',1,.45),('face',.1,'growl',.6,0),('sit',.5,'thud',1,0),('sit',1.3,'purr',.6,0),('lock',.1,'thud',.4,0),('told',1.5,'creak',.6,0),('friend',.3,'purr',.6,0),('end',1.9,'growl',.9,0),('end',2.9,'gasp',.7,0)]
