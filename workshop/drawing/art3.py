import random,math
random.seed(7)
o=[];A=o.append
ST,SH,LT,GL='#f4e2bf','#d6b98a','#fff6df','#41608a'
def R(x,y,w,h,f,e=''):A(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" {e}/>')
def C(x,y,r,f,e=''):A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>')
def E(x,y,a,b,f,e=''):A(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="{f}" {e}/>')
def P(d,f,e=''):A(f'<path d="{d}" fill="{f}" {e}/>')
def L(d,s,w,e=''):A(f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>')
A('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 900" width="900" height="900"><defs>
<linearGradient id="sky" x2="0" y2="1"><stop offset="0" stop-color="#3d9bdc"/><stop offset=".55" stop-color="#a9dcf0"/><stop offset="1" stop-color="#ffe9bf"/></linearGradient>
<linearGradient id="lawn" x2="0" y2="1"><stop offset="0" stop-color="#a5cc52"/><stop offset="1" stop-color="#5a9a3a"/></linearGradient>
<linearGradient id="water" x2="0" y2="1"><stop offset="0" stop-color="#8fd3e6"/><stop offset="1" stop-color="#2f86b5"/></linearGradient>
<linearGradient id="path" x2="0" y2="1"><stop offset="0" stop-color="#f7dfa8"/><stop offset="1" stop-color="#e6bd78"/></linearGradient></defs>''')
R(0,0,900,560,'url(#sky)')
for r,a in((130,.18),(95,.28),(68,.45)):C(610,118,r,'#fff3b0',f'opacity="{a}"')
C(610,118,48,'#fff6c9')
def cloud(x,y,s):
    b=[(-70,8,30),(-35,-12,40),(12,-24,48),(55,-4,36),(88,12,24)]
    A(f'<g transform="translate({x} {y}) scale({s})">')
    for dx,dy,r in b:C(dx,dy+9,r,'#cfe6f2')
    R(-72,14,164,34,'#cfe6f2','rx="17"')
    for dx,dy,r in b:C(dx+3,dy,r,'#fff')
    R(-70,6,160,32,'#fff','rx="16"');A('</g>')
def tree(x,y,w,h,c1,c2):
    n=4
    R(x-w*.05,y-h*.12,w*.1,h*.14,'#6b4a34')
    for i in range(n):
        t=i/n;ww=w*(1-.2*i)/2;yy=y-h*.08-h*.21*i
        P(f'M{x-ww} {yy}Q{x-ww*.35} {yy-h*.12} {x} {yy-h*.4}Q{x+ww*.35} {yy-h*.12} {x+ww} {yy}Q{x+ww*.5} {yy+h*.035} {x} {yy}Q{x-ww*.5} {yy+h*.035} {x-ww} {yy}Z',c1)
        P(f'M{x} {yy-h*.4}Q{x+ww*.35} {yy-h*.12} {x+ww} {yy}Q{x+ww*.5} {yy+h*.035} {x+ww*.1} {yy}Q{x+ww*.2} {yy-h*.2} {x} {yy-h*.4}Z',c2)
def bush(x,y,r,c1,c2,c3):
    for dx,dy,k in((-.6,.15,.62),(.6,.12,.65),(0,-.3,.8),(-.3,.3,.6),(.35,.35,.6)):C(x+dx*r,y+dy*r,k*r,c1)
    for dx,dy,k in((-.45,.0,.42),(.65,-.05,.5),(.12,-.45,.62)):C(x+dx*r,y+dy*r,k*r,c2)
    for dx,dy,k in((.75,-.2,.25),(.3,-.65,.3)):C(x+dx*r,y+dy*r,k*r,c3)
def pin(x,y,h=26,w=8):
    R(x-w/2,y-h*.45,w,h*.45,ST);R(x-w/2,y-h*.45,w*.4,h*.45,SH)
    P(f'M{x-w*.75} {y-h*.45}L{x} {y-h}L{x+w*.75} {y-h*.45}Z',ST);P(f'M{x-w*.75} {y-h*.45}L{x} {y-h}L{x} {y-h*.45}Z',SH);C(x,y-h,w*.3,LT)
def parapet(x,y,w,n):
    R(x-4,y-4,w+8,12,LT);R(x-4,y+6,w+8,4,SH)
    s=w/n
    for i in range(n):
        cx=x+s*(i+.5);P(f'M{cx-s*.36} {y-4}v-9q{s*.36} -14 {s*.72} 0v9Z',ST);C(cx,y-10,s*.12,SH)
    pin(x,y,34,10);pin(x+w,y,34,10)
def arch(x,y,w,h,f=GL,rope=True):
    d=f'M{x} {y+h}V{y+w*.55}Q{x+w*.02} {y+w*.1} {x+w/2} {y-w*.12}Q{x+w*.98} {y+w*.1} {x+w} {y+w*.55}V{y+h}Z'
    P(d,f)
    P(f'M{x} {y+h}V{y+w*.55}Q{x+w*.02} {y+w*.1} {x+w/2} {y-w*.12}V{y+w*.1}Q{x+w*.25} {y+w*.25} {x+w*.22} {y+w*.6}V{y+h}Z','#24395e','opacity=".55"')
    if rope:
        L(d[:-1],LT,max(3,w*.14));L(d[:-1],SH,max(1.4,w*.07),f'stroke-dasharray="2 {max(4,w*.18):.1f}"')
def window(x,y,w,h):
    arch(x,y,w,h);L(f'M{x+w/2} {y}V{y+h}M{x} {y+h*.6}H{x+w}',LT,2.4);R(x-5,y+h,w+10,5,LT);R(x-5,y+h+4,w+10,3,SH)
def block(x,y,w,h):
    R(x,y,w,h,ST);R(x,y,w*.1,h,SH,'opacity=".75"');R(x+w*.93,y,w*.07,h,LT)
def flowers(x,y,a,b,cols,n):
    for _ in range(n):
        t=random.random()*6.283;q=math.sqrt(random.random())*.92;px,py=x+a*q*math.cos(t),y+b*q*math.sin(t)
        c=random.choice(cols);C(px,py,4.6,c);C(px+1,py-1,1.7,'#fff7c8')
def swan(x,y,s,f=1):
    A(f'<g transform="translate({x} {y}) scale({s*f} {s})">')
    P('M-34 4Q-40 -20 -8 -16Q14 -14 24 0Q22 14 -6 14Q-30 14 -34 4Z','#fff');P('M-34 4Q-30 14 -6 14Q22 14 24 0Q6 10 -34 4Z','#cfe0ea')
    L('M20 0Q34 -8 26 -24Q18 -40 32 -44','#fff',8.5);C(33,-44,6.5,'#fff');P('M38 -47L51 -41L38 -39Z','#f08a24');C(35,-46,1.7,'#222');P('M-28 -6Q-10 -26 10 -8Q-6 0 -28 -6Z','#eaf3f8');A('</g>')

cloud(150,150,1.0);cloud(770,250,.62);cloud(255,300,.5);cloud(300,62,.42)
for x,y,s_ in((90,275,1.1),(135,250,.8),(545,235,1.1),(590,262,.8),(712,150,.9)):
    L(f'M{x-16*s_} {y-6*s_}q{9*s_} {-7*s_} {16*s_} {5*s_}q{7*s_} {-12*s_} {16*s_} {-5*s_}','#2b4a6b',3.6*s_)
P('M0 440Q120 370 260 420T520 400T760 380T900 420V640H0Z','#8fbfc6')
P('M0 490Q140 430 300 470T600 460T900 450V660H0Z','#76ad8a')
for x,y,r in((30,560,58),(110,520,56),(200,500,50),(380,520,52),(760,500,64),(830,470,70),(890,520,66)):
    bush(x,y,r,'#2f7550','#3f8b58','#62a662')
tree(150,640,110,250,'#276a4b','#3c8a56');tree(820,660,150,400,'#1f5b45','#2f7a52');tree(745,650,90,250,'#276a4b','#3c8a56')
R(0,600,900,70,'#2f7550')
ST2,SH2,LT2='#f0dcb4','#cfae7c','#fff4d8'
def round_arch(x,y,w,h,f=GL):
    P(f'M{x} {y+h}V{y+w/2}A{w/2} {w/2} 0 0 1 {x+w} {y+w/2}V{y+h}Z',f)
    P(f'M{x} {y+h}V{y+w/2}A{w/2} {w/2} 0 0 1 {x+w*.5} {y}V{y+w*.2}Q{x+w*.24} {y+w*.25} {x+w*.22} {y+w*.6}V{y+h}Z','#24395e','opacity=".55"')
    L(f'M{x} {y+h}V{y+w/2}A{w/2} {w/2} 0 0 1 {x+w} {y+w/2}V{y+h}',LT2,max(2.6,w*.12))
def crenel(x,y,w,n):
    R(x-4,y,w+8,8,LT);R(x-4,y+8,w+8,4,SH);s_=w/n
    for i in range(n):R(x+s_*i+s_*.18,y-9,s_*.62,10,ST);R(x+s_*i+s_*.18,y-9,s_*.2,10,SH)
def turret(x,y,h,w=16):
    R(x-w/2,y,w,h,ST);R(x-w/2,y,w*.35,h,SH);R(x-w/2-3,y-4,w+6,7,LT);R(x-w/2-3,y+h*.5,w+6,5,LT)
    P(f'M{x-w/2-1} {y-4}L{x} {y-30}L{x+w/2+1} {y-4}Z',ST);P(f'M{x-w/2-1} {y-4}L{x} {y-30}V{y-4}Z',SH);C(x,y-31,3.4,LT)
B=650
# left wing with orange roof and small corner tower
P('M70 500L104 456H236V500Z','#d85f35');P('M70 500L104 456H122L98 500Z','#ad4327')
for i in range(8):L(f'M{104+i*17} 498L{124+i*14} 458','#bd4e2c',1.8)
P('M58 522L84 492H232V522Z','#ec7a46');P('M58 522L84 492H102L86 522Z','#c4552f')
for i in range(9):L(f'M{92+i*16} 520L{106+i*15} 494','#d4643a',1.8)
R(60,520,170,B-520,ST2);R(60,516,172,7,LT)
for i in range(4):round_arch(82+i*36,540,18,30)
for i in range(4):round_arch(78+i*36,596,26,B-596)
R(60,582,170,6,LT);R(60,588,170,3,SH)
block(0,486,64,B-486);crenel(0,486,64,5)
for i in range(2):round_arch(12+i*26,512,16,30);round_arch(12+i*26,580,16,34)
R(200,418,22,B-418,'#8c7360');R(200,418,8,B-418,'#6d5747');R(196,414,30,8,'#a88d76');P('M198 414L211 384L224 414Z','#7a6251');L('M211 386V366','#4c3a30',3);R(207,440,9,20,'#3b2d2a');R(196,500,30,6,'#a88d76')
# main block
P('M452 402L500 352H650L700 402Z','#8d5f5a');P('M452 402L500 352H520L486 402Z','#6d4547')
for i in range(12):L(f'M{470+i*19} 400L{507+i*12} 354','#7b504e',1.6)
block(440,402,270,60);crenel(440,402,270,18)
for i in range(6):round_arch(470+i*40,424,18,30)
block(440,470,284,B-470);R(436,462,292,8,LT);crenel(440,462,284,17)
for i in range(6):round_arch(464+i*42,490,20,38)
R(436,546,292,7,LT);R(436,553,292,4,SH)
for i in range(2):arch(462+i*52,572,32,B-572,'#4b3a4a')
turret(724,404,84,18)
# porch
block(576,566,132,B-566);crenel(576,566,132,9)
for i in range(3):round_arch(588+i*39,586,30,B-586,'#5a3f4e')
# square tower
block(470,268,92,134);crenel(470,268,92,7);R(466,330,100,6,LT);R(466,336,100,3,SH)
for i in range(3):round_arch(483+i*26,288,15,28)
for i in range(3):round_arch(483+i*26,350,15,30)
turret(562,262,140,15)
# spire
x0=450
def ring(y,w):R(x0-w/2,y,w,7,LT);R(x0-w/2,y+7,w,3,SH)
R(x0-19,400,38,160,ST);R(x0-19,400,13,160,SH);P(f'M{x0-19} 560h38l-19 26Z',SH)
R(x0-16,300,32,100,ST);R(x0-16,300,11,100,SH);round_arch(x0-6,318,13,30);round_arch(x0-6,420,13,34);ring(394,48);ring(300,42)
P(f'M{x0-15} 300L{x0-9} 214H{x0+9}L{x0+15} 300Z',ST);P(f'M{x0-15} 300L{x0-9} 214H{x0-3}L{x0-5} 300Z',SH)
P(f'M{x0-10} 214L{x0-4} 128H{x0+4}L{x0+10} 214Z',ST);P(f'M{x0-10} 214L{x0-4} 128H{x0}L{x0-3} 214Z',SH)
for y,w in((272,34),(244,30),(212,30),(184,22),(156,17)):
    ring(y,w)
    for sx in(-1,1):P(f'M{x0+sx*(w/2-3)-4} {y}l4-16l4 16Z',LT if sx>0 else SH)
L(f'M{x0} 92V44','#5b4a45',3)
C(x0,106,19,'#4c3a44');E(x0+5,100,8,9,'#7c6370');A(f'<g fill="none" stroke="#e5a823" stroke-width="3.2"><ellipse cx="{x0}" cy="106" rx="19" ry="6"/><ellipse cx="{x0}" cy="106" rx="6" ry="19"/></g>');R(x0-8,124,16,6,LT)
# entrance pavilion
block(226,430,190,B-430);crenel(226,430,190,11);turret(228,402,120,22);turret(414,402,120,22)
P('M286 420Q321 372 356 420Z',ST);C(321,404,9,SH);C(321,404,5,LT);pin(321,392,24,8)
cx,cy=321,522
for r,c in((74,SH2),(70,LT2),(61,SH2),(57,ST2)):P(f'M{cx-r} {cy}A{r} {r} 0 0 1 {cx+r} {cy}V{cy+22}H{cx-r}Z',c)
for i in range(13):
    a=math.pi*(i/12);C(cx-65*math.cos(a),cy-65*math.sin(a),4.6,LT if i%2 else '#c79f68')
for i in range(9):
    a=math.pi*(i/8);C(cx-50*math.cos(a),cy-50*math.sin(a),4,'#dfc08c')
P(f'M{cx-43} {cy+4}A43 43 0 0 1 {cx+43} {cy+4}Z',GL);P(f'M{cx-43} {cy+4}A43 43 0 0 1 {cx} {cy-39}V{cy-30}Q{cx-32} {cy-26} {cx-33} {cy+4}Z','#24395e','opacity=".55"')
for i in range(1,6):
    a=math.pi*i/6;L(f'M{cx} {cy+4}L{cx-43*math.cos(a):.1f} {cy+4-43*math.sin(a):.1f}',LT2,2.6)
L(f'M{cx-43} {cy+4}A43 43 0 0 1 {cx+43} {cy+4}Z',LT2,5)
for i in range(2):round_arch(cx-26+i*28,cy+12,24,38)
for x in(246,378):round_arch(x,cy+4,18,42)
R(222,578,198,9,LT);R(222,587,198,5,SH)
for i in range(15):R(228+i*13,566,5,13,LT)
R(222,562,198,5,LT)
for i in range(3):
    round_arch(244+i*56,600,42,B-600,'#e2b98c');round_arch(256+i*56,614,18,B-614)
# terrace and garden
R(0,646,900,254,'url(#path)');R(0,646,900,9,LT);R(0,655,900,6,SH)
for x in range(6,900,46):bush(x,668,15,'#2f7550','#3f8b58','#62a662')
R(0,676,900,224,'url(#path)')
def hl(d,w,k=1):
    L(d,'#1d5732',w,f'transform="translate(0 {w*.62*k:.1f})"');L(d,'#2f8047',w);L(d,'#5fae4a',w*.34,f'transform="translate({w*.08:.1f} {-w*.2:.1f})"')
def norm(t,x,y,w,h):
    out=[];n=0
    for tok in t.split():
        if tok[0].isalpha():out.append(tok)
        else:
            a,b=tok.split(',');out.append(f'{x+float(a)*w:.1f} {y+float(b)*h:.1f}')
    return ' '.join(out)
def maze(x,y,w,h,k,cols,soil='#b9cf72',num=14):
    o_='M 0,.5 Q .02,.1 .2,.08 L .44,0 Q .5,.2 .56,0 L .8,.08 Q .98,.1 1,.5 Q .98,.9 .8,.92 L .56,1 Q .5,.8 .44,1 L .2,.92 Q .02,.9 0,.5 Z'
    P(norm(o_,x,y+k*.5,w,h),'#1d5732');P(norm(o_,x,y,w,h),soil)
    hl(norm(o_,x,y,w,h),k)
    for m in(0,1):
        f=lambda t:' '.join(q if q[0].isalpha() else (lambda a,b:f'{1-float(a) if m else float(a)},{b}')(*q.split(',')) for q in t.split())
        hl(norm(f('M .13,.62 Q .12,.26 .24,.26 Q .39,.28 .37,.56 Q .33,.8 .23,.7 Q .19,.56 .27,.5'),x,y,w,h),k*.72)
    hl(norm('M .5,.33 L .565,.5 L .5,.68 L .435,.5 Z',x,y,w,h),k*.6)
    for fx in(.15,.5,.85):
        for _ in range(num//3):C(x+w*(fx+random.uniform(-.05,.05)),y+h*(.5+random.uniform(-.24,.24)),max(3.2,k*.32),random.choice(cols))
maze(6,694,212,34,8,['#e8413c','#ff8f3c'],num=12)
maze(244,694,186,34,8,['#fff','#ffd23f'],num=12)
maze(-34,750,246,66,11,['#d94fa0','#f58ac2','#fff'],num=24)
maze(240,752,188,60,11,['#ffd23f','#ff8f3c'],num=21)
maze(-30,836,318,92,14,['#e8413c','#ff9d8f','#fff'],num=30)
for x,y,r in((229,708,12),(226,770,17),(446,748,15),(22,738,12)):
    E(x+4,y+r*.95,r*1.1,r*.32,'#c79a55');C(x,y,r,'#2e7a45');C(x+r*.25,y-r*.25,r*.65,'#5aa552')
# two people resting on a green bench, seen from behind
E(382,893,82,9,'#c79a55')
for x in(322,436):R(x,836,7,58,'#174a34')
def sitter(x,shirt,shade,hat,band,hair):
    P(f'M{x-23} 872Q{x-25} 822 {x} 818Q{x+25} 822 {x+23} 872Z',shirt);P(f'M{x-23} 872Q{x-25} 822 {x-4} 818Q{x-14} 836 {x-13} 872Z',shade)
    R(x-6,806,12,16,'#c98f6b');C(x,798,14,hair);E(x,793,25,7.5,band);E(x,791,25,7,hat);P(f'M{x-14} 791Q{x-13} 772 {x} 771Q{x+13} 772 {x+14} 791Z',hat);R(x-14,785,28,5,band)
sitter(356,'#f7f7f2','#d5dde2','#fffaf0','#d9cdb4','#8b7a6a');sitter(406,'#8e3a7c','#6d285e','#f2d48c','#b98a3a','#5b3f33')
for y in(838,853,868):R(316,y,133,9,'#24694a','rx="2"');R(316,y,133,3,'#4a9a72','rx="1"')
# pond
def stones(pts):
    for i,(x,y,r) in enumerate(pts):
        E(x,y+3,r*1.1,r*.8,'#8b8172');E(x,y,r*1.1,r*.8,('#c9bfab','#b8ad98','#d8cfbd')[i%3]);E(x+r*.25,y-r*.25,r*.55,r*.32,'#ebe4d5')
wat='M470 800Q500 742 610 740Q760 728 912 748V912H560Q470 880 470 800Z'
P(wat,'url(#water)')
A('<clipPath id="w"><path d="'+wat+'"/></clipPath><g clip-path="url(#w)" opacity=".42">')
R(560,740,150,72,ST);R(560,740,150,10,'#e8cf9e');R(596,740,34,120,ST);P('M607 852h12l-6 44Z',SH);C(613,846,9,'#4c3a44')
for i in range(5):R(574+i*27,756,13,34,GL,'rx="6"')
A('</g>')
for x,y,w in((500,812,56),(640,872,70),(760,806,60),(560,772,44),(830,872,56),(700,836,50)):L(f'M{x} {y}q{w/4} -6 {w/2} 0t{w/2} 0','#e4f7fb',3.4)
stones([(474,776,17),(464,806,19),(470,838,18),(488,866,20),(518,888,21),(556,900,20),(498,752,16),(530,740,15),(566,735,14),(604,733,15),(642,731,14),(682,731,15),(722,731,14),(764,733,15),(806,736,16),(850,741,17),(892,746,16)])
swan(660,816,1.12);swan(566,846,.74,-1)
for x,y in((742,866),(604,790),(690,772)):E(x,y,19,7,'#3f9a4d');P(f'M{x-9} {y-2}q9 -17 18 0Z','#ff9ec4')
# iris island
stones([(806,884,20),(842,890,22),(878,884,20)])
for i in range(11):
    a=-1.15+i*.23;L(f'M842 878Q{842+30*math.sin(a):.0f} {842} {842+72*math.sin(a):.0f} {872-78*math.cos(a):.0f}',('#3f9a4d','#2e7a45','#7dbb52')[i%3],6)
for x,y in((812,806),(846,792),(878,810)):C(x,y,8,'#7a55c4');C(x-6,y+5,6,'#a97fdd');C(x+6,y+5,6,'#a97fdd');C(x,y+2,3,'#ffd23f')
# right bank
for x,y,r in((752,676,24),(790,690,32),(838,682,38),(886,690,42)):bush(x,y,r,'#2e7a45','#4a9a4b','#7dbb52')
for i in range(74):
    x=random.uniform(738,900);C(x,random.uniform(654+max(0,(790-x)*.12),722),random.uniform(4.4,6.2),random.choice(['#e0245e','#ff5c93','#ff9dbd','#d6336c']))
# pine branch, top right
L('M905 60Q820 70 730 40M880 62Q830 110 770 118M905 130Q860 150 812 190','#5b4030',8)
for x,y,r in((735,38,24),(775,48,28),(820,58,32),(866,48,34),(775,118,24),(815,100,28),(815,188,22),(858,156,30),(895,120,32),(893,20,34)):
    E(x,y+5,r*1.35,r*.52,'#1f5b45');E(x+3,y-1,r*1.1,r*.38,'#2f7a52');E(x+8,y-5,r*.6,r*.17,'#62a662')
A('</svg>');open('art.svg','w').write('\n'.join(o))
