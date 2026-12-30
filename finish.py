import json,subprocess,wave,re,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
from script import LINES
T=json.load(open('timeline.json')); FPS=T['fps']; total=T['total']/FPS; SR=44100
def sh(*a): subprocess.run(a,check=True)
sh('ffmpeg','-y','-v','error','-i','voice.wav','-ar',str(SR),'-ac','1','-c:a','pcm_s16le','v.wav')
w=wave.open('v.wav'); v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.0; n=int(total*SR); v=np.pad(v,(0,max(0,n-len(v))))[:n]
rs=np.random.default_rng(3); m=np.zeros(n)
def put(x,t,g=1):
    a=max(0,int(t*SR)); x=x[:max(0,n-a)]; m[a:a+len(x)]+=x*g
def tt(d): return np.arange(int(d*SR))/SR
def bell(f,d=.9): t=tt(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-(4+3*k)*t)/k for k in (1,2.7,5.1))*.4
def whoosh(d=.62): t=tt(d); x=np.convolve(rs.standard_normal(len(t)),np.ones(10)/10,'same'); return x*np.sin(np.pi*t/d)**2

def pop(f=420): x=tt(.08); return np.sin(2*np.pi*(f*x+f*14*x*x))*np.exp(-40*x)
def boom(): t=tt(.9); return np.tanh(2*np.sin(2*np.pi*(40*t+35*(1-np.exp(-9*t))/9)))*np.exp(-4*t)
# a light ticking beat with a soft bass under the voice
hz=lambda k:440*2**((k-69)/12); beat=60/104; t=0; i=0
while t<total-.3:
    x=tt(.05); put(rs.standard_normal(len(x))*np.exp(-120*x),t,.05 if i%2 else .09)
    if i%2==0: x=tt(.4); put(np.sin(2*np.pi*hz([45,45,48,43][(i//8)%4])*x)*np.exp(-6*x),t,.16)
    x=tt(.3); put(np.sin(2*np.pi*hz([69,72,76,72,67,71,74,71][i%8])*x)*np.exp(-11*x),t,.05)
    t+=beat/2; i+=1
NUM=('goose','freeze','hic','jolt','finger')
for l in T['lines']:
    s=l['start']; k=l['shot']
    put(whoosh(),s-.25,.45); put(boom(),s+.3,.4)
    if k in NUM:
        morph=s+min(1.25,l['dur']*.28); put(whoosh(),morph,.4); put(bell(880+90*NUM.index(k),.8),morph+.55,.22)
    if k=='end': put(bell(1318),s+.3,.3); put(bell(1760),s+.5,.3)
    for j,q in enumerate(l['words']): put(pop(380+40*(j%4)),q[1],.09)
out=np.tanh((v*1.15+m*(1-.45*np.minimum(1,np.convolve(np.abs(v),np.ones(2000)/2000,'same')*8)))*1.05)*.93
w=wave.open('mix.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
# captions: a few words build up, the newest one sits in a selection box
F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',84)
text={k:t for k,_,_,t in LINES}; groups=[]
for l in T['lines']:
    words=text[l['id']].split(); h=l['words'] or [['',l['start'],l['start']+l['dur']]]
    when=[h[min(len(h)-1,int(j/len(words)*len(h)))][1] for j in range(len(words))]
    g=[]
    for j,wd in enumerate(words):
        g.append((wd,when[j]))
        if len(g)>=3 or wd[-1] in '.?!,' or j==len(words)-1: groups.append(g); g=[]
starts=[g[0][1] for g in groups]+[total]
os.makedirs('out',exist_ok=True)
for f in range(T['total']):
    t=f/FPS; im=Image.open('frames/%05d.png'%f).convert('RGB').resize((1080,1920),Image.LANCZOS); d=ImageDraw.Draw(im)
    i=max([k for k in range(len(groups)) if starts[k]<=t+.05],default=None)
    if i is not None:
        shown=[w for w,s in groups[i] if s<=t+.05]
        widths=[d.textlength(w,font=F) for w,_ in groups[i]]; sp=30
        W=sum(widths)+sp*(len(widths)-1); size=min(1,960/W)
        x=540-W/2; y=330
        for j,(wd,_) in enumerate(groups[i][:len(shown)]):
            cur=j==len(shown)-1
            if cur:
                box=(x-14,y-10,x+widths[j]+14,y+104); d.rectangle(box,outline=(60,140,255),width=4)
                for cx,cy in ((box[0],box[1]),(box[2],box[3])): d.ellipse((cx-11,cy-11,cx+11,cy+11),fill=(60,140,255))
            d.text((x,y),wd,font=F,fill=(255,255,255) if cur else (150,150,158))
            x+=widths[j]+sp
    im.save('out/%05d.png'%f)
sh('ffmpeg','-y','-v','error','-framerate',str(FPS),'-i','out/%05d.png','-i','mix.wav','-vf','unsharp=5:5:0.4','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','final/upload.mp4')
sh('ffmpeg','-y','-v','error','-i','final/upload.mp4','-vf','scale=720:1280','-c:v','libx264','-crf','27','-c:a','aac','-b:a','128k','final/phone.mp4')
