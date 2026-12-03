import json, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("/tmp/kokoro/kokoro-v1.0.onnx","/tmp/kokoro/voices-v1.0.bin")
V="af_heart"; SP=0.95
scenes=json.load(open("/tmp/ap/narration.json"))
out={}
for sc in scenes:
    sid=sc["id"]; parts=[]; marks=[]; t=0.0
    for seg in sc["segments"]:
        if isinstance(seg,(int,float)):
            sil=np.zeros(int(24000*seg),dtype=np.float32); parts.append(sil); t+=seg; marks.append(("pause",seg)); continue
        s,sr=k.create(seg,voice=V,speed=SP,lang="en-us")
        s=s.astype(np.float32); gap=np.zeros(int(sr*0.25),dtype=np.float32)
        d=len(s)/sr; marks.append((seg,round(t,2),round(d,2))); parts+= [s,gap]; t+=d+0.25
    a=np.concatenate(parts); sf.write(f"/tmp/ap/audio/{sid}.wav",a,24000)
    out[sid]={"dur":round(t,2),"marks":marks}; print(sid,round(t,1))
json.dump(out,open("/tmp/ap/timing.json","w"),indent=1)
