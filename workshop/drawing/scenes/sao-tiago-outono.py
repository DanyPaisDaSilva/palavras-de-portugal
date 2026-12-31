# from the photo: the yellow fort of São Tiago seen from the sea in low golden light: grey lower bastion with yellow caps and the little round sentry box at its left corner, high ochre walls above it, yellow houses with orange roofs inside, quay and black rocks in front; Funchal climbs the slopes behind, white church dome at the right
import re
skyf('fall',615,200);GR='none';SK=1;GREEN=.45
def crag(pts,cs,seed=1,dens=900,k0=16,k1=46,bed=0,bc='#7a5232',lean=0,e=''):
    """rock face of broken stone inside the outline pts; bed: number of layers, lean: how much the layers sink to the right"""
    q=random.Random(seed);d=pts if isinstance(pts,str) else 'M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'Z';P(d,cs[0],e);ns=[float(v) for v in re.findall(r'-?\d+\.?\d*',d)] if isinstance(pts,str) else [v for p in pts for v in p];xs=ns[0::2];ys=ns[1::2];k=len(o);A(f'<clipPath id="k{k}"><path d="{d}"/></clipPath><g clip-path="url(#k{k})">')
    for _ in range(int((max(xs)-min(xs))*(max(ys)-min(ys))/dens)):
        x,y=q.uniform(min(xs)-20,max(xs)),q.uniform(min(ys),max(ys));w=q.uniform(k0,k1);P(f'M{x:.0f} {y:.0f}l{w*.4:.0f} {-w*.5:.0f}l{w*.4:.0f} {w*.4:.0f}l{-w*.1:.0f} {w*1.1:.0f}l{-w*.5:.0f} {w*.2:.0f}Z',q.choice(cs[1:]),f'opacity="{q.uniform(.35,.7):.2f}"')
    for i in range(bed):
        y=min(ys)+(i+.6)*(max(ys)-min(ys))/bed+q.uniform(-4,4);x=min(xs)
        while x<max(xs):w=q.uniform(40,120);L(f'M{x:.0f} {y+(x-min(xs))*lean:.0f}q{w*.5:.0f} {q.uniform(-6,6):.0f} {w*.85:.0f} {w*.85*lean+q.uniform(-4,4):.0f}',bc,q.uniform(1.6,3.2),f'opacity="{q.uniform(.3,.6):.2f}"');x+=w
    Z()
def clipd(d):k=len(o);A(f'<clipPath id="z{k}"><path d="{d}"/></clipPath><g clip-path="url(#z{k})">')
def foam(x,y,w,s=1,seed=1,slope=0):
    q=random.Random(seed);n=max(2,int(w/(9*s)))
    for i in range(n):t=i/n;C(x+w*t,y+w*t*slope+q.uniform(-4,5)*s,q.uniform(4,9)*s,q.choice(('#fff','#e4f3f4','#fff')))
def crest(x,y,w,s=1,c='#eef9f8',c2='#a9dbd8'):
    L(f'M{x} {y}q{w*.12} {-13*s} {w*.25} {-3*s}t{w*.25} 0t{w*.25} 0t{w*.25} 0',c,5*s);L(f'M{x+w*.06} {y+7*s}q{w*.12} {-9*s} {w*.24} {-2*s}t{w*.24} 0t{w*.24} 0',c2,3*s,'opacity=".8"')
def para(x,y,s,c,c2='#fff'):G(x,y,s);E(6,0,34,6,'#000','opacity=".14"');L('M0 0L-6 -70','#8d5a36',4);P('M-52 -62Q-40 -104 -8 -108Q30 -106 42 -70Q-4 -84 -52 -62Z',c);P('M-24 -71Q-20 -100 -8 -108Q8 -100 14 -75Q-6 -80 -24 -71Z',c2);Z()
def towel(x,y,w,c,c2):P(f'M{x} {y}h{w}l{w*.22} {w*.34}h{-w}Z',c);[P(f'M{x+w*(.1+i*.24)} {y}h{w*.1}l{w*.22} {w*.34}h{-w*.1}Z',c2) for i in range(4)]
def along(pts,t):
    """point at the height y=t on the line pts (sorted by y)"""
    for a,b in zip(pts,pts[1:]):
        if a[1]<=t<=b[1]:return a[0]+(b[0]-a[0])*(t-a[1])/max(1e-6,b[1]-a[1])
    return pts[-1][0]
for x,y,s in((116,52,.8),(352,40,.62),(640,34,.5)):pc(x,y,s,'#fff4e6','#e6c3a4')
lowsun(488,58,30);birds((230,96,1.1),(268,116,.9),(560,92,1));gull(222,34,.0001)
# green-brown mountains, cloud on their tops
def mt(pts,a,b,sd):
    d='M'+'L'.join(f'{x} {y}' for x,y in pts)+'Z';GP(d,a,b);clipd(d);q=random.Random(sd)
    for _ in range(46):x,y=q.uniform(min(p[0] for p in pts),max(p[0] for p in pts)),q.uniform(min(p[1] for p in pts),260);w=q.uniform(26,70);P(f'M{x:.0f} {y:.0f}l{w*.5:.0f} {w*.5:.0f}l{-w*.2:.0f} {w*.8:.0f}l{-w*.5:.0f} {-w*.3:.0f}Z',q.choice(('#3f5a3f','#6a6a45','#8a6a48','#4f6f45')),'opacity=".45"')
    Z()
with evergreen():
    mt([(-5,168),(60,146),(150,142),(230,118),(300,108),(360,100),(420,106),(470,124),(520,140),(560,300),(-5,300)],'#7f7a55','#5f7a4f',3)
    mt([(430,150),(480,116),(540,96),(600,90),(660,96),(720,82),(780,70),(840,50),(905,40),(905,320),(430,320)],'#56704a','#4f7048',6)
for x,y,s in((566,84,.42),(700,76,.5),(866,40,.62),(330,98,.36)):pc(x,y,s,'#fff8ee','#e3cfc0')
GP('M0 290H905V715H760L640 660H-5V300Z','#a9a070','#8d8263')
# ---- the town: hundreds of white houses with orange roofs, small far up, bigger below
with evergreen():
    q=random.Random(5)
    lim=lambda x:172-(x-0)*.02 if x<430 else max(96,176-(x-430)*.17)
    for y in range(110,300,9):
        k=(y-100)/200;x=q.uniform(-6,10)
        while x<900:
            w=9+13*k+q.uniform(-2,4)
            if y>lim(x)+q.uniform(0,26) and q.random()<.78:h=w*.62;R(x,y-h,w,h,q.choice(('#fff','#fff6e6','#fbe6c5','#f5d3ae')));R(x,y-h,w*.2,h,'#8a6a5a','opacity=".25"');P(f'M{x-1.500:.1f} {y-h:.1f}L{x+w*.25:.1f} {y-h-w*.26:.1f}H{x+w*.75:.1f}L{x+w+1.500:.1f} {y-h:.1f}Z',q.choice(('#d9683f','#c9553a','#e07a4c')));(R(x+w*.4,y-h*.7,w*.18,h*.45,'#4a5a70') if w>13 else None)
            elif q.random()<.6 and y>lim(x)-6:bush(x+5,y,5+5*k,'#3f5f3a','#5f7f45','#93a55a')
            x+=w+q.uniform(1,5)
    random.seed(7);town(lambda x:296,-10,905,318,470,25,wall=['#fff','#fffaf0','#fbe6c5','#f7dcae','#f5e3d0'],w0=32,w1=52,h0=28,h1=42)
    P('M-5 470Q30 470 60 500V612H-5Z','#8d8478');stones(0,44,530,600,34,4,9,('#a59b8c','#7a7166','#bdb3a2'))
    random.seed(11);town(lambda x:440,-10,170,470,496,24,wall=['#fff6df','#f7dcae','#fffaf0'],w0=34,w1=50,h0=30,h1=40);town(lambda x:440,700,905,470,480,24,wall=['#fff','#fffaf0'],w0=34,w1=50,h0=30,h1=40)
    # flats
    for x,y,w,h in((34,320,30,52),(270,330,58,40),(420,314,40,34)):R(x,y-h,w,h,'#eef0f0');R(x,y-h,w*.2,h,'#c9cfd6');[R(x+w*.28+a*w*.24,y-h+6+b*11,w*.15,6,'#5f7f9f') for a in range(3) for b in range(int(h//11)-1)]
    for x,y,r in((30,404,20),(66,414,18),(232,372,15),(330,396,16),(100,340,13),(560,330,14),(470,392,14),(14,512,18),(34,524,15),(8,532,14)):bush(x,y,r,'#2f5f38','#4a7f42','#86a550')
    [ft(x,y,s,h) for x,y,s,h in((214,392,.46,'gold'),(384,392,.44,'orange'),(520,372,.42,'gold'),(596,350,.4,'red'),(150,330,.36,'orange'))]
    cyp(664,410,96);cyp(688,416,82);palm(66,440,.62);palm(96,444,.5,-1);palm(620,404,.5)
# white dome of the church, white palace with green shutters, dark trees
R(776,268,62,92,'#fffaf0');R(776,268,16,92,'#d9d5cc');R(768,260,78,10,'#fff');R(768,268,78,4,'#b9b4ad');round_arch(796,288,22,44,'#5a4a45');P('M770 260Q764 218 792 202Q802 194 807 168Q812 194 822 202Q850 218 844 260Z','#fff');P('M770 260Q764 218 792 202Q802 194 807 168Q800 204 792 222Q784 240 788 260Z','#d3d3dc');L('M807 170V142M800 150H814','#e8e4dc',4)
R(844,290,60,60,'#fffaf0');[round_arch(850+i*19,302,13,26,'#5a5a6a') for i in range(3)];P('M838 292L852 274H905V292Z','#d9683f')
with evergreen():[bush(x,y,r,'#2a4f33','#40703c','#7d9545') for x,y,r in((772,376,24),(808,384,30),(850,378,32),(890,386,30),(738,392,20))]
R(640,404,190,52,'#f7f8fa');R(640,404,190,6,'#d5d9de');P('M632 406L652 388H816L838 406Z','#d9683f');P('M632 406L652 388H690L672 406Z','#a8452f');R(714,374,42,22,'#f7f8fa');P('M706 376L735 360L764 376Z','#d9683f');[R(720+i*12,379,8,13,'#5f7f9f') for i in range(3)];[(R(650+i*22,418,9,17,'#41608a'),R(645+i*22,418,5,17,'#2f5a45'),R(659+i*22,418,5,17,'#2f5a45')) for i in range(8)]
P('M700 640H905V714L840 734L760 706Z','#7d6c57');P('M790 676H905V690H810Z','#a5937a')
# rocky slope at the right with the terrace house and its scalloped awning
crag([(770,470),(820,452),(905,448),(905,700),(800,700),(764,640)],('#8a7355','#5a4836','#a98f6a','#6f5b42','#c4a87d'),4,360,12,34);R(830,404,80,54,'#fffaf0');R(830,404,80,8,'#fff');P('M822 406L838 386H905V406Z','#c98f6a');[P(f'M{826+i*18} 414h18l-9 16Z',c) for i,c in enumerate(('#fff','#e8e4dc','#fff','#e8e4dc','#fff'))];R(838,430,68,26,'#4a4a50');[R(836+i*22,414,4,44,'#fff') for i in range(4)]
with evergreen():[bush(x,y,r,'#3a6a35','#5f8f42','#9db555') for x,y,r in((866,494,20),(884,516,18),(852,520,14))]
# ---- the fort, in measures of the photo
A('<g transform="translate(-5 340) scale(.46)">')
Y,YS,YD,YL='#f0b02f','#cf8f1c','#a06a12','#ffd566'
GY,GS,GL_,BR='#a9a294','#7f7a72','#cbc4b4','#6b3a2c'
def quoin(x0,y0,x1,y1,w,sd=1,w2=None):
    """rough brown corner stones from top to bottom"""
    q=random.Random(sd);n=int((y1-y0)/14);w2=w2 or w
    for i in range(n):t=i/n;a=x0+(x1-x0)*t;W_=w+(w2-w)*t;R(a+q.uniform(-7,3),y0+(y1-y0)*t,W_+q.uniform(-3,10),13,q.choice(('#6b3a2c','#54291f','#7d4a38','#5f3328')))
def tur(x,y,w,h,foot=26):
    """round sentry box with its dome; x centre, y foot"""
    R(x-w/2,y-h,w,h,Y);R(x-w/2,y-h,w*.32,h,YS);R(x-w/2-4,y-h-3,w+8,8,YL);R(x-w/2-3,y-6,w+6,7,YL);P(f'M{x-w/2} {y}H{x+w/2}L{x+w*.1} {y+foot}H{x-w*.1}Z',YS);P(f'M{x-w/2-3} {y-h-2}Q{x-w/2} {y-h-w*.75} {x} {y-h-w*.86}Q{x+w/2} {y-h-w*.75} {x+w/2+3} {y-h-2}Z',YL);P(f'M{x-w/2-3} {y-h-2}Q{x-w/2} {y-h-w*.75} {x} {y-h-w*.86}Q{x-w*.2} {y-h-w*.5} {x-w*.16} {y-h-2}Z',YS);C(x,y-h-w*.92,w*.12,YL);R(x-w*.05,y-h*.72,w*.26,h*.34,'#4a3a2c')
def mer(x,y,w,h,d=14):
    P(f'M{x} {y}V{y-h}H{x+w}V{y}Z',Y);P(f'M{x} {y}V{y-h}H{x+w*.24}V{y}Z',YS);P(f'M{x-3} {y-h+2}L{x+d*.7} {y-h-d}H{x+w+d*.7}L{x+w+3} {y-h+2}Z','#8a4a35')
# houses inside
def hip(x0,x1,yt,yb,ridge0,ridge1,c='#d9622f'):P(f'M{x0} {yb}L{ridge0} {yt}H{ridge1}L{x1} {yb}Z',c);P(f'M{x0} {yb}L{ridge0} {yt}H{ridge0+(ridge1-ridge0)*.2+8}L{x0+(x1-x0)*.24} {yb}Z','#a5432a');[L(f'M{ridge0+(ridge1-ridge0)*k/7:.0f} {yt+3}L{x0+(x1-x0)*k/7:.0f} {yb-2}','#a5432a',2.4,'opacity=".5"') for k in range(2,7)]
def fw(x,y,w,h):R(x-4,y-4,w+8,h+8,'#f7e3b0');R(x,y,w,h,'#3f4f66');L(f'M{x+w/2} {y}v{h}M{x} {y+h*.45}h{w}','#f7e3b0',2.4)
R(1190,96,400,100,Y);R(1190,96,60,100,YS);hip(1176,1606,44,104,1214,1566);[fw(x,122,26,40) for x in(1278,1368,1458,1536)]
R(1130,60,62,90,Y);tur(1132,132,34,62)
R(620,118,430,130,Y);R(620,118,120,130,YS);hip(604,1064,52,126,720,930,'#c9652f');[fw(x,162,24,42) for x in(660,706)];[mer(x,140-(x-840)*.06,34,26) for x in(840,900,960,1010)]
R(214,176,100,80,YS);R(214,170,100,8,YL);hip(200,320,150,178,226,290)
R(300,128,120,132,Y);P('M420 128L496 134V240L420 260Z',YS);P('M284 134L384 78L512 138L420 142Z','#d9622f');P('M284 134L384 78L420 142Z','#e8763f');[fw(x,y,20,30) for x in(314,348,384) for y in(150,206)];R(488,176,130,70,YS);C(560,206,17,'#8a5a18');C(560,206,9,'#f7e3b0')
# flag pole with the blue and yellow flag of Madeira
L('M1210 182V-196','#e8e4dc',7);P('M1212 -194q36 -14 66 0t66 0v72q-30 14 -66 0t-66 0Z','#2c5fb8');P('M1256 -199q22 2 44 9v72q-22 -7 -44 -9Z','#f4c02a');L('M1278 -182v38M1262 -163h32','#d9281c',9)
# court, wall with battlements at the side of the upper bastion
P('M480 240L760 228L900 300L840 330L372 262Z','#8f8a80');P('M744 140L900 216V310L744 236Z',YS);[mer(748+i*34,146+i*17,24,24,9) for i in range(4)];[round_arch(764+i*46,184+i*20,20,46,'#5a3d1a') for i in range(3)]
# upper bastion
P('M870 176L1066 158L1660 196V250L1070 210L880 232Z','#8f8264');P('M880 190L1070 170L1660 208V236L1070 200L880 222Z',YL)
P('M898 214L1072 194L1062 452H826L852 330Z',Y);P('M1030 200L1086 194L1062 452H1010Z',YD);P('M1076 196L1546 230L1540 474L1058 452Z',Y);P('M1200 204L1546 230L1540 474L1206 460Z',YS);P('M1290 452Q1296 392 1370 372Q1450 372 1500 410L1530 474L1290 466Z','#8f8a86','opacity=".75"')
L('M892 226L1072 204L1548 240','#5f3f1c',8);P('M1540 228L1620 224L1624 492L1540 440Z',Y);P('M1566 250L1612 250L1614 420L1560 400Z','#a59c90');P('M1612 210L1664 214L1692 462L1624 500Z',GL_);P('M1612 210L1632 212L1650 484L1624 500Z',GS);R(1628,266,24,26,'#4a4a50')
bricks(910,240,100,200,16,YS,.7);bricks(1080,230,110,210,14,YS,.7);bricks(1230,250,290,200,26,YD,.5)
quoin(1066,214,1056,452,14,3);quoin(1532,240,1530,452,24,4);quoin(884,222,860,330,26,8,34)
tur(888,214,48,72,20)
# lower wall at the left with its gate and the battlements
P('M356 256L856 322L826 462L374 406Z',YS);P('M356 256L856 322L853 336L357 270Z','#7a4a24');[mer(x,268+(x-380)*.13,48,24,14) for x in(372,436,502,568,634,700,764)];round_arch(572,342,50,94,'#4a3018');bricks(390,290,180,110,16,YD,.55);bricks(640,320,140,120,14,YD,.55);quoin(792,318,790,456,44,5,52)
P('M88 306L280 358L374 372V404L250 410L96 380Z',YS);[mer(x,y,52,26,16) for x,y in((112,316),(178,328),(246,342),(312,356))];tur(80,300,32,52,18)
P('M282 392L382 362V402L290 420Z',GL_);[R(x,y,16,20,'#5f5a52') for x,y in((296,392),(344,378))]
# lower grey bastion: caps
P('M150 470L330 420L450 420L700 470L960 452L1330 470L1560 470L1640 520V560H150Z','#8a857a')
def cap(p,top):
    a,b,c,d=p;P(f'M{a[0]} {a[1]}L{b[0]} {b[1]}L{c[0]} {c[1]}L{d[0]} {d[1]}Z',top);P(f'M{d[0]} {d[1]}L{c[0]} {c[1]}V{c[1]+44}L{d[0]} {d[1]+44}Z',GY);P(f'M{c[0]} {c[1]}L{b[0]} {b[1]}V{b[1]+40}L{c[0]} {c[1]+44}Z',GS)
CP=((((160,404),(330,414),(262,444),(156,424)),YL),(((346,424),(442,430),(376,464),(338,448)),YL),(((456,436),(690,474),(656,498),(446,462)),GL_),(((700,474),(956,456),(926,488),(676,502)),YL),(((988,456),(1098,456),(1064,486),(986,478)),YL),(((1128,452),(1330,470),(1216,500),(1124,480)),GL_),(((1368,466),(1558,478),(1552,502),(1410,500)),GL_))
[cap(*c) for c in CP]
P('M152 472L640 534L628 668L140 594Z',GS);P('M640 534L1104 526V674L690 682Z',GL_);P('M1100 526L1240 512L1222 694L1100 674Z',GS);P('M1240 540L1640 536L1660 692H1230Z',GY);[L(d,'#5f5a52',5) for d in('M152 474L640 536','M640 536L1104 528L1236 516','M1240 544L1640 540')]
bricks(170,500,440,90,34,'#6b665e',.7);bricks(710,550,370,110,34,'#a59d8d',.8);bricks(1270,560,350,110,30,'#8a8478',.8);P('M430 584L632 548L629 620Z','#5f5a56','opacity=".35"')
quoin(640,536,646,682,40,6,48);quoin(1226,512,1218,690,38,7);quoin(1624,540,1640,690,28,9)
R(112,456,40,150,GS);R(112,456,14,150,'#5f5a52');tur(132,456,36,58,10)
P('M1660 510L1712 516L1724 580L1664 640Z','#e3ddd0')
# yellow wall at the right
P('M1676 240L1912 312V392L1682 336Z',Y);P('M1676 240L1912 312V324L1677 252Z',YL);P('M1682 336L1912 392V408L1684 352Z','#7a2f28');P('M1690 392L1900 408L1860 452L1694 446Z','#d5cbb8')
# quay
P('M-5 566L140 594L628 668L1222 696L1660 692L1930 770L1836 796L1650 738L1250 744L520 748L-5 654Z','#d3c6ae');P('M-5 566L140 594L628 668L1222 696L1660 692V700L1222 706L624 680L138 604L-5 576Z','#8f8676','opacity=".6"');P('M-5 654L520 748L1250 744L1650 738L1836 796V850L1640 790L1250 796L520 800L-5 704Z','#5a4d3f');[L(d,'#a89c86',3,'opacity=".7"') for d in('M180 604L110 676','M320 626L250 700','M460 646L400 726','M600 668L540 746','M760 680L740 746','M900 686V746','M1050 690L1060 744','M1400 700L1420 740','M1540 698L1570 738')]
Z()
# ---- sea with black rocks
W0=len(o);A(f'<defs>{grad("mar",(0,"#3f86a5"),(1,"#1f4f7a"))}</defs>');P('M-5 664L240 708L580 706L760 703L840 730L905 712V905H-5Z','url(#mar)')
for x,y,w,s in((10,712,120,.5),(20,770,110,.7),(30,850,130,.9),(770,770,110,.7),(760,850,130,.9),(620,884,120,.9)):crest(x,y,w,s,'#e4f0f2','#7fb5c9')
RC=('#4a3c33','#5f4d3f','#3a2f2a','#75604b')
def reef(pts,sd):
    q=random.Random(sd)
    for x,y,r in sorted(pts,key=lambda p:p[1]):
        E(x,y+3,r*1.25,r*.3,'#e9f3f2','opacity=".85"')
        for _ in range(3):rock(x+q.uniform(-r*.6,r*.6),y+q.uniform(-4,4),r*q.uniform(.55,.9),q.choice(RC))
        P(f'M{x-r*.2:.0f} {y-r*.7:.0f}l{r*.3:.0f} {-r*.16:.0f}l{r*.3:.0f} {r*.24:.0f}Z','#c9974f','opacity=".75"')
reef([(150,716,22),(196,724,26),(244,730,24),(292,732,28),(344,738,30),(398,734,28),(450,738,32),(506,736,28),(560,732,28),(614,732,26),(664,728,24),(712,726,20),(230,768,30),(288,776,36),(350,780,40),(416,782,38),(480,784,42),(544,780,38),(606,778,36),(662,768,28),(300,822,36),(366,834,42),(436,838,40),(506,832,38),(570,824,32),(384,880,28),(460,886,30),(56,744,20),(92,752,26),(66,790,22),(116,780,24),(28,776,14),(190,874,30),(222,880,20)],4)
[(C(x+rnd(-20,20),y-rnd(0,30),rnd(3,8),pick(('#fff','#e4f0f2')))) for x,y in((686,790),(248,842),(604,858),(150,850)) for _ in range(11)]
KEEP.append((W0,len(o)))
# people on the quay: an angler, walkers, two who sit in the last sun
def q_(x,y,h,*a,**k):person(x,y,h,*a,**k)
q_(96,652,44,'#c9301f','#2d3340',neck='#f3e6cd',arms=[(HOLD,None),(FWL,None)]);L('M83 624L30 588','#5a3d2c',2.4);L('M30 588Q22 640 24 704','#fff',1.2)
q_(214,664,46,'#2f6a8f','#4a3a30','#b9b4ad',hat='flat',neck='#e0a83a');q_(238,667,44,'#8a4a8f','#4a3a50','#d9d5cc',SKIN[0],skirt=True,neck='#f3e6cd');dog(268,672,.24,'#f3ead8','#8a5a36')
q_(430,676,46,'#e0a83a','#3f4f6a','#4a3426',SKIN[1],arms=[(UP,None),(DNR,None)],neck='#c9452f');q_(456,678,36,'#d9452f','#2f5f8f','#8a5a2c',hat='wool');q_(640,676,46,'#3f7a52','#2d3340','#4a3426',SKIN[2]);q_(662,676,44,'#fff6e2','#5a4a6a','#8a5a2c',skirt=True,neck='#c9452f')
[bust(x,y,40,c,hair=h,hat=t) for x,y,c,h,t in((500,434,'#c9301f','#4a3426','straw'),(522,435,'#2f6a8f','#8a5a2c',None),(600,440,'#e0a83a','#2b2320',None))]
# fishing boat coming home, gulls, cormorant drying its wings
with evergreen():
    E(806,834,86,10,'#17415f','opacity=".5"');bust(776,806,84,'#f4b41a',hair='#b9b4ad',skin=SKIN[1],hat='wool',hatc='#2f6a8f',arms=[(UP,None),(HOLDR,None)]);G(806,824,1.12);P('M-76 -26Q0 -10 78 -44L62 6Q0 18 -58 8Z','#2c6fb0');P('M-76 -26Q0 -10 78 -44L74 -32Q0 2 -72 -14Z','#f4c02a');P('M-72 -14Q0 2 74 -32L71 -24Q0 9 -69 -7Z','#d9362b');R(2,-62,38,42,'#fffaf0');R(-3,-66,48,7,'#d9362b');R(8,-54,11,13,'#41608a');R(24,-54,11,13,'#41608a');L('M50 -34V-92','#5a3d2c',3);C(50,-92,4,'#f4c02a');Z();foam(730,834,60,.9,5)
    bust(56,856,70,'#2f6a8f',hair='#4a3426',hat='straw',skin=SKIN[2],arms=[(HOLD,None),(HOLDR,None)]);rowboat(66,872,.92,'#c9452f','#fff6e2');None
    None
    gull(700,846,.95,-1);stand(478,744,1.0);stand(372,790,.9,-1);G(192,862,.92);L('M-3 -6V6M5 -6V6','#2b2b2b',2.4);P('M-6 -40Q-34 -52 -42 -26Q-26 -34 -18 -16L-8 -10ZM8 -40Q36 -52 44 -26Q28 -34 20 -16L10 -10Z','#2f2b33');P('M-9 -8Q-12 -44 2 -50Q14 -44 11 -8Z','#3a3540');L('M2 -46Q0 -62 8 -68','#3a3540',7);P('M8 -73L24 -70L9 -65Z','#e8a52a');C(8,-69,1.5,'#fff');Z()
