# Camp week reels 22-27/12: builds scenes, renders with motion.py, designs SFX per scene, mixes.
# Usage: reel3.py NAME WORKDIR MUSIC.mp3 MUSIC_START   -> WORKDIR/NAME-ig.mp4 (SFX only) + NAME-fb.mp4 (music baked)
import sys,os,json,subprocess,wave,re
import numpy as np
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.abspath(here+'/../../..')
name,W,mus,ms=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]); I=root+'/camps/winter-2026/lab/raw-all/'; O=W+'/ov/'
def fx(t,x,y,**k): return dict(type=t,x=x,y=y,**k)
def glow(pts,c='#3ee08a',r=.022,start=.2,mode='on'): return dict(type='glow',pts=pts,color=c,r=r,start=start,mode=mode)
def sc(bg,dur,ov=None,**k): return dict(bg=I+bg,dur=dur,overlay=O+ov+'.png' if ov else None,parallax=.8,**k)
P=['#ff2fb3','#5fc8ff','#ffd84d']
R={
'boom':dict(scenes=[
 sc('h4.jpg',3.0,'a1',move='in',focus=[.55,.4],text_at=0,overlays=[dict(p=O+f'n{3-i}.png',at=i*1.0,to=i+1.0) for i in range(3)],fx=[glow([[.555,.56]],'#ff2fb3',.08,0,'slow'),fx('bubbles',.555,.6,width=.1,color='#ffd1f0')]),
 sc('b2.jpg',2.3,'a2',move='punch',focus=[.52,.35],flash=0,whip=1,text_at=.15,grow=[dict(box=[.24,.36,.45,.57],start=0,dur=.7,to=1.3),dict(box=[.42,.3,.62,.57],start=.12,dur=.8,to=1.32),dict(box=[.59,.38,.79,.57],start=.25,dur=.7,to=1.3)],
   fx=[fx('sparks',.35,.4,color='#ffb3e2',start=0),fx('sparks',.52,.34,color='#bfe9ff',start=.1),fx('sparks',.68,.42,color='#fff3a0',start=.2),fx('bubbles',.52,.5,width=.4,color='#ffffff')]),
 sc('b1.jpg',2.5,'a3',move='in',focus=[.52,.4],whip=-1,grow=[dict(box=[.36,.3,.74,.56],start=0,dur=1.2,to=1.16)],fx=[fx('bubbles',.54,.45,width=.25,color='#fff6c0'),fx('smoke',.54,.3,colors=['#fff3a0','#ffffff'],start=.1,rate=9,rise=110)]),
 sc('c2.jpg',2.4,'a4',move='pan',focus=[.6,.42],whip=1,fx=[glow([[.755,.55]],'#b04dff',.05,.2,'slow'),glow([[.215,.45]],'#ff4d4d',.03,.6,'slow'),fx('bubbles',.4,.45,width=.12,color='#d8ffd0')]),
 sc('c1.jpg',2.1,'a5',move='out',focus=[.45,.4],whip=-1,grow=[dict(box=[.36,.42,.6,.62],start=0,dur=.8,to=1.12)],fx=[fx('bubbles',.48,.5,width=.16,color='#d8ffd0')]),
 dict(card=O+'ae.png',dur=3.4)],
 sfx=[('beep3',0),('pour',0,.2),('boom',1,0),('fizz',1,.05),('fizz',2,.1),('shim',3,.3),('fizz',4,.1)]),
'mission':dict(scenes=[
 sc('a1.jpg',2.7,'b1',move='in',focus=[.4,.45],text_at=0,fx=[glow([[.225,.555],[.3,.56]],r=.018,start=.1),]),
 sc('a3.jpg',2.2,'b2',move='in',focus=[.45,.45],whip=1,fx=[glow([[.44,.56],[.5,.55],[.55,.55]],'#ffd84d',.018,.4)]),
 sc('a4.jpg',2.2,'b3',move='pan',focus=[.5,.4],whip=-1,fx=[glow([[.43,.5]],'#6fe7ff',.02,.4),fx('sparks',.43,.5,color='#bff4ff',start=.5)]),
 sc('a2.jpg',2.4,'b4',move='punch',focus=[.5,.42],whip=1,flash=.45,fx=[glow([[.5,.42],[.61,.42]],r=.04,start=.45),fx('sparks',.555,.4,color='#3ee08a',start=.45)]),
 sc('a5.jpg',2.3,'b5',move='in',focus=[.5,.4],whip=-1,fx=[glow([[.24,.565],[.72,.51]],r=.02,start=.2)]),
 dict(card=O+'be.png',dur=3.4)],
 sfx=[('stamp',0,.02),('beeps',1,.4),('zap',2,.5),('shim',3,.45),('ding',3,.45),('chirp',4,.3)]),
'today':dict(scenes=[
 sc('a6.jpg',3.0,'c1',move='in',focus=[.6,.4],text_at=.05,overlays=[dict(p=O+'c1b.png',at=1.3)],fx=[glow([[.28,.375],[.345,.375]],r=.016,start=.2)]),
 sc('c1.jpg',1.9,'c2',move='punch',focus=[.45,.4],flash=0,whip=1,grow=[dict(box=[.36,.42,.6,.62],start=0,dur=.8,to=1.15)],fx=[fx('bubbles',.48,.5,width=.16,color='#d8ffd0')]),
 sc('b2.jpg',1.9,'c3',move='in',focus=[.52,.38],whip=-1,fx=[fx('bubbles',.52,.45,width=.4,color='#ffffff')],grow=[dict(box=[.24,.3,.8,.57],start=0,dur=1,to=1.1)]),
 sc('h6.jpg',1.9,'c4',move='in',focus=[.6,.35],whip=1,fx=[glow([[.632,.357],[.69,.357]],'#3ee08a',.022,.35)]),
 sc('a2.jpg',1.9,'c5',move='punch',focus=[.5,.42],whip=-1,fx=[glow([[.5,.42],[.61,.42]],r=.035,start=.3)]),
 sc('b6.jpg',1.9,'c6',move='in',focus=[.5,.42],whip=1,fx=[glow([[.5,.55],[.62,.5],[.36,.53]],'#ffd84d',.022,.2,'slow'),fx('sparks',.5,.5,color='#ffd84d',start=.3)]),
 dict(card=O+'ce.png',dur=3.6)],
 sfx=[('msg',0,.05),('msg',0,1.3),('fizz',1,0),('msg',2,.3),('msg',3,.3),('beeps',3,.6),('msg',4,.3),('chirp',4,.6),('msg',5,.3),('ding',5,.6)]),
}
R['ad-jaddeh']=dict(scenes=[
 sc('a6.jpg',3.2,'d1',move='in',focus=[.55,.4],text_at=.05,overlays=[dict(p=O+'d1b.png',at=1.5)],fx=[glow([[.28,.375],[.345,.375]],r=.016,start=.2)]),
 sc('a3.jpg',2.1,'d2',move='punch',focus=[.45,.45],flash=0,whip=1,fx=[glow([[.44,.56],[.5,.55],[.55,.55]],'#ffd84d',.018,.3)]),
 sc('a4.jpg',2.1,'d3',move='pan',focus=[.5,.4],whip=-1,fx=[glow([[.43,.5]],'#6fe7ff',.02,.4),fx('sparks',.43,.5,color='#bff4ff',start=.4)]),
 sc('a2.jpg',2.5,'d4',move='punch',focus=[.5,.42],whip=1,flash=.45,fx=[glow([[.5,.42],[.61,.42]],r=.04,start=.45),fx('sparks',.555,.4,color='#3ee08a',start=.45)]),
 sc('b2.jpg',2.1,'d5',move='in',focus=[.52,.36],whip=-1,grow=[dict(box=[.24,.36,.45,.57],start=0,dur=.7,to=1.25),dict(box=[.42,.3,.62,.57],start=.1,dur=.8,to=1.28),dict(box=[.59,.38,.79,.57],start=.2,dur=.7,to=1.25)],fx=[fx('bubbles',.52,.48,width=.4,color='#ffffff')]),
 dict(card=O+'de.png',dur=4.2)],
 sfx=[('rain',0,0),('msg',0,.08),('msg',0,1.5),('beeps',1,.4),('zap',2,.4),('shim',3,.45),('ding',3,.45),('chirp',3,.9),('fizz',4,.05)])
if name=='holidays':
    j=json.load(open(here+'/scenes-v2.json'))
    for s in j['scenes']:
        if 'bg' in s: s['bg']=root+'/camps/winter-2026/lab/v2/'+os.path.basename(s['bg'])
        for k in ('overlay','card'):
            if k in s: s[k]=W+'/ov2/'+os.path.basename(s[k]).replace('ov2-','')
    del j['scenes'][2]   # coloured smoke is not in the 5-day programme
    R[name]=dict(scenes=j['scenes'],sfx=[('rain',0,0),('buzz',0,.6),('buzz',0,1.6),('boom',1,0),('fizz',1,.05),('pour',2,.05),('shim',2,.6),('hum',3,.05),('zap',3,.3),('chirp',4,.45),('beeps',4,.85)])
c=R[name]; js=f'{W}/{name}.json'; json.dump(dict(xfade=.17,scenes=c['scenes']),open(js,'w')); v=f'{W}/{name}-v.mp4'
if '--audio' not in sys.argv: subprocess.run([sys.executable,here+'/motion.py',js,v],check=True)
J=v+'.json'; sfx=f'{W}/{name}-sfx.wav'
if c['sfx'] is None: subprocess.run([sys.executable,here+'/sfx2.py',sfx,J],check=True)
else:
    src=open(here+'/sfx2.py').read().split('\nc=cuts')[0]; sys.argv=['x',sfx,J]; g={}; exec(src,g)
    add=g['add']; cuts=g['cuts']; st=[0]+cuts; SR=g['SR']; T=lambda d:np.arange(int(d*SR))/SR
    def tone(f,d,k): t=T(d); return np.sin(2*np.pi*f*t)*np.exp(-t*k)
    def boom(): t=T(.9); f=70*np.exp(-t*5)+34; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*4)*1.2+g['rng'].standard_normal(len(t))*np.exp(-t*12)*.35
    def msg(): a=tone(880,.12,20); b=tone(1318,.2,16); o=np.zeros(int(.3*SR)); o[:len(a)]+=a; i=int(.08*SR); o[i:i+len(b)]+=b[:len(o)-i]; return o*.5
    def stamp(): return np.concatenate([g['thump']()*1.3])+0
    for x in cuts: add(g['whoosh'](),x-.2,.65); add(g['thump'](),x+.05,.65); add(g['pop'](),x+.3,.7)
    for e in c['sfx']:
        k,i=e[0],e[1]; t=st[i]+(e[2] if len(e)>2 else 0)
        if k=='beep3':
            for n in range(3): add(tone(740,.22,9),n,.7); add(g['thump'](),n,.5)
            add(tone(1480,.3,8),2.75,.35)
        else: add(dict(rain=lambda:g['rain'](cuts[0])*.6,buzz=g['buzz'],hum=g['hum'],pour=g['pour'],boom=boom,fizz=lambda:g['fizz'](1.6),shim=g['shimmer'],stamp=stamp,beeps=g['beeps'],zap=g['zap'],ding=g['ding'],chirp=g['chirp'],msg=msg)[k](),t,.95)
    add(g['ding'](),cuts[-1]+.25,1); add(g['ding'](2093),cuts[-1]+.45,.6)
    o=g['out'][:int(SR*g['DUR'])]; o=o/np.max(np.abs(o))*.89
    w=wave.open(sfx,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype('<i2').tobytes()); w.close()
D=json.load(open(J))['total']; enc=['-c:v','libx264','-preset','slow','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-t',str(D),'-movflags','+faststart']
def run(a): subprocess.run(['ffmpeg','-y','-v','error']+a,check=True)
run(['-i',v,'-i',sfx]+enc+[f'{W}/{name}-ig.mp4'])
run(['-i',v,'-i',sfx,'-ss',str(ms),'-i',mus,'-filter_complex',f'[2:a]loudnorm=I=-17:TP=-2,afade=t=in:d=0.15,afade=t=out:st={D-.8}:d=0.8[m];[1:a]volume=0.75,aformat=channel_layouts=stereo[s];[m][s]amix=inputs=2:normalize=0,alimiter=limit=0.9[a]','-map','0:v','-map','[a]']+enc+[f'{W}/{name}-fb.mp4'])
