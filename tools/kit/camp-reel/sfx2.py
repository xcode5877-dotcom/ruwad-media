# SFX bed for the camp reel: whoosh+thump on each cut, pop on each caption, fizz on chemistry, zap on physics, beeps on robots, ding on the end card.
import numpy as np, wave, sys
import json
SR=44100; J=json.load(open(sys.argv[2])); cuts=J['cuts']; DUR=J['total']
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
def rain(d):
    n=int(d*SR); x=rng.standard_normal(n); y=np.zeros(n); s=0
    for i in range(n): s+=0.25*(x[i]-s); y[i]=s
    drops=(rng.random(n)<0.0015)*rng.random(n)*3
    return (y*0.25+np.convolve(drops,np.exp(-np.arange(200)/20),'same')*0.3)
def buzz(d=0.5):
    n=int(d*SR); t=np.arange(n)/SR; g=((t*8)%1<0.5)
    return np.sin(2*np.pi*180*t)*0.25*g*np.exp(-t*2)
def hum(d=1.4):
    n=int(d*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*60*t)+0.5*np.sin(2*np.pi*120*t)+0.3*np.sin(2*np.pi*180*t*(1+0.02*np.sin(t*9))))*0.12*np.minimum(1,t/0.2)*np.exp(-t*0.6)
def shimmer(d=1.0):
    n=int(d*SR); t=np.arange(n)/SR; y=np.zeros(n)
    for k,f in enumerate([1760,2217,2637,3520]):
        i=int(k*0.07*SR); m=n-i; tt=np.arange(m)/SR; y[i:]+=np.sin(2*np.pi*f*tt)*np.exp(-tt*4)*0.12
    return y
def pour(d=0.9):
    n=int(d*SR); x=rng.standard_normal(n); y=np.zeros(n); s=0
    for i in range(n): s+=0.08*(x[i]-s); y[i]=s
    return y*np.sin(np.pi*np.arange(n)/n)*1.2*(1+0.5*np.sin(np.arange(n)/SR*60))
def chirp():
    n=int(0.35*SR); t=np.arange(n)/SR; f=900+1800*t/0.35
    return np.sin(2*np.pi*np.cumsum(f)/SR)*0.25*np.exp(-t*4)
c=cuts
add(rain(c[0]),0.0,0.6); add(buzz(),0.6,0.8); add(buzz(),1.6,0.6); add(pop(),0.05,0.7)
for x in c: add(whoosh(),x-0.2,0.65); add(thump(),x+0.05,0.6); add(pop(),x+0.3,0.75)
add(thump(),c[0],0.9); add(fizz(1.8),c[0]+0.02,1.0)
add(fizz(1.5),c[1]+0.05,0.8)
add(pour(),c[2]+0.05,0.6); add(shimmer(),c[2]+0.6,0.9)
add(hum(),c[3]+0.05,0.9); add(zap(),c[3]+0.3,0.7); add(zap(),c[3]+0.9,0.5)
add(chirp(),c[4]+0.45,1.0); add(beeps(),c[4]+0.85,0.8)
add(ding(),c[5]+0.25,1.0); add(ding(2093),c[5]+0.45,0.6)
out=out[:int(SR*DUR)]; out=out/np.max(np.abs(out))*0.89
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
