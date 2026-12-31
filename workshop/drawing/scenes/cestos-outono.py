# from the photo: seen from behind, two carreiros in straw boaters, dark jumpers, white trousers and brown boots with thick rubber soles, one foot on the runner, push the wicker sledge with two passengers down the wet road from Monte; high wall at the left, white houses and orange roofs of Funchal below, half bare trees and a round hedge at the right
import re
skyf('fall',614,110);GR='none';SK=0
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
sun(118,40,26,'#fff3cf','#ffd98a');pc(292,44,.56,'#fff8ea','#e9d3b4');pc(640,36,.5,'#fff8ea','#e9d3b4');gull(836,48,.98,-1);birds((420,40,1.1),(462,62,.95),(520,30,1))
i='sw';A(f'<defs>{grad(i,(0,"#5f9fc4"),(1,"#8fc4d6"))}</defs>');R(0,84,900,90,f'url(#{i})');ripples(92,150,26,'#eaf6f6');P('M0 84V70Q30 62 64 74L96 84Z','#8aa0b8')
G(470,128,.62);P('M-110 0H112L96 24H-92Z','#fff');P('M-110 0H112L108 8H-106Z','#2c5f8f');R(-80,-18,160,18,'#fff');R(-62,-34,120,16,'#f3f6f8');[R(-74+k*15,-13,9,7,'#41608a') for k in range(10)];[R(-56+k*15,-29,9,7,'#41608a') for k in range(8)];R(28,-54,20,20,'#e0762f');Z()
sail(216,136,.3,'#fff6e2');sail(700,132,.27,'#e0a83a');sail(800,146,.2)
# ---- Funchal below: roofs, blocks of flats, gardens
GP('M0 160Q200 140 420 152T900 142V700H0Z','#7d9a5a','#6a8a4a');random.seed(12)
with evergreen():
    town(lambda x:150,-10,905,172,250,22,wall=['#fff','#fffaf0','#fbeedd','#f6dcc4'],roof=None,w0=24,w1=38,h0=20,h1=30)
    for x,y,w,h in((206,300,50,92),(262,300,44,104),(318,300,40,84),(566,300,70,56),(690,276,52,66)):
        R(x,y-h,w,h,'#e9eef2');R(x,y-h,w*.2,h,'#c3ced8');[R(x+w*.28+a*(w*.22),y-h+8+b*13,w*.14,8,'#6f8aa5') for a in range(3) for b in range(int(h//13)-1)]
    town(lambda x:270,-10,905,290,420,27,wall=['#fff','#fffaf0','#fbeedd','#f6dcc4','#f3d9a5'],w0=34,w1=54,h0=28,h1=42)
    town(lambda x:420,90,905,450,660,34,wall=['#fff','#fffaf0','#fbeedd','#f6dcc4'],w0=46,w1=68,h0=36,h1=52)
    for x,y,r in((130,226,17),(168,330,19),(436,250,18),(520,236,14),(596,330,20),(660,236,16),(300,372,18),(818,220,16),(780,300,17),(130,470,22),(490,390,16),(560,560,22)):bush(x,y,r,'#2f6a45','#4a8a50','#7dB565')
    # the square tower of the cathedral with its pointed roof
    R(384,196,26,56,'#e8dcc6');R(384,196,8,56,'#c9b99a');P('M380 198L397 160L414 198Z','#d9703a');[R(390+k*9,206,6,14,'#5a4a45') for k in(0,1)]
[ft(x,y,s,h) for x,y,s,h in((452,330,.5,'gold'),(118,392,.6,'orange'),(740,420,.62,'gold'),(286,470,.56,'red'))]
R(0,150,900,540,'#f3e6d2','opacity=".20"')
with evergreen():
    GP('M-5 640Q200 610 450 630T905 620V880H-5Z','#4f7f45','#2f5a38');[bush(x,y,r,*c) for x,y,r,c in ((rnd(90,900),rnd(640,830),rnd(16,28),pick((('#2f5f3a','#4a7f45','#77a552'),('#5f7a35','#86a045','#b5c25a'),('#35663f','#54875a','#86ad68')))) for _ in range(90))]
# ---- right: nearly bare trees with the last yellow leaves, evergreens, round hedge
with evergreen():
    for _ in range(60):bush(rnd(700,905),rnd(560,690),rnd(14,26),*pick((('#2f5f3a','#4a7f45','#77a552'),('#5f7a35','#86a045','#b5c25a'),('#3f6a45','#5a8a50','#86b060'))))
def tw(x,y,h,lean,seed,w=13,nl=26):
    q=random.Random(seed);c=('#5f4c42','#7a6456');pts=[(x+lean*(t/8)**1.3,y-h*t/8) for t in range(9)]
    for k in range(8):L(f'M{pts[k][0]:.0f} {pts[k][1]:.0f}L{pts[k+1][0]:.0f} {pts[k+1][1]:.0f}',c[0],w*(1-k*.09));L(f'M{pts[k][0]+w*.2:.0f} {pts[k][1]:.0f}L{pts[k+1][0]+w*.15:.0f} {pts[k+1][1]:.0f}',c[1],w*.3*(1-k*.08))
    tips=[]
    for k in range(2,9):
        for d in(-1,1):
            a,b=pts[k];u=a+d*q.uniform(36,78)*(1.1-k*.05);v=b-q.uniform(26,70);L(f'M{a:.0f} {b:.0f}Q{(a+u)/2:.0f} {b-6:.0f} {u:.0f} {v:.0f}',c[0],w*.34)
            for _ in range(3):p,r=u+q.uniform(-24,34)*d,v-q.uniform(14,44);L(f'M{(a+2*u)/3:.0f} {(b+2*v)/3:.0f}L{p:.0f} {r:.0f}',c[0],w*.18);tips.append((p,r))
    for _ in range(nl):a,b=q.choice(tips);leaf(a+q.uniform(-10,10),b+q.uniform(-6,10),q.uniform(.6,.95),q.choice(('#e8b23a','#f0c14b','#d9822b','#c9a030','#e0a83a')))
kk=len(o);tw(846,700,470,18,3,17,40);tw(752,690,380,-14,5,12,28);tw(900,690,430,-20,8,12,18);KEEP.append((kk,len(o)))
with evergreen():
    for x,y,r in((700,760,44),(752,744,56),(812,730,64),(880,716,72)):C(x,y,r,'#2f5f38')
    q=random.Random(3)
    for _ in range(230):a=q.uniform(3.0,6.4);k=q.choice(((700,760,44),(752,744,56),(812,730,64),(880,716,72)));t=math.sqrt(q.random());C(k[0]+k[2]*t*math.cos(a),k[1]+k[2]*t*math.sin(a),q.uniform(4,8),q.choice(('#3f7a42','#5a9a4c','#7fb558','#4a8a48')))
# ---- left: high wall of the lane
WL='M-5 96L34 108Q70 300 112 520L128 846L-5 880Z';P(WL,'#a5988a');clipd(WL);q=random.Random(6)
for _ in range(120):x,y=q.uniform(-10,120),q.uniform(110,870);w=q.uniform(16,34);R(x,y,w,q.uniform(9,16),q.choice(('#8f8275','#b9ad9f','#7d7165','#c4b9aa')),'opacity=".75" rx="2"')
for x,w,op in((8,10,.4),(30,8,.3),(58,9,.25)):P(f'M{x} 90Q{x+20} 460 {x+26} 880H{x+26+w}Q{x+20+w} 460 {x+w} 90Z','#4a4038',f'opacity="{op}"')
Z();L('M-5 92L36 106Q72 300 114 520L120 640','#6f6358',10);L('M-5 88L38 102Q74 296 116 516','#d3c8b8',4)
with evergreen():
    for x,y,r in((10,118,20),(36,150,18),(44,196,16),(54,244,15),(12,160,18),(26,206,15)):bush(x,y,r,'#2f6a3a','#4a8a45','#7db555')
    q=random.Random(9);[(C(x+q.uniform(-16,16),y+q.uniform(-16,16),4.6,c)) for x,y,c in((10,118,'#d94fa0'),(36,150,'#f58ac2'),(44,196,'#d94fa0'),(54,244,'#f58ac2'),(12,160,'#d94fa0')) for _ in range(8)]
    cat(66,372,.0001)
# ---- the wet road
GP('M-5 872L128 838Q400 818 700 822T905 806V905H-5Z','#8f9298','#6f7278');q=random.Random(2);[L(f'M{x:.0f} {y:.0f}h{q.uniform(30,90):.0f}','#c9d6de',2.4,'opacity=".6"') for x,y in((q.uniform(0,860),q.uniform(840,896)) for _ in range(26))]
puddle(820,866,52,'#c3dbe6');puddle(70,884,46,'#c3dbe6');E(454,874,300,13,'#3a3a42','opacity=".35"')
# ---- sledge and men, drawn in the measures of the photo
sk=len(o);A('<g transform="translate(-305 50) scale(1.18)">')
# passengers
A('<g transform="translate(-9 0)">')
P('M520 440Q514 372 552 356L590 346H628Q668 352 672 440Z','#1f6a72');P('M520 440Q514 372 552 356L566 352Q548 390 550 440Z','#000','opacity=".2"');P('M630 440Q628 384 650 370L676 362Q706 366 712 440Z','#c9452f')
R(598,328,22,24,SKIN[1]);C(609,312,25,'#a5a29c');P('M586 318Q596 340 610 338Q628 338 633 318L634 330Q620 346 600 342Q588 336 586 318Z',SKIN[1]);E(634,318,5,8,SKIN[1]);P('M584 308Q584 286 609 286Q634 286 634 306Q610 296 584 308Z','#8a867f')
P('M590 340Q612 354 634 340L638 354Q612 368 586 354Z','#e8b23a')
A('<g transform="translate(-6 -4)">');C(664,336,25,'#7a4a2c');[C(664+22*math.cos(a*.7),338+22*math.sin(a*.7),8.5,('#8a5634','#6b3f26')[a%2]) for a in range(9)];P('M646 316Q664 304 684 316L682 324Q664 314 648 324Z','#2c6fb0');C(652,312,7,'#2c7fd0');C(640,316,6,'#2c7fd0');P('M646 356Q664 368 684 356L688 370Q664 382 642 370Z','#f3e6cd');Z()
Z()
# the basket
WK='M452 446H800L794 656H506Z';P('M446 440L520 446V660L470 640Z','#5a3f2a');P('M508 440H806L798 662H508Z','#7a5636');clipd('M508 440H806L798 662H508Z')
for j in range(26):
    y=468+j*7.6
    for i in range(20):L(f'M{506+i*16+(j%2)*8} {y:.1f}q8 {-4.4 if (i+j)%2 else 4.4} 15 0',('#b98a55','#a07345','#cba06a','#8d6238')[(i*3+j)%4],4.6)
[L(f'M{514+i*24} 466V660','#5f4128',2.4,'opacity=".6"') for i in range(13)];Z()
R(500,436,312,32,'#6b4630','rx="4"');R(500,436,312,8,'#8d6244','rx="4"');[L(f'M{520+i*60} 456h{34}','#543421',2) for i in range(5)]
R(504,530,300,13,'#c9924f','rx="6"');R(504,530,300,5,'#e3b472','rx="3"');L('M604 524l26 26M630 524l-26 26M617 520v32','#7a4a26',5);C(617,537,7,'#8d5a30')
R(496,655,310,13,'#5a3d2a','rx="3"');R(496,655,310,4,'#8d6244','rx="2"')
# wooden runners, seen from their ends
for x in(464,752):P(f'M{x} 658H{x+42}V690Q{x+21} 696 {x} 690Z','#4a3222');P(f'M{x} 658H{x+42}V666H{x}Z','#8d6244');R(x+6,672,30,4,'#6b4a33')
W0,W1,W2='#fbfaf6','#dcdde2','#c3c6d0'
def boot(x,y,s,r,f=1,c='#8a4a26',cd='#6b3519'):
    """boot from behind and from the side, thick pale rubber sole"""
    G(x,y,s,f,r);P('M-20 -46L20 -46L24 -20Q48 -12 54 2L54 8H-24Z',c);P('M-20 -46H-6L-8 8H-24Z',cd);P('M-24 4H56Q58 18 48 18H-22Q-28 16 -24 4Z','#d9c39a');P('M-24 11H57Q57 18 48 18H-22Q-28 16 -24 11Z','#a58a60');L('M-18 -36H20M-18 -28H22','#5a2c14',2.4);Z()
# --- the man at the left
boot(413,672,.84,0,1);P('M383 346Q378 440 388 560L384 656Q412 664 440 656L446 560Q452 480 454 420L470 350Z',W0);P('M383 346Q378 440 388 560L384 656L398 659L402 560Q392 440 400 350Z',W1)
boot(482,644,.86,0,1);P('M436 350Q446 440 456 540L454 636Q484 644 512 634L514 540Q520 470 522 404L500 372Z',W0);P('M436 350Q446 440 456 540L454 636L468 639L470 540Q462 440 456 360Z',W1);L('M448 372Q452 420 456 470',W2,3);L('M404 440q18 8 34 0M470 450q18 8 34 0M396 590q18 8 40 0M464 590q18 6 40 0',W2,2.6);R(480,414,28,34,W1,'rx="3" transform="rotate(5 494 430)"')
S1,S1D,S1L='#54404f','#3d2d3a','#6f5868'
P('M496 184Q446 200 424 236Q400 284 381 354Q430 338 474 364Q506 382 522 408Q536 372 546 330Q566 300 580 256Q578 222 556 204Q528 184 496 184Z',S1);P('M496 184Q446 200 424 236Q400 284 381 354Q396 348 410 347Q424 290 446 246Q466 212 496 184Z',S1D);L('M506 206Q520 290 500 372M470 230Q460 300 440 344',S1D,3,'opacity=".7"');L('M383 350Q430 334 474 360Q506 378 522 404',S1L,5)
P('M546 238Q568 226 580 250Q600 300 606 350L607 424Q594 434 578 428L572 356Q556 310 546 284Z',S1);P('M546 238L560 290Q574 330 578 360L584 430L578 428L572 356Q556 310 546 284Z',S1D)
P('M582 428Q596 420 610 428L624 446Q630 456 625 472L616 470L612 456L611 476L602 476L600 458L596 472L588 470L588 452Q580 442 582 428Z',SKIN[1])
R(516,184,36,24,SKIN[1],'transform="rotate(16 534 196)"');P('M512 200Q530 192 556 208L552 216Q530 204 508 208Z',S1L)
E(541,190,27,25,SKIN[1]);P('M513 186Q514 208 532 212Q548 210 552 196L552 178Z','#6d6257');E(554,196,5,8,SKIN[1])
G(539,170,1,1,17);E(0,3,52,15,'#cfa757');E(0,0,52,14,'#ecd193');E(0,-1,40,9,'#d9b56a');P('M-31 -2V-22Q0 -36 31 -22V-2Q0 9 -31 -2Z','#f3dda6');P('M-31 -2V-22L-16 -26V3Q-25 1 -31 -2Z','#cfa757');E(0,-23,31,8,'#f9e9bf');P('M-31 -4V-13Q0 -2 31 -13V-4Q0 8 -31 -4Z','#2b2b3a');[L(f'M{-44+i*11} {3+abs(i-4)*-.6:.1f}q5 4 10 1','#b98f45',1.4) for i in range(8)];Z()
# --- the man at the right
boot(764,640,.84,0,1);P('M704 396Q706 470 720 530L744 634Q774 642 800 630L790 540Q782 490 792 430L800 360Z',W0);P('M704 396Q706 470 720 530L744 634L758 637L738 530Q724 470 722 390Z',W1)
boot(852,652,.98,18,1);P('M774 356Q784 440 802 510L826 628Q854 632 880 610L866 520Q862 440 846 374Z',W0);P('M774 356Q784 440 802 510L826 628L840 629L818 510Q800 430 794 360Z',W1);R(808,392,34,44,W1,'rx="3" transform="rotate(-4 825 414)"');L('M808 402l34 -3M724 460q22 8 44 2M734 560q24 8 46 0M812 540q24 6 48 -4',W2,2.6)
S2,S2D,S2L='#1f2c44','#141e30','#3a4a68'
P('M704 214Q684 226 680 262Q690 330 704 400Q750 352 790 350Q820 350 844 376Q846 300 826 246Q800 214 752 204Q724 204 704 214Z',S2);P('M826 246Q846 300 844 376L828 362Q826 290 804 232Z',S2D);L('M750 214Q744 290 752 356M790 236Q802 300 800 348',S2D,3,'opacity=".8"');L('M705 396Q750 348 790 346Q820 346 843 371',S2L,5)
P('M704 218Q680 226 672 262Q658 310 652 350L648 408Q660 420 676 414L684 356Q700 316 712 288Z',S2);P('M704 218Q680 226 672 262Q658 310 652 350L648 408L656 412L664 352Q676 290 704 218Z',S2L,'opacity=".6"')
P('M650 408Q662 402 676 410L684 430Q688 446 682 458L674 458L672 442L668 458L660 456L660 440L655 452L648 448Q646 424 650 408Z',SKIN[0])
R(716,204,40,18,SKIN[0]);P('M706 214Q732 202 764 212L766 220Q734 212 704 224Z',S2L);E(734,204,27,24,SKIN[0]);P('M706 200Q710 222 734 222Q758 220 762 196L760 188H708Z','#8f8a84');E(708,210,5,8,SKIN[0])
G(732,196,1,1,-12);E(0,3,47,14,'#cfa757');E(0,0,47,13,'#ecd193');E(0,-1,37,8,'#d9b56a');P('M-29 -2V-21Q0 -34 29 -21V-2Q0 9 -29 -2Z','#f3dda6');P('M-29 -2V-21L-15 -25V3Q-24 1 -29 -2Z','#cfa757');E(0,-22,29,7.5,'#f9e9bf');P('M-29 -4V-12Q0 -2 29 -12V-4Q0 8 -29 -4Z','#2b2b3a');[L(f'M{-40+i*11} {3+abs(i-4)*-.6:.1f}q5 4 10 1','#b98f45',1.4) for i in range(7)];Z()
Z();KEEP.append((sk,len(o)))
# leaves on the road and plants at the foot of the wall
with evergreen():[bush(x,y,r,'#3f7a3f','#6fa045','#a9c95a') for x,y,r in((34,846,22),(74,840,16))]
pile(110,862,.62);litter(150,890,850,896,26,1.6);blowing(6,650,790,470,630,1.15);robin(812,664,1.1,-1)
