# Ruwad winter-camp reel: AI stills (#424 raws) + HTML overlays, Ken Burns + xfade. Usage: build.py OUTDIR
import subprocess, sys, os
here=os.path.dirname(os.path.abspath(__file__)); O=sys.argv[1]; R=os.path.abspath(here+'/../../../camps/winter-2026/lab')
S=[('s1','raw-01',2.8,'in'),('s2','raw-02',2.2,'up'),('s3','raw-03',2.2,'in'),('s4','raw-04',2.4,'up'),('s5','raw-05',2.2,'in'),('s6','raw-06',2.6,'up'),('end',None,4.0,'in')]
FPS=30; X=0.3
def run(c):
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
for k,(s,img,d,mv) in enumerate(S):
    n=int(d*FPS); ov=f'{O}/ov-{s}.png'; out=f'{O}/sc{k}.mp4'
    if img:
        zx = "iw/2-(iw/zoom/2)"; zy = "ih*0.30-(ih/zoom*0.30)" if mv=='in' else f"(ih-ih/zoom)*(0.35-0.15*on/{n})"
        z = f"min(1+0.10*on/{n},1.10)" if mv=='in' else "1.08"
        vf=(f"[0:v]scale=-1:3840,crop=2160:3840,zoompan=z='{z}':x='{zx}':y='{zy}':d={n}:s=1080x1920:fps={FPS},format=yuva420p[bg];"
            f"[1:v]format=rgba,fade=in:st={0.0 if k==0 else 0.18}:d=0.22:alpha=1[t];[bg][t]overlay=0:0,format=yuv420p")
        run(['ffmpeg','-y','-i',f'{R}/{img}.jpg','-loop','1','-i',ov,'-filter_complex',vf,'-t',str(d),'-r',str(FPS),'-c:v','libx264','-preset','veryfast','-crf','18',out])
    else:
        vf=f"[0:v]scale=2160:3840,zoompan=z='1+0.04*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={FPS},format=yuv420p"
        run(['ffmpeg','-y','-i',ov,'-filter_complex',vf,'-t',str(d),'-r',str(FPS),'-c:v','libx264','-preset','veryfast','-crf','18',out])
trans=['slideleft','wipeup','slideleft','wipeup','slideleft','fadeblack']
inp=[]; 
for k in range(len(S)): inp+=['-i',f'{O}/sc{k}.mp4']
f=[]; prev='[0:v]'; t=0; cuts=[]
for k in range(1,len(S)):
    t+=S[k-1][2]-X; cuts.append(round(t,2))
    lab=f'[v{k}]'; f.append(f"{prev}[{k}:v]xfade=transition={trans[k-1]}:duration={X}:offset={t:.2f}{lab}"); prev=lab
run(['ffmpeg','-y',*inp,'-filter_complex',';'.join(f),'-map',prev,'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',f'{O}/video.mp4'])
total=t+S[-1][2]
open(f'{O}/cuts.txt','w').write(' '.join(map(str,cuts))+f'\n{total:.2f}\n'); print(cuts,total)
