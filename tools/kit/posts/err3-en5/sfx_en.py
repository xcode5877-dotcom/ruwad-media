import numpy as np, wave, sys
SR=44100; DUR=30.4
out=np.zeros(int(SR*DUR)+SR)
rng=np.random.default_rng(91209)
def add(sig,t,g=1.0):
    i=int(t*SR); out[i:i+len(sig)]+=sig[:max(0,len(out)-i)]*g
def env(n,a=0.005,r=0.2):
    t=np.arange(n)/SR; e=np.minimum(1,t/a)*np.exp(-t/r); return e
def whoosh(d=0.45):
    n=int(d*SR); x=rng.standard_normal(n); t=np.arange(n)/SR
    # sweeping one-pole lowpass
    y=np.zeros(n); c0=0.02; c1=0.5; s=0
    for i in range(n):
        c=c0+(c1-c0)*(i/n)**1.5; s+=c*(x[i]-s); y[i]=s
    e=np.sin(np.pi*np.clip(t/d,0,1))**2
    return y*e*1.6
def thump():
    n=int(0.25*SR); t=np.arange(n)/SR; f=110*np.exp(-t*18)+45
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14)*0.9
def pop():
    n=int(0.09*SR); t=np.arange(n)/SR; f=900+1400*np.exp(-t*60)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*45)*0.55
def ding(f=1318.5):
    n=int(0.8*SR); t=np.arange(n)/SR
    s=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*(3+2*m)) for m,a in [(1,1),(2.0,0.35),(2.76,0.2),(5.4,0.08)])
    return s*env(n,0.002,2)*0.32
def beep(f):
    n=int(0.16*SR); t=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*f*t))*0.12*np.exp(-t*12)
def bell(rep=6):  # school bell: rapid hammer on bell
    res=[]
    n=int(0.09*SR*rep+1.2*SR); y=np.zeros(n)
    for k in range(rep):
        b=ding(1046.5); i=int(k*0.09*SR); y[i:i+len(b)]+=b*(0.8 if k%2 else 1.0)
    return y*0.7
add(bell(5),0.0,0.6)
for t in [3.75,6.55,10.79,21.79,26.29]: add(whoosh(),t,0.55); add(thump(),t+0.42,0.55)
for t in [0.1,3.95,6.75,10.99,16.44,21.99,26.6]: add(pop(),t,0.8)
def buzz(d=0.38):
    n=int(d*SR); t=np.arange(n)/SR
    s=np.sign(np.sin(2*np.pi*140*t))+np.sign(np.sin(2*np.pi*147*t))
    return s*0.11*np.minimum(1,t/0.01)*np.exp(-t*3)
add(bell(4),0.0,0.45)
for t,f in [(0.05,660),(0.65,660),(1.25,660),(1.85,1320)]: add(beep(f),t,1.0)
add(pop(),1.9,0.8)
for t in [4.0,8.0,11.6,15.4,19.0,22.8,26.4]: add(whoosh(),t-0.2,0.55); add(thump(),t+0.15,0.55)
for t in [4.35,11.95,19.35,26.7]: add(pop(),t,0.8)
for t in [5.9,13.5,20.9]: add(buzz(),t,0.9)
for t in [8.35,15.75,23.15]: add(ding(1567.98),t,0.9)
add(bell(8),27.0,0.55)
out=out[:int(SR*DUR)]
out=out/np.max(np.abs(out))*0.89
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
