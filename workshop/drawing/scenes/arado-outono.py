# from the photo taken at the viewpoint: small high fall into a green pool, below it two falls round a big rounded rock, the right one wide and straight, the left one thin and slanting; mossy oak in front at the left, pines at the right
skyf('mist',666,200);GR='none';SK=0;GREEN=.0
r=random.Random(21)
A('<g transform="translate(-212 0) scale(1.0613)">')
D,M,Q,H='#4d4a55','#75717c','#9a959e','#c3bec4'
R(195,-5,860,860,'#5d5863')
def rp(ps,c,e=''):
    """rounded polygon"""
    n=len(ps);m=[((ps[i][0]+ps[(i+1)%n][0])/2,(ps[i][1]+ps[(i+1)%n][1])/2) for i in range(n)];P(f'M{m[-1][0]:.1f} {m[-1][1]:.1f}'+''.join(f'Q{ps[i][0]} {ps[i][1]} {m[i][0]:.1f} {m[i][1]:.1f}' for i in range(n))+'Z',c,e)
def rk(ps,c=M,li=5,cr=2):
    xs=[p[0] for p in ps];ys=[p[1] for p in ps];x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys);w,h=x1-x0,y1-y0;cx,cy=sum(xs)/len(xs),sum(ys)/len(ys);rp(ps,c)
    rp([(a+(cx-a)*.12+w*.05,b+(cy-b)*.12-h*.02) if a>cx else ((a+cx)/2,(b+cy)/2) for a,b in ps],'#fff','opacity=".10"');rp([(a+(cx-a)*.2,b+(cy-b)*.62-h*.24) for a,b in ps],'#fff','opacity=".17"')
    [L(f'M{x:.0f} {y:.0f}q{r.uniform(-12,12):.0f} {h*.14:.0f} {r.uniform(-16,16):.0f} {h*.3:.0f}',D,2.4,'opacity=".6"') for x,y in((r.uniform(x0+w*.25,x1-w*.25),r.uniform(y0+h*.2,y1-h*.45)) for _ in range(cr))]
    [E(r.uniform(x0+w*.22,x1-w*.22),r.uniform(y0+h*.2,y1-h*.25),r.uniform(2.5,6),r.uniform(2,4),r.choice(('#e2dee0','#c9b84f','#aeb58a')),'opacity=".75"') for _ in range(li)]
# cliffs
for ps,c in((((500,-10),(560,-10),(640,40),(650,130),(600,170),(520,130)),M),(((610,-10),(742,-10),(735,60),(700,140),(660,130),(650,50)),Q),(((420,60),(520,40),(590,110),(560,200),(450,210),(400,150)),'#6b6470'),(((590,120),(650,120),(700,150),(696,250),(650,260),(590,220)),Q),(((520,190),(590,170),(650,230),(660,290),(600,320),(520,280)),M),(((420,240),(520,220),(600,270),(610,330),(540,370),(430,360)),Q),(((590,290),(660,290),(690,340),(640,370),(590,360)),H),(((370,290),(440,280),(500,330),(500,400),(400,410),(360,360)),M),
 (((195,60),(330,30),(430,120),(410,260),(300,300),(195,260)),'#625d68'),(((720,190),(780,200),(790,280),(760,360),(724,330)),M),(((740,300),(800,280),(840,340),(830,460),(790,520),(752,420)),Q),(((760,430),(840,420),(880,560),(860,690),(780,720),(764,560)),'#615c68'),(((1000,60),(1060,40),(1060,150),(990,130)),Q),(((930,20),(1010,10),(1010,80),(940,90)),M)):rk(ps,c)
# dark slope below the left fall
P('M400 420L470 470L560 620L620 720L640 860H380L340 640L360 480Z','#4f4a56');rk([(370,450),(430,480),(480,560),(470,640),(390,620),(350,540)],'#625d68');rk([(430,590),(500,600),(570,690),(560,760),(470,740),(410,660)],M);rk([(350,640),(420,650),(480,740),(470,850),(360,850),(320,740)],'#68636e',8);rk([(470,740),(560,740),(600,800),(590,860),(480,860)],Q,6)
[L(d,D,3,'opacity=".7"') for d in('M400 470L520 640','M390 520L500 690','M430 470L560 660')]
# hollow behind the falls
P('M480 440Q520 380 560 360H700L770 420V760H610Q540 640 500 560Z','#38343f')
# upper pool and falls
with evergreen():P('M660 280Q690 268 730 282L734 322Q700 332 664 320Z','#2f8f7f');P('M668 286Q696 276 726 288L728 300Q696 292 668 300Z','#9fd8c8')
FW,FB='#ffffff','#a9d3e2'
def fall(ps0,ps1,n,w):
    """white water between the left line ps0 and the right line ps1"""
    P('M'+'L'.join(f'{a} {b}' for a,b in ps0)+'L'+'L'.join(f'{a} {b}' for a,b in reversed(ps1))+'Z','#e8f5f9')
    for i in range(n):
        t=(i+.5)/n;pt=[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for a,b in zip(ps0,ps1)];L('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in pt),(FW,FB)[i%2],w,f'opacity="{1 if i%2==0 else .85}"')
fall([(702,166),(696,220),(684,278)],[(714,166),(720,220),(732,278)],7,3.6);[C(r.uniform(684,734),r.uniform(272,284),r.uniform(4,8),'#fff') for _ in range(12)]
L('M668 308q14 -5 26 0t30 -2','#e8f5f9',3);P('M664 318Q700 330 734 320L744 352L752 392H692L672 360Z','#cfe9ec');L('M674 330Q700 340 732 332M680 350Q710 360 740 350M690 372Q716 380 746 372','#fff',5);L('M676 340Q704 350 736 342','#7fb9b8',3)
P('M404 412Q440 380 500 386L520 398Q480 402 452 424L424 438Z','#dff1f5');L('M412 414Q450 392 504 393','#fff',4)
# right fall, wide and straight
fall([(692,386),(684,480),(678,620),(672,770)],[(752,388),(764,480),(768,620),(774,770)],15,5.6)
# left fall, thin and slanting
fall([(424,430),(426,474),(470,520),(520,590),(548,650),(580,716)],[(462,408),(452,466),(508,520),(560,590),(588,650),(616,716)],8,4.6)
# the big rounded rock between them
rk([(540,360),(610,336),(680,352),(698,430),(680,560),(664,690),(600,700),(548,610),(526,480)],'#86818c',16,4);P('M664 700Q690 560 694 420Q676 380 650 360Q676 470 640 700Z','#2f2b36','opacity=".35"');[L(d,D,3,'opacity=".7"') for d in('M540 470Q600 500 690 450','M560 590Q610 570 670 600')];KEEP.append((len(o),len(o)+4));[E(x,y,a,b,'#6f8f3f','opacity=".85"') for x,y,a,b in((676,470,9,24),(664,520,7,18),(540,430,8,16))]
# foam and pool at the bottom
P('M540 750Q570 706 640 706Q730 712 800 756V830H516Z','#3f8f8a');[C(r.uniform(666,782),r.uniform(752,776),r.uniform(8,16),pick(('#fff','#e8f5f9'))) for _ in range(34)];[C(r.uniform(576,630),r.uniform(708,730),r.uniform(6,12),'#fff') for _ in range(16)];ripples(770,800,8,'#e8f5f9',560,800)
[C(r.uniform(640,810),r.uniform(690,760),r.uniform(1.5,3.4),'#fff','opacity=".8"') for _ in range(40)]
rk([(500,740),(548,734),(566,790),(550,850),(480,850)],'#7d7884',5,1);rk([(560,800),(600,786),(630,820),(620,860),(550,860)],Q,4,1)
# woods at the right: evergreen shrubs and pines, rusty oaks between them
def crown(x,y,w,h,cs,n):
    for _ in range(n):a=r.uniform(0,6.28);q=math.sqrt(r.random());C(x+w*q*math.cos(a),y+h*q*math.sin(a),r.uniform(10,18),r.choice(cs[:2]))
    for _ in range(n//2):a=r.uniform(0,6.28);q=math.sqrt(r.random());C(x+w*q*math.cos(a)+4,y+h*q*math.sin(a)-6,r.uniform(5,10),cs[2])
EG=('#3f6a45','#517f52','#83ab6a');YL=('#c98a1f','#e0a52f','#f7d66a');OR=('#b5552f','#d9762f','#f5a955');RU=('#8f3f28','#b5542f','#e08a4a')
with evergreen():
    P('M860 210Q940 180 1060 200V860H880L840 700L850 480L800 300Z','#5f5d42')
    for ps,c in((((900,90),(960,70),(1000,110),(980,190),(900,200)),Q),(((980,120),(1060,110),(1060,220),(1000,230)),M),(((940,190),(1010,180),(1030,250),(960,270)),'#8a8590')):rk(ps,c)
    crown(1040,30,40,26,YL,14);crown(930,40,40,30,('#4f7a3a','#6a9445','#a5c25a'),16)
    crown(810,60,90,70,EG,60);crown(820,180,86,70,EG,60);crown(800,262,34,28,EG,16)
    crown(1010,300,60,90,OR,40);crown(900,340,60,60,YL,34);crown(1030,470,44,70,RU,30);crown(910,460,60,54,EG,30);crown(860,560,30,50,YL,18);crown(980,560,80,50,OR,40)
    for x,yb,h_ in((985,440,390),(900,330,200) ):
        if x==900:continue
        L(f'M{x} {yb}V{yb-h_*.9}','#7a5a44',8)
        for i in range(15):
            t=i/14;y=yb-h_*.12-h_*.86*t;w=62*(1-t)**.8+6;P(f'M{x-w} {y+14}Q{x-w*.4} {y-6} {x} {y-22}Q{x+w*.4} {y-6} {x+w} {y+14}Q{x+w*.4} {y+4} {x} {y+12}Q{x-w*.4} {y+4} {x-w} {y+14}Z',('#24563a','#2f6a48','#3a7a55')[i%3])
    crown(900,410,44,40,('#4f7a3a','#6a9445','#a5c25a'),24);[L(f'M{790+r.uniform(0,40):.0f} {300+i*8}q6 -5 12 0','#7fa552',3) for i in range(26)]
    crown(806,400,16,80,('#4f7a3a','#6a9445','#a5c25a'),22)
# undergrowth at the left
with evergreen():
    crown(330,560,60,50,('#6f7a4a','#8a8f55','#b5b56a'),30);crown(230,600,40,70,RU,24);crown(350,470,30,40,OR,16);crown(420,250,16,20,EG,8);crown(300,690,60,40,YL,26)
# ---- the old mossy oak
T,TD,MO='#6a5a4c','#43372f','#7f8f3a'
def limb(ps,w0,w1):
    n=len(ps)
    for i in range(n-1):
        (a,b),(c,d)=ps[i],ps[i+1];k=14
        for j in range(k):t=j/k;x,y=a+(c-a)*t,b+(d-b)*t;w=w0+(w1-w0)*(i+t)/(n-1);C(x,y,w/2,T)
    for i in range(n-1):
        (a,b),(c,d)=ps[i],ps[i+1]
        L(f'M{a-(w0+(w1-w0)*i/(n-1))*.27} {b}L{c-(w0+(w1-w0)*(i+1)/(n-1))*.27} {d}',TD,(w0+(w1-w0)*(i+.5)/(n-1))*.4,'opacity=".55"')
        for j in range(16):t=j/16;x,y=a+(c-a)*t,b+(d-b)*t;w=w0+(w1-w0)*(i+t)/(n-1);(r.random()<.6) and E(x+w*r.uniform(-.12,.34),y+r.uniform(-6,6),w*r.uniform(.08,.17),w*r.uniform(.18,.5),r.choice((MO,'#9aa84a',MO,'#d9d6c9')),'opacity=".9"')
KEEP.append((len(o),len(o)+4000))
limb([(222,-6),(300,40),(360,70),(396,130)],13,20);limb([(196,232),(250,240),(290,226),(330,190),(352,150)],10,11) if 0 else None
limb([(258,860),(256,740),(252,600),(262,510),(292,400),(318,310),(362,210),(396,130),(440,60),(462,-8)],62,30);limb([(288,400),(262,330),(226,268),(196,236)],28,18);limb([(246,560),(222,470),(196,420)],22,12);limb([(396,140),(452,190),(500,196),(540,232)],15,7);limb([(440,60),(500,24),(566,10)],20,9);limb([(320,300),(300,220),(318,150),(300,80)],14,7)
# oak leaves, gold and rust
with evergreen():
    for cx,cy,sx,sy,n in((250,60,70,60,120),(360,40,50,40,70),(300,150,60,40,70),(230,170,40,50,55),(500,70,60,46,80),(560,30,34,30,34),(470,230,50,26,46),(545,236,26,18,22),(420,150,30,30,30),(230,340,40,50,54),(350,330,30,30,26),(230,450,34,34,34),(440,10,60,16,34),(590,70,20,20,12)):
        for _ in range(n):leaf(cx+r.gauss(0,sx*.6),cy+r.gauss(0,sy*.6),r.uniform(.95,1.5),r.choice(('#e0a83a','#d9822b','#f0c14b','#c9702f','#b5542f','#e8b84a','#a9a03f')),r.uniform(0,360),r.choice(('oak','oak','oval')))
    for x,y in((430,320),(640,210),(600,420),(560,300),(780,140),(500,470),(660,470),(820,520),(620,620)):leaf(x,y,1.1,r.choice(LEAF),r.uniform(0,360),'oak')
Z()
# bushes along the bottom edge: strawberry tree with red fruit, heather, golden bracken
with evergreen():
    def crown2(x,y,w,h,cs,n):crown(x,y,w,h,cs,n)
    crown2(560,868,90,36,EG,44);crown2(690,842,60,44,YL,36);crown2(420,880,60,30,('#5a7a3a','#7a9a45','#b5c25a'),24);crown2(850,820,60,60,OR,36);crown2(30,880,60,40,EG,30)
    [ (C(x,y,6,c),C(x-2,y-2,2,'#fff','opacity=".6"')) for x,y,c in((r.uniform(490,630),r.uniform(846,890),r.choice(('#d9302a','#e8622a','#f0a53a'))) for _ in range(22))]
    for x,y,s in((130,896,1.2),(330,896,1.1),(792,898,1.2)):
        for a in(-46,-30,-14,4,20,36,50):L(f'M{x} {y}q{a*.5*s:.0f} {-40*s:.0f} {a*s:.0f} {(-52+abs(a)*.6)*s:.0f}',r.choice(('#d9902f','#c9702f','#e8b84a')),5);[L(f'M{x+a*s*q:.0f} {y-52*s*q*(1.1-abs(a)*.008):.0f}l{-6} 5M{x+a*s*q:.0f} {y-52*s*q*(1.1-abs(a)*.008):.0f}l6 4','#e0a83a',2.6) for q in(.45,.65,.85)]
squirrel(128,560,1.05,-1) if 0 else None;robin(346,226,1.05,1)
# wooden rail of the viewpoint, walkers in rain jackets looking at the water
P('M560 900Q640 868 760 872T900 860V900Z','#8d7a5a')
back(716,888,196,'#c9301f','#3a4a6a','#c9c2ba',arms=[('M-20 -108Q-34 -92 -26 -76',None),('M20 -108Q36 -96 34 -78',None)],bun=True);back(806,890,206,'#e0a83a','#4a3f38','#6d5a48',SKIN[1],arms=[('M-20 -108Q-34 -92 -28 -76',None),('M20 -108Q34 -92 28 -76',None)],hat='flat');umbrella(748,742,1.2,'#2f6a8f','#f3e6cd',4);C(748,744,8,SKIN[0]);L('M734 756L748 746','#c9301f',12)
person(628,890,128,'#3f8f6a','#4a3a30','#6b3f22',SKIN[0],neck='#e8b23a',hat='wool',hatc='#c9452f',arms=[(UP,None),(HIPR,None)])
rock(196,898,34,'#8f8a94');shroom(228,896,1.25,'#c98f4a');shroom(262,898,.95,'#b5652f');shroom(156,896,.9,'#c9452f',True);squirrel(88,884,1.2,1)
blowing(6,380,640,560,720,1)
