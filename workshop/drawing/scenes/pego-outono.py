# from the photo: the restored water mills in the gorge of Penha Garcia seen from above, orange roofs stepping down the slope, the thin stream between tilted pale slabs, eucalyptus at the left; a grandfather shows the snake marks (fossils) in the rock
skyf('mist',312,120);GR='grass';SK=0
GREEN=.1
def crag(d,box,base,cs,n,s0=20,s1=46,ang=-20,j=18,seed=1,crack="#3f3c3e",flat=(.5,.85)):
    """a rock wall: the outline d filled with tilted slabs that catch the light on their upper side"""
    r=random.Random(seed);k=len(o);P(d,base);A(f'<clipPath id="r{k}"><path d="{d}"/></clipPath><g clip-path="url(#r{k})">');x0,y0,x1,y1=box
    ps=sorted(((r.uniform(x0,x1),r.uniform(y0,y1)) for _ in range(n)),key=lambda p:p[1])
    for x,y in ps:
        w=r.uniform(s0,s1);h=w*r.uniform(*flat);c=r.choice(cs);q=[r.uniform(.8,1.2) for _ in range(6)];G(x,y,1,1,(ang(x,y) if callable(ang) else ang)+r.uniform(-j,j))
        P(f'M{-w*.55*q[0]:.0f} {h*.1:.0f}L{-w*.3*q[1]:.0f} {-h*.55:.0f}L{w*.25*q[2]:.0f} {-h*.62:.0f}L{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.36*q[4]:.0f} {h*.5:.0f}L{-w*.36*q[5]:.0f} {h*.55:.0f}Z',c)
        P(f'M{-w*.55*q[0]:.0f} {h*.1:.0f}L{-w*.3*q[1]:.0f} {-h*.55:.0f}L{w*.25*q[2]:.0f} {-h*.62:.0f}L{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.2:.0f} {-h*.22:.0f}L{-w*.2:.0f} {-h*.14:.0f}Z','#fff','opacity=".26"')
        P(f'M{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.36*q[4]:.0f} {h*.5:.0f}L{-w*.36*q[5]:.0f} {h*.55:.0f}L{w*.1:.0f} {h*.3:.0f}Z',crack,'opacity=".32"');Z()
    Z()
def rubble(ps,cs,seed=1,row=11,mortar='#5f4a35',sk=0):
    """rubble wall of small rounded stones inside the outline ps; sk leans the rows"""
    r=random.Random(seed);k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';P(d,mortar);A(f'<clipPath id="u{k}"><path d="{d}"/></clipPath><g clip-path="url(#u{k})">');xs=[p[0] for p in ps];ys=[p[1] for p in ps];b=min(ys)-abs(sk)*(max(xs)-min(xs))-6
    while b<max(ys)+abs(sk)*(max(xs)-min(xs))+6:
        h=row*r.uniform(.8,1.25);a=min(xs)-r.uniform(0,14)
        while a<max(xs):w=row*r.uniform(1.1,2.5);R(a,b+(a-xs[0])*sk,w-1.8,h-1.8,r.choice(cs),f'rx="{row*.32:.1f}"');a+=w
        b+=h
    Z()
def lerp(p,q,t):return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
def troof(a,b,c,d,n=12,m=5,cs=('#cf5f3a','#d9703f','#c2502f','#e08a58'),ln='#8f3a22',seed=1):
    """tiled roof: ridge a-b, eaves d-c"""
    r=random.Random(seed);poly((a,b,c,d),cs[0])
    for i in range(n):
        for j in range(m):
            p=lerp(lerp(a,b,i/n),lerp(d,c,i/n),j/m);q=lerp(lerp(a,b,(i+1)/n),lerp(d,c,(i+1)/n),j/m);s=lerp(lerp(a,b,(i+1)/n),lerp(d,c,(i+1)/n),(j+1)/m);t=lerp(lerp(a,b,i/n),lerp(d,c,i/n),(j+1)/m)
            P(f'M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}L{s[0]:.1f} {s[1]:.1f}L{t[0]:.1f} {t[1]:.1f}Z',r.choice(cs));L(f'M{t[0]:.1f} {t[1]:.1f}L{s[0]:.1f} {s[1]:.1f}',ln,1.6,'opacity=".55"')
    for i in range(n+1):p=lerp(a,b,i/n);q=lerp(d,c,i/n);L(f'M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}',ln,2.2,'opacity=".7"')
    L(f'M{a[0]} {a[1]}L{b[0]} {b[1]}','#e8a37a',5);L(f'M{d[0]} {d[1]}L{c[0]} {c[1]}','#7a2f1c',3)
random.seed(4)
OC=('#b98a55','#a5753f','#c9a06a','#8f6238','#d9b684','#9c7a55','#b5693f')
# far wall of the gorge in the sun, then the grey slopes
lowsun(560,30,24);crag('M0 60Q120 20 250 30T470 60L520 78L560 60L640 34L760 12L900 30V300H0Z',(0,10,900,300),'#b8a27a',('#c9b384','#b59c6e','#d9c698','#a58d64','#bdaf92'),170,24,50,-34,16,3,'#6b5a45')
crag('M0 120Q160 90 300 110Q460 130 560 170Q640 130 740 110Q830 80 900 90V900H0Z',(0,90,900,900),'#9a968c',('#b5b1a6','#a5a198','#c6c2b6','#8f8b84','#bcb39c','#97917f'),430,30,66,lambda x,y:-38 if x<520 else -58,12,4,'#4f4b4c')
GG=('#8f9f55','#a5a558','#7f8f4a')
[bush(x,y,r,*(('#a5672f','#c98a3f','#e0b05a'),('#7f7a35','#a59a45','#c9b95f'),('#8f4a2f','#b5653f','#d98f58'))[i%3]) for i,(x,y,r) in enumerate(((300,130,14),(352,150,16),(262,206,13),(180,176,14),(470,176,15),(240,250,12),(530,250,13),(590,300,15),(210,300,14),(300,232,11),(120,150,13)))]
def tuft(x,y,w,seed,cs=('#d9b45c','#c49a48','#a5a04a')):
    r=random.Random(seed)
    for _ in range(int(w*.6)):a=x+r.uniform(-w,w);b=y+r.uniform(-w*.3,w*.3);L(f'M{a:.0f} {b:.0f}q-2 -7 -6 -11M{a:.0f} {b:.0f}v-13M{a:.0f} {b:.0f}q2 -7 6 -11',r.choice(cs),2.6)
with evergreen():[tuft(x,y,w,i) for i,(x,y,w) in enumerate(((330,190,30),(200,230,24),(430,150,30),(560,210,26),(760,340,40),(860,300,30),(700,300,24),(500,300,20),(230,130,24)))]
# grassy terrace with the road up the valley at the top right
P('M640 120Q720 60 900 40V150Q780 150 700 190Q650 170 640 120Z','#a5b45a');P('M664 170Q662 120 680 92L694 92Q684 130 692 176Z','#d9c9a8')
[ft(x,y,s,h) for x,y,s,h in((730,104,.5,'gold'),(764,96,.42,'orange'),(716,150,.4,'gold'),(884,150,.55,'red'))]
def mini(x,y,w,h,seed,modern=False):
    """small stone house from above: front wall and sloping roof"""
    if modern:R(x,y-h,w,h,'#f3efe6');R(x,y-h,w*.45,h*.55,'#c9653f');win(x+w*.6,y-h*.8,w*.16,h*.36);troof((x+w*.16,y-h*1.42),(x+w*.84,y-h*1.42),(x+w+6,y-h),(x-6,y-h),9,3,seed=seed);return
    rubble(((x,y),(x,y-h),(x+w,y-h*1.1),(x+w,y)),OC,seed,8);R(x+w*.3,y-h*.72,w*.16,h*.72,'#4a3226');troof((x+w*.14,y-h*1.5),(x+w*1.04,y-h*1.62),(x+w+5,y-h*1.02),(x-5,y-h*.94),8,3,seed=seed)
mini(588,86,62,40,2,True);smoke(636,30,90,16,.5,seed=2);mini(390,92,84,40,3);mini(742,198,30,26,4);mini(664,204,92,44,5);mini(834,262,104,54,6);mini(560,130,40,20,7)
# tall stone pine beside the upper houses
with evergreen():
    P('M474 262L478 120H488L494 262Z','#7a5138')
    for a,b,w in((484,96,40),(462,130,46),(512,134,44),(484,160,60),(452,184,40),(520,188,42),(486,204,54)):
        C(a,b,w*.62,'#2f6a45');C(a-5,b-7,w*.46,'#4a8f58');[L(f'M{a+rnd(-w*.5,w*.4):.0f} {b+rnd(-w*.35,w*.3):.0f}l7 -8',c_,3) for c_ in('#7dbb70','#6bab62','#8fc47c') for _ in range(4)]
# the old stone path winding up between the mills and the stream
P('M430 900Q520 760 500 640Q480 560 520 500Q600 420 612 350Q606 300 660 262Q690 236 700 196H724Q726 240 690 280Q650 310 652 356Q640 440 566 512Q540 560 560 640Q590 760 560 900Z','#c9bb9c')
random.seed(9)
for _ in range(120):
    t=rnd(0,1);y=200+680*t;x=(712 if t<.1 else 0) or [712,664,632,628,590,540,520,526,540,520,500][min(10,int(t*10))]+rnd(-24,24);E(x,y,rnd(5,12),rnd(3,5.5),pick(('#b0a182','#ddd2b6','#a5957a','#d3c5a5')))
# left: the first mill, half hidden behind the eucalyptus
rubble(((-10,262),(80,286),(80,400),(-10,410)),OC,11,12);rubble(((80,286),(110,268),(112,384),(80,400)),('#8f6238','#7a5230','#a5753f'),12,12);troof((-30,214),(62,226),(116,266),(-20,262),8,4,seed=3);R(26,316,20,26,'#4a3226')
# middle mill, two floors, gable to the left, door and window in the sunny side
rubble(((226,338),(298,302),(372,350),(372,506),(240,470)),OC,21,13);rubble(((372,350),(470,300),(472,452),(430,486),(372,508)),('#a5753f','#8f6238','#b98a55','#7f5a35','#c9a06a'),22,13,sk=-.35);troof((292,300),(400,248),(480,298),(374,354),12,6,seed=4);poly(((292,300),(222,338),(216,332),(296,292)),'#e8a37a');L('M216 336L294 298L374 354','#7a2f1c',4)
poly(((414,470),(414,398),(436,388),(436,456)),'#4a3226');poly(((408,398),(408,390),(442,376),(442,384)),'#d9b684');poly(((412,360),(412,330),(432,320),(432,350)),'#3f3430');poly(((408,328),(408,321),(436,308),(436,316)),'#d9b684');G(462,440,1);E(0,0,9,20,'#8f8b84');E(-3,0,8,19,'#d3cfc4');C(-3,0,4,'#5a5654');Z()
pot(398,502,.55,('#c9452f','#e8812b'))
# lower mill: the big L shaped roof in front
rubble(((222,560),(338,584),(338,692),(226,668)),OC,31,13);rubble(((34,602),(178,654),(226,566),(226,690),(190,804),(58,768)),('#a5753f','#8f6238','#b98a55','#9c7a55','#c9a06a'),32,13)
troof((244,428),(120,464),(20,600),(176,656),11,8,seed=5);troof((258,424),(372,474),(338,586),(214,546),11,7,seed=6);troof((244,428),(258,424),(222,556),(176,656),2,8,seed=7);L('M120 464L20 600','#7a2f1c',4);poly(((284,674),(284,612),(308,618),(308,680)),'#4a3226');poly(((278,612),(278,604),(314,611),(314,619)),'#d9b684');R(116,686,24,28,'#3f3430');R(110,680,36,7,'#d9b684')
random.seed(2);[rock(x,y,r,'#a5a198') for x,y,r in((60,470,14),(92,464,10),(228,424,8),(300,440,9),(346,466,9))]
# big round millstones leaning and lying by the door
def millst(x,y,s,k=.5):E(x+3*s,y+7*s,30*s,30*k*s,'#5f5a55');E(x,y,30*s,30*k*s,'#d9d5ca');E(x,y,24*s,24*k*s,'none','stroke="#a5a198" stroke-width="2"');[L(f'M{x+8*s*math.cos(a):.0f} {y+8*k*s*math.sin(a):.0f}L{x+24*s*math.cos(a):.0f} {y+24*k*s*math.sin(a):.0f}','#a5a198',2) for a in(0,.8,1.6,2.4,3.1,3.9,4.7,5.5)];E(x,y,7*s,7*k*s,'#5a5654')
millst(404,606,1.05);millst(376,650,.8)
# stream: small falls between the slabs, pools with leaves
i='st';A(f'<defs>{grad(i,(0,"#b9dbe6"),(1,"#4f8fae"))}</defs>');P('M702 470Q716 520 690 560Q650 600 640 650Q640 690 590 702Q560 716 566 760Q540 830 530 900H640Q640 820 662 762Q700 744 720 700Q700 660 720 610Q744 570 740 520Q736 490 730 470Z','#6b6660');P('M708 470Q722 522 698 564Q660 604 650 654Q650 696 600 710Q572 722 578 764Q552 830 542 900H628Q628 820 650 756Q690 736 706 700Q688 656 708 606Q732 566 728 520Q726 490 722 470Z',f'url(#{i})')
[L(d,'#fff',4,'opacity=".9"') for d in('M700 566Q684 584 676 604','M690 582Q676 600 668 616','M646 700Q628 708 618 714','M714 480Q720 500 718 520')];ripples(720,890,12,'#eef8fb',x0=560,x1=640);P('M740 640Q800 620 880 640Q900 650 900 690Q820 700 770 690Q730 680 740 640Z','#6b6660');P('M750 644Q800 628 876 646Q900 654 900 682Q820 692 776 682Q742 674 750 644Z',f'url(#{i})');ripples(652,676,4,'#eef8fb',x0=766,x1=890)
# tilted pale slabs along the water
def slab(ps,c,cd):
    r=random.Random(int(ps[0][0]*3+ps[0][1]));a,b,c_,d=ps;q=[]
    for (p,z,m) in((a,b,6),(b,c_,2),(c_,d,6),(d,a,2)):
        for i in range(m):t=i/m;j=r.uniform(-6,6) if i else 0;q.append((p[0]+(z[0]-p[0])*t+j,p[1]+(z[1]-p[1])*t+j*.6))
    poly([(round(x+5,1),round(y+9,1)) for x,y in q],cd);k=len(o);dd='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in q)+'Z';P(dd,c);A(f'<clipPath id="sl{k}"><path d="{dd}"/></clipPath><g clip-path="url(#sl{k})">')
    for i in range(3):
        t=(i+.6)/3.2;u=lerp(a,d,t);v=lerp(b,c_,t);L(f'M{u[0]:.0f} {u[1]:.0f}Q{(u[0]+v[0])/2+r.uniform(-7,7):.0f} {(u[1]+v[1])/2:.0f} {v[0]:.0f} {v[1]:.0f}','#8f8672',2.4,'opacity=".7"')
    for _ in range(5):t,w=r.random(),r.random();u=lerp(lerp(a,b,t),lerp(d,c_,t),w);E(u[0],u[1],r.uniform(5,11),r.uniform(3,5),r.choice(('#e6dfc9','#b5a78a','#c9b97a')),'opacity=".8"')
    Z()
for ps,c in((((640,900),(760,724),(800,716),(700,900)),'#c9c2b2'),(((706,900),(806,716),(836,722),(764,900)),'#b9b1a0'),(((520,712),(610,610),(650,600),(560,722)),'#d3cbba'),(((566,650),(640,560),(664,560),(602,650)),'#bfb7a6'),(((740,600),(800,520),(840,520),(770,618)),'#c9c2b2'),(((784,620),(850,530),(890,540),(820,630)),'#b9b1a0'),(((640,486),(676,420),(700,424),(670,494)),'#d3cbba')):slab(ps,c,'#6f6860')
slab(((766,900),(836,712),(960,704),(960,900)),'#d9d1bf','#6f6860')
[rock(x,y,r,c) for x,y,r,c in((700,484,20,'#b5b1a6'),(730,480,18,'#c6c2b6'),(716,472,14,'#a5a198'),(748,700,18,'#b5b1a6'),(778,704,16,'#c6c2b6'),(870,700,20,'#a5a198'),(748,650,14,'#c6c2b6'),(890,646,16,'#b5b1a6'),(816,634,12,'#a5a198'))]
# the snake marks in the big slab
def snake(d,w):L(d,'#a88a68',w);L(d,'#c4a27c',w*.74);L(d,'#8f6f50',w*.14);L(d,'#ead6b4',w*.74,f'stroke-dasharray="1.5 {w*.42:.0f}" opacity=".7"')
snake('M812 880Q800 836 832 820T862 776T886 734',17);snake('M856 890Q850 858 880 842T904 800',14)
# autumn bushes and trees beside the stream
[ft(x,y,s,h) for x,y,s,h in((800,470,1.15,'gold'),(862,512,1.25,'orange'),(742,440,.8,'lime'),(886,420,1,'gold'),(560,420,.62,'orange'))];bush(664,430,22,'#a5672f','#c98a3f','#e0b05a');bush(420,560,18,'#7f7a35','#a59a45','#c9b95f');bush(886,600,30,'#8f4a2f','#b5653f','#d98f58');bush(760,630,18,'#a5672f','#c98a3f','#e0b05a');bare(590,560,.62,'#8a7364',18)
# plank bridge with a hiker, more hikers on the path
P('M548 764L690 742L694 752L552 776Z','#8d5a36');P('M548 760L690 738L690 745L548 768Z','#c08a5a');[L(f'M{562+q*18} {758-q*2.8:.0f}v7','#8d5a36',2) for q in range(8)]
person(628,750,96,'#d9762f','#4a3a30','#4a3426',SKIN[1],arms=[(DN,None),(HOLDR,None)],hat='wool',hatc='#2f6a8f',neck='#e8b23a');person(530,560,84,'#2f6a8f','#4a3a30','#8a5a2c',SKIN[0],arms=[(HOLD,None),(UPR,None)],hat='wool',hatc='#c9452f',neck='#e0a83a');person(568,556,88,'#6f7f3a','#3f3a44','#b9b4ad',SKIN[1],arms=[(HIP,None),(DNR,None)],hat='flat');goat(330,214,.62);goat(276,180,.5,-1,'#efe6d6')
# leaves carried down
litter(440,570,560,890,26,1.3);litter(640,900,560,890,22,1.4);litter(560,640,740,890,9,1.4);litter(20,360,440,640,16,1)
# grandfather and grandchild at the fossil slab
person(742,888,168,'#8a4a35','#3f3a44','#b9b4ad',SKIN[1],arms=[(HIP,None),('M18 -108Q36 -100 50 -84',None)],hat='flat',beard='#d8d4cc',neck='#e8b23a');person(686,892,112,'#c9452f','#2f5f7a','#6b3a22',SKIN[0],arms=[(UPR,None),(HIP,None)],hat='wool',hatc='#e0a83a')
# our own slope in the lower left: heather, mushrooms, dark bank under the leaves of the eucalyptus
GP('M0 900V776Q120 770 220 812Q340 850 420 900Z','#8f8a45','#6f6a38');bush(250,846,24,'#8a4a7a','#b56aa0','#d99ac5');bush(332,884,24,'#8a4a7a','#b56aa0','#d99ac5');KEEP.append((len(o)-24,len(o)));litter(0,380,820,896,18,1.5);shroom(190,886,1.3);shroom(222,892,.95,'#c9452f',True);robin(420,846,1.2,-1);rock(428,878,40,'#b5b1a6');hedgehog(280,892,.01)
# eucalyptus: hanging blue-green leaves, evergreen
def euca(x,y,n,l,seed,cs=('#3f6f52','#5a8a62','#7aa57a','#2f5a45','#94b88a','#a5b87a')):
    r=random.Random(seed)
    for _ in range(n):
        a=r.uniform(-1,1);b=r.random();c=r.choice(cs);G(x+a*l*1.12,y+b*l*1.0-6,r.uniform(.7,1.05),1,r.uniform(-34,34)+a*16);P('M0 0Q9 16 3 40Q-6 26 -4 10Z',c);L('M0 2Q3 18 2 36','#cfe6d9',1,'opacity=".5"');Z()
with evergreen():
    L('M-10 110Q90 90 150 30T250 -10','#a58a72',11);L('M70 86Q130 120 170 170','#a58a72',6);L('M150 30Q200 60 232 110','#a58a72',5);L('M-10 176Q30 180 60 206','#a58a72',6)
    for i,(x,y,n,l) in enumerate(((30,40,28,46),(100,60,30,50),(160,130,30,46),(222,60,26,40),(226,112,16,24),(30,170,26,42),(80,130,24,38),(150,10,24,42))):euca(x,y,n,l,i)
    L('M-10 890Q30 800 20 700M20 760Q60 730 90 690M14 820Q70 800 110 760','#a58a72',7)
    for i,(x,y,n,l) in enumerate(((24,650,30,40),(84,700,28,36),(40,770,32,40),(120,770,24,34),(20,850,22,34),(90,846,24,34))):euca(x,y,n,l,20+i)
blowing(3,500,600,268,330,.9)
