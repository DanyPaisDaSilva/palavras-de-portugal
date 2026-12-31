start('day',142,400)
GR='lake';SK=2
sun(780,96,42);skyfill(0,150,skip=(5,),seed=4);birds((420,190,1.2),(460,214,1));pc(620,210,.6)
P('M0 420V280Q90 220 180 250T360 300T560 220T760 300T900 270V420Z','#8fb09a');P('M0 430V340Q160 290 300 330T640 340T900 330V430Z','#5f8f55');forest(400,60,14,26,('#3f7f45','#5a9a4b','#c9a03a','#7aae52'),16)
# the little white church with a tall stone tower (from photos)
S=('#b9a88a','#8f7f63','#d9caae')
G(196,470,1)
R(-120,-92,230,92,'#fffdf6');P('M-126 -90L-100 -120H100L114 -90Z','#d5623f');[L(f'M{-112+i*20} -92L{-94+i*18} -118','#a8432f',2) for i in range(12)];R(-126,-94,240,7,S[0]);[(R(x-9,-70,18,28,S[0]),R(x-6,-67,12,22,'#41608a')) for x in(-40,60)];R(0,-54,26,54,S[0]);R(4,-50,18,50,'#7a3b2c')
P('M-150 0V-104Q-146 -120 -130 -122Q-124 -146 -112 -150Q-100 -146 -94 -122Q-80 -120 -76 -104V0Z',S[0]);R(-140,-100,54,100,'#fffdf6');round_arch(-126,-60,26,60,'#6b3f28');C(-113,-82,9,'#41608a');[L(f'M{x} -100V0',S[1],3) for x in(-150,-76)];cross(-113,-148,.6)
R(110,-170,54,170,S[0]);R(110,-170,18,170,S[1]);bricks(130,-166,32,160,16,S[1]);R(104,-176,66,9,S[2]);R(112,-226,50,52,S[0]);R(112,-226,17,52,S[1]);round_arch(126,-218,24,42,'#3a2a24');P('M138 -206q9 4 8 16h-16q-1 -12 8 -16Z','#c9982c');R(106,-234,62,9,S[2]);[pin(x,-234,22) for x in(110,164)];P('M116 -234Q112 -262 130 -270Q126 -290 137 -304Q148 -290 144 -270Q162 -262 158 -234Z',S[0]);P('M116 -234Q112 -262 130 -270Q126 -290 137 -304Q132 -270 130 -234Z',S[1]);cross(137,-302,.6);Z()
[cyp(x,474,h) for x,h in((20,150),(46,120))]
# long low bridge with many arches of grey stone; river with its reflection
BY=lambda x:430-26*math.sin((x-330)/570*3.14) if x>330 else 430
R(0,466,900,40,'#8fbf5a')
sea(486,720,'#8fd3e0','#3a8fb0',34)
pts=[(x,BY(x)) for x in range(330,920,30)];P('M330 540L'+'L'.join(f'{a} {b:.0f}' for a,b in pts)+'V540Z',S[0]);pbricks([(330,540)]+pts+[(900,540)],S,110,.7);L('M'+'L'.join(f'{a} {b-3:.0f}' for a,b in pts),S[2],8);L('M'+'L'.join(f'{a} {b+7:.0f}' for a,b in pts),S[1],4)
for i,x in enumerate(range(362,900,78)):
    y=462-14*math.sin((x-330)/570*3.14)
    P(f'M{x} 540V{y+24:.0f}A28 28 0 0 1 {x+56} {y+24:.0f}V540Z','#a9dfe8');P(f'M{x} 540V{y+24:.0f}A28 28 0 0 1 {x+18} {y-2:.0f}Q{x+10} {y+14:.0f} {x+10} {y+30:.0f}V540Z',S[1]);[L(f'M{x+28+28*math.cos(a):.0f} {y+24+28*math.sin(a):.0f}L{x+28+37*math.cos(a):.0f} {y+24+37*math.sin(a):.0f}',S[1],2) for a in[math.pi+i*.524 for i in range(7)]]
    P(f'M{x-22} 540V{y+34:.0f}L{x-11} {y+20:.0f}L{x} {y+34:.0f}V540Z',S[2]);P(f'M{x-22} 552H{x}L{x-11} 562Z',S[1],'opacity=".6"');E(x+28,556,24,5,'#fff','opacity=".35"')
[person(x,BY(x)-2,52,c,'#5a4a40',hat=h,arms=[(UP,None)] if k else None) for k,(x,c,h) in enumerate(((420,'#d9362b','straw'),(560,'#2c7fd0','cap'),(600,'#f4b41a',None),(760,'#e2618a','straw')))]
# river bank: ducks, rowing boat, picnic, flowers, cow fair on the sand
rowboat(620,650,1,'#d9362b','#fff');bust(596,640,100,'#1b8a4b',hat='straw',skin=SKIN[1],arms=[(FWL,None)]);rowboat(620,652,.01);duck(760,620,1);duck(820,650,1,-1);duck(420,620,.9);sail(500,.1,.01);fish(420,690,.8);fish(760,700,.8,'#f4b41a','#d98a1c',-1);ripples(570,700,20)
GP('M0 900V640Q120 620 240 664T520 730T900 716V900Z','#a5cf5a','#5f9f3a');P('M0 636Q120 616 240 660T520 726T900 712','none','stroke="#e8d59c" stroke-width="12"')
random.seed(7);daisies(10,300,700,880,60,('#fff','#ffd23f'),6);daisies(640,890,760,890,40,('#fff','#ffd23f','#f58ac2'),6);[L(f'M{x} {y}v-{h}','#5a8a3a',4) or E(x,y-h-10,5,13,'#7a4a2c') for x,y,h in((250,690,60),(268,694,74),(286,700,56),(540,740,60),(558,742,72))]
P('M360 850L560 838L620 886L330 896Z','#d9362b');[L(f'M{372+i*32} {849-i*2}L{346+i*42} 895','#fff',4) for i in range(6)];[L(f'M{352-(y-856)*.6:.0f} {y+4}L{574+(y-856)*1.2:.0f} {y-6}','#fff',4) for y in(862,880)];bread(430,868,.7);wine(520,870,.6);person(330,860,150,'#2c7fd0','#5a4a40','#4a3426',SKIN[1],arms=[(HOLD,None),(UPR,None)],hat='straw');person(640,866,146,'#e2618a','#8a5ad0','#c98a4a',SKIN[0],skirt=True,arms=[(UP,None)],hat='straw');cow(150,800,1,'#c98a4a',1);cow(60,720,.01);dog(250,884,.8);rt(860,800,1.5)
