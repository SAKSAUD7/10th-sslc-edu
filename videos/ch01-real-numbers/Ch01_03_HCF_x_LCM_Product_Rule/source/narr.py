import json, sys, os, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
D=sys.argv[1]; only=sys.argv[2:]  # work dir; optional scene ids to regenerate
k=Kokoro("/tmp/kok/kokoro-v1.0.onnx","/tmp/kok/voices-v1.0.bin")
V="af_heart"; SP=0.95
scenes=json.load(open(f"{D}/narration.json"))
os.makedirs(f"{D}/audio",exist_ok=True)
tp=f"{D}/timing.json"; out=json.load(open(tp)) if os.path.exists(tp) else {}
for sc in scenes:
    sid=sc["id"]
    if only and sid not in only: continue
    parts=[]; marks=[]; t=0.0
    for seg in sc["segments"]:
        if isinstance(seg,(int,float)):
            parts.append(np.zeros(int(24000*seg),dtype=np.float32)); t+=seg; marks.append(("pause",round(t-seg,2),seg)); continue
        s,sr=k.create(seg,voice=V,speed=SP,lang="en-us")
        s=s.astype(np.float32); gap=np.zeros(int(sr*0.3),dtype=np.float32)
        d=len(s)/sr; marks.append((seg,round(t,2),round(d,2))); parts+=[s,gap]; t+=d+0.3
    sf.write(f"{D}/audio/{sid}.wav",np.concatenate(parts),24000)
    out[sid]={"dur":round(t,2),"marks":marks}; print(sid,round(t,1),flush=True)
json.dump(out,open(tp,"w"),indent=1)
