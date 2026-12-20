# SFX bed for the camp reel: whoosh+thump on each cut, pop on each caption, fizz on chemistry, zap on physics, beeps on robots, ding on the end card.
import numpy as np, wave, sys
SR=44100; cuts=[float(x) for x in open(sys.argv[2]).readline().split()]; DUR=float(open(sys.argv[2]).read().split('\n')[1])
out=np.zeros(int(SR*(DUR+1))); rng=np.random.default_rng(122026)
def add(sig,t,g=1.0):
    i=int(t*SR); n=min(len(sig),len(out)-i); out[i:i+n]+=sig[:n]*g
def whoosh(d=0.42):
    n=int(d*SR); x=rng.standard_normal(n); y=np.zeros(n); s=0
    for i in range(n):
        c=0.015+0.5*(i/n)**1.6; s+=c*(x[i]-s); y[i]=s
    return y*np.sin(np.pi*np.arange(n)/n)**2*1.6
def thump():
    n=int(0.25*SR); t=np.arange(n)/SR; f=100*np.exp(-t*18)+42
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14)
def pop():
    n=int(0.09*SR); t=np.arange(n)/SR; f=800+1600*np.exp(-t*60)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*45)*0.6
def ding(f=1567.98):
    n=int(1.2*SR); t=np.arange(n)/SR
    return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*(3+2*m)) for m,a in [(1,1),(2,0.35),(2.76,0.2)])*0.35
def fizz(d=1.2):
    n=int(d*SR); x=rng.standard_normal(n); m=(rng.random(n)<0.004)*rng.random(n)
    y=np.convolve(m,np.exp(-np.arange(300)/40),'same')*np.sin(2*np.pi*3000*np.arange(n)/SR)
    return (x*0.05+y*0.8)*np.minimum(1,np.arange(n)/(0.1*SR))*np.exp(-np.arange(n)/SR*1.5)
def zap():
    n=int(0.35*SR); t=np.arange(n)/SR; f=2400*np.exp(-t*9)+180
    return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*8)*0.18
def beeps():
    y=np.zeros(int(0.6*SR))
    for k,f in enumerate([1200,1500,1800]):
        n=int(0.08*SR); t=np.arange(n)/SR; i=int(k*0.15*SR); y[i:i+n]+=np.sin(2*np.pi*f*t)*0.25*np.exp(-t*20)
    return y
add(pop(),0.02,0.9); add(whoosh(0.5),0.0,0.35)
for c in cuts: add(whoosh(),c-0.22,0.6); add(thump(),c+0.12,0.6); add(pop(),c+0.22,0.8)
add(fizz(),cuts[0]+0.3,0.7); add(zap(),cuts[1]+0.35,0.9); add(beeps(),cuts[2]+0.4,1.0); add(beeps(),cuts[3]+0.45,0.6)
add(ding(),cuts[5]+0.3,1.0); add(ding(2093),cuts[5]+0.5,0.6)
out=out[:int(SR*DUR)]; out=out/np.max(np.abs(out))*0.89
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
