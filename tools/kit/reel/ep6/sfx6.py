import numpy as np, wave, json, sys
sys.path.insert(0,'/tmp/claude-0/reel3/tools')
SR=48000
tl=json.load(open('timeline.json')); O,N=tl['old'],tl['new']
def m(t):
    for i in range(len(O)-1):
        if t<O[i+1] or i==len(O)-2: return N[i]+(t-O[i])/(O[i+1]-O[i])*(N[i+1]-N[i])
DUR=33.9; out=np.zeros(int(SR*DUR)+SR); rng=np.random.default_rng(61204)
def add(sig,t,g=1.0):
    i=int(t*SR); n=min(len(sig),len(out)-i); out[i:i+n]+=sig[:n]*g
def whoosh(d=0.45,up=True):
    n=int(d*SR); x=rng.standard_normal(n); y=np.zeros(n); s=0
    for i in range(n):
        k=(i/n) if up else 1-i/n; c=0.02+0.5*k**1.5; s+=c*(x[i]-s); y[i]=s
    t=np.arange(n)/SR; return y*np.sin(np.pi*t/d)**2*1.6
def thump(f0=110):
    n=int(0.25*SR); t=np.arange(n)/SR; f=f0*np.exp(-t*18)+45
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14)*0.9
def pop():
    n=int(0.09*SR); t=np.arange(n)/SR; f=900+1400*np.exp(-t*60)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*45)*0.55
def ding(f=1567.98,dec=2):
    n=int(0.8*SR); t=np.arange(n)/SR
    s=sum(a*np.sin(2*np.pi*f*mm*t)*np.exp(-t*(3+2*mm)) for mm,a in [(1,1),(2.0,.35),(2.76,.2),(5.4,.08)])
    return s*np.minimum(1,t/0.002)*0.32
def knock():
    n=int(0.12*SR); t=np.arange(n)/SR; x=rng.standard_normal(n)*np.exp(-t*60)*0.5
    return x+np.sin(2*np.pi*180*t)*np.exp(-t*40)*0.8
def bell(rep):
    y=np.zeros(int(0.09*SR*rep+1.2*SR))
    for k in range(rep):
        b=ding(1046.5); i=int(k*0.09*SR); y[i:i+len(b)]+=b*(0.8 if k%2 else 1)
    return y*0.7
def sad():
    n=int(0.9*SR); t=np.arange(n)/SR; f=440*np.exp(-t*0.9)
    return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.08*np.exp(-t*2)
add(whoosh(0.5,False),m(0.0)-0.05 if m(0.0)>0.05 else 0,0.5); add(thump(),m(0.7),0.7)
for t in [.25,1.9,3.4,5.6,9.0,11.0,14.0,16.6,19.0]: add(pop(),m(t),0.6)
for t in [3.9,4.4,5.0,5.7,6.3]: add(thump(160),m(t),0.45)
for t in [8.0,8.6]: add(knock(),m(t),0.9)
add(whoosh(),m(9.1)-0.1,0.45); add(thump(),m(9.45),0.4)
for t in [11.6,14.1,16.6]: add(pop(),m(t),0.6)
for t in [14.4,15.4,16.4]: add(ding(),m(t),0.6)
add(ding(2093,3),m(17.6),0.6)
add(sad(),m(19.0),0.8)
add(whoosh(0.4,False),m(21.8),0.5); add(thump(90),m(22.05),0.6)
add(bell(5),m(22.2),0.5)
for t in [22.6,23.1,23.7]: add(pop(),m(t),0.6)
out=out[:int(SR*DUR)]
w=wave.open('sfx.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
st=np.stack([out,out],1); st=st/np.abs(st).max()*0.6
w.writeframes((st*32767).astype('<i2').tobytes()); w.close(); print('ok')
