# from the photo: a dark red rabelo with yellow tips moored on the Douro, seen from the Gaia bank; behind it the tall houses of the Ribeira climb the hill up to the church with its bell tower. A misty autumn morning
skyf('mist',521,460);GR='sea';SK=1;GREEN=.15
lowsun(196,92,44);fc(66,56,.56);fc(330,120,.6);fc(470,54,.62);fc(700,58,.56);vee(600,96,1.15,11);birds((66,170,1.1),(110,150,.9),(262,44,1));gull(842,66,1,-1)
def hill(x):
    p=[(-20,340),(60,330),(150,300),(250,282),(330,272),(400,258),(500,250),(600,234),(660,222),(740,206),(820,196),(900,206),(1010,220)]
    for (a,b),(c,d) in zip(p,p[1:]):
        if a<=x<=c:return b+(d-b)*(x-a)/(c-a)
    return 330
FY=1.22;TY=lambda y:400-(388-y)*FY
P('M0 400V'+f'{TY(326):.0f}'+''.join(f'L{x-60} {TY(hill(x)+5):.0f}' for x in range(60,980,20))+'V400Z','#a9a08c')
ROOF=('#c9603a','#b5512f','#d6764a','#a8492c');WL=('#efe6d2','#d9d2c4','#e8c67a','#c98a5a','#b9bfc2','#a5483f','#f3ead8','#8f9aa3','#d9a24a','#cfc2a5')
def hs(x0,x1,top,base,c,cols,rows,roof=None,g='#4a5566',fr='#f4efe4',bal=False,arc=False,rh=9):
    """tall narrow house, in the coordinates of the photo"""
    X0,X1,T,B=x0-60,x1-60,TY(top),TY(base);w=X1-X0;R(X0,T,w,B-T,c);R(X0,T,w*.1,B-T,'#000','opacity=".13"');P(f'M{X0-2:.1f} {T+1:.1f}L{X0+w*.14:.1f} {T-rh:.1f}H{X1-w*.14:.1f}L{X1+2:.1f} {T+1:.1f}Z',roof or pick(ROOF));L(f'M{X0-1:.1f} {T+1:.1f}H{X1+1:.1f}','#6d4636',1.6,'opacity=".7"')
    s=w/cols;h=(B-T)/rows
    for i in range(cols):
        for j in range(rows):
            a=X0+s*(i+.5);b=T+h*j+h*.2;ww=min(5.6,s*.52);hh=min(11.5,h*.6)
            if arc and j==rows-1:P(f'M{a-ww*.8:.1f} {B:.1f}V{b+3:.1f}Q{a:.1f} {b-3:.1f} {a+ww*.8:.1f} {b+3:.1f}V{B:.1f}Z','#4a3a34')
            else:R(a-ww/2-1.1,b-1.1,ww+2.2,hh+2.2,fr);R(a-ww/2,b,ww,hh,g);R(a-.45,b,.9,hh,fr)
        if 0:pass
    if bal:[R(X0+2,T+h*j+h*.2+11,w-4,2,'#33383f') for j in range(1,rows-1)]
# houses going up the hill, far ones first
random.seed(44)
for y in range(236,350,13):
    x=52
    while x<985:
        w=rnd(17,30);t=hill(x+w/2)
        if y>t+13:
            hs(x,x+w,max(t+3,y-rnd(17,25)),y+4,pick(WL),2 if w<24 else 3,1 if y<270 else 2,rh=rnd(6,9))
            if random.random()<.1:bush(x+w-60,TY(y)-3,7,'#5a7a3a','#c98a2f','#e0b84a')
            x+=w-1
        else:x+=14
# church of the Vitória with its bell tower and domed top, the long palace beside it, the white church further left
hs(815,846,206,232,'#b9b0a0',3,2,'#8f8a80');[pin(x-60,TY(206),14,4) for x in(817,830,844)];hs(846,886,212,240,'#ece4d4',5,2);hs(886,920,216,240,'#c9b48f',4,2);hs(700,744,226,250,'#cfc6b4',4,2);hs(660,700,230,252,'#d9cdb8',4,2)
P(f'M{742-60} {TY(252)}V{TY(214)}L{761-60} {TY(203)}L{780-60} {TY(214)}V{TY(252)}Z','#f6f1e6');L(f'M{742-60} {TY(214)}L{761-60} {TY(203)}L{780-60} {TY(214)}','#a89a80',3);[(R(x-60,TY(228),5,11,'#4a5566')) for x in(748,759,770)];C(701,TY(217),3.5,'#4a5566');cross(701,TY(203),.42);R(682,TY(252),4,TY(214)-TY(252)+0 or 1,'#a89a80');[R(x,TY(214),4,46,'#a89a80') for x in(682,717)]
R(784-60,TY(212),17,TY(250)-TY(212),'#a89f8a');R(784-60,TY(212),6,TY(250)-TY(212),'#857b68');round_arch(729,TY(208),7,15,'#4a4038');R(722,TY(212),21,3,'#d9d0ba');R(722,TY(196),21,3,'#d9d0ba') if 0 else None;P(f'M725 {TY(212)}Q725 {TY(199)} 732.500 {TY(194)}Q740 {TY(199)} 740 {TY(212)}Z','#6f8478');R(730,TY(194)-7,5,8,'#a89f8a');cross(732.5,TY(194)-6,.4)
P(f'M{278-60} {TY(300)}V{TY(282)}L{297-60} {TY(268)}L{318-60} {TY(282)}V{TY(300)}Z','#f6f1e6');cross(237,TY(269),.42);C(237,TY(280),3,'#4a5566');[pin(x-60,TY(281),14,4) for x in(279,317)];R(333-68,TY(268),16,22,'#7d776a');P(f'M264 {TY(268)}Q266 {TY(256)} 273 {TY(252)}Q280 {TY(256)} 282 {TY(268)}Z','#5f6a62');cross(273,TY(252),.42);round_arch(269,TY(266),7,13,'#3f3a34')
mistband(214,60,.5)
# the front row along the old wall, house by house
for a in((72,88,322,'#d9cba8',2,4),(88,122,313,'#eef0ee',4,5),(122,144,332,'#efe2bd',2,3),(145,157,316,'#6a6d72',1,5),(157,177,312,'#33414f',2,5),(177,198,314,'#d9a24a',2,5),(198,211,312,'#d97f4a',1,5),(211,231,306,'#dca08f',2,5),(231,246,306,'#5f656c',2,5),(246,262,326,'#f3efe4',2,4),(262,278,324,'#e3e3de',2,4),(278,322,311,'#d3d8da',5,5),(322,342,316,'#c9822f',2,4),(342,371,304,'#e8b23a',3,5),(400,424,320,'#a9a79f',2,4),(424,446,318,'#a5483f',2,4),(446,480,330,'#b9b2a2',3,4),(480,514,328,'#cfc6b4',3,4),(515,540,320,'#3f5a78',3,4),(540,560,320,'#e9c9bd',2,4),(560,590,317,'#aab4b8',3,5),(590,618,311,'#c5cdd0',3,5),(618,646,324,'#f3efe4',3,4),(648,681,300,'#d9cfb4',3,6),(815,848,292,'#a9a59b',3,5),(848,880,300,'#c4bcae',3,4),(882,920,332,'#a03a34',3,3),(920,956,290,'#a5342f',4,5),(956,990,290,'#ecdca9',4,5)):
    hs(a[0],a[1],a[2],364,*a[3:],bal=a[4]>2,rh=9 if a[1]-a[0]>16 else 7)
P(f'M{371-60} {TY(364)}V{TY(300)}L{404-60} {TY(312)}V{TY(364)}Z','#b5aa98');bricks(312,TY(312),32,50,10,'#94897a')
P(f'M{372-60} {TY(364)}V{TY(346)}Q{386-60} {TY(334)} {400-60} {TY(346)}V{TY(364)}Z','#f6f1e6');round_arch(322,TY(352),8,18,'#5a3d2c');cross(326,TY(341),.3)
hs(735,779,268,364,'#efdba0',4,7,arc=True,rh=10);hs(779,812,268,364,'#a9b0d0',3,7,arc=True,rh=10);hs(683,749,290,364,'#e8a24a',6,5,arc=True,bal=True,rh=11)
# old wall, quay, sunshades, a few people
R(0,TY(364),900,17,'#8f8574');bricks(0,TY(364)-6,900,24,46,'#6d6456',.6);[P(f'M{x} {TY(364)+17}v-9q4 -6 8 0v9Z','#4a4038') for x in range(20,900,34)];R(0,TY(364)-1,900,2.500,'#c9bfa9')
R(0,387,900,16,'#cfc6b4');[P(f'M{x-11} 384L{x} 376L{x+11} 384Z','#fff') or R(x-.8,382,1.600,9,'#8a8378') for x in(246,276,560,584,722,750,776,846,872)]
[(R(x-1.800,385,3.600,8,c),C(x,383,1.900,'#c98f6b')) for x,c in zip((40,62,150,164,214,310,338,398,420,470,500,530,612,640,690,816,832,890),('#c9452f','#2f5f7a','#e0a83a','#3f7a52','#6a4a7a','#c9452f','#2d3340','#e0a83a','#2f5f7a','#8a3f5f','#3f7a52','#c9452f','#2d3340','#e0a83a','#c9452f','#2f5f7a','#8a3f5f','#e0a83a'))]
sea(402,900,'#b3c5c6','#4f7684',90,'#e6f0ef');R(0,398,900,7,'#8a7f6d')
# reflections of the houses
for x,c in((40,'#e9e4d6'),(110,'#d9a24a'),(170,'#c97f6a'),(240,'#d3d8da'),(298,'#e8b23a'),(372,'#a5483f'),(470,'#6a7f94'),(556,'#e9ded0'),(650,'#e8a24a'),(700,'#efdba0'),(742,'#a9b0d0'),(880,'#a5342f')):
    for i in range(5):w=rnd(20,44);R(x-w/2+rnd(-8,8),408+i*9,w,3.200,c,'rx="1.6" opacity=".5"')
# boats at the far quay: two black rabelos with yellow tips, little ferries
def far(x,y,s,f=1,cab=True):
    G(x,y,s,f);R(-52,6,104,3,'#2b3a42','opacity=".4"');P('M-64 -12Q-50 0 -30 -2H34Q52 -2 66 -14Q58 8 40 9H-40Q-56 8 -64 -12Z','#2f2a2c');P('M-64 -12Q-56 -3 -44 -1.500L-48 4Q-58 0 -64 -12ZM66 -14Q56 -4 46 -2L50 4Q60 0 66 -14Z','#f0b92e')
    if cab:R(-30,-17,54,15,'#3a3d42');R(-34,-20,62,4,'#5a5d62');[R(-26+i*10,-14,7,8,'#cfe0e6') for i in range(5)]
    Z()
far(490,410,1.02);far(622,412,1.02,-1);far(128,414,.92);L('M118 404V342M118 350L100 402M118 350L136 402','#4a4a50',1.800)
for x,y,c,f in((44,448,'#2f5f8a',1),(794,452,'#c9301f',-1)):P(f'M{x-20} {y-7}H{x+16}L{x+24*f} {y-9}L{x+15} {y}H{x-17}Z',c);[(R(a-3,y-15,6,9,q),C(a,y-18,3,'#c98f6b')) for a,q in((x-6,'#e0a83a'),(x+5,'#33414f'))]
far(706,506,1.12);far(842,474,.96,-1);mist(150,430,300,.4);mist(700,438,330,.38);mist(430,470,260,.3)
# ---- the rabelo
RD,RD2,RDL,YE,YE2='#7a1f26','#551419','#9c3436','#f2b829','#c98a14'
E(530,708,330,20,'#2b4650','opacity=".45"');[R(rnd(180,800),rnd(704,752),rnd(30,80),3.6,pick((RD,'#3a2a30',YE,'#a9c4c8')),'rx="1.8" opacity=".45"') for _ in range(34)]
def rope(d,w=2,c='#efe6d0'):L(d,c,w)
A('<g transform="translate(-4 150) scale(.925)">')
L('M476 70L404 254M476 70L420 418M478 70L484 500M478 72L650 236L720 528M476 74L334 420','#4a4a4e',1.700,'opacity=".8"')
# steering oar: very long, from the platform down to the water
P('M372 402L378 408L66 516L58 506Z',RD);P('M66 503L20 516L14 522L18 531L70 518Z',RDL);P('M336 416L376 401L379 407L340 423Z',YE);E(18,534,34,5,'#e6f0ef','opacity=".6"')
# inside of the boat and the far side
P('M196 470Q240 500 300 510L470 520L664 540L742 536L895 528L893 548L742 562L664 566L460 552L280 520Z',RD2);P('M725 534L730 526L770 534L895 526L895 536L742 548Z',RD)
# shelter at the stern, yellow after-deck
P('M284 512Q284 488 304 488Q322 490 322 516Z','#33302f');P('M290 512Q291 495 304 495Q316 497 316 514Z','#15181c')
P('M189 466L197 463Q222 478 250 486Q280 494 296 489L286 511Q240 505 214 488Z',YE);P('M189 466Q222 500 286 511L288 506Q236 498 197 463Z',YE2,'opacity=".5"')
# platform for the steersman: two ladders, crossed red beams, dark deck
P('M349 424L398 512M398 430L349 510M349 470L398 480','none',f'stroke="{RD}" stroke-width="6"')
for x0,x1,y0,y1 in((322,346,416,516),(400,424,418,520)):
    [L(f'M{x} {y0}L{x-2} {y1}','#a9a7a8',6.500) for x in(x0,x1)];[L(f'M{x0} {y0+d}L{x1-1} {y0+d-1}',c,5) for d,c in((14,'#7a1f26'),(32,YE),(50,'#a9a7a8'),(68,YE),(86,YE))]
P('M308 440L436 428L444 420V430L436 439L312 449Z','#3a3d42');P('M308 440L436 428L444 420L322 430Z','#5a5d62');P('M388 420L436 413V419L388 427Z',YE)
# casks, dark with light ends
def cask(x,y,s=1):
    G(x,y,s);P('M-6 -21Q26 -27 58 -19Q68 0 60 20Q26 28 -4 22Z','#34353a');P('M-6 -21Q26 -27 58 -19L61 -10Q28 -18 -10 -10Z','#5f6168','opacity=".8"');[L(f'M{a} {-24+abs(a-24)*.06}q9 23 1 {47-abs(a-24)*.05}','#8f9298',3) for a in(8,24,44)]
    E(-4,0,15,21.500,'#26272b');E(-4,0,12.500,18.500,'#c98f4e');[L(f'M{a} {-16+abs(a+4)*.5}V{16-abs(a+4)*.5}','#9a642f',1.300) for a in(-11,-4,3)];E(-4,0,5,7,'none','stroke="#7a4a22" stroke-width="1.500"');Z()
for a in((500,494,.82),(556,496,.86),(604,518,.98)):cask(*a)
# mast
P('M472 62H480L446 520H435Z','#2f2a28');P('M472 62H475L440 520H435Z','#5a4c44')
for a in((438,517,.98),(486,521,1),(536,526,1.02)):cask(*a)
L('M306 398L648 550','#6b4a36',7);L('M306 397L648 548','#8f6a4e',2.500);[L(f'M{x} {y}l5 11','#e0cfa8',5) for x,y in((464,464),(520,489))]
# side of the hull
P('M190 466Q216 500 276 513L462 537L664 550V566L742 562L894 546L911 567Q880 597 800 607Q640 609 470 592Q330 576 275 560Q225 528 190 466Z',RD);P('M212 498Q240 536 280 552Q340 568 470 582Q640 597 800 594Q870 588 903 557L911 567Q880 597 800 607Q640 609 470 592Q330 576 275 560Q232 536 212 498Z',RD2);L('M206 490Q246 540 330 553Q520 582 690 583Q820 580 900 556',RDL,3);L('M664 566L742 562L894 546','#b5484a',3)
T=[(192,468),(215,487),(245,501),(285,511),(340,520),(400,528),(462,536)];tp=[]
for (a,b),(c,d) in zip(T,T[1:]):n=max(2,int((c-a)/6));tp+=[(a+(c-a)*i/n,b+(d-b)*i/n) for i in range(n)]
tp.append(T[-1])
for i,((a,b),(c,d)) in enumerate(zip(tp,tp[1:])):
    h1,h2=[min(15,3+(x-192)*.3) for x in(a,c)];P(f'M{a:.1f} {b:.1f}L{c+.4:.1f} {d:.1f}V{d+h2:.1f}L{a:.1f} {b+h1:.1f}Z',YE if i%2 else '#6a4a50')
P('M462 535L664 549V566L462 551Z','#bdb9b2');L('M462 535L664 549','#e6e2da',2.500);[L(f'M{x-5} {y}h10M{x-3} {y-5}l6 10M{x+3} {y-5}l-6 10','#3a3438',1.800) for x,y in((476,544),(496,545.500),(630,555),(650,556.500))];L('M512 548q8 -9 14 0t14 1t14 1t14 1t14 1t14 1t14 0','#7a1f26',2.600)
P('M892 545Q930 537 954 519L970 503L975 509Q956 546 911 568Z',YE);P('M911 568Q956 546 975 509L968 512Q948 540 902 556Z',YE2,'opacity=".6"')
C(768,540,7.500,'#d9362b');C(766,538,2.500,'#ff9a8a');E(797,606,11,8,YE)
rope('M300 508q-22 -6 -14 8t10 -6L272 566');rope('M722 556q-14 -8 -8 8t14 -6L752 620',2.400);rope('M784 528q10 8 2 22',2);rope('M960 512l12 -10',2)
# flag, and the steersman with his hand on the oar
L('M430 416V352','#8a8378',2.600)
with evergreen():P('M430 354q-9 -4 -15 0v21q6 -4 15 0Z','#1b7a3f');P('M415 354q-10 5 -20 1v21q10 4 20 -1Z','#d9362b') ;C(415,365,4.600,'#f2c12e')
person(374,432,76,'#f3efe4','#33383f','#4a3426',SKIN[1],vest='#5a3040',hat='wide',arms=[(FWL,'#f3efe4'),(HIPR,'#f3efe4')],neck='#c9452f')
Z()
person(640,684,66,'#3f6f8f','#4a3a30','#b9b4ad',SKIN[0],hat='flat',neck='#e0a83a',arms=[(HOLD,None),(HOLDR,None)]) if 0 else bust(664,664,84,'#3f6f8f','#4a3a30','#b9b4ad',SKIN[0],hat='flat',neck='#e0a83a',arms=[(HOLD,None),(FW,None)])
# leaves on the water, ducks, a gull on the bow
litter(20,880,470,560,10,1.2);litter(10,300,690,780,8,1.7);litter(330,680,744,800,9,1.8);duck(424,776,1.05);duck(486,790,1,-1);duck(80,662,.0001) if 0 else None;gull(118,560,.0001) if 0 else None
gull(792,560,.0001) if 0 else None;0
# ---- the quay of Gaia in front: bollard, angler, a painter at her easel
GP('M0 818Q440 800 900 822V900H0Z','#b5ab99','#928876');L('M0 818Q440 800 900 822','#e6dfd0',7);[P(f'M{x} {y}h{w}v{h}h{-w}Z',pick(('#a59b89','#c4bba8','#998f7d')),'opacity=".8"') for y,h in((830,16),(849,20),(873,26)) for x,w in((i*62-rnd(0,26),rnd(44,56)) for i in range(16))]
litter(0,900,832,892,34,1.5)
P('M352 846V812Q352 802 366 802Q380 802 380 812V846Z','#3a3f45');E(366,808,19,8,'#4f555c');E(366,846,18,5,'#2b2f34');rope('M380 822Q420 838 470 832Q560 822 640 728L692 722',4,'#d9c9a0') if 0 else rope('M349 830q17 9 34 0M349 838q17 9 34 0M383 832Q470 850 520 838',5,'#d9c9a0')
# angler on a box with his rod, a bucket with fish
L('M160 798L318 690','#6b4a34',4);L('M318 690L322 772','#eef4f4',1.600);C(322,774,5,'#d9362b');E(322,779,13,3,'#e6f0ef','opacity=".8"')
R(66,848,66,40,'#8d5a36');R(66,848,66,8,'#b97a48');[L(f'M{x} 856V888','#6b3f26',2) for x in(88,110)]
G(104,856,1.16);P('M-20 -12Q-22 6 4 8L34 6L36 26H50L46 -8Q20 -16 -20 -12Z','#3a4a5a');E(46,27,13,5,'#3a2a20');P('M-22 -4Q-28 -60 -10 -68H12Q24 -60 20 -4Z','#4f7a52');P('M-22 -4Q-28 -60 -10 -68H-2Q-12 -50 -10 -4Z','#000','opacity=".15"');L('M10 -56Q30 -40 46 -48','#4f7a52',11);C(48,-49,6,SKIN[1]);R(-5,-76,11,10,SKIN[1]);C(1,-86,15,SKIN[1]);C(8,-88,1.700,'#2b2320');C(-1,-88,1.700,'#2b2320');P('M-13 -84Q-12 -70 2 -68Q14 -70 15 -84Q8 -77 2 -78T-13 -84Z','#d8d4cc');P('M-15 -92Q-17 -110 1 -111Q18 -110 17 -92Z','#c9452f');R(-16,-96,34,8,'#fff6e2','rx="4"');C(1,-113,5.500,'#fff6e2');P('M-13 -74Q1 -64 14 -74L15 -64Q1 -56 -14 -64Z','#e0a83a');Z()
P('M188 860H228L222 892H194Z','#7fa3b5');P('M188 860H200L202 892H194Z','#5d8294');E(208,860,20,5,'#3f5f6d');fish(206,856,.42,'#c5d2d8','#7d93a0',1,-24);L('M188 858Q208 826 228 858','#5a6068',2.400)
cat(262,892,.78,'#5a5a64','#3f3f48')
# painter: her small picture shows the boat
L('M716 892L748 742L786 892M748 742L752 880','#8d5a36',6);R(694,752,116,86,'#fffdf6');R(698,756,108,34,'#c9d8da');R(698,790,108,44,'#7fa3ad');[R(702+i*13,772-(i%3)*4-i*.8,12,20+(i%3)*4+i*.8,c) for i,c in enumerate(('#e8b23a','#a5483f','#efe6d2','#c98a5a','#d3d8da','#e8a24a','#a9b0d0','#a5342f'))];P('M710 804Q750 822 796 802Q786 822 752 822Q722 820 710 804Z','#7a1f26');P('M710 804q8 7 16 8l-6 5ZM796 802q-8 7 -16 9l8 4Z','#f2b829');L('M746 812V770','#2f2a28',2.400);R(688,836,128,7,'#8d5a36')
back(852,894,164,'#8a4a6f','#3a4a5f','#8a5a2c',SKIN[0],arms=[(FWL,None),(DNR,None)],bun=True);P('M836 772Q852 784 868 772L870 762Q852 772 834 762Z','#e0a83a');L('M799 786L782 776','#5a3d2c',3)
umbrella(560,890,.0001) if 0 else None
person(548,892,120,'#e0a83a','#2f5f8a','#4a3426',SKIN[0],hat='wool',hatc='#c9452f',neck='#3f7a52',arms=[(FWL,None),(DNR,None)]);person(634,894,168,'#4a6a8a','#3a3f4a','#6b3f22',SKIN[1],hat='wool',hatc='#f3e6cd',neck='#c9452f',arms=[(FWL,None),(HIPR,None)]);bread(511,816,.2)
