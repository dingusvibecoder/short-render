import json,subprocess,numpy as np,wave
T=json.load(open('timeline.json')); total=T['total']/T['fps']; SR=44100
def sh(*a): subprocess.run(a,check=True)
sh('ffmpeg','-y','-v','error','-i','voice.wav','-ar',str(SR),'-ac','1','-c:a','pcm_s16le','v.wav')
w=wave.open('v.wav'); v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.0; n=int(total*SR); v=np.pad(v,(0,max(0,n-len(v))))[:n]
rs=np.random.default_rng(3); m=np.zeros(n)
def put(x,t,g=1):
    a=int(t*SR)
    if a<0: x=x[-a:]; a=0
    if a>=n: return
    x=x[:n-a]; m[a:a+len(x)]+=x*g
def tt(d): return np.arange(int(d*SR))/SR
def bell(f,d=.9): t=tt(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-(4+3*k)*t)/k for k in (1,2.7,5.1))*.4
def whoosh(d=.45): t=tt(d); x=rs.standard_normal(len(t)); x=np.convolve(x,np.ones(12)/12,'same'); return x*np.sin(np.pi*t/d)**2
def boom(): t=tt(1.2); return np.tanh(2*np.sin(2*np.pi*(38*t+40*(1-np.exp(-9*t))/9)))*np.exp(-3*t)
def scratch(): t=tt(.55); return np.sign(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.2,.35,.55],[1400,250,1100,180]))/SR))*.25*np.exp(-2*t)+whoosh(.55)*.4
# soft curious pulse under the voice, a bed of the place, then one sound for each thing that happens
from script import SFX, BED
hz=lambda k:440*2**((k-69)/12)
beat=60/92; i=0; t=0
while t<total-.3:
    x=tt(.35); note=[57,64,60,64,55,62,59,62][i%8]; put(np.sin(2*np.pi*hz(note)*x)*np.exp(-9*x),t,.08)
    if i%8==0: d=beat*4; x=tt(d); put(np.sin(2*np.pi*hz([45,41,43,40][(i//8)%4])*x)*np.minimum(1,x*4)*np.exp(-.7*x),t,.13)
    t+=beat/2; i+=1
def smoothn(x,k): return np.convolve(x,np.ones(k)/k,'same')
def noise(d,k): x=tt(d); return smoothn(rs.standard_normal(len(x)),k)*np.sqrt(k)
def pop(): x=tt(.09); return np.sin(2*np.pi*(260*x+900*x*x*6))*np.exp(-38*x)
def splash(): x=tt(1.4); return (noise(1.4,6)*np.exp(-4*x)+noise(1.4,40)*np.exp(-2*x))*np.minimum(1,x*60)*.6
def blub(): x=tt(.12); f0=rs.uniform(180,420); return np.sin(2*np.pi*(f0*x+900*x*x))*np.sin(np.pi*x/.12)
def crack(): x=tt(.35); return (noise(.35,2)*(rs.random(len(x))>.93)*3+noise(.35,3)*np.exp(-30*x))*np.exp(-6*x)
def click(): x=tt(.06); return noise(.06,2)*np.exp(-80*x)
def smash(): x=tt(.7); return (noise(.7,1)*np.exp(-9*x)+sum(np.sin(2*np.pi*f*x)*np.exp(-11*x) for f in (2100,3400,5200))*.2)
def growl(): x=tt(1.3); f0=70+18*np.sin(2*np.pi*2.3*x); p=2*np.pi*np.cumsum(f0)/SR; return np.tanh(3*(np.sin(p)+.5*np.sin(2*p)+noise(1.3,25)*.8))*np.sin(np.pi*x/1.3)**.6*.7
def gasp(): x=tt(.45); return noise(.45,5)*np.sin(np.pi*x/.45)**2*(1+x*3)*.5
def spray(): x=tt(1.3); return (noise(1.3,1)-noise(1.3,8)*.6)*np.minimum(1,x*12)*np.minimum(1,(1.3-x)*4)*.35
def step(): x=tt(.14); return noise(.14,60)*np.exp(-28*x)
def thud(): return boom()[:int(.3*SR)]
def heart(): x=tt(.5); return (np.sin(2*np.pi*55*x)*np.exp(-22*x))+np.pad(np.sin(2*np.pi*50*x)*np.exp(-22*x),(int(.18*SR),0))[:len(x)]
def scrape(): x=tt(.8); return noise(.8,9)*np.sin(np.pi*x/.8)**2*(.6+.4*np.sin(2*np.pi*27*x))*.5
def ding(): return bell(1318)
if BED=='water': put(noise(total,60)*(.6+.4*np.sin(2*np.pi*.23*tt(total))),0,.10)
if BED=='wind': put(noise(total,90)*(.6+.4*np.sin(2*np.pi*.17*tt(total))),0,.14)
if BED=='forest':
    put(noise(total,90),0,.07)
    for j in range(int(total/1.7)):
        x=tt(.18); f0=rs.uniform(2500,3900); put(np.sin(2*np.pi*(f0*x+2500*x*x))*np.sin(np.pi*x/.18)**2*(1+np.sin(2*np.pi*22*x))/2,j*1.7+rs.uniform(0,1),.05)
for l in T['lines']:
    s=l['start']-.22; d=l['dur']
    put(whoosh(),max(0,s-.1),.28)
    for shot,at_,name,gain,every in SFX:
        if shot!=l['shot']: continue
        fn=globals()[name]; t_=at_ if at_>=0 else d+at_
        while True:
            put(fn(),s+t_,gain)
            if not every: break
            t_+=every
            if t_>d: break
put(bell(1318),total-1.3,.25); put(bell(1760),total-1.1,.25)
out=np.tanh((v*1.15+m*(1-.45*np.minimum(1,np.convolve(np.abs(v),np.ones(2000)/2000,'same')*8)))*1.05)*.93
w=wave.open('mix.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
def ts(s): return '%d:%02d:%05.2f'%(s//3600,(s%3600)//60,s%60)
ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: c,Liberation Sans,78,&H00FFFFFF,&H00101010,&H80000000,1,6,2,2,80,80,560

[Events]
Format: Layer, Start, End, Style, Text
"""
# captions use the written script (the recogniser only supplies the timing), and never overlap
from script import LINES
text={k:t for k,_,_,t in LINES}
ev=[]
for l in T['lines']:
    words=text[l['id']].split()
    h=l['words'] or [['',l['start'],l['start']+l['dur']]]
    at=lambda q: h[min(len(h)-1,int(q*len(h)))][1]+0 if q<1 else h[-1][2]
    g=[]
    for j,wd in enumerate(words):
        g.append((wd,at(j/len(words))))
        if len(g)>=4 or wd[-1] in '.?!,' or j==len(words)-1:
            ev.append([g[0][1],at((j+1)/len(words))+.08,' '.join(x[0] for x in g).upper()]); g=[]
for i,(a,b,t_) in enumerate(ev):
    if i+1<len(ev): b=min(b,ev[i+1][0])
    ass+=f"Dialogue: 0,{ts(a)},{ts(max(b,a+.05))},c,{t_}\n"
open('c.ass','w').write(ass)
sh('ffmpeg','-y','-v','error','-framerate',str(T['fps']),'-i','frames/%05d.png','-i','mix.wav','-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,noise=alls=4:allf=t,ass=c.ass','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','final/upload.mp4')
sh('ffmpeg','-y','-v','error','-i','final/upload.mp4','-vf','scale=720:1280','-c:v','libx264','-crf','27','-c:a','aac','-b:a','128k','final/phone.mp4')
sh('ffmpeg','-y','-v','error','-i','final/upload.mp4','-vf',f"fps=16/{total},scale=300:-1,tile=8x2",'-frames:v','1','final/sheet.png')
