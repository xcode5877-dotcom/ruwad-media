import subprocess, json
X=0.3
G=[ [('1c3',0.6),('1c2',0.6),('1c1',0.6),('1',2.5)],
    [('2a',1.9),('2',2.4)],
    [('3',3.9)],
    [('4a',1.9),('4',2.2)],
    [('5',3.9)],
    [('6a',1.9),('6',2.2)],
    [('7',3.9)],
    [('8',4.0)] ]
TR=['smoothleft','circleopen','smoothleft','circleopen','smoothleft','circleopen','fadeblack']
def run(c): subprocess.run(c,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
D=[]
for i,g in enumerate(G):
    lst=f'out3/g{i}.txt'
    with open(lst,'w') as f:
        for k,d in g: f.write(f"file 'f{k}.png'\nduration {d}\n")
        f.write(f"file 'f{g[-1][0]}.png'\n")
    dur=sum(d for _,d in g); D.append(dur); N=int(dur*30)
    run(['ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-vf',f"fps=30,scale=1080:1920,zoompan=z='1+0.035*on/{N}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,format=yuv420p",'-t',str(dur),'-c:v','libx264','-preset','veryfast','-crf','18',f'out3/s{i}.mp4'])
inp=[]; 
for i in range(len(G)): inp+=['-i',f'out3/s{i}.mp4']
fc=''; prev='[0:v]'; acc=D[0]
for k in range(1,len(G)):
    off=acc-X; o=f'[v{k}]'
    fc+=f"{prev}[{k}:v]xfade=transition={TR[k-1]}:duration={X}:offset={off:.3f}{o};"; prev=o; acc=off+D[k]
fc=fc.rstrip(';')
run(['ffmpeg','-y',*inp,'-filter_complex',fc,'-map',prev,'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','out3/video.mp4'])
# timeline for sfx
starts=[0]; a=D[0]
for k in range(1,len(G)): starts.append(a-X); a=a-X+D[k]
json.dump({'D':D,'starts':starts,'total':a},open('out3/tl.json','w'))
print(starts,a)
