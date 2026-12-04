import numpy as np, soundfile as sf
sr=48000
def env(n,a=0.005,r=0.2):
    t=np.arange(n)/sr; return np.minimum(1,t/a)*np.exp(-t/r)
def save(name,x): x=x/np.abs(x).max()*0.8; sf.write(f"/tmp/ace/sfx/{name}.wav",np.stack([x,x],1).astype(np.float32),sr)
t=lambda d: np.arange(int(sr*d))/sr
# pop
tt=t(0.12); f=900*np.exp(-tt*18)+300; save("pop", np.sin(2*np.pi*np.cumsum(f)/sr)*env(len(tt),0.002,0.04))
# soft tick
tt=t(0.05); save("tick", np.sin(2*np.pi*2200*tt)*env(len(tt),0.001,0.01))
# whoosh: filtered noise with sweep
tt=t(0.7); n=np.random.randn(len(tt)); 
from scipy.signal import butter, lfilter
out=np.zeros_like(n); seg=len(tt)//20
for i in range(20):
    fc=400+3000*np.sin(np.pi*i/19); b,a=butter(2,[fc*0.6/(sr/2),min(0.99,fc*1.4/(sr/2))],btype='band')
    out[i*seg:(i+1)*seg]=lfilter(b,a,n[i*seg:(i+1)*seg])
w=np.sin(np.pi*tt/0.7)**2; save("whoosh", out*w)
# chime (two notes)
tt=t(1.2); x=np.sin(2*np.pi*880*tt)*env(len(tt),0.003,0.5)
x2=np.zeros_like(tt); s=int(0.09*sr); x2[s:]=np.sin(2*np.pi*1318.5*tt[:-s])*env(len(tt)-s,0.003,0.6)
save("chime", x+0.8*x2+0.2*np.sin(2*np.pi*1760*tt)*env(len(tt),0.003,0.3))
# correct: rising arpeggio
tt=t(0.6); x=np.zeros_like(tt)
for k,fq in enumerate([659,784,1047]):
    s=int(k*0.08*sr); x[s:]+=np.sin(2*np.pi*fq*tt[:-s or None])*env(len(tt)-s,0.002,0.18)
save("correct",x)
# wrong: low double buzz
tt=t(0.45); x=np.sign(np.sin(2*np.pi*150*tt))*0.3+np.sin(2*np.pi*150*tt); e=env(len(tt),0.002,0.12); e2=np.zeros_like(e); s=int(0.2*sr); e2[s:]=e[:-s]
save("wrong", x*(e+e2))
# swell/rise for title
tt=t(1.4); x=sum(np.sin(2*np.pi*f*tt) for f in (220,277.2,329.6,440))*(tt/1.4)**2*np.exp(-np.maximum(0,tt-1.25)*30)
save("rise",x)
# impact/boom for logo
tt=t(1.5); f=120*np.exp(-tt*3)+40; x=np.sin(2*np.pi*np.cumsum(f)/sr)*env(len(tt),0.002,0.5)+0.3*np.random.randn(len(tt))*env(len(tt),0.001,0.05)
save("boom",x)
print("ok")
