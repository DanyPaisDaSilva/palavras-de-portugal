# from the photo: University hill from the far bank beside the Santa Clara bridge. On top the long palace with the clock tower behind it, the lower wing with arched windows
# and the library with its big pilasters; white, cream and yellow houses with orange roofs; low grey-green bridge with shallow arches growing towards us at the right; river wall. Autumn: students in capes arrive
skyf('fall',307,420);GR='lake';SK=1;GREEN=.12
lowsun(138,112,38);pc(270,54,.6,'#fff','#d5dde4');pc(600,40,.56,'#fff','#d5dde4');pc(812,96,.78,'#fff','#d5dde4');pc(40,186,.42,'#fff','#d5dde4');vee(700,150,.95,7);birds((250,130,1.1),(290,152,.9),(330,34,1))
group('cid')
P('M0 262Q70 232 160 226T330 184H640Q720 180 780 220T900 262V412H0Z','#8f8a52');r=random.Random(5);k=len(o)
CT=(('#a5622a','#cf8f3a','#f0c062'),('#8f4a2a','#c4602f','#e88a4a'),('#4f7048','#6a8a55','#93ab66'),('#b5862f','#dcae3f','#f5d468'))
for x,y,q in((0,262,22),(24,250,18),(840,240,24),(872,250,28),(900,262,28),(812,226,18),(300,184,20),(318,176,16),(186,218,14)):bush(x,y,q,*r.choice(CT))
KEEP.append((k,len(o)));k=len(o)
UW,US,UT,UR='#efe9dc','#b9b2a4','#fbf7ee','#b85c3c'
def roof(x,y,w,h,c=UR,i=.13):
    P(f'M{x-5} {y}L{x+w*i} {y-h}H{x+w*(1-i)}L{x+w+5} {y}Z',c);P(f'M{x-5} {y}L{x+w*i} {y-h}H{x+w*(i+.05)}L{x+w*.1} {y}Z','#000','opacity=".2"');[L(f'M{x+w*t:.0f} {y-1}L{x+w*(i+(1-2*i)*t):.0f} {y-h+2}','#000',1.3,'opacity=".13"') for t in[q/int(w/9+1) for q in range(1,int(w/9+1))]]
# clock tower behind the palace
G(442,110,.84,1);G(-442,-108)
R(424,34,36,74,UT);R(424,34,11,74,US);R(419,52,46,6,'#d9c9a5');R(421,30,42,6,'#fff6df');[R(422+i*6.7,22,3,9,'#efe3c8') for i in range(7)];R(420,19,44,4,'#fff6df');R(431,4,22,16,UT);R(431,4,7,16,US);round_arch(438,7,8,13,'#5a4a3e');P('M428 5Q442 -9 456 5Z',UR);C(445,72,9.5,'#d9c9a5');C(445,72,7.5,'#fff');L('M445 72V67M445 72l4 2','#2b3a4a',1.8);round_arch(430,38,7,12,'#5a4a3e');round_arch(446,38,7,12,'#5a4a3e');L('M442 -4v-12','#5a4a3e',2.4);P('M442 -16l16 4l-16 5Z','#d9362b');Z();Z()
# long palace
R(322,116,152,78,UW);R(322,116,16,78,US);R(430,116,44,78,'#dcd5c6');roof(322,117,152,27);R(318,115,160,5,UT);R(322,150,152,3,US);[win(344+i*13.500,126,6,14,'#fff','#4a5f78') for i in range(9)];[win(344+i*13.500,160,6,13,'#fff','#4a5f78') for i in range(9)];[R(x,118,4,76,US) for x in(430,470)]
# middle wing with arched windows, link, library with pilasters
R(474,132,82,70,UT);roof(474,133,82,15,'#c9603f');R(470,131,90,4,'#fff');[round_arch(481+i*15,142,8,16,'#4a5f78') for i in range(5)];[round_arch(481+i*15,170,8,18,'#4a5f78') for i in range(5)];R(556,136,28,56,UT);roof(552,137,34,8,'#c9603f');round_arch(564,150,12,20,'#4a5f78')
R(584,112,62,82,UT);P('M646 112L672 128V194H646Z',US);roof(582,113,66,18);P('M646 112L672 128L668 122L640 98Z','#8f4530');R(580,111,70,5,US);[R(x,114,7,80,'#8a7d6a') for x in(584,603,621,639)];[round_arch(592+i*18,124,10,20,'#4a5f78') for i in range(3)];[R(593+i*18,156,8,18,'#4a5f78') for i in range(3)];[R(652+i*9,136+i*3,5,16,'#5a6f86') for i in range(2)]
# long white building at the right, terraces of the old town
R(668,168,102,44,UT);roof(668,169,102,10,'#c9603f');[R(674+i*9.6,176+j*13,6,8,'#5a7a98') for i in range(10) for j in range(3)]
R(784,190,62,36,UT);R(780,186,70,5,'#d9d2c2');[R(790+i*11,198+j*13,7,8,'#5a7a98') for i in range(5) for j in range(2)]
hl_=lambda x:([a+(b-a)*(x-u)/(v-u) for (u,a),(v,b) in zip(((0,262),(160,226),(330,186),(660,192),(780,220),(900,262)),((160,226),(330,186),(660,192),(780,220),(900,262))) if u<=x<=v] or[262])[0]
random.seed(23);WL=['#fffdf6','#fffdf6','#fbf3e2','#f6e9cc','#fffaf0','#f3d58f','#f0cdb8','#fffdf6','#e9eef0'];RF=['#d9683f','#cf5a3a','#e07c4a','#c9553a']
for y in range(232,374,25):
    x=-6+rnd(-10,4)
    while x<900:
        w=rnd(26,46)
        if y-30>hl_(min(899,max(0,x+w/2))):cot(x,y+rnd(-4,4),w,rnd(28,40),pick(WL),pick(RF))
        x+=w+rnd(-2,4)
        if random.random()<.13 and y-22>hl_(min(899,max(0,x))):bush(x+5,y-6,10,*pick(CT));x+=9
# houses one recognises: tower with a pointed roof and loggia, yellow corner house, big blocks at the right, cream front on the square
R(112,286,46,90,'#fbf0d5');R(112,286,14,90,'#d9c9a0');P('M104 288L135 246L166 288Z','#d5623f');P('M104 288L135 246L126 288Z','#a8432f');round_arch(120,300,12,22,'#5a4a3e');round_arch(138,300,12,22,'#5a4a3e');R(108,328,54,4,'#c9b88f');[round_arch(116+i*14,344,9,30,'#6a5a48') for i in range(3)]
house(560,376,96,50,'#f0c75f','#d5623f',n=6,rows=3);house(790,376,108,46,'#f3ead8','#cf5a3a',n=7,rows=3);house(178,372,92,46,'#fbf7ee','#c9553a',n=6,rows=3);house(392,374,76,40,'#e8a48f','#cf5a3a',n=5,rows=2);house(14,376,86,42,'#fffdf6','#d9683f',n=6,rows=2);house(690,376,70,42,'#fffdf6','#cf5a3a',n=4,rows=2)
KEEP.append((k,len(o)))
with evergreen():cyp(276,250,62,'#2f5f45','#4a8060')
# quay: wall, trees in autumn colours
P('M0 372H900V412H0Z','#cdbd9c');bricks(0,376,900,34,70,'#a08f6c',.6);R(0,370,900,6,'#efe4c8');[E(x,rnd(388,404),rnd(8,18),rnd(4,8),'#8a7d62','opacity=".45"') for x in range(10,900,60)]
for x,s,h in((22,.5,'gold'),(60,.44,'orange'),(100,.42,'red'),(330,.5,'gold'),(372,.46,'orange'),(484,.52,'red'),(524,.46,'gold'),(668,.5,'orange'),(772,.5,'gold')):ft(x,374,s,h)
Z()
# river
i='rv';A(f'<defs>{grad(i,(0,"#b9d3d6"),(.3,"#6fa3b5"),(1,"#2f6f8f"))}</defs>');R(0,412,900,330,f'url(#{i})');mirror('cid',412,.42);R(0,412,900,330,'#3f7f95','opacity=".12"')
ripples(424,700,40,'#e4f1f5',op=.75)
# white tour boat behind the bridge
G(742,420,.62);P('M-96 -16H96L82 6H-84Z','#fff');P('M-88 -4H90L82 6H-84Z','#2c6fa0');R(-70,-36,130,20,'#fff');[R(-62+i*16,-32,11,11,'#41608a') for i in range(8)];R(-76,-41,142,6,'#e9eef0');Z()
# ----- the bridge
XS=[*range(200,900,40),900]
g1,g2,g3,g4='#7f9a8c','#5d786c','#2f4540','#b9c4a5'
A('<g opacity=".45">');P('M176 412H900V640Q700 520 480 470T176 420Z','#2f5548');Z()
deck=lambda x:347-12*((x-160)/740)**.6
AR=((182,232,379,357),(238,333,383,355),(333,507,393,354),(507,863,424,356));PI_=((182,40,376,404),(236,86,380,410),(332,126,390,430),(505,160,420,458),(862,120,424,520))
# underside seen through the arches
for a,b,s,t in AR:P(f'M{a} {s}Q{(a+b)/2} {2*t-s} {b} {s}L{b+(b-a)*.1} {s}Q{(a+b)/2+(b-a)*.22} {2*t-s+16} {a+(b-a)*.2} {s-2}Z',g3)
P('M863 424Q884 392 908 380V424Z',g3)
d=f'M164 {deck(164):.0f}';d+=''.join(f'L{x} {deck(x):.0f}' for x in XS)+'L900 381Q880 392 863 428'
for a,b,s,t in reversed(AR):d+=f'L{b} {s}Q{(a+b)/2} {2*t-s} {a} {s}'
P(d+'L182 384H164Z',g1);[L(f'M{x} {deck(x)+9:.0f}v3',g2,2) for x in range(180,900,24)];L('M164 354'+''.join(f'L{x} {deck(x)+7:.0f}' for x in XS),g2,3,'opacity=".6"')
for a,b,s,t in AR:L(f'M{a} {s}Q{(a+b)/2} {2*t-s} {b} {s}','#a9bdb0',3.4)
for x,w,y0,y1 in PI_:P(f'M{x} {y0}H{x+w}L{x+w*.9} {y1}H{x+w*.02}Z',g2);P(f'M{x+w*.68} {y0}H{x+w}L{x+w*.9} {y1}H{x+w*.66}Z',g4);P(f'M{x+w*.04} {y0+(y1-y0)*.16}H{x+w*.62}V{y0+(y1-y0)*.42}H{x+w*.04}Z',g3,'opacity=".55"');E(x+w*.46,y1+1,w*.5,3.4,'#e4f1f5','opacity=".7"')
# parapet, lamps, tram-yellow lorry replaced by a small blue bus, people crossing
P('M160 336'+''.join(f'L{x} {deck(x)-11-(x-160)*.012:.0f}' for x in XS)+''.join(f'L{x} {deck(x):.0f}' for x in XS[::-1])+'L160 347Z','#dfe0b8');[L(f'M{x} {deck(x)-10-(x-160)*.012:.0f}V{deck(x)-1:.0f}','#a9ad85',1.8) for x in range(168,900,9)]
for x in(250,430,620,826):L(f'M{x} {deck(x)-10:.0f}v-84q2 -12 18 -12','#4a5560',3.2);E(x+20,deck(x)-106,8,3.4,'#fff3c0')
kb=len(o);G(700,326,.9);R(-46,-44,92,40,'#2f7fb5','rx="6"');R(-46,-22,92,6,'#fff');[R(-39+i*17,-39,13,14,'#dff0fa') for i in range(5)];Z();G(348,332,1);[(R(a-4,-24,8,14,c),C(a,-28,5,'#d99a70')) for a,c in((-10,'#c9452f'),(6,'#e0a83a'),(150,'#6a4a7a'),(162,'#3f7a52'))];Z();KEEP.append((kb,len(o)))
P('M160 340'+''.join(f'L{x} {deck(x)-7:.0f}' for x in XS)+''.join(f'L{x} {deck(x):.0f}' for x in XS[::-1])+'L160 347Z','#dfe0b8');[L(f'M{x} {deck(x)-6:.0f}V{deck(x)-1:.0f}','#a9ad85',1.8) for x in range(168,900,9)]
# a rowing crew training on the calm water, ducks, leaves
def quad(x,y,s):
    G(x,y,s);E(0,10,190,9,'#1f4f68','opacity=".5"');P('M-196 -2Q0 -14 200 -4Q120 12 0 12T-196 -2Z','#f7f2e6');P('M-190 2Q0 14 190 0Q120 12 0 12T-190 2Z','#c9452f')
    for i,(c,hc,h) in enumerate((('#1b1b24','#c9452f','#4a3426'),('#1b1b24',None,'#b06a2c'),('#1b1b24','#e0a83a','#2b2320'),('#1b1b24',None,'#6b3f22'))):
        a=-114+i*66;L(f'M{a+8} -22L{a+66} 14','#efe6d2',4);P(f'M{a+60} 10l18 5l-3 7l-18 -6Z','#e8b23a');P(f'M{a-15} -4Q{a-20} -34 {a-8} -44H{a+8}Q{a+16} -34 {a+14} -4Z',c);R(a-14,-26,28,5,'#fff');L(f'M{a+4} -38Q{a+22} -34 {a+24} -18',c,8);C(a+24,-16,4.6,SKIN[i%2]);C(a+1,-54,11,SKIN[i%2]);P(f'M{a-11} -52Q{a-13} -67 {a} -67Q{a+13} -67 {a+11} -56Q{a+2} -62 {a-11} -52Z',h);hc and P(f'M{a-12} -57Q{a-12} -72 {a} -72Q{a+13} -72 {a+13} -57Z',hc)
    Z()
kq=len(o);quad(270,540,1.05);KEEP.append((kq,len(o)))
duck(560,506,.85);duck(690,560,1,-1);duck(66,472,.7);litter(0,900,500,640,20,1.5);
duck(800,548,1.05,-1);duck(846,572,.8,-1)
# the river wall in front, lichen and leaves on top
P('M0 700L900 640V672L0 740Z','#cfc6b4');P('M0 740L900 672V812H0Z','#97907f');P('M0 740L900 672V682L0 752Z','#6f695c');[P(f'M{x} {740-x*.0756:.0f}L{x+4} {740-x*.0756+90:.0f}','none','stroke="#6f695c" stroke-width="2.4"') for x in range(120,900,150)];[E(rnd(0,900),rnd(766,800),rnd(10,26),rnd(4,8),pick(('#847d6d','#a9a291','#b5a24a'))) for _ in range(36)];[(lambda x:E(x,722-x*.0716+rnd(-8,8),rnd(7,18),rnd(2,4),pick(('#d9b85f','#efe8d8','#a9a08c'))))(rnd(10,890)) for _ in range(40)]
GP('M0 812V800H900V900H0Z','#c9b8a0','#a5937c');r=random.Random(3)
for j in range(6):
    y=800+j*18
    for i in range(-1,20):R(i*48+(j%2)*24,y,45,16,r.choice(('#cdbda6','#bfae96','#d9cab4','#b5a48c')),'rx="3"')
[(lambda x:leaf(x,716-x*.072+rnd(-7,7),rnd(.8,1.1)))(x) for x in(250,330,380,520,600,860)];litter(0,900,812,894,46,1.6)
# students: black capes for the older ones, coats and bags for the new ones
kp=len(o)
def stu(x,y,h,hair,skin,arms=None,f=1,skirt=False,**kw):
    person(x,y,h,'#1b1b24','#1b1b24',hair,skin,arms=None,f=f,skirt=skirt,**kw);G(x,y,h/150,f);P('M-13 -120Q-40 -112 -38 -34Q-36 -10 -28 -10L-14 -62Z','#0f0f16');P('M13 -120Q40 -112 38 -34Q36 -10 28 -10L14 -62Z','#24242e');P('M-7 -119L0 -92L7 -119Z','#fff');P('M-2 -114h4l3 22l-5 6l-5 -6Z','#0f0f16');P('M-14 -121Q-26 -116 -28 -104L-9 -112Z','#2f2f3c')
    for d in arms or():L(d,'#1b1b24',10);t=d.replace('Q',' ').replace('M',' ').split();C(float(t[-2]),float(t[-1]),6,skin)
    Z()
stu(84,888,196,'#3a2418',SKIN[0],[HOLDR,DN]);G(98,772,1,1,-8);R(-20,-16,40,30,'#8a2f2f','rx="2"');R(-15,-10,30,3,'#e8c98a');Z()
stu(182,892,190,'#a8602e',SKIN[1],[UPR,DN],skirt=True,long=False)
person(292,890,184,'#e0a83a','#3f5270','#4a3426',SKIN[0],arms=[(UP,None),(DNR,None)],hat='wool',hatc='#2f7f8f',neck='#c9452f');L('M262 836V748' if 0 else 'M322 800V776','#5a4a40',4);G(336,890,1.1);R(-20,-62,40,56,'#c9452f','rx="5"');R(-20,-62,12,56,'#000','rx="5" opacity=".18"');L('M-10 -62V-84H10V-62','#4a4a55',4);R(-8,-46,18,12,'#f4c23b','rx="2"');C(-12,-3,5,'#2b2b33');C(12,-3,5,'#2b2b33');Z()
# two on the wall looking at the river, seen from behind, a guitar beside them
def sitb(x,y,s,c,cd,hair,bun=False,scarf=None,hat=None):
    G(x,y,s);E(0,2,50,8,'#000','opacity=".25"');P('M-44 2Q-48 -48 -22 -74Q-10 -80 0 -80Q10 -80 22 -74Q48 -48 44 2Q0 10 -44 2Z',c);P('M44 2Q48 -48 22 -74Q14 -79 6 -80Q26 -44 20 7Z',cd);R(-6,-88,12,12,SKIN[0]);C(0,-101,17,hair);E(-17,-99,3,5,SKIN[0]);E(17,-99,3,5,SKIN[0])
    if bun:C(0,-121,8.5,hair)
    if scarf:P('M-16 -84Q0 -74 16 -84L17 -74Q0 -62 -17 -74Z',scarf);P('M3 -70L1 -36L15 -34L13 -72Z',scarf)
    if hat:P('M-19 -103Q-20 -129 0 -130Q20 -129 19 -103Z',hat);R(-20,-108,40,9,'#fff6e2','rx="4"');C(0,-131,6,'#fff6e2')
    Z()
sitb(520,712,1,'#15151d','#262633','#4a3426');sitb(604,706,.96,'#2f7f8f','#246472','#b06a2c',True,'#f0d9a5')
G(690,694,.86,1,-8);P('M-60 0Q-62 -34 -30 -36Q0 -36 16 -10L78 -14V6L16 8Q0 30 -30 30Q-60 28 -60 0Z','#2b2b33');P('M-60 0Q-62 -34 -30 -36Q0 -36 16 -10L78 -14V-8Q20 -4 10 2Q-20 -20 -60 0Z','#4a4a58');[R(a,-12,5,8,'#e5c06a') for a in(-22,40)];Z()
cat(816,690,.72,'#8d8a90','#6a6870',-1)
# a family strolling and pigeons, chestnuts to share
person(770,892,176,'#6a4a8a','#3a3340','#b9b4ad',SKIN[0],arms=[(HOLD,None),(DNR,None)],neck='#f0d9a5',bun=True);person(836,888,112,'#c9452f','#2f6a8f','#6b3f22',SKIN[0],arms=[(UP,None),(HIPR,None)],hat='wool',hatc='#3f7a52',neck='#e8b23a')
basket(640,892,1.05,'chestnuts');pigeon(480,866,1.1);pigeon(536,884,1.1,-1,'#e8ecf0');pile(420,890,.62)
KEEP.append((kp,len(o)));blowing(4,30,440,600,690,1.1)
