# from the photos: white vaulted cellar with a hanging lamp, huge red-brown clay jars with dark shoulders and thick rims, one covered with a white cloth, chalk writing on the bellies; a man crouches at the foot of a jar and lets the first new wine run into a wide glazed basin. Saint Martin's day: friends taste it with roasted chestnuts
skyf('fall',744,900);GR='none';IN=1;SK=2;FALL=False
r=random.Random(6)
R(0,0,900,900,'#efe8da')
# vault: white groins with cool shadows, back wall under a flat arch, recess at the right with the open door to the vineyard
GP('M0 0H900V330H0Z','#d5dbe4','#f6f2e8')
P('M-10 210Q60 40 300 40Q520 44 566 250L560 480H-10Z','#f9f0db');P('M-10 210Q60 40 300 40Q520 44 566 250L548 250Q500 66 300 62Q80 60 -10 250Z','#c3cad6');L('M-10 196Q70 26 300 26Q534 30 582 250','#fff',9)
P('M0 0H250Q90 10 0 110Z','#e9edf2');P('M0 0H130Q50 20 0 70Z','#b9c2cf');P('M330 0H560Q600 90 590 230Q560 60 330 0Z','#f7f5ef');P('M560 0H700Q620 90 604 250Q600 90 560 0Z','#c9d0db')
P('M604 420V240Q620 60 760 14Q850 0 910 40V700H604Z','#f3efe6');P('M604 420V240Q620 60 760 14L790 26Q650 80 640 250V420Z','#b9c1cd');L('M604 420V240Q620 60 760 14','#fff',8)
P('M650 470V260Q664 110 776 96Q880 100 892 250V470Z','#aab3c0');P('M672 470V270Q684 130 780 118Q872 124 880 262V470Z','#dfe3e8')
k=len(o);A(f'<clipPath id="dr{k}"><path d="M700 470V262Q706 170 782 162Q856 170 860 262V470Z"/></clipPath><g clip-path="url(#dr{k})">');GP('M690 150H870V300H690Z','#6fb0dc','#ffe6bd');sun(822,206,15,'#fff3cf','#ffd98a');ridge(262,8,'#a5935a',4,60,480,690,870);cot(712,270,40,26,'#fffdf6','#d5623f');P('M690 268H870V480H690Z','#b58a4a')
for y0,h in((290,26),(322,36),(366,50)):vrow(690,y0,870,y0+4,h,h,8,gr=False)
Z();P('M700 470V262Q706 170 782 162Q856 170 860 262V470H848V262Q844 184 782 176Q718 184 712 262V470Z','#7a4a2c');P('M700 470V262Q704 210 730 186L742 200V470Z','#8d5a36');[L(f'M{x} 210V470','#5f3a22',2.4) for x in(716,729)]
for x,y,w in((60,330,60),(210,120,50),(420,110,44),(620,300,30),(140,170,40),(470,200,36)):L(f'M{x} {y}q{w*.3} -5 {w*.6} 0t{w*.4} 3','#d9cfb8',3,'opacity=".8"')
# lamp on its cord, bunches of grapes hung up to dry, clay jugs on a shelf
L('M404 0V92','#f3efe2',3);C(404,132,54,'#ffe9a8','opacity=".35"');C(404,132,34,'#fff0b8','opacity=".5"');P('M396 92H412L456 122H352Z','#e8743a');P('M396 92H404L392 122H352Z','#c9592a');E(404,122,52,6,'#f7d9b0');C(404,130,11,'#fff6d0')
for x,y in((150,92),(222,72)):L(f'M{x} {y-60 if y>80 else 14}V{y}','#a58a5a',3);grapes(x,y+58,.8,leaf_=True)
L('M150 34V60','#a58a5a',3);R(286,60,60,1,'none')
# the jars
TA,TB,TC,TD='#a5532f','#7f3a20','#c9754a','#5f5148'
def talha(x,y,w,h,seed,cloth=None,rim='#8a4a2e',chalk=None,tone=None,spots=0,g=0):
    """x centre, y foot, w widest, h height"""
    TA,TB,TC=tone or ('#a5532f','#7f3a20','#c9754a');q=random.Random(seed);m=w*.27;d=f'M{x-m} {y-h*.9:.0f}Q{x-w*.36:.0f} {y-h*.84:.0f} {x-w*.45:.0f} {y-h*.72:.0f}Q{x-w*.56:.0f} {y-h*.5:.0f} {x-w*.42:.0f} {y-h*.24:.0f}Q{x-w*.33:.0f} {y-h*.08:.0f} {x-w*.24:.0f} {y}H{x+w*.24:.0f}Q{x+w*.33:.0f} {y-h*.08:.0f} {x+w*.42:.0f} {y-h*.24:.0f}Q{x+w*.56:.0f} {y-h*.5:.0f} {x+w*.45:.0f} {y-h*.72:.0f}Q{x+w*.36:.0f} {y-h*.84:.0f} {x+m} {y-h*.9:.0f}Z'
    E(x+w*.04,y,w*.42,w*.07,'#2b1a12','opacity=".35"');P(d,TA);k=len(o);A(f'<clipPath id="ta{k}"><path d="{d}"/></clipPath><g clip-path="url(#ta{k})">')
    P(f'M{x-w} {y-h}H{x-w*.2:.0f}Q{x-w*.44:.0f} {y-h*.5:.0f} {x-w*.12:.0f} {y+4}H{x-w}Z',TB,'opacity=".75"');P(f'M{x+w*.16:.0f} {y-h*.74:.0f}Q{x+w*.36:.0f} {y-h*.5:.0f} {x+w*.2:.0f} {y-h*.2:.0f}Q{x+w*.46:.0f} {y-h*.46:.0f} {x+w*.32:.0f} {y-h*.74:.0f}Z',TC,'opacity=".75"')
    for _ in range(34):a,b=x+q.uniform(-.5,.5)*w,y-q.uniform(.02,.72)*h;l=q.uniform(.05,.16)*w;L(f'M{a:.0f} {b:.0f}q{l*.5:.0f} {l*.12:.0f} {l:.0f} 0',q.choice(('#8a4426','#c9754a','#6b3019','#b86238')),q.uniform(2,5),'opacity=".55"')
    for _ in range(spots):a,b=x+q.uniform(-.5,.5)*w,y-q.uniform(.02,.74)*h;z=q.uniform(2,9);[E(a+q.uniform(-z,z),b+q.uniform(-z,z),q.uniform(.3,.8)*z,q.uniform(.3,.7)*z,q.choice(('#3a1a10','#4a2214','#2f1610')),'opacity=".7"') for _ in range(3)]
    P(f'M{x-w*.6:.0f} {y-h}H{x+w*.6:.0f}V{y-h*.765:.0f}Q{x} {y-h*.715:.0f} {x-w*.6:.0f} {y-h*.765:.0f}Z',TD);P(f'M{x-w*.6:.0f} {y-h}H{x-w*.18:.0f}Q{x-w*.3:.0f} {y-h*.82:.0f} {x-w*.3:.0f} {y-h*.73:.0f}L{x-w*.6:.0f} {y-h*.765:.0f}Z','#3f342e','opacity=".7"');P(f'M{x+w*.12:.0f} {y-h*.9:.0f}Q{x+w*.3:.0f} {y-h*.84:.0f} {x+w*.36:.0f} {y-h*.77:.0f}L{x+w*.24:.0f} {y-h*.755:.0f}Q{x+w*.2:.0f} {y-h*.84:.0f} {x+w*.12:.0f} {y-h*.9:.0f}Z','#8f7f72','opacity=".8"')
    L(f'M{x-w*.6:.0f} {y-h*.765:.0f}Q{x} {y-h*.715:.0f} {x+w*.6:.0f} {y-h*.765:.0f}','#7a4a34',max(3,w*.022));Z()
    E(x,y-h*.9,m*1.02,w*.05,TD);R(x-m*1.1,y-h*.965,m*2.2,h*.05,rim,f'rx="{h*.022:.0f}"');E(x,y-h*.965,m*1.1,w*.055,rim);E(x,y-h*.968,m*.88,w*.036,'#2f1d14');R(x-m*1.0,y-h*.95,m*.5,h*.014,'#fff','opacity=".25" rx="2"')
    L(f'M{x-m*1.05:.0f} {y-h*.885:.0f}Q{x} {y-h*.85:.0f} {x+m*1.05:.0f} {y-h*.885:.0f}','#d9cba8',2.4)
    if cloth:P(f'M{x-m*1.2:.0f} {y-h*.965:.0f}C{x-m:.0f} {y-h*1.03:.0f} {x+m:.0f} {y-h*1.03:.0f} {x+m*1.2:.0f} {y-h*.965:.0f}L{x+m*1.3:.0f} {y-h*.85:.0f}Q{x+m*1.05:.0f} {y-h*.86:.0f} {x+m*.9:.0f} {y-h*.9:.0f}Q{x+m*.5:.0f} {y-h*.86:.0f} {x+m*.1:.0f} {y-h*.905:.0f}Q{x-m*.4:.0f} {y-h*.87:.0f} {x-m*.8:.0f} {y-h*.9:.0f}Q{x-m*1.1:.0f} {y-h*.83:.0f} {x-m*1.4:.0f} {y-h*.82:.0f}Z',cloth);L(f'M{x-m*.7:.0f} {y-h*.985:.0f}Q{x-m*.8:.0f} {y-h*.94:.0f} {x-m*1.05:.0f} {y-h*.87:.0f}M{x+m*.5:.0f} {y-h*.99:.0f}Q{x+m*.7:.0f} {y-h*.94:.0f} {x+m*1.05:.0f} {y-h*.88:.0f}','#c9c6bd',3)
    if chalk:
        a,b,z=chalk;E(a,b,24*z,13*z,'none',f'stroke="#f3ece0" stroke-width="{2.6*z:.1f}"');L((f'M{a-10*z:.0f} {b-5*z:.0f}v{10*z:.0f}M{a+2*z:.0f} {b-5*z:.0f}q{9*z:.0f} 0 {4*z:.0f} {5*z:.0f}q{-6*z:.0f} {5*z:.0f} {5*z:.0f} {5*z:.0f}',f'M{a-9*z:.0f} {b-6*z:.0f}l{-4*z:.0f} {7*z:.0f}h{9*z:.0f}m{-4*z:.0f} {-3*z:.0f}v{8*z:.0f}M{a+6*z:.0f} {b-6*z:.0f}v{12*z:.0f}',f'M{a-3*z:.0f} {b-6*z:.0f}h{8*z:.0f}l{-5*z:.0f} {12*z:.0f}',f'M{a-6*z:.0f} {b-6*z:.0f}v{12*z:.0f}M{a+5*z:.0f} {b-6*z:.0f}v{12*z:.0f}')[g],'#f3ece0',2.4*z)
        for j,n in enumerate((7,10,5)):
            c=b+(28+j*21)*z;x0=a-n*5.6*z;L(f'M{x0:.0f} {c:.0f}'+''.join(f'q{3*z:.1f} {-q.uniform(5,13)*z:.1f} {5.6*z:.1f} 0t{5.6*z:.1f} {q.uniform(-2,2)*z:.1f}' for _ in range(n)),'#f3ece0',2.3*z)
P('M0 610Q300 590 900 600V900H0Z','#a5654a')

# tiled floor
GP('M0 640Q300 628 560 640T900 640V900H0Z','#b5714f','#8f4f36');[L(f'M0 {y}Q450 {y-6} 900 {y}','#6f3a28',2.4,'opacity=".6"') for y in(668,704,752,816)];[L(f'M{450+i*70} 640L{450+i*150} 900','#6f3a28',2.4,'opacity=".6"') for i in range(-7,8)]
E(282,640,70,12,'#3f2418','opacity=".35"');talha(282,646,232,458,3,chalk=(312,404,1.05),tone=('#b5663c','#8a4526','#d98a5a'),g=2);talha(504,676,246,490,5,cloth='#f4f0e6',chalk=(520,388,1),g=1)
# stool and ladder between the jars
G(392,672,1);[L(d,'#4a2c1a',8) for d in('M-22 -70L-30 0M22 -70L30 0M-26 -28H26')];R(-32,-80,64,12,'#6b4229','rx="3"');Z();jug_=lambda x,y,s:(G(x,y,s),L('M24 -60Q58 -56 26 -18','#8a4428',8),P('M-16 -74H18L24 -56Q40 -20 20 0H-18Q-38 -20 -22 -56Z','#c98a4a'),P('M-16 -74H-4L-8 -54Q-22 -20 -6 0H-18Q-38 -20 -22 -56Z','#9a6430'),R(-18,-78,38,8,'#9a6430','rx="3"'),L('M-26 -34Q0 -24 28 -34','#f3e6c4',3.4),Z());jug_(390,592,.62)
P('M856 900V250Q858 150 910 110V900Z','#fbf9f3');P('M856 900V250Q858 150 910 110V136Q874 170 872 260V900Z','#c3cad6')
talha(738,752,262,510,8,rim='#b58a3a',chalk=(752,474,.9),tone=('#8f452a','#642a18','#b5653f'),spots=46,g=3);talha(38,770,330,640,11,cloth='#fbf8f0',chalk=(66,410,1.25))
# tap at the foot of the jar, wine running into the glazed basin
G(660,728,1);R(-26,-9,40,17,'#8d5a36','rx="6"');R(-30,-12,11,23,'#b5814f','rx="3"');L('M-10 -8V-22','#6b4229',6);R(-18,-28,17,8,'#b5814f','rx="3"');Z()
L('M634 742Q620 760 620 812','#8a1f3c',9);L('M632 744Q619 762 618 806','#d9708a',2.6)
E(626,866,150,24,'#2b1a12','opacity=".35"');P('M482 800Q492 862 566 874H686Q760 862 770 800Z','#b58a3a');P('M482 800Q492 862 566 874H600Q520 852 506 806Z','#8a6424');E(626,800,146,34,'#d9b35a');E(626,802,128,27,'#8f6a28');E(626,808,112,20,'#7a1a34');E(604,803,60,8,'#b54a66','opacity=".7"');[E(620,812,a,b,'none','stroke="#e09ab0" stroke-width="2.4"') for a,b in((14,3.4),(30,6.6))];P('M640 868Q720 862 752 822Q746 856 690 870Z','#f3dc9a','opacity=".5"')
# the cellar man, crouching, violet jumper, short beard
G(372,884,1)
P('M-52 -66L-66 -8H34V-26L-4 -34Z','#3a4a66');E(20,-6,28,9,'#2b2018')
P('M-66 -104Q-70 -40 -22 -34L62 -70L54 -8H100L118 -96Q120 -132 78 -132L-20 -124Z','#4f6a94');P('M-66 -104Q-70 -40 -22 -34L62 -70L64 -84L-20 -52Q-56 -56 -58 -104Z','#3a5076');E(84,-5,34,10,'#2b2018')
P('M-72 -92Q-84 -190 6 -242Q64 -266 100 -232L104 -176Q62 -150 44 -108Q-10 -84 -72 -92Z','#7a4a9a');P('M-72 -92Q-84 -190 6 -242Q-36 -190 -30 -88Q-52 -86 -72 -92Z','#5a3478')
L('M84 -206Q118 -150 172 -152L214 -162','#8d5fb0',30);L('M150 -152L214 -162','#7a4a9a',30);R(204,-178,14,31,'#5a3478','transform="rotate(-9 211 -162)"');C(232,-164,14,SKIN[0])
P('M84 -240L92 -262L124 -250L112 -224Z','#d1976e');P('M74 -238Q92 -220 116 -232L112 -216Q88 -208 70 -224Z','#e8b23a')
C(118,-280,36,SKIN[0]);P('M84 -270Q74 -312 104 -320Q142 -328 150 -298Q126 -306 112 -296Q104 -290 102 -272L94 -262Z','#33251c');E(98,-276,7,10,SKIN[0]);P('M100 -264Q104 -240 132 -242Q154 -246 154 -268Q140 -262 128 -264Q112 -258 100 -264Z','#33251c');C(126,-284,3,'#2b2320');C(144,-284,3,'#2b2320');L('M120 -293q6 -5 12 -1M139 -294q6 -4 10 0','#33251c',3);L('M137 -280Q146 -272 138 -269','#c98a66',2.6);L('M126 -256Q135 -249 144 -257','#f3d9d0',3)
L('M66 -206Q90 -120 150 -124L212 -136','#8d5fb0',32);L('M84 -160Q104 -124 150 -124','#6b3f8a',5,'opacity=".6"');R(200,-154,15,34,'#5a3478','transform="rotate(-11 208 -136)"');C(230,-140,15,SKIN[0]);L('M236 -146L262 -158','#5a3d2c',7);Z()
# friends who taste
person(196,888,322,'#c9452f','#3f4a5f','#8a5a2c',SKIN[0],neck='#f0c14b',arms=[(HIP,None),('M18 -110Q36 -104 38 -124',None)],bun=True)
person(76,896,336,'#4f6a4a','#5a4a40','#c9c4bb',SKIN[1],neck='#d9702b',hat='flat',beard='#d9d4cc',arms=[(HOLD,None),('M18 -110Q34 -96 34 -118',None)])
def gl(x,y,s):G(x,y,s);E(0,0,15,4,'#d6e8ef');R(-1.7,-34,3.4,33,'#d6e8ef');P('M-18 -78Q-21 -40 0 -34Q21 -40 18 -78Z','#e4f2f7','opacity=".9"');P('M-18.500 -62Q-19 -40 0 -35Q19 -40 18.500 -62Z','#8a1f3c');E(0,-62,18.5,4,'#b54a66');Z()
gl(280,632,.86);gl(154,642,.86)
# chestnuts, bread and a bottle on the low wall at the right, a cat that waits
R(806,800,110,110,'#e6d9c0');R(800,792,116,14,'#fbf6ea');R(806,806,16,100,'#b9a88a');basket(858,794,.95,'chestnuts');cat(778,892,.84,'#e08a3a','#b9682a',-1);nut(824,790,1,10);[nut(x,y,1.2,q) for x,y,q in((300,884,10),(326,892,-20),(556,894,30))];[leaf(x,y,1.5,c,q,'maple') for x,y,c,q in((500,890,'#e0a83a',20),(716,892,'#c9553a',-30),(276,860,'#d9822b',50))]
