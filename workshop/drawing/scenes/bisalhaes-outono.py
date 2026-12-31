# from the photo: ring jugs with a spout and a loose clay ring, a double gourd bottle, dishes with a pierced rim, all black on a pale cloth. Behind: the open oven in the earth, smothered with broom and dark soil
skyf('mist',206,420);GR='none';SK=2
lowsun(780,90,36);fc(130,76,.7);fc(440,56,.8);fc(630,120,.42);birds((300,130,1.1),(336,154,.9),(560,60,1))
ridge(230,20,'#9fb0ae',3);ridge(270,16,'#a59f78',5);woods(300,64,18,32,26)
house(60,330,110,52,'#d9cdb6','#b5553a',n=3,rows=1,door=2);house(700,336,96,50,'#fbf7ee','#cf5a3a',n=3,rows=1);house(806,344,110,64,'#c9bda4','#b5553a',n=3,rows=1)
GP('M0 336Q240 312 460 330T900 340V560H0Z','#a59a55','#8a7a40');[ft(x,y,s,h) for x,y,s,h in((236,350,1.2,'orange'),(330,346,.95,'gold'),(620,352,1.25,'gold'),(544,346,.85,'red'))]
with evergreen():pine(420,344,.95);pine(476,342,.75)
# the pit oven: a mound of dark earth, smoke coming out at the sides, broom and pine needles ready
P('M250 520Q270 424 390 404Q520 396 596 440Q650 476 668 520Z','#4a3a2e');P('M250 520Q270 424 390 404Q340 440 330 520Z','#352920');[E(rnd(290,620),rnd(430,512),rnd(8,20),rnd(3,7),pick(('#5f4b3b','#3a2d24','#6b5544'))) for _ in range(46)];[rock(x,522,r,'#8a7f70') for x,r in((248,17),(286,14),(330,16),(376,13),(424,17),(470,14),(516,16),(560,13),(604,17),(650,15))]
[smoke(x,y,h,w,.42,'#e4e2dc',s) for x,y,h,w,s in((350,410,190,40,2),(470,398,230,50,5),(570,428,170,36,9))]
G(120,512,1);E(20,2,92,10,'#000','opacity=".2"');k=len(o);[L(f'M{-60+rnd(0,150):.0f} {-rnd(0,8):.0f}q{rnd(-14,14):.0f} {-rnd(24,44):.0f} {rnd(-26,26):.0f} {-rnd(52,84):.0f}',pick(('#8f8a3a','#a5703f','#6f7a35','#c9a04a')),4) for _ in range(60)];KEEP.append((k,len(o)));Z()
person(212,520,170,'#5a6a7a','#4a3a30','#b9b4ad',SKIN[1],arms=[(HOLD,None),(FW,None)],hat='flat',neck='#b5452f',beard='#d8d4cc');G(266,410,1,1,66);L('M-20 0H92','#a5703a',6);P('M90 -14H122V14H90Z','#8d939b');Z()
person(720,524,168,'#8a3f5f','#3a3440','#4a3426',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],apron='#efe6d6',neck='#e8b23a',bun=True)
R(776,420,124,96,'#8a7f70');bricks(778,424,120,90,40,'#6b6054',.7);R(768,410,140,14,'#b5553a');barrow(836,520,1.05,-1);k=len(o);[L(f'M{812+rnd(-24,50):.0f} {470+rnd(-6,4):.0f}l{rnd(-20,20):.0f} {-rnd(14,34):.0f}',pick(('#c9a04a','#a5703f','#8f8a3a')),4) for _ in range(26)];KEEP.append((k,len(o)));rooster(866,452,1.0,'#c9452f')
B=('#3c3c42','#232327','#63636d','#83838e')
def pt(x,y,s,k,f=1):
    G(x,y,s,f);E(3,2,46,8,'#000','opacity=".22"')
    if k=='ring':
        P('M-30 0H30L22 -14H-22Z',B[1]);C(0,-66,44,'none',f'stroke="{B[0]}" stroke-width="31"');C(0,-66,54,'none',f'stroke="{B[2]}" stroke-width="3" opacity=".8" stroke-dasharray="90 400" transform="rotate(200 0 -66)"');C(0,-66,59,'none',f'stroke="{B[1]}" stroke-width="3" opacity=".6"')
        [L(f'M{47*math.cos(a):.1f} {-66+47*math.sin(a):.1f}l{7*math.cos(a+.9):.1f} {7*math.sin(a+.9):.1f}',B[3],2.4) for a in[i*.31 for i in range(20)]];C(0,-66,34,'none',f'stroke="{B[3]}" stroke-width="2" stroke-dasharray="2 6"')
        P('M-12 -122L-8 -138H8L12 -122Z',B[0]);E(0,-139,11,4,B[2]);P('M-44 -104L-66 -126L-58 -132L-34 -114Z',B[0]);E(-62,-129,6,4,B[2],'transform="rotate(-42 -62 -129)"');P('M14 -120Q44 -138 40 -102','none',f'stroke="{B[0]}" stroke-width="9"');C(33,-114,15,'none',f'stroke="{B[2]}" stroke-width="6"')
    elif k=='gourd':
        P('M-24 0Q-52 -26 -38 -54Q-28 -70 -14 -72Q-30 -84 -26 -102Q-20 -116 -9 -118V-134H9V-118Q20 -116 26 -102Q30 -84 14 -72Q28 -70 38 -54Q52 -26 24 0Z',B[0]);P('M-24 0Q-52 -26 -38 -54Q-28 -70 -14 -72Q-30 -84 -26 -102Q-20 -116 -9 -118V-134H-3V-116Q-12 -96 -4 -74Q-26 -60 -22 -34Q-20 -12 -8 0Z',B[1]);E(0,-134,11,4,B[2]);P('M22 -108Q52 -96 36 -56','none',f'stroke="{B[0]}" stroke-width="8"');[L(f'M-36 {y_}Q0 {y_+12} 36 {y_}',B[3],2) for y_ in(-50,-42)];[C(-26+i*8.6,-32+3*(i%2),2.4,B[3]) for i in range(7)];L('M-22 -96Q0 -88 22 -96',B[3],2)
    elif k=='dish':
        E(0,-26,76,29,B[0]);E(0,-26,76,29,'none',f'stroke="{B[1]}" stroke-width="2"');E(0,-24,54,19,B[1]);E(0,-22,46,14,B[0]);[E(65*math.cos(a),-26+24*math.sin(a),4,2.6,'#e9e2d2') for a in[i*.349 for i in range(18)]];[L(f'M{40*math.cos(a):.0f} {-22+11*math.sin(a):.0f}l{-16*math.cos(a):.0f} {-4.500*math.sin(a):.0f}',B[3],2) for a in[i*.524 for i in range(12)]];P('M70 -36Q104 -46 102 -26Q100 -12 72 -18','none',f'stroke="{B[0]}" stroke-width="10"')
    elif k=='jug':
        P('M-24 0Q-54 -36 -40 -70Q-28 -92 -20 -100V-120H22V-100Q30 -92 40 -70Q54 -36 24 0Z',B[0]);P('M-24 0Q-54 -36 -40 -70Q-28 -92 -20 -100V-120H-8V-100Q-20 -76 -22 -48Q-22 -22 -8 0Z',B[1]);E(1,-120,21,6,B[2]);P('M18 -120L40 -128L24 -110Z',B[0]);P('M-22 -112Q-66 -108 -54 -62Q-48 -44 -36 -42','none',f'stroke="{B[0]}" stroke-width="10"');[L(f'M-40 {y_}Q0 {y_+14} 40 {y_}',B[3],2.2) for y_ in(-66,-44)];[L(f'M{-32+i*11} -54l5.500 10l5.500 -10',B[3],2.2) for i in range(6)]
    elif k=='pan':
        P('M-52 -40Q-56 0 -24 0H24Q56 0 52 -40Z',B[0]);P('M-52 -40Q-56 0 -24 0H-10Q-34 -8 -32 -40Z',B[1]);E(0,-40,53,14,B[2]);E(0,-39,45,10,B[1]);[P(f'M{a*50} -36q{a*24} -2 {a*8} 18','none',f'stroke="{B[0]}" stroke-width="8"') for a in(-1,1)];[C(-36+i*10.3,-20+2.500*(i%2),2.6,B[3]) for i in range(8)]
    Z()
# long table with a pale cloth, pots close by
P('M0 552H900V900H0Z','#efe8d8');P('M0 552H900V570H0Z','#fbf7ec');[L(f'M{x} 572Q{x+rnd(-24,24):.0f} 720 {x+rnd(-60,60):.0f} 900','#d5ccb8',7,'opacity=".7"') for x in range(30,900,92)];[L(f'M0 {y}Q450 {y+16} 900 {y}','#ddd4c0',5,'opacity=".6"') for y in(640,742,846)]
for x,y,s,k_,f in((80,612,.72,'jug',1),(196,606,.66,'gourd',1),(300,612,.62,'pan',1),(420,612,.7,'ring',1),(540,606,.6,'dish',1),(650,612,.66,'gourd',-1),(752,612,.7,'jug',-1),(852,610,.62,'pan',1)):pt(x,y,s,k_,f)
for x,y,s,k_,f in((110,760,1.1,'ring',1),(330,752,1.02,'gourd',1),(520,742,1.02,'dish',1),(700,760,1.06,'jug',-1),(842,752,1.0,'ring',-1)):pt(x,y,s,k_,f)
for x,y,s,k_,f in((70,892,.9,'dish',1),(262,892,1.12,'jug',1),(446,892,1.2,'ring',-1),(626,892,.98,'pan',1),(800,892,1.02,'gourd',1)):pt(x,y,s,k_,f)
litter(10,890,630,890,24,1.9);[(burr(x,y,.95),nut(x+26,y+8,1.05,20)) for x,y in((186,816),(556,820),(884,872))]
