# Camp-week question stories (23-27/12): question / answer / countdown CTA. Writes qday-camp.html.
OPT=lambda t,k,s,c='':f'<div class="opt {c}" style="top:{t}px"><i>{k}</i><span>{s}</span></div>'
def q(id,tag,h,art,opts):
    return f'<div class="slide" id="{id}1"><div class="top" style="top:170px"><span class="tag">{tag}</span><span class="num">1/3</span></div><div class="h Z" style="top:270px;font-size:92px">{h}</div>{art}'+''.join(OPT(1150+165*i,k,s) for i,(k,s) in enumerate(zip('أبج',opts)))+'<div class="sub" style="top:1650px;color:#FFD84D;font-weight:900">جاوبوا قبل ما تقلبوا… الجواب بالستوري الجاي</div></div>'
def a(id,h,art,card,ask):
    return f'<div class="slide" id="{id}2"><div class="top" style="top:170px"><span class="tag">الجواب</span><span class="num">2/3</span></div><div class="h Z" style="top:260px;font-size:100px">{h}</div>{art}<div class="card" style="top:1130px;text-align:center;font-size:44px">{card}</div><div class="sub" style="top:1530px;color:#FFD84D;font-weight:900;font-size:50px">{ask}</div></div>'
def c(id,big,line,bg):
    return f'<div class="slide" id="{id}3"><img class="ph" src="{R}/{bg}"><div class="fd"></div><img src="logo-white.png" style="position:absolute;left:60px;top:170px;width:170px"><div class="h Z" style="top:940px;font-size:150px;line-height:1.05">{big}</div><div class="sub" style="top:1165px;font-size:48px">{line}<br><b class="y">مخيم الشتا <span class="ltr">28/12 – 6/1</span></b> · ابتدائي وإعدادي</div><div class="cta">سجّلوا هسا عالواتساب<span>0546111668</span></div><div class="sub" style="top:1645px;font-size:40px">معهد رُوّاد · دبورية</div></div>'
R='/home/claude/ruwad-media/camps/winter-2026/lab/raw-all'
svg=lambda b,t=560,h=540:f'<svg style="position:absolute;left:90px;top:{t}px" width="900" height="{h}" viewBox="0 0 900 540">{b}</svg>'
bulb=lambda x,y,on:(f'<circle cx="{x}" cy="{y}" r="120" fill="#FFD84D" opacity=".28"/>' if on else '')+f'<circle cx="{x}" cy="{y}" r="62" fill="{"#FFD84D" if on else "#39615c"}" stroke="#fff" stroke-width="7"/><path d="M{x-22} {y+10} l14 -26 l14 26 l14 -26" fill="none" stroke="{"#a86a00" if on else "#9fd0c9"}" stroke-width="6"/><rect x="{x-28}" y="{y+58}" width="56" height="40" rx="8" fill="#9fd0c9"/>'
def pencil(on): return svg(f'<path d="M190 420 H60 V150 H384 M516 150 H840 V420 H710" fill="none" stroke="{"#3EE08A" if on else "#9fd0c9"}" stroke-width="12"/><g><rect x="268" y="370" width="362" height="100" fill="#FFB52E"/><rect x="268" y="403" width="362" height="34" fill="#F09A12"/><path d="M270 370 L190 420 L270 470 Z" fill="#F3D9A8"/><path d="M218 402 L184 420 L218 438 Z" fill="#222"/><path d="M630 370 L710 420 L630 470 Z" fill="#F3D9A8"/><path d="M682 402 L716 420 L682 438 Z" fill="#222"/></g><rect x="370" y="112" width="0" height="0"/>'+bulb(450,130,on)+'<g transform="translate(20,235)"><rect width="80" height="130" rx="12" fill="#14332F" stroke="#fff" stroke-width="6"/><rect x="25" y="-18" width="30" height="18" fill="#fff"/><text x="40" y="60" font-size="54" font-weight="900" fill="#FFD84D" text-anchor="middle" font-family="L">+</text><text x="40" y="115" font-size="54" font-weight="900" fill="#fff" text-anchor="middle" font-family="L">−</text></g>')
def nail(on):
    coils=''.join(f'<ellipse cx="{300+i*34}" cy="235" rx="17" ry="62" fill="none" stroke="#F0843A" stroke-width="13"/>' for i in range(10))
    clip=lambda x,y,r:f'<g transform="translate({x},{y}) rotate({r})"><path d="M0 0 h70 a16 16 0 0 1 0 32 h-58 a11 11 0 0 1 0 -22 h50" fill="none" stroke="#d6e6e3" stroke-width="8"/></g>'
    clips=(clip(675,195,20)+clip(700,235,-15)+clip(680,270,50)+clip(740,180,60)) if on else (clip(620,480,0)+clip(730,470,12)+clip(520,490,-8)+clip(810,490,5))
    return svg(f'<rect x="215" y="215" width="430" height="40" fill="#b9c7c5"/><path d="M645 215 L690 235 L645 255Z" fill="#b9c7c5"/><rect x="190" y="185" width="28" height="100" rx="8" fill="#94a5a3"/>{coils}<path d="M300 297 V430 H330 M606 297 V430 H470" fill="none" stroke="#F0843A" stroke-width="11"/><rect x="330" y="385" width="140" height="90" rx="12" fill="#14332F" stroke="#fff" stroke-width="6"/><rect x="470" y="410" width="16" height="40" fill="#fff"/><text x="400" y="448" font-size="54" font-weight="900" fill="#FFD84D" text-anchor="middle" font-family="L">−  +</text>{clips}')
def maze(ans):
    s=104; ox=190; oy=6; g=''
    for r in range(5):
        for k in range(5): g+=f'<rect x="{ox+k*s}" y="{oy+r*s}" width="{s-6}" height="{s-6}" rx="14" fill="#14332F" stroke="#4b7d77" stroke-width="4"/>'
    cen=lambda k,r:(ox+k*s+s/2-3,oy+r*s+s/2-3)
    if ans: g+='<path d="'+'M'+' L'.join(f'{x} {y}' for x,y in [cen(*p) for p in PATH])+'" fill="none" stroke="#3EE08A" stroke-width="16" stroke-linejoin="round"/>'
    for t,(k,r) in dict(A=(2,1),B=(3,1),C=(2,2)).items():
        x,y=cen(k,r); okk=ans and t==ANS
        g+=f'<circle cx="{x}" cy="{y}" r="36" fill="{"#3EE08A" if okk else "#FFD84D"}"/><text x="{x}" y="{y+19}" font-size="54" font-weight="900" text-anchor="middle" fill="#14332F" font-family="L">{t}</text>'
    x,y=cen(*PATH[0]); g+=f'<g transform="translate({x},{y})"><rect x="-32" y="-26" width="64" height="56" rx="14" fill="#fff"/><circle cx="8" cy="-2" r="8" fill="#1e8f55"/><circle cx="8" cy="16" r="0"/><circle cx="-12" cy="-2" r="8" fill="#1e8f55"/><path d="M36 -10 L52 2 L36 14Z" fill="#FF5A5A"/></g>'
    return svg(g,450,540)
# robot program: F2, L, F1, R, F0 ... simulate to be certain
def sim(prog,k=0,r=4,d=0):
    D=[(1,0),(0,-1),(-1,0),(0,1)]; p=[(k,r)]     # 0=east, left turn = +1 (counter-clockwise)
    for m in prog:
        if m=='L': d=(d+1)%4
        elif m=='R': d=(d-1)%4
        else:
            for _ in range(m): k+=D[d][0]; r+=D[d][1]; p.append((k,r))
    return p
PATH=sim([2,'L',3,'R',1]); ANS={(2,1):'A',(3,1):'B',(2,2):'C'}[PATH[-1]]; print(PATH,ANS)
cmd='<div class="sub" style="top:%dpx;font-size:44px;font-weight:900;line-height:1.5">'
door=svg('<rect x="520" y="10" width="300" height="520" rx="10" fill="#6b4a2f" stroke="#fff" stroke-width="7"/><circle cx="570" cy="290" r="30" fill="#d6e6e3"/><g fill="#F3C9A0" stroke="#14332F" stroke-width="6"><rect x="60" y="255" width="300" height="86" rx="43"/><rect x="330" y="262" width="150" height="36" rx="18"/></g><rect x="20" y="235" width="170" height="126" rx="30" fill="#3EE08A" stroke="#14332F" stroke-width="6"/><path d="M488 275 l16 -22 l8 24 l18 -14 l-8 28 l20 6 l-24 14" fill="none" stroke="#FFD84D" stroke-width="9" stroke-linejoin="round"/><text x="430" y="200" font-size="80" font-weight="900" fill="#FFD84D" text-anchor="middle" font-family="R">طَق!</text>')
H='''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>
.ph{position:absolute;left:0;top:0;width:1080px;height:1620px;object-fit:cover;object-position:50% 0}
.fd{position:absolute;left:0;right:0;top:560px;bottom:0;background:linear-gradient(rgba(26,67,63,0),#1A433F 32%)}
.cta{position:absolute;left:90px;right:90px;top:1385px;background:#FFD84D;color:#14332F;border-radius:36px;text-align:center;padding:22px;font-weight:900;font-size:50px}.cta span{display:block;font-family:L;font-size:92px;line-height:1.1;direction:ltr}
.Z{font-family:Z,L}</style></head><body><div class="bg"></div><div class="grid"></div>'''
L=lambda s:f'<span class="ltr">{s}</span>'
H+=q('x','سؤال اليوم · علوم سادس','قلم مبري من الجهتين<br>بنص الدائرة… <span class="y">بتضوي؟</span>',pencil(0),['بتضوي','ما بتضوي','بس إذا القلم مبلول'])
H+=a('x','<span class="g">أ</span> · <span class="g">بتضوي!</span>',pencil(1),'رصاص القلم مش رصاص، هو <b>غرافيت</b>.<br>مش معدن، ومع هيك بيوصّل الكهربا.<br>الخشب اللي حواليه عازل.<br><b>تنبيه:</b> بطارية صغيرة بس، ولا مرة بريزة البيت.','مين جاوب أ من أول مرة؟')
H+=c('x','ضل <span class="y ltr">5</span> أيام','دوائر، لمبات وتجارب بإيديهم.','c3.jpg')
H+=q('y','سؤال اليوم · علوم سادس','مسمار + سلك + بطارية<br><span class="y">= شو؟</span>',nail(0),['مغناطيس','لمبة','ولا إشي'])
H+=a('y','<span class="g">أ</span> · <span class="g">مغناطيس!</span>',nail(1),'التيار بيمرّ بالسلك الملفوف، فالمسمار الحديد<br>بيصير <b>مغناطيس كهربائي</b>.<br>قطعنا التيار؟ كل المشابك بتوقع.<br>لفّات أكثر = مغناطيس أقوى.','هيك الرافعات بتحمل حديد')
H+=c('y','ضل <span class="y ltr">4</span> أيام','الليلة '+L('7')+': شو بيصير بعد '+L('3-2-1')+'؟','b1.jpg')
prog=f'قدّام {L(2)} · لفّ شمال · قدّام {L(3)} · لفّ يمين · قدّام {L(1)}'
H+='<div class="slide" id="z1"><div class="top" style="top:170px"><span class="tag">لغز اليوم · برمجة</span><span class="num">1/3</span></div><div class="h Z" style="top:250px;font-size:100px">وين بيوقف <span class="y">الروبوت؟</span></div>'+maze(0)+'<div class="card" style="top:1040px;text-align:center;font-size:46px;line-height:1.6"><b>البرنامج:</b> الروبوت وجهه للسهم الأحمر<br>'+f'قدّام {L(2)} ثم لفّ شمال<br>قدّام {L(3)} ثم لفّ يمين<br>قدّام {L(1)}'+'</div><div class="sub" style="top:1450px;font-size:58px;font-weight:900">'+L('A')+' ولا '+L('B')+' ولا '+L('C')+'؟</div><div class="sub" style="top:1600px;color:#FFD84D;font-weight:900">ردّوا عالستوري بحرف… الجواب بالستوري الجاي</div></div>'
H+=f'<div class="slide" id="z2"><div class="top" style="top:170px"><span class="tag">الجواب</span><span class="num">2/3</span></div><div class="h Z" style="top:250px;font-size:100px">الروبوت وقف على <span class="g ltr">{ANS}</span></div>'+maze(1)+f'<div class="card" style="top:1060px;text-align:center;font-size:44px"><b>الفخ:</b> «لفّ» يعني بيدور محلّه، ما بيمشي.<br>اللي جاوب {L("A")} نسي آخر خطوة.<br>هيك بيفكّر المبرمج: أمر أمر، بالترتيب.</div><div class="sub" style="top:1480px;color:#FFD84D;font-weight:900;font-size:50px">مين حلّها من أول مرة؟</div></div>'
H+=c('z','ضل <span class="y ltr">3</span> أيام','الليلة '+L('7')+': مهمة سرّية، والبطل روبوت.','a1.jpg')
H+=q('u','سؤال اليوم · علوم سادس','بالشتا بتلمس الباب…<br><span class="y">وبتلسعك. ليش؟</span>',door,['المقبض ساخن','شحنات انتقلت من جسمك','المقبض مغناطيس'])
H+=a('u','<span class="g">ب</span> · <span class="g">شحنات</span>',door,'جسمك جمّع <b>شحنات كهربا ساكنة</b>.<br>أول ما لمست المعدن، انتقلت فجأة للمقبض.<br>هاد اسمه <b>تفريغ كهربائي</b>،<br>وأحيانًا بتشوف شرارة صغيرة.','مين انلسع هالأسبوع؟')
H+=c('u','ضل <span class="y">يومين</span>','كهربا ساكنة؟ بالمخيم بيجرّبوها عالبالون.','c4.jpg')
H+=c('t','<span class="y">بكرا</span> بنبلّش','كيمياء · فيزياء · روبوتات · '+L('AI')+' · تحديات','c6.jpg')
H+='<script>document.getElementById(new URLSearchParams(location.search).get("s")).style.display="block";</script></body></html>'
open('qday-camp.html','w').write(H)
