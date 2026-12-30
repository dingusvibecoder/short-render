import json,subprocess,numpy as np,wave
T=json.load(open('timeline.json')); total=T['total']/T['fps']; SR=44100
def sh(*a): subprocess.run(a,check=True)
sh('ffmpeg','-y','-v','error','-i','voice.wav','-ar',str(SR),'-ac','1','-c:a','pcm_s16le','v.wav')
w=wave.open('v.wav'); v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.0; n=int(total*SR); v=np.pad(v,(0,max(0,n-len(v))))[:n]
rs=np.random.default_rng(3); m=np.zeros(n)
def put(x,t,g=1):
    a=int(t*SR); x=x[:max(0,n-a)]; m[a:a+len(x)]+=x*g
def tt(d): return np.arange(int(d*SR))/SR
def bell(f,d=.9): t=tt(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-(4+3*k)*t)/k for k in (1,2.7,5.1))*.4
def whoosh(d=.45): t=tt(d); x=rs.standard_normal(len(t)); x=np.convolve(x,np.ones(12)/12,'same'); return x*np.sin(np.pi*t/d)**2
def boom(): t=tt(1.2); return np.tanh(2*np.sin(2*np.pi*(38*t+40*(1-np.exp(-9*t))/9)))*np.exp(-3*t)
def scratch(): t=tt(.55); return np.sign(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.2,.35,.55],[1400,250,1100,180]))/SR))*.25*np.exp(-2*t)+whoosh(.55)*.4
# own lounge beat that stops dead when mom shows up
stop=next(l['start'] for l in T['lines'] if l['shot']=='reveal')
beat=60/84
chords=[[57,60,64,67],[53,57,60,64],[55,59,62,65],[52,55,59,62]]
hz=lambda k:440*2**((k-69)/12)
i=0; t=0
while t<stop-.1:
    c=chords[(i//8)%4]
    if i%8==0:
        d=beat*4; x=tt(d); put(sum(np.sin(2*np.pi*hz(k)*x)+.3*np.sin(4*np.pi*hz(k)*x) for k in c)*np.minimum(1,x*8)*np.exp(-.5*x),t,.035)
        put(np.sin(2*np.pi*hz(c[0]-24)*x)*np.exp(-.9*x),t,.16)
    if i%4 in (0,): put(boom()[:int(.3*SR)],t,.2)
    if i%4==2: x=tt(.16); put(rs.standard_normal(len(x))*np.exp(-30*x),t,.07)
    x=tt(.04); h=rs.standard_normal(len(x)); put((h-np.roll(h,1))*np.exp(-90*x),t,.035)
    t+=beat/2; i+=1
for l in T['lines']:
    s=l['start']; k=l['shot']
    if k!='close': put(whoosh(),s-.3,.25)
    if k=='close': put(boom(),s,.5); put(bell(1318),s+1.4,.25)
    if k=='desk':
        for j in range(3): put(bell(2100,.5),s+l['dur']-.6+j*.09,.2)
    if k=='car': put(boom(),s,.35); t_=tt(1.1); put(np.tanh(3*np.sin(2*np.pi*np.cumsum(np.interp(t_,[0,.5,1.1],[60,190,70]))/SR))*np.exp(-1.6*t_),s-.1,.2)
    if k=='watch':
        for j in range(10): x=tt(.02); put(np.sin(2*np.pi*3500*x)*np.exp(-200*x),s+j*.3,.25)
    if k=='push': put(bell(988),s,.3); put(bell(1318),s+l['dur']+.05,.4)
    if k=='reveal': put(scratch(),s-.45,.6)
    if k=='reveal2': put(bell(1568),s+l['dur']+.3,.35); put(bell(2093),s+l['dur']+.5,.3)
out=np.tanh((v*1.15+m*(1-.45*np.minimum(1,np.convolve(np.abs(v),np.ones(2000)/2000,'same')*8)))*1.05)*.93
w=wave.open('mix.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
def ts(s): return '%d:%02d:%05.2f'%(s//3600,(s%3600)//60,s%60)
ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: c,Liberation Sans,78,&H00FFFFFF,&H00101010,&H80000000,1,6,2,2,80,80,470

[Events]
Format: Layer, Start, End, Style, Text
"""
# captions use the written script (the recogniser only supplies the timing), and never overlap
from script import LINES
text={k:t for k,_,_,t in LINES}
ev=[]
for l in T['lines']:
    words=text[l['id']].replace('nine hundred and ninety seven dollars','$997').replace('nine million','9 million').replace('four A M','4 AM').split()
    h=l['words'] or [['',l['start'],l['start']+l['dur']]]
    at=lambda q: h[min(len(h)-1,int(q*len(h)))][1]+0 if q<1 else h[-1][2]
    g=[]
    for j,wd in enumerate(words):
        g.append((wd,at(j/len(words))))
        if len(g)>=3 or wd[-1] in '.?!,' or j==len(words)-1:
            ev.append([g[0][1],at((j+1)/len(words))+.08,' '.join(x[0] for x in g).upper()]); g=[]
for i,(a,b,t_) in enumerate(ev):
    if i+1<len(ev): b=min(b,ev[i+1][0])
    ass+=f"Dialogue: 0,{ts(a)},{ts(max(b,a+.05))},c,{t_}\n"
open('c.ass','w').write(ass)
sh('ffmpeg','-y','-v','error','-framerate',str(T['fps']),'-i','frames/%05d.png','-i','mix.wav','-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,noise=alls=4:allf=t,ass=c.ass','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','final/upload.mp4')
sh('ffmpeg','-y','-v','error','-i','final/upload.mp4','-vf','scale=720:1280','-c:v','libx264','-crf','27','-c:a','aac','-b:a','128k','final/phone.mp4')
sh('ffmpeg','-y','-v','error','-i','final/upload.mp4','-vf',f"fps=16/{total},scale=300:-1,tile=8x2",'-frames:v','1','final/sheet.png')
