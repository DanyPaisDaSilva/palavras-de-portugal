# from the photo: women round the great heap of dry maize, flowered headscarves and printed blouses, one in black bending down at the left, one seen from behind at the right with a cob in her hands, the big wicker basket with orange cobs in front; on a farmyard in the Minho in the evening, somebody has found the red cob
skyf('falldusk',771,420);GR='none';SK=2;FALL=False
moon(610,66,34);stars(26,150)
def gc(x,y,s,a='#c9a5c4',b='#9d7fae'):pc(x,y,s,a,b)
gc(470,60,.46);gc(720,116,.42,'#e8b8b0','#c98fa5');starlings(520,150,24,46,16,3,'#3a3560');gc(300,36,.4)
# hills, village lights, maize stooks on the field
P('M0 320V210Q140 160 300 190T560 200T900 170V320Z','#6d5f8a');P('M200 420V250Q400 214 600 240T900 226V420Z','#7a6a5a');[C(x,y,rnd(8,16),pick(['#8a6a3a','#a57a3a','#6a5a3a','#94582f'])) for x,y in[(rnd(280,900),rnd(236,262)) for _ in range(40)]]
[(cot(x,y,22,18,'#efe0cf','#a8452f',.9)) for x,y in((372,250),(404,254),(500,246),(700,244))]
R(200,262,700,200,'#8f7a45')
def stook(x,y,s):
    P(f'M{x-34*s} {y}Q{x-14*s} {y-70*s} {x} {y-104*s}Q{x+14*s} {y-70*s} {x+34*s} {y}Z','#b58a3f');[L(f'M{x+a*s} {y}Q{x+a*.45*s} {y-60*s} {x+a*.12*s} {y-98*s}',c,3*s) for a,c in((-28,'#8f6a2c'),(-18,'#e0bb6a'),(-8,'#8f6a2c'),(4,'#e8c87a'),(14,'#8f6a2c'),(24,'#d9ab55'))];R(x-9*s,y-74*s,18*s,6*s,'#7a5524');[L(f'M{x} {y-100*s}q{a*s} {-10*s} {a*1.6*s} {4*s}','#d9b05a',3*s) for a in(-12,-5,6,13)]
[stook(x,y,s) for x,y,s in((430,318,.72),(494,322,.8),(566,318,.74),(640,324,.8))]
# granite farmhouse with stairs and balcony, cobs hung to dry
G1,G2,G3='#b8ab9c','#94877a','#d3c7b6'
R(0,120,264,320,G1);r=random.Random(4)
for j in range(16):
    a=-r.uniform(0,30)
    while a<264:w=r.uniform(26,54);R(max(0,a),120+j*20,min(w,264-a)-3,17,r.choice([G1,G3,'#a89b8c','#c5b8a6']),'rx="2"');a+=w
P('M-10 124L40 62H236L286 124Z','#b5472f');[L(f'M{4+i*20} 122L{48+i*13.6:.0f} 66','#8a3322',3) for i in range(14)];R(-10,120,298,8,'#8a3322');P('M170 70V34H204V70Z',G2);R(164,28,46,9,G3);smoke(188,26,70,16,.45,'#f0e2ea',2)
for x in(36,150):R(x-7,158,54,66,G3);R(x,165,40,54,'#ffd98a');L(f'M{x+20} 165v54M{x} 190h40','#7a4a2c',4)
R(-6,244,240,12,'#7a4f30');[R(x,256,8,50,'#7a4f30') for x in(8,112,218)];L('M0 206H236','#7a4f30',7);[L(f'M{x} 208V244','#7a4f30',4) for x in range(8,236,17)]
[(L(f'M{x} 128v14','#8d5a36',3),[corncob(x+a,156+b,.62,q) for a,b,q in((-8,2,14),(8,2,-14),(0,10,0))]) for x in(14,104,124,216,236)]
# espigueiro on its pillars
R(676,300,14,50,G2);R(760,300,14,50,G2);R(844,300,14,50,G2);[E(x,300,16,6,G3) for x in(683,767,851)]
R(664,212,206,84,'#a5764a');[R(670+i*13,216,6,76,'#5a3d2a') for i in range(15)];[E(673+i*13,q,3,5,pick(['#f0b92e','#f7cf55'])) for i in range(15) for q in range(222,290,11)];R(660,208,214,9,G3);R(660,290,214,10,G3);P('M648 212L690 172H846L888 212Z','#b5472f');[L(f'M{662+i*18} 210L{696+i*12.6:.0f} 175','#8a3322',2.6) for i in range(12)];cross(692,174,.7,G3);cross(844,174,.7,G3)
# string of lamps over the yard
L('M-10 96Q200 200 470 118T910 96','#3a2f4a',2.6)
def bulb(x,y):C(x,y+9,17,'#ffe9a0','opacity=".28"');C(x,y+9,8,'#ffe08a');R(x-3,y-2,6,6,'#3a2f4a')
[bulb(x,y) for x,y in((300,148),(372,142),(440,126),(516,108),(590,104),(664,104),(744,108),(822,106),(880,100))]
R(0,392,900,260,'#a58a6a')
# tall dry stalks
MZ=('#d9ab4a','#c98f2f','#e8c878','#a5702a','#b5853a','#f0d794')
def blade(x,y,l,a,w,c):
    t=math.radians(a);dx,dy=math.cos(t),math.sin(t);nx,ny=-dy,dx;b=rnd(-.22,.22)*l;P(f'M{x:.0f} {y:.0f}Q{x+dx*l*.5+nx*(b+w):.0f} {y+dy*l*.5+ny*(b+w):.0f} {x+dx*l:.0f} {y+dy*l:.0f}Q{x+dx*l*.5+nx*(b-w):.0f} {y+dy*l*.5+ny*(b-w):.0f} {x:.0f} {y:.0f}Z',c)
def stalk(x,y,h,k=1):
    L(f'M{x} {y}Q{x+6*k} {y-h*.5} {x+2*k} {y-h}','#a5803a',6);[ (L(f'M{x+3*k} {y-h*q}q{d*26} {-22} {d*46} {10+20*(q<.7)}',c,6)) for q,d,c in((.3,1,'#c9a04a'),(.42,-1,'#d9b55f'),(.55,1,'#b58a3a'),(.68,-1,'#c9a04a'),(.8,1,'#e0c070'),(.9,-1,'#b58a3a'))];[L(f'M{x+2*k} {y-h}q{a} {-14} {a*2.2} {-16}','#e0c070',3.4) for a in(-10,-4,3,9)]
[stalk(x,560,h,k) for x,h,k in((30,300,1),(286,330,-1),(306,290,1),(716,300,1))]
# ---- the people behind the heap
def face(sk,skd,hair,old=False,glas=False,man=False):
    P('M-14 26H14V60Q0 74 -14 60Z',skd);P('M-37 -4Q-38 -42 0 -44Q38 -42 37 -4Q36 22 22 38Q10 48 0 48Q-10 48 -22 38Q-36 22 -37 -4Z',sk);P('M-37 -4Q-38 -42 0 -44Q-24 -30 -25 2Q-22 30 -6 47Q-14 46 -22 38Q-36 22 -37 -4Z',skd,'opacity=".5"')
    P('M-37 0Q-40 -46 0 -48Q40 -46 37 0Q30 -28 4 -33Q-28 -30 -37 0Z',hair);[P(f'M{a} -12q9 -7 17 0','none',f'stroke="{hair if not old else "#a9a29a"}" stroke-width="3.6" stroke-linecap="round"') for a in(-25,8)];[C(a,-1,3.9,'#2b2018') for a in(-15,17)];L('M2 1Q7 12 5 16Q1 19 -4 17',skd,3);[E(a,17,8,5.4,'#e8705a','opacity=".4"') for a in(-24,25)];P('M-13 26Q2 42 17 25Q2 31 -13 26Z','#a5303a');P('M-10 27.500Q2 36 14 26.500Q2 31 -10 27.500Z','#fff')
    if old:L('M-22 8q4 4 8 3M14 11q5 1 8 -3',skd,2)
    if glas:[C(a,-1,11,'none','stroke="#3a2f38" stroke-width="2.6"') for a in(-15,17)];L('M-4 -2h10','#3a2f38',2.6)
def sprig(d,n,cs,x0,y0,x1,y1,q=3.4):
    k=len(o);A(f'<clipPath id="h{k}"><path d="{d}"/></clipPath><g clip-path="url(#h{k})">');[C(rnd(x0,x1),rnd(y0,y1),rnd(q*.7,q*1.2),pick(cs)) for _ in range(n)];Z()
def wom(x,y,s,bl,cs,scarf=None,sc=('#fff',),sk=0,hair='#4a3020',skirt='#2f2a34',f=1,pose='cob',old=False,glas=False,stripe=None,vest=None,cap=False,beard=None):
    S_=SKIN[sk];D_=('#d1976e','#b9805c','#a8734f')[sk];G(x,y,s,f)
    P('M-60 186L-84 430H84L60 186Z',skirt);[L(f'M{a} 200L{a*1.35:.0f} 420','#000',3,'opacity=".22"') for a in(-40,-14,14,40)]
    T='M-32 54Q-74 60 -82 104L-64 200H64L82 104Q74 60 32 54Q0 74 -32 54Z';P(T,bl);P('M-32 54Q-74 60 -82 104L-64 200H-40L-52 110Z','#000','opacity=".14"');sprig(T,46,cs,-82,54,82,200) if cs else None
    if stripe:[L(f'M{a} 66L{a*.86:.0f} 198',stripe,2.6) for a in range(-66,68,12)]
    if vest:P('M-34 56Q-70 62 -76 100L-60 200H-10L-22 90ZM34 56Q70 62 76 100L60 200H10L22 90Z',vest)
    if scarf:P('M-34 14Q-52 30 -46 66L-26 58ZM34 14Q54 34 46 70L26 58Z',scarf)
    face(S_,D_,hair,old,glas)
    if beard:P('M-30 22Q-24 48 0 50Q24 48 30 20Q18 30 2 24Q-16 32 -30 22Z',beard);P('M-10 28Q2 38 14 27Q2 32 -10 28Z','#7a2a2a')
    if scarf:
        h='M-41 2Q-50 -62 0 -62Q50 -62 41 2Q34 -26 0 -31Q-34 -26 -41 2Z';P(h,scarf);sprig(h,26,sc,-48,-62,48,2,3.6);P('M-41 2Q-50 -62 0 -62Q-34 -50 -34 -12Z','#000','opacity=".14"');[(C(a,22,3,'#f4c52c')) for a in(-37,37)]
    if cap:P('M-40 -14Q-46 -58 0 -60Q48 -58 42 -20L58 -10Q36 -8 18 -18Q-10 -26 -40 -14Z','#6d5a48');P('M-40 -14Q-46 -58 0 -60Q-28 -46 -26 -20Z','#000','opacity=".18"')
    if pose=='cob':
        for m in(-1,1):A2=f'M{m*78} 82Q{m*112} 140 {m*90} 176L{m*30} 170L{m*26} 144L{m*62} 140L{m*50} 92Z';P(A2,vest and bl or bl);sprig(A2,16,cs,min(0,m*110),82,max(0,m*110),178) if cs else None;L(f'M{m*62} 140L{m*50} 100','#000',3,'opacity=".25"')
        corncob(2,176,1.5,14,'#f0a52a');P('M-18 178Q-40 200 -34 232Q-16 214 -6 184ZM14 180Q34 196 40 226Q16 214 6 186Z','#e8d59a');E(-22,158,13,11,S_);E(24,154,13,11,S_);L('M-28 152l12 2M-28 160l12 2M18 150l12 2M18 158l12 1',D_,2.4)
    elif pose=='king':
        A2='M-78 82Q-112 140 -90 176L-30 184L-26 158L-60 144L-50 92Z';P(A2,bl);sprig(A2,16,cs,-110,82,0,184) if cs else None;E(-24,170,13,11,S_);A3='M46 62L84 84Q112 30 116 -30L88 -36Q82 10 46 62Z';P(A3,bl);sprig(A3,14,cs,46,-36,116,84) if cs else None;R(88,-46,28,12,'#fffdf6');corncob(104,-60,1.7,8,'#c4281f');P('M88 -56Q74 -84 80 -112Q96 -92 100 -62ZM112 -56Q134 -78 132 -108Q114 -92 108 -62Z','#e8d59a');E(103,-54,14,12,S_);L('M94 -58h16M94 -51h16',D_,2.4)
    elif pose=='open':
        for m in(-1,1):A2=f'M{m*48} 62L{m*82} 92Q{m*110} 120 {m*138} 92L{m*122} 66Q{m*104} 78 {m*82} 60Z';P(A2,bl);sprig(A2,10,cs,min(0,m*140),60,max(0,m*140),120) if cs else None;E(m*138,72,13,12,S_)
    elif pose=='conc':
        P('M-48 118H48V190H-48Z','#a8232b');[R(-46+i*12,118,5,72,'#f0d0a0') for i in range(8)]
        for m in(-1,1):P(f'M{m*44} 110H{m*74}V198H{m*44}Z','#2f2a34');[C(m*58,124+i*15,4,'#fff6e2') for i in range(5)];P(f'M{m*78} 82Q{m*112} 130 {m*92} 170L{m*66} 168L{m*70} 142L{m*50} 96Z',bl);E(m*68,158,12,13,S_)
    Z()
wom(820,300,.7,'#fffaf0',None,sk=1,hair='#4a3426',skirt='#3a3440',pose='conc',vest='#5a4636',cap=True,beard='#4a3426')
wom(690,352,.86,'#5a3f8a',('#3f9a6a','#e05a9a','#f4c52c'),'#c9452f',('#f4c52c','#fff'),0,'#4a3020','#2a2832',glas=False)
wom(228,352,.9,'#2f4f8a',('#fff','#8fb6ef','#d9d0b0'),'#8a5a34',('#f07a9a','#5fae5a','#f4c52c'),0,'#8a8580','#4a2f3a',old=True,glas=True)
wom(592,344,.86,'#4f7a5a',None,sk=2,hair='#33251c',skirt='#3a3440',f=-1,pose='cob',vest='#3f3a4a',cap=True)
wom(118,366,.94,'#3f7fae',None,'#2a2a34',('#4a4a5a',),1,'#a9a29a','#2a2832',stripe='#a9d0e8',old=True)
wom(336,360,.9,'#d9c9a5',('#a5823f','#fff6e2'),'#a8452f',('#f4c52c','#fff','#5fae5a'),1,'#5a3a24','#2f2a34',f=-1,glas=True)
wom(438,356,.95,'#fffaf0',('#e8b0b8','#c9d8ea'),'#c9803a',('#1f7a45','#e05a9a','#fff'),0,'#4a3020','#5a2f3f',pose='king')
# ---- the heap of maize
HP='M-10 640Q120 560 260 586Q420 560 540 560Q690 548 800 500L910 470V910H-10Z';P(HP,'#8f622a')
_t=[(-10,640),(120,592),(260,586),(420,566),(540,560),(690,540),(800,502),(910,472)]
def top(x):return next((b+(d-b)*(x-a)/(c-a) for (a,b),(c,d) in zip(_t,_t[1:]) if a<=x<=c),560)
pts=sorted(((rnd(-20,900),random.random()) for _ in range(620)),key=lambda q:q[1])
for x,t in pts:
    y=top(max(-10,min(909,x)))+8+t*(890-top(max(-10,min(909,x))));k=.7+.6*t;blade(x,y,rnd(50,110)*k,rnd(-28,28)+(180 if random.random()<.4 else 0)+(rnd(-60,-20) if t<.06 else 0),rnd(4,8)*k,pick(MZ+(('#7d8a3f','#8a5a24') if random.random()<.4 else ())))
[corncob(x,y,s,q,'#ee9a22') for x,y,s,q in((420,640,1.1,70),(330,690,1.2,-50),(600,640,1.1,110),(560,702,1.2,40),(250,640,1,20),(150,660,1.1,-70),(650,600,1,-30),(620,760,1.2,80))]
# ---- the big wicker basket, tilted, with cobs
G(462,772,1.06,1,7);E(6,112,104,14,'#3a2412','opacity=".35"')
P('M-116 -60Q-112 70 -64 112H70Q116 66 118 -60Z','#c9903f');k=len(o);A(f'<clipPath id="bk{k}"><path d="M-116 -60Q-112 70 -64 112H70Q116 66 118 -60Z"/></clipPath><g clip-path="url(#bk{k})">');[[R(-120+i*20+(j%2)*10,-40+j*15,11,12,('#e8b86a','#a5702c')[(i+j)%2],'rx="2"') for i in range(13)] for j in range(11)];[L(f'M-122 {-26+j*15}Q0 {-6+j*15} 122 {-26+j*15}','#8d5a26',2.4) for j in range(10)];Z()
E(0,-62,118,58,'#7a4f22');[L(f'M{-104+i*16} -84Q{-90+i*14} -50 {-70+i*11} -26','#a5743a',4) for i in range(14)]
k=len(o);A(f'<clipPath id="bo{k}"><path d="M-112 -62A112 53 0 0 0 112 -62V-140H-112Z"/></clipPath><g clip-path="url(#bo{k})">');[corncob(a,b,1.35,q,c) for a,b,q,c in((-60,-28,80,'#e8861c'),(-10,-34,95,'#f0a52a'),(76,-34,70,'#e8861c'),(-70,-8,60,'#f0a52a'),(-20,-12,100,'#ee9a22'),(40,-14,75,'#e8861c'),(84,-10,110,'#f0a52a'),(10,2,85,'#e8861c'),(-44,4,70,'#ee9a22'),(60,6,95,'#ee9a22'))];Z()
E(0,-62,118,58,'none','stroke="#e0ab5a" stroke-width="10"');E(0,-62,118,58,'none','stroke="#8d5a26" stroke-width="10" stroke-dasharray="5 11"');L('M-52 -114Q-30 -150 0 -150Q34 -150 50 -114','#a5702c',11);L('M-52 -114Q-30 -150 0 -150Q34 -150 50 -114','#e0ab5a',4);Z()
# ---- the woman in black bending down at the left
G(0,0,1);B1,B2,B3='#34333f','#22212b','#4d4b5c'
P('M-10 730Q30 668 110 664Q180 664 226 716L250 772Q210 800 200 910H-10Z',B1);P('M-10 730Q30 668 110 664Q60 700 50 910H-10Z',B2);sprig('M-10 730Q30 668 110 664Q180 664 226 716L250 772Q210 800 200 910H-10Z',60,('#6a6880','#8a8aa5'),-10,664,250,910,2.6)
[L(d,B2,4) for d in('M120 690Q100 780 120 900','M170 700Q150 760 160 820','M80 700Q70 780 84 890')]
P('M150 712Q214 720 236 780L300 838L282 866L214 822Q160 800 150 712Z',B3);sprig('M150 712Q214 720 236 780L300 838L282 866L214 822Q160 800 150 712Z',14,('#8a8aa5','#a5a5be'),150,712,300,866,2.6);R(284,842,16,16,'#c9a23a','rx="4"');P('M286 836Q310 838 326 852Q334 862 322 864L306 862Q318 872 308 876Q290 876 276 862Z',SKIN[1]);L('M306 862L294 856','#b9805c',2.6)
P('M224 744Q226 716 256 704L292 730Q304 752 290 772Q270 790 248 778Z',SKIN[1]);P('M224 744Q226 716 256 704L262 712Q240 730 248 778Z','#b9805c','opacity=".5"');P('M288 742Q300 748 296 756L288 758Z',SKIN[1]);C(276,744,3.6,'#2b2018');L('M268 734q8 -5 15 0','#a9a29a',3);L('M272 766Q280 766 286 760','#a5303a',3);P('M254 706Q270 700 282 716Q266 722 258 740Q246 730 254 706Z','#c4beb8')
P('M168 700Q180 648 232 654Q272 664 276 708Q258 712 250 738Q244 770 256 800Q230 800 214 770Q176 750 168 700Z',B2);P('M168 700Q180 648 232 654Q204 672 206 716Q210 750 230 780Q176 750 168 700Z',B3);P('M236 776L268 812L244 836L222 786Z',B3);sprig('M168 700Q180 648 232 654Q272 664 276 708Q258 712 250 738Q244 770 256 800Q230 800 214 770Q176 750 168 700Z',18,('#c9452f','#8a8aa5'),168,650,276,800,2.8);Z()
# ---- the woman seen from behind at the right, in the measures of the photo
G(418,430,.545)
P('M380 860L340 1010H860L820 850Z','#2a2832')
BO='M520 400Q410 440 392 560L350 690L250 640L225 700L300 830Q350 860 440 840L820 780Q850 640 836 430Q800 370 740 350Z';P(BO,'#e8c5b8');P('M392 560L350 690L300 700Q290 780 360 850Q330 856 300 830L225 700L250 640L350 690Z','#cfa294','opacity=".6"');P('M836 430Q850 640 820 780L700 802Q800 640 760 360Z','#cfa294','opacity=".6"');P('M390 850L370 940L720 960L700 800Z','#e8c5b8');sprig(BO,210,('#c9305a','#d9627f','#b5452f'),225,350,850,860,5.5);sprig('M390 850L370 940L720 960L700 800Z',50,('#c9305a','#d9627f'),370,800,720,960,5.5);L('M480 500Q460 700 480 830M640 780Q600 700 620 600','#b98a7c',6)
P('M446 836L826 776L830 812L450 872Z','#2a2832');P('M700 822L820 780L872 806L850 850L812 846L850 968H716Z','#2a2832');L('M716 830L790 960M820 790L850 830','#4d4b5c',7)
P('M232 640L262 652L250 714L222 722Z','#f3ddd3');P('M240 652Q190 622 160 634L172 654Q120 654 102 672L104 700Q120 724 170 732Q220 730 240 716Z',SKIN[0]);L('M110 684L190 676M116 702L190 694M130 720L196 710','#d1976e',5)
P('M390 552L372 600L300 560L250 520Q230 520 236 548L280 588L330 612Z',SKIN[0]);P('M250 486Q220 500 250 580Q262 640 300 668Q340 640 322 580Q300 510 250 486Z','#f0a52a');[C(262+(i%3)*16+(i//3)*6,520+(i//3)*22,6,'#c98018') for i in range(18)];P('M236 470Q270 520 276 580Q290 650 318 676Q260 672 240 590Q226 530 236 470ZM262 470Q320 540 334 640Q340 670 330 690L318 668Q306 560 262 470Z','#f0e2b0')
P('M242 566Q224 556 226 536Q240 524 256 540L300 566L292 590Z',SKIN[0])
SF='M512 160Q520 60 620 52Q720 60 736 170Q730 260 752 340Q744 450 712 494Q672 500 640 470Q600 400 560 330Q516 260 512 160Z';P('M556 266Q500 290 498 340Q540 390 600 420L712 552Q742 500 738 410Q700 300 556 266Z','#2a2f55');P('M600 420L660 560L738 776L746 660L690 540L640 440Z','#2a2f55');P('M600 420L660 560L700 672L690 560L640 450Z','#3f467a')
P(SF,'#b56a34');P('M512 160Q520 60 620 52Q560 90 552 170Q556 270 610 370Q580 360 560 330Q516 260 512 160Z','#8f4f24','opacity=".7"')
k=len(o);A(f'<clipPath id="sf"><path d="{SF}"/></clipPath><g clip-path="url(#sf)">')
for i in range(8):
    for j in range(11):
        a=512+i*36+(j%2)*18;b=70+j*42;[E(a+dx,b+dy,9,5,'#2f8a45',f'transform="rotate({q} {a+dx} {b+dy})"') for dx,dy,q in((-11,6,30),(11,6,-30),(0,-11,90))];C(a,b,7.5,('#f05a8a','#f4c52c','#fff')[(i*2+j)%3] if (i+j)%4 else '#5d9fe0');C(a,b,2.6,'#8a2a4a')
Z();L('M622 54Q610 160 660 300Q690 400 712 490','#8f4f24',5,'opacity=".5"')
Z()
# dry leaves lying in front of everybody
[blade(x,y,l,a,7,c) for x,y,l,a,c in((330,892,120,-8,'#e8c878'),(560,896,110,-172,'#d9ab4a'),(240,898,90,-20,'#f0d794'),(600,880,90,-30,'#c98f2f'),(20,896,120,-6,'#e0bb6a'),(120,898,100,-12,'#c98f2f'))]
KEEP.append((0,len(o)))
