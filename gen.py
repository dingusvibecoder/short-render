import sys,json,re,os,difflib,torch,torchaudio,numpy as np
from script import S,WHO
from faster_whisper import WhisperModel
from chatterbox.tts import ChatterboxTTS
i,K=map(int,sys.argv[1:3]); torch.set_num_threads(os.cpu_count())
jobs=[(s,a,w,t) for s,L in S.items() for a,w,t in L]+[(s,a,'N2',t) for s,L in S.items() for a,w,t in L if w=='N']
jobs=[j for j in jobs if j[0] in set(['st-ccat', 'st-cchef', 'st-cgym', 'st-cphoto', 'st-cwifi', 'st-hnight1', 'st-hnight2', 'st-hnight3', 'st-hnight4', 'st-hnight5', 'st-kfood', 'st-kpets', 'st-kschool', 'st-ksleep', 'st-kweather', 'st-rnap', 'st-rshadow', 'st-rsneeze', 'st-rspoon', 'st-rstairs', 'st-vambul', 'st-vking', 'st-vrocket', 'st-vsub', 'st-vtank'])] in set(['st-hnight1', 'st-hnight2', 'st-hnight3', 'st-rnap', 'st-rshadow', 'st-rsneeze', 'st-rspoon', 'st-rstairs'])] in ('st-ocean','st-antarctica')][i::K]; M=ChatterboxTTS.from_pretrained(device='cpu'); W=WhisperModel('small.en',compute_type='int8'); os.makedirs('vox',exist_ok=True)
norm=lambda x:re.sub(r'[^a-z0-9 ]','',x.lower())
for s,a,w,t in jobs:
    ref,ex,cfg=WHO[w]; x=t.replace('*','').replace('G P S','GPS'); 
    for k in range(2):
        n=f'vox/{s}-{a}-{w}-{k}'; torch.manual_seed(100*k+7)
        try: y=M.generate(x,audio_prompt_path=f'ref/{ref}.wav' if ref else None,exaggeration=ex+(.12*(k-1)),cfg_weight=cfg,temperature=.75)
        except Exception as e: print('ERR',n,e,flush=True); continue
        torchaudio.save(n+'.wav',y,M.sr,encoding='PCM_S',bits_per_sample=16)
        seg,_=W.transcribe(n+'.wav',word_timestamps=True,language='en'); ws=[(q.word.strip(),round(q.start,3),round(q.end,3)) for g in seg for q in g.words]
        got=norm(' '.join(q[0] for q in ws)); sc=difflib.SequenceMatcher(None,norm(x),got).ratio(); json.dump(dict(s=s,a=a,w=w,k=k,text=t,got=got,score=round(sc,3),dur=round(y.shape[-1]/M.sr,2),words=ws),open(n+'.json','w')); print(n,round(sc,2),got,flush=True)
