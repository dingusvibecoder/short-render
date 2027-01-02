import sys,json,re,os,gc,difflib,torch,numpy as np,soundfile as sf,librosa
from script3 import LINES,WHO
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
who=['ALEX','JASON','GUS'][int(sys.argv[1])//4]; seed=int(sys.argv[1])%4; torch.set_num_threads(os.cpu_count()); os.makedirs('out',exist_ok=True)
load=lambda n:Qwen3TTSModel.from_pretrained('Qwen/'+n,device_map='cpu',dtype=torch.float32)
W=WhisperModel('small.en',compute_type='int8'); norm=lambda x:re.sub(r'[^a-z ]','',x.lower()).strip()
def hear(x,sr,txt):
    y=librosa.resample(x.astype(np.float32),orig_sr=sr,target_sr=16000); seg,_=W.transcribe(y,word_timestamps=True,language='en'); ws=[(q.word.strip(),round(q.start,3),round(q.end,3)) for g in seg for q in g.words]
    return round(difflib.SequenceMatcher(None,norm(txt),norm(' '.join(w[0] for w in ws))).ratio(),3),ws
def clean(x): x=np.asarray(x,dtype=float).reshape(-1); return x/np.abs(x).max()*.85
ins,ref=WHO[who]; M=load('Qwen3-TTS-12Hz-1.7B-VoiceDesign'); best=None
for k in range(3):
    torch.manual_seed(1000*seed+k); w,sr=M.generate_voice_design(text=ref,language='English',instruct=ins,max_new_tokens=400); x=clean(w[0]); s,ws=hear(x,sr,ref); print('ref',who,seed,k,s,round(len(x)/sr,1),flush=True)
    if best is None or s>best[0]+.02: best=(s,x,sr)
    if s>.97: break
s,x,sr=best; sf.write(f'out/{who}-{seed}-ref.wav',x,sr); del M; gc.collect()
B=load('Qwen3-TTS-12Hz-1.7B-Base'); P=B.create_voice_clone_prompt(ref_audio=(x.astype(np.float32),sr),ref_text=ref); R=[]
for i,(k,w_,shot,st,txt,sub) in enumerate(LINES):
    if w_!=who: continue
    for t in range(5):
        torch.manual_seed(77*i+t)
        try: w,sr=B.generate_voice_clone(text=txt.replace('!!!','!'),language='English',voice_clone_prompt=P,max_new_tokens=120)
        except Exception as e: print('ERR',k,e,flush=True); continue
        x=clean(w[0]); s,ws=hear(x,sr,txt); n=f'{who}-{seed}-{k}-{t}'; sf.write(f'out/{n}.wav',x,sr); R.append(dict(n=n,who=who,seed=seed,id=k,take=t,score=s,dur=round(len(x)/sr,2),words=ws)); print(n,s,round(len(x)/sr,2),' '.join(q[0] for q in ws),flush=True)
json.dump(R,open(f'out/{who}-{seed}.json','w'))
