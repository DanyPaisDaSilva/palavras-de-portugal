# from the photo of the late autumn: white water falling in steps over the granite between the pools, huge mossy boulder upper right, small granite hut with red roof and green door upper left, dark conifer at the left, stone-walled pool at the right, rust-coloured bushes, mist
skyf('mist',302,300);GR='grass';SK=1;GREEN=.0
S=('#b7b0a4','#948d82','#d3cdc1')
# hazy hill, terraces with walls, bare trees in the mist
P('M0 150Q140 60 320 96Q470 40 640 84Q780 60 900 120V330H0Z','#a9b2ab');P('M0 200Q200 120 420 150Q640 110 900 170V340H0Z','#a39c84')
woods(150,34,16,28,20,440,900,('#b58a5a','#a8764a','#c9a05a','#8f7a55','#b5653a','#c98a3a'));woods(176,16,12,22,14,180,440,('#a8764a','#b5653a','#8f6a4a','#c9a05a'))
with evergreen():[tree(x,y,w,h,'#4a6b5c','#5b7d6b') for x,y,w,h in((560,170,54,120),(610,176,46,100),(860,180,60,140))]
mist(300,120,300,.5);mist(620,140,280,.4);mist(110,150,220,.45)
GP('M0 214Q180 190 330 214T620 214T900 200V900H0Z','#a59a5c','#6f6a3a')
random.seed(4)
def cob(x,y,r,c):
    q=rnd(-14,14);t=f'transform="rotate({q:.0f} {x:.0f} {y:.0f})"';E(x,y,r*1.12,r*.86,'#5a564c',t);E(x,y-1.5,r*1.04,r*.76,c,t);E(x-r*.25,y-r*.34,r*.5,r*.22,'#fff','opacity=".4" '+t)
CB=('#c9c3b7','#b5aea1','#a39c90','#d6d0c4','#928b80','#b9a894')
[cob(x,y,r,pick(CB)) for x,y,r in [(rnd(330,470),rnd(222,250),rnd(8,14)) for _ in range(26)]+[(i*17,226+rnd(-4,4),10) for i in range(3)]]
bare(300,250,.9,'#6d5648',10);bare(400,232,.7,'#7d6a5c',8)
# hut
def gr(ps,n,c=S,seed=1):
    poly(ps,c[0]);r=random.Random(seed);k=len(o);A(f'<clipPath id="g{k}"><path d="M{"L".join(f"{a} {b}" for a,b in ps)}Z"/></clipPath><g clip-path="url(#g{k})">');xs=[p[0] for p in ps];ys=[p[1] for p in ps]
    for _ in range(n):x,y=r.uniform(min(xs),max(xs)),r.uniform(min(ys),max(ys));w=r.uniform(12,24);R(x-w/2,y-5,w,r.uniform(7,11),r.choice(c[1:]),'rx="3"')
    Z()
gr(((60,262),(60,214),(150,214),(150,262)),40,('#a39c90','#857e73','#bdb6a9'),5)
gr(((138,284),(138,166),(222,178),(222,284)),70);gr(((222,284),(222,178),(286,190),(286,284)),40,('#968e80','#7d7567','#aaa294'),2);P('M128 168L150 146L292 176L288 194L224 182Z','#cf5236');P('M224 182L236 164L292 176L288 194Z','#b5452f');[L(f'M{136+i*16:.0f} {168+i*2.4:.0f}L{156+i*17:.0f} {148+i*3.6:.0f}','#a83c26',2.4,'opacity=".7"') for i in range(8)]
with evergreen():R(168,216,30,68,'#cbc4b7');R(172,220,22,64,'#2f6a4c');L('M183 222V284','#1f4a35',2.4)
# conifer at the left edge
with evergreen():
    [tree(x,y,w,h,a,b) for x,y,w,h,a,b in((28,352,170,330,'#1f4a38','#2f6a4c'),(96,356,110,190,'#27553f','#3a7a55'))]
# upper pool and its long weir with falling water
GP('M300 262Q420 246 560 258V284H296Z','#c9d9d6','#8fadb0');ripples(264,280,6,'#f3f8f6',x0=310,x1=540);P('M288 282H566L560 316H282Z','#dfe9e8');[L(f'M{294+i*15} 284q{rnd(-3,3):.0f} 16 -2 30','#fff' if i%2 else '#a9c4c8',5) for i in range(18)];R(284,280,284,5,'#8a8478')
# the huge boulder with moss
G(60,-20);P('M494 352Q478 322 496 262Q500 196 556 166Q640 138 730 158Q790 176 800 250Q812 316 772 352Z','#6f6d6b');P('M494 352Q478 322 496 262Q500 196 556 166Q640 138 730 158Q790 176 800 250Q690 206 600 232Q540 252 540 320L548 352Z','#a6a39e');P('M516 230Q540 178 630 160Q730 156 780 206Q690 176 610 190Q552 200 516 230Z','#c5c2bb')
with evergreen():P('M500 252Q506 200 556 170Q590 158 626 160Q560 180 548 214Q536 240 500 252Z','#8f9f42');P('M500 252Q506 200 556 170Q570 166 582 164Q536 186 522 220Q514 244 500 252Z','#b5b84f');P('M492 316Q520 300 542 312Q556 336 546 352H494Q486 334 492 316Z','#8f9f42');E(700,166,34,7,'#8f9f42')
[L(d,'#4f4d52',8,'opacity=".55"') for d in('M604 246Q594 290 604 338','M650 236Q646 290 656 342','M696 232Q704 290 694 340','M740 240Q752 290 738 336')];[E(x,y,a,b,'#d6d3bb','opacity=".65"') for x,y,a,b in((560,258,8,12),(640,200,15,6),(700,200,16,5),(676,290,9,13),(760,280,8,12))];Z()
# information board like a small roof on two posts, mossy stones at the right
[R(x,212,5,92,'#5a4334') for x in(866,892)];P('M852 216L866 194H900V216Z','#4a4a50');R(868,226,26,40,'#f3ead8');[R(872,231+i*9,18,4,c) for i,c in enumerate(('#2c7fd0','#8f9f42','#c98a3a','#8f9f42'))]
[rock(x,y,r,c) for x,y,r,c in((850,344,40,'#b5aea1'),(888,322,26,'#a39c90'),(800,350,26,'#c9c3b7'),(884,366,28,'#c9c3b7'))]
# granite slabs with little falls, second pool and its long wall
P('M200 400Q210 330 290 318H560Q690 316 780 352L800 420H200Z','#8a8478');P('M208 392Q230 330 300 320Q372 322 380 384Z','#c5bfb3');P('M372 384Q380 326 470 322Q560 322 566 384Z','#cfc9bd');P('M560 384Q560 330 640 326Q752 332 770 392Z','#c1bbae');[P(d,'#a39c90') for d in('M208 392Q230 330 300 320Q250 350 262 390Z','M372 384Q380 326 470 322Q410 348 418 384Z','M560 384Q560 330 640 326Q590 350 604 388Z')]
with evergreen():[E(x,y,a,b,c) for x,y,a,b,c in((262,336,26,7,'#9aa545'),(650,334,30,7,'#8f9f42'),(500,328,22,5,'#a9ad4a'),(730,352,20,7,'#b5a03a'))]
def fall(x,y,w,h,w2=None,n=5):
    w2=w2 or w*1.35;P(f'M{x-w/2} {y}H{x+w/2}Q{x+w*.5} {y+h*.4} {x+w2/2} {y+h}H{x-w2/2}Q{x-w*.5} {y+h*.4} {x-w/2} {y}Z','#eef6f7')
    for i in range(n):t=(i+.5)/n;L(f'M{x-w/2+w*t:.0f} {y+4}Q{x-w/2+w*t:.0f} {y+h*.5:.0f} {x-w2/2+w2*t:.0f} {y+h-3}','#b5d0d6' if i%2 else '#fff',max(2.4,w/n*.42))
def foam(x,y,w):
    for _ in range(int(w/5)):C(x+rnd(-w/2,w/2),y+rnd(-4,6),rnd(4,9),pick(('#fff','#eaf5f6')))
fall(340,316,40,72,54);fall(546,320,34,66,50,4)
GP('M176 398Q330 378 520 388Q700 384 806 400Q770 440 640 440H230Z','#b9d3d2','#7fa3a6');ripples(396,430,10,'#f3f8f6',x0=230,x1=760);foam(340,390,60);foam(546,388,52)
P('M196 438H700L690 456H210Z','#6f6a5e');R(196,434,506,6,'#a89f8d')
# big middle slabs, the tall double fall in the middle
P('M150 470Q240 440 380 452Q520 438 640 452Q700 470 690 560L640 790H220Q130 640 150 470Z','#6a655c')
P('M150 520Q160 456 250 452Q360 456 384 520Q400 600 372 660Q280 660 200 620Q146 590 150 520Z','#c1bbae');P('M150 520Q160 456 250 452Q190 490 204 560Q214 600 240 636Q220 632 200 620Q146 590 150 520Z','#9a9387');P('M300 468Q336 520 350 640Q366 650 372 650Q384 560 340 470Z','#d9a45a','opacity=".7"')
P('M520 520Q520 460 590 452Q690 456 700 520Q704 590 660 640Q590 640 556 600Z','#cfc9bd');P('M520 520Q520 460 590 452Q552 490 564 548Q574 600 610 636Q576 622 556 600Z','#a39c90')
P('M180 690Q200 630 290 640Q390 660 400 740Q380 790 280 780Q190 760 180 690Z','#b5aea1');P('M180 690Q200 630 290 640Q230 670 240 730Q250 766 270 780Q190 760 180 690Z','#8f887c')
with evergreen():[E(x,y,a,b,c,f'transform="rotate({r} {x} {y})"') for x,y,a,b,c,r in((214,474,34,9,'#9aa545',-18),(650,474,36,9,'#8f9f42',14),(318,650,36,8,'#a9ad4a',10),(580,560,10,24,'#9aa545',16),(230,662,24,7,'#b5a03a',-14))]
P('M396 560Q440 520 500 560L520 700H380Z','#2f3536');fall(432,440,66,170,92,7);fall(500,560,64,170,104,7);P('M398 604Q436 590 470 610Q476 660 452 700H400Q384 650 398 604Z','#4a4a4c');P('M398 604Q436 590 470 610Q436 610 420 650Q414 680 420 700H400Q384 650 398 604Z','#6a6a6c');fall(404,612,30,100,52,4)
# plunge pool with foam and floating leaves
GP('M150 760Q300 700 470 716Q600 716 640 760Q650 830 560 900H120Q110 820 150 760Z','#a9cdd0','#4f8086');foam(420,718,90);foam(510,734,130);ripples(760,890,16,'#eaf5f6',x0=170,x1=580);litter(180,560,770,880,16,1.8);rock(338,842,42,'#5f6062');rock(560,820,30,'#7a7a7a');rock(210,884,36,'#8a8a86')
# pools with a wall of round stones at the right
P('M690 470Q760 420 900 424V640Q780 610 700 560Z','#7a7468');GP('M742 440Q820 424 900 430V478H760Z','#8f9a80','#6b7a68');[cob(x,y,r,pick(CB)) for x,y,r in((750,482,14),(780,486,17),(814,484,18),(850,488,18),(884,486,16))]
GP('M716 510Q800 490 900 500V612Q800 590 716 540Z','#8a9a86','#4f665e');ripples(520,580,6,'#c9d6c9',x0=770,x1=890);litter(760,890,516,580,7,1.6)
for i in range(13):x=704+i*16.500;y=540+i*7.2;cob(x,y,13,pick(CB));cob(x+8,y+20,13,pick(CB));cob(x-2,y+40,13,pick(CB));cob(x+6,y+58,12,pick(CB))
fall(838,606,20,74,34,3)
# rust-coloured bushes, bracken, grass bank
def rust(x,y,s,cs=('#8f4a2c','#b5652f','#d9853a'),n=26,seed=1):
    r=random.Random(seed)
    for i in range(n):a=-1.57+r.uniform(-1.15,1.15);l=s*r.uniform(.55,1);ex,ey=x+l*math.cos(a),y+l*math.sin(a);L(f'M{x+r.uniform(-.18,.18)*s:.0f} {y}Q{x+(ex-x)*.4:.0f} {y-l*.5:.0f} {ex:.0f} {ey:.0f}','#6d4634',2.4);[C(x+(ex-x)*q+r.uniform(-7,7),y+(ey-y)*q+r.uniform(-7,7),r.uniform(3.4,6.5),r.choice(cs)) for q in(.6,.75,.9,1)]
rust(110,470,120,('#8f4a2c','#b5652f','#c9452f'),30,2);rust(60,640,150,('#a5622a','#d9822b','#e0a83a'),40,3);rust(630,650,120,('#a5732a','#c99a35','#e0b84a'),32,4);rust(240,300,50,('#8f4a4a','#a55a4a','#c9704a'),14,6);rust(820,420,60,('#8f4a2c','#b5652f','#c9452f'),14,7)
rust(290,604,56,('#c9853a','#d9a53f','#b5652f'),16,9);[E(x,y,a,b,'#e6e2cf','opacity=".7"') for x,y,a,b in((236,540,10,7),(300,496,14,7),(350,520,6,9),(252,606,8,6))];L('M262 470Q290 520 280 570M280 520L320 540','#8f887c',3);rock(336,662,16,'#c9c3b7');GP('M580 900Q600 780 700 720Q800 680 900 690V900Z','#a9ad4f','#7f8a3a');GP('M0 900V700Q90 690 140 760Q180 830 170 900Z','#b0954a','#7f6a38');tufts(600,890,740,890,40,('#8f9a3f','#c9b04a','#b5853a'));tufts(6,150,740,890,22,('#c98a3a','#d9a53f','#a5652f'));litter(600,900,740,896,26,1.7);litter(0,160,770,896,14,1.6)
[rock(x,y,r,c) for x,y,r,c in((690,726,30,'#c9c3b7'),(640,762,22,'#a39c90'),(610,850,26,'#b5aea1'),(150,770,24,'#b5aea1'),(120,722,18,'#c9c3b7'))];foam(838,690,40)
# two walkers in warm clothes with a thermos, a little dog, mushrooms and a robin
person(726,880,166,'#c9452f','#3a4a5e','#8a5a2c',SKIN[0],neck='#e8b23a',hat='wool',hatc='#2f6a8f',arms=[(HOLD,None),(UPR,None)]);person(806,886,176,'#e0a83a','#4a3f38','#4a3426',SKIN[1],neck='#2f6a8f',hat='wool',hatc='#c9452f',arms=[(HOLD,None),(HIPR,None)],beard='#4a3426');dog(868,890,.66,'#e8d9c0','#a5703a',-1);G(786,782,.8);R(-6,-24,12,24,'#2f7a6a','rx="3"');R(-5,-30,10,8,'#d6dbe0','rx="2"');Z()
shroom(60,868,1.35);shroom(98,884,1,'#a5532f');shroom(26,884,.9,'#c98f4a');robin(218,846,1.1);blowing(5,560,700,20,60,1.1)
mist(420,206,260,.4);mist(90,700,.1,.1)
