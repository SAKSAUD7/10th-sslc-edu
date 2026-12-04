import sys, numpy as np, soundfile as sf
dur=float(sys.argv[1]); out_path=sys.argv[2]
sr=48000; t=np.arange(int(sr*dur))/sr
def hz(m): return 440*2**((m-69)/12)
chords=[[48,55,64,71],[45,52,60,67],[41,48,57,64],[43,50,59,62]]
seg=8.0; out=np.zeros_like(t)
for i in range(int(dur/seg)+1):
    c=chords[i%4]; s0=int(i*seg*sr); n=min(int((seg+3)*sr),len(t)-s0)
    if n<=0: break
    tt=np.arange(n)/sr; env=np.minimum(1,tt/2.5)*np.minimum(1,np.maximum(0,(seg+3-tt)/3.0))
    x=sum(np.sin(2*np.pi*hz(m)*tt+0.3*np.sin(2*np.pi*0.2*tt))*(0.6 if k==0 else 0.35) for k,m in enumerate(c))
    x+=0.15*np.sin(2*np.pi*hz(c[0]-12)*tt); out[s0:s0+n]+=x*env
for j in range(int(dur/2)):
    s0=int(j*2*sr); c=chords[(j//4)%4]; m=c[(j*3)%4]+12; n=int(1.6*sr)
    if s0+n>len(t): break
    tt=np.arange(n)/sr; out[s0:s0+n]+=0.12*np.sin(2*np.pi*hz(m)*tt)*np.exp(-tt*2.2)
out/=np.abs(out).max(); out*=0.9*np.minimum(1,t/3)*np.minimum(1,(dur-t)/4)
sf.write(out_path,np.stack([out,out],1).astype(np.float32),sr)
