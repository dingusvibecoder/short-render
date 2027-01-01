import json,difflib,re,torch,torchaudio,numpy as np
from script import LINES,FPS
from faster_whisper import WhisperModel
from chatterbox.tts import ChatterboxTTS
M=ChatterboxTTS.from_pretrained(device='cpu'); W=WhisperModel('small.en',compute_type='int8')
CAST={'N':('am_adam',.6,.42),'K':('bm_george',.85,.35),'W':('af_bella',.85,.35),'S':('af_nova',1.1,.3),'G':('af_sarah',1.0,.3),'L':('am_puck',.8,.4)}
norm=lambda s:re.sub(r'[^a-z ]','',s.lower())
SR=M.sr; at=.15; out=[]; track=[]
for i,(k,who,shot,text) in enumerate(LINES):
    ref,ex,cfg=CAST[who]; best=None
    for t in range(3):
        torch.manual_seed(31*t+i); y=M.generate(text,audio_prompt_path=f'ref/{ref}.wav',exaggeration=ex+.1*(t-1),cfg_weight=cfg,temperature=.75)
        torchaudio.save('t.wav',y,SR,encoding='PCM_S',bits_per_sample=16)
        seg,_=W.transcribe(torchaudio.functional.resample(y[0].float(),SR,16000).numpy(),word_timestamps=True,language='en'); ws=[(q.word.strip(),q.start,q.end) for g in seg for q in g.words]
        sc=difflib.SequenceMatcher(None,norm(text),norm(' '.join(w[0] for w in ws))).ratio()
        if not best or (sc,-y.shape[-1])>(best[0],-len(best[1])): best=(sc,y[0].numpy(),ws)
        if best[0]>.97: break
    sc,x,ws=best; x=x/np.abs(x).max()*.85
    if ws: a=max(0,int((ws[0][1]-.1)*SR)); b=min(len(x),int((ws[-1][2]+.2)*SR)); x=x[a:b]; ws=[(w,s-a/SR,e-a/SR) for w,s,e in ws]
    SP=1.1   # his narrator is brisk
    torchaudio.save('t.wav',torch.from_numpy(x).float()[None],SR)
    import subprocess; subprocess.run(['ffmpeg','-y','-v','error','-i','t.wav','-af',f'atempo={SP}','-c:a','pcm_s16le','u.wav'],check=True)
    x=torchaudio.load('u.wav')[0][0].numpy(); ws=[(w,a/SP,b/SP) for w,a,b in ws]
    dur=len(x)/SR; print(k,round(sc,2),round(dur,2),flush=True)
    out.append(dict(id=k,who=who,shot=shot,start=at,dur=dur,words=[[w,at+s,at+e] for w,s,e in ws])); track.append((at,x)); at+=dur+.18
total=at+1.6; n=int(total*FPS); mix=np.zeros(int(total*SR)+SR)
for s,x in track: mix[int(s*SR):int(s*SR)+len(x)]+=x
env=[]
for f in range(n):
    c=mix[int(f/FPS*SR):int((f+1)/FPS*SR)]; env.append(float(np.sqrt(np.mean(c*c))) if len(c) else 0)
p=np.percentile([e for e in env if e>.01],92); env=[round(min(1,e/p),2) for e in env]
torchaudio.save('voice.wav',torch.from_numpy(mix[:int(total*SR)]).float()[None],SR)
json.dump(dict(total=n,fps=FPS,lines=out,env=env),open('timeline.json','w'))
print('total',total)
