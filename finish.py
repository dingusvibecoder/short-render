import json,subprocess,numpy as np,wave
T=json.load(open('timeline.json')); T['total']=max(1,T['total']-20); total=T['total']/T['fps']; SR=44100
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
#MUSIC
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
def clank(): x=tt(.5); return (sum(np.sin(2*np.pi*k_*x+k_)*np.exp(-(8+k_/700)*x) for k_ in (640,1130,1710,2590,3870))*.22+noise(.5,1)*np.exp(-60*x)*.5)
def gong(): x=tt(3); return sum(np.sin(2*np.pi*98*k_*x)*np.exp(-(1+.5*k_)*x)/k_**.7 for k_ in (1,2.02,2.41,3.05,4.2))*.35
def creak(): x=tt(1.1); f0=np.interp(x,[0,.3,.7,1.1],[95,150,120,210]); p=np.cumsum(f0)/SR; return (np.maximum(0,np.sin(2*np.pi*p))**12)*np.sin(2*np.pi*(700+90*np.sin(5*x))*x)*np.sin(np.pi*x/1.1)**.5*.8
def slurp(): x=tt(.9); return noise(.9,3)*np.sin(np.pi*x/.9)*(.5+.5*np.sign(np.sin(2*np.pi*(19+14*x)*x)))*.5
def roar(): x=tt(1.9); f0=np.interp(x,[0,.25,1,1.9],[70,165,120,55])*(1+.05*np.sin(2*np.pi*29*x)); p=2*np.pi*np.cumsum(f0)/SR; return np.tanh(3.2*(np.sin(p)+.6*np.sin(2.01*p)+.4*np.sin(3.02*p)+noise(1.9,7)*.9))*np.minimum(1,x*14)*np.minimum(1,(1.9-x)*2)*.75
def purr(): x=tt(1.8); return noise(1.8,45)*(.5+.5*np.sin(2*np.pi*24*x))**2*np.sin(np.pi*x/1.8)**.7*.9
# the score: a plucked lute, a low drone and drums; it follows the story
def lute(k,d=1.2,br=.5):
    fq=hz(k); N=int(SR/fq); e=rs.uniform(-1,1,N); e=np.convolve(e,np.ones(3)/3,'same'); L=int(d*SR); o=np.zeros(L+N); o[:N]=e
    for j in range(N,L,N-1):
        w_=min(N-1,L-j); o[j:j+w_]=.996*((1-br)*o[j-N+1:j-N+1+w_]+br*o[j-N:j-N+w_]) if j-N+1>=0 else 0
    return o[:L]*np.exp(-1.6*tt(d)[:L])
def drum(g=1): x=tt(.5); return (np.sin(2*np.pi*(58*x+30*(1-np.exp(-22*x))/22))*np.exp(-9*x)+noise(.5,30)*np.exp(-30*x)*.3)*g
def drone(k,d): x=tt(d); return sum(np.sin(2*np.pi*hz(k)*h_*x*(1+dt))/h_**1.4 for h_ in (1,2,3,4) for dt in (0,.0015))*np.minimum(1,x*3)*np.minimum(1,(d-x)*3)*.25
at_={l['shot']:l['start']-.22 for l in T['lines']}; B=60/112; i=0; t=0; CH=[(50,(62,65,69,74)),(46,(62,65,70,74)),(48,(60,64,67,72)),(45,(61,64,69,73))]; CH2=[(50,(62,66,69,74)),(55,(62,67,71,74)),(47,(62,66,71,74)),(57,(61,64,69,73))]
PAT=(0,2,1,3,2,1,3,2)
while t<total-.2:
    calm=t<at_['midnight']; fight=at_['eye']<=t<at_['beg']; quiet=at_['midnight']<=t<at_['eye'] or at_['walk']<=t<at_['sit']; end=t>=at_['end']
    bass,nn=(CH2 if at_['sit']<=t<at_['end'] else CH)[(i//8)%4]
    if fight:
        if i%2==0: put(drum(),t,.42)
        if i%8 in (3,6,7): put(drum(),t,.26)
        put(lute(nn[PAT[i%8]]-12,.5,.35),t,.3)
        if i%8==0: put(drone(bass-12,B*4),t,.34)
    elif quiet:
        if i%8==0: put(drone(38,B*4.3),t,.22)
        if i%8 in (0,1): put(drum(),t,.2)
    else:
        put(lute(nn[PAT[i%8]],1.0),t,.3 if i%4==0 else .22)
        if i%8==0: put(lute(bass-12+12,1.8,.5),t,.3); put(drone(bass-12,B*4),t,.08)
        if i%8 in (0,4) and not end: put(drum(),t,.14)
    t+=B/2; i+=1
if BED=='water': put(noise(total,60)*(.6+.4*np.sin(2*np.pi*.23*tt(total))),0,.10)
if BED=='wind': put(noise(total,90)*(.6+.4*np.sin(2*np.pi*.17*tt(total))),0,.14)
if BED=='forest':
    put(noise(total,90),0,.07)
    for j in range(int(total/1.7)):
        x=tt(.18); f0=rs.uniform(2500,3900); put(np.sin(2*np.pi*(f0*x+2500*x*x))*np.sin(np.pi*x/.18)**2*(1+np.sin(2*np.pi*22*x))/2,j*1.7+rs.uniform(0,1),.05)
for l in T['lines']:
    s=l['start']-.22; d=l['dur']
    put(whoosh(.3),max(0,s-.08),.13)
    for shot,at_,name,gain,every in SFX:
        if shot!=l['shot']: continue
        fn=globals()[name]; t_=at_ if at_>=0 else d+at_
        while True:
            put(fn(),s+t_,gain)
            if not every: break
            t_+=every
            if t_>d: break
out=np.tanh((v*1.15+m*(1-.45*np.minimum(1,np.convolve(np.abs(v),np.ones(2000)/2000,'same')*8)))*1.05)*.93
w=wave.open('mix.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
def ts(s): return '%d:%02d:%05.2f'%(s//3600,(s%3600)//60,s%60)
ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: c,Lato Black,104,&H00FFFFFF,&H00100810,&H90000000,1,7,4,2,60,60,610
Style: h,Lato Black,56,&H00FFFFFF,&H00180C14,&H00180C14,1,7,3,8,60,60,250

[Events]
Format: Layer, Start, End, Style, Text
"""
# captions use the written script (the recogniser only supplies the timing), and never overlap
from script import LINES,HOT
import re
text={k:t for k,_,_,t in LINES}
ev=[]
for l in T['lines']:
    words=text[l['id']].split()
    h=l['words'] or [['',l['start'],l['start']+l['dur']]]
    at=lambda q: h[min(len(h)-1,int(q*len(h)))][1]+0 if q<1 else h[-1][2]
    g=[]
    for j,wd in enumerate(words):
        g.append((wd,at(j/len(words))))
        if 1:
            ev.append([g[0][1],at((j+1)/len(words))+.12,g[0][0]]); g=[]
for i,(a,b,t_) in enumerate(ev):
    if i+1<len(ev): b=min(b,ev[i+1][0])
    c_={'r':'{\\c&H3A35FF&}','y':'{\\c&H2BC8FF&}'}.get(HOT.get(re.sub('[^A-Z]','',t_.upper()),''),'')
    if i+1<len(ev) and ev[i+1][0]-b<.25: b=ev[i+1][0]
    ass+=f"Dialogue: 0,{ts(a)},{ts(max(b,a+.05))},c,{{\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100)}}{c_}{t_}\n"
S_={l['shot']:l['start']-.22 for l in T['lines']}; E_={l['shot']:l['start']+l['dur'] for l in T['lines']}
HUD=[('brock','brock',.9,"SIR BROCK'S SURVIVAL CHANCE",'100%','6BFF5A'),('tip','tip',0,"SIR BROCK'S SURVIVAL CHANCE",'100%','6BFF5A'),('drank','drank',1.1,"SIR BROCK'S SURVIVAL CHANCE",'41%','2BC8FF'),('midnight','midnight',0,"SIR BROCK'S SURVIVAL CHANCE",'12%','2B8CFF'),('eye','eye',0,"SIR BROCK'S SURVIVAL CHANCE",'0.3%','3A35FF'),('end','end',1.3,"THE KING'S SURVIVAL CHANCE",'0.1%','3A35FF')]
for i,(a,b,o,n_,v_,c_) in enumerate(HUD):
    st=S_[a]+o; en=S_[HUD[i+1][0]]+HUD[i+1][2] if i<3 else (S_['run'] if a=='eye' else S_['eye'] if a=='midnight' else total)
    ass+=f"Dialogue: 1,{ts(st)},{ts(en)},h,{{\\fscx90\\fscy90\\t(0,120,\\fscx100\\fscy100)}}{n_}\\N{{\\fs128\\c&H{c_}&}}{v_}\n"
open('c.ass','w').write(ass)
sh('ffmpeg','-y','-v','error','-framerate',str(T['fps']),'-i','frames/%05d.png','-i','mix.wav','-filter_complex','[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,format=gbrp,split[a][b];[b]curves=all=0/0 0.55/0 1/1,scale=270:480,gblur=sigma=9,scale=1080:1920[g];[a][g]blend=all_mode=screen:all_opacity=0.55,eq=saturation=1.12:contrast=1.05,vignette=PI/7,noise=alls=3:allf=t,ass=c.ass[v]','-map','[v]','-map','1:a','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','final/upload.mp4')
sh('ffmpeg','-y','-v','error','-i','final/upload.mp4','-vf','scale=720:1280','-c:v','libx264','-crf','27','-c:a','aac','-b:a','128k','final/phone.mp4')
sh('ffmpeg','-y','-v','error','-i','final/upload.mp4','-vf',f"fps=16/{total},scale=300:-1,tile=8x2",'-frames:v','1','final/sheet.png')
