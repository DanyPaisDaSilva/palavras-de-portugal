# from the photo: the coast seen from the viewpoint above Portinho; scrubby ridge falling to the sea at the left, two curved beaches, the small rocky islet, the long sandspit of Troia on the horizon, the wooden ramp for paragliders in front, a yellow paraglider. Autumn: rust and ochre patches in the evergreen scrub, light through the clouds, empty beaches, walkers
skyf('fallgold',431,262);GR='sea';SK=2;FALL=False
[P(d,'#fff3cf','opacity=".3"') for d in('M640 70L520 250H600Z','M660 70L690 250H770Z','M650 70L620 250H670Z')]
lowsun(648,52,34);pc(566,84,.62,'#fff6e6','#d9b3a6');pc(724,92,.7,'#fff6e6','#d9b3a6');pc(120,60,.9,'#fff6e6','#d9b3a6');pc(360,54,.56,'#fff6e6','#d9b3a6');pc(850,44,.5,'#fff6e6','#d9b3a6');pc(40,170,.42,'#fff6e6','#d9b3a6');pc(430,150,.4,'#fff6e6','#d9b3a6')
birds((276,120,1.1),(310,140,.9));vee(222,166,1.15,9);pc(316,196,.62,'#fff6e6','#d9b3a6');gull(470,206,.8);pc(566,176,.44,'#fff6e6','#d9b3a6');birds((560,220,1.2),(604,206,1));gull(806,196,1.0,-1);birds((700,170,1.1),(738,206,1.2))
# sea with the light of the low sun, Troia on the horizon
i='se';A(f'<defs>{grad(i,(0,"#c9dcd6"),(.12,"#7fbcc4"),(.5,"#2f8fa8"),(1,"#176a86"))}</defs>');R(0,244,900,660,f'url(#{i})')
P('M150 250Q420 238 900 246V250Q560 250 420 262Q330 272 250 282Q300 262 150 258Z','#8f8a5a');P('M250 283Q340 270 430 261Q600 250 900 249V253Q620 256 460 266Q340 276 250 286Z','#f3dfb2');P('M90 252Q200 236 330 244L300 256H90Z','#8a9a9a');[R(x,244-h,7,h,'#f4ead8') for x,h in((262,10),(274,14),(286,9),(300,12),(318,8))];[R(x,218,4,30,c) for x,c in((132,'#d9d2c8'),(142,'#d9d2c8'))]
P('M372 292Q450 282 530 290Q470 300 372 292Z','#e8dcae');P('M430 312q40 -8 80 0q-36 7 -80 0Z','#7fc9c4','opacity=".8"')
[E(650+a,y,w,3,'#ffeec2','opacity=".7"') for a,y,w in((0,268,80),(-10,284,60),(14,300,74),(-4,322,50),(20,346,64),(-16,372,40),(8,400,54))]
r=random.Random(9)
for k in range(90):y=300+440*r.random();q=.5+(y-300)/330;x=r.uniform(330,880);w=r.uniform(22,42)*q;L(f'M{x:.0f} {y:.0f}q{w/4:.0f} {-5*q:.1f} {w/2:.0f} 0t{w/2:.0f} 0','#d9f0f0',1.4+1.3*q,f'opacity="{r.uniform(.4,.8):.2f}"')
# ---- the mountain at the left, in the measures of the photo
A('<g transform="translate(0 0) scale(1.5)">')
SEA='#7fd0c9'
P('M168 296Q160 268 176 250Q196 226 228 214L236 220Q206 236 192 254Q180 272 184 294ZM310 286Q330 310 334 342Q350 380 420 412L480 446L470 452Q400 424 350 402Q316 370 320 330Q318 306 300 290Z',SEA,'opacity=".75"')
P('M0 168Q60 164 120 178Q170 188 192 206Q206 214 200 224Q184 236 172 256Q160 276 172 296L250 290L306 286Q322 306 322 334Q330 374 380 402Q440 430 500 452Q560 474 600 494V600H0Z','#8f8a4a')
sk=len(o);A(f'<clipPath id="mt{sk}"><path d="M0 168Q60 164 120 178Q170 188 192 206Q206 214 200 224Q184 236 172 256Q160 276 172 296L250 290L306 286Q322 306 322 334Q330 374 380 402Q440 430 500 452Q560 474 600 494V600H0Z"/></clipPath><g clip-path="url(#mt{sk})">')
P('M0 168Q60 164 120 178Q170 188 192 206L206 220Q150 250 100 246T0 262Z','#7d8650');P('M0 230Q80 220 150 240Q190 246 168 290Q100 300 0 330Z','#8a8a48');P('M150 292Q230 280 312 286L330 350Q260 370 200 350T110 330Z','#6f7f48');P('M0 330Q120 320 220 360T400 420L600 500V600H0Z','#a5913f')
# limestone ledges
for d,w in(('M0 200Q60 194 110 188T186 206',5),('M4 224Q70 210 120 212',4),('M96 246Q140 232 188 216',6),('M10 262Q50 262 90 244',3),('M40 316Q60 306 88 312',4),('M130 330Q190 336 240 366',3)):L(d,'#e6d8b8',w);L(d,'#b8a583',1.4,'transform="translate(0 3)"')
P('M282 306Q296 288 312 288Q322 306 320 330L306 326Q300 312 282 330L290 316Z','#dba36a');P('M296 300l10 -8l8 10l-6 14Z','#f0c896')
# the scrub: evergreen with rust and ochre patches
CS=(('#3f5f3a','#567a48','#7f9f5a'),('#4a6a40','#66864a','#93a95a'),('#8f5a2a','#b87a35','#dfae55'),('#5a6a35','#7a8a42','#aab25a'),('#8a4428','#b5602f','#dd8a4a'))
def scr(x,y,q,w=None):bush(x,y,q,*(CS[w] if w is not None else r.choice((CS[0],CS[1],CS[0],CS[1],CS[2],CS[3],CS[4]))))
L('M100 292Q84 310 92 350','#7d8088',3);L('M122 298Q124 318 158 342','#e0cfa5',2.6);L('M158 342Q210 344 268 370','#e0cfa5',2.2)
for _ in range(330):
    y=180+r.random()**.9*290;x=r.uniform(-4,330 if y<330 else 600);q=1.6+(y-170)/42
    if y<262 and x>205:continue
    scr(x,y,q*r.uniform(.8,1.2))
Z()
# beaches with a thin line of surf
SAND='#f4dcab'
P('M168 292Q156 274 170 256Q184 236 200 224L228 214Q214 226 196 236Q178 254 178 272Q178 286 184 294Z',SAND);P('M306 288Q320 292 326 312Q328 344 348 368Q382 394 452 432L462 438Q440 440 404 424Q350 404 326 374Q312 340 318 318Q316 300 304 292Z',SAND);L('M228 214Q212 228 196 238Q178 256 179 274Q180 286 186 294M318 290Q328 304 328 322Q332 346 350 368Q384 394 454 431L470 440','#fff',2.6,'opacity=".9"')
# the little houses of Portinho behind the beach
for x,y,w,h in((306,384,12,7),(320,394,14,8),(334,388,12,7),(314,372,10,6),(330,402,13,8)):R(x,y-h,w,h,'#fffdf6');P(f'M{x-1} {y-h}l{w*.3:.1f} {-w*.28:.1f}h{w*.5:.1f}L{x+w+1} {y-h}Z','#d5623f');R(x+w*.4,y-h*.7,2.4,3.6,'#41608a')
# the islet (Pedra da Anicha)
E(437,315,30,5,'#d5eef0','opacity=".9"')
P('M417 313Q416 304 426 303Q432 298 442 300Q452 304 458 312L454 316H420Z','#b89a72');P('M417 313Q416 304 426 303L430 316H420Z','#8a6f52');P('M424 303Q434 296 446 303Q438 308 424 303Z','#7d8a4a');[L(d,'#7d6248',1.2) for d in('M432 306l3 8','M444 304l4 9','M438 309l-2 6')]
Z()
# boats: a fishing boat, a sail, the ferry far away, a rowing pair of fishermen
sail(590,372,.52,'#fff6e2','#7a3f2c');sail(834,436,.74,'#fff','#2f6a8f',-1);L('M862 442q20 4 40 0','#fff',3,'opacity=".7"')
G(724,322,.42);P('M-90 0H92L76 26H-76Z','#2f6a8f');R(-78,-18,150,18,'#fff');[C(-64+i*20,-9,5,'#41608a') for i in range(7)];R(-46,-40,86,22,'#fff');R(-8,-58,24,18,'#e0a83a');E(0,28,104,6,'#e4f7fb');Z()
E(648,584,62,7,'#d5eef0','opacity=".8"');rowboat(648,584,.92,'#c9452f','#fff',1,True);gull(560,440,.72);gull(792,530,.8,-1);E(836,640,56,6,'#d5eef0','opacity=".8"');bust(822,630,56,'#e0a83a',hat='cap');rowboat(836,642,.86,'#1b7a4b','#f4d03a',-1);[C(868+i*9,638,4,'#f08a24') for i in range(2)];[P(f'M{x-8} {y}Q{x-6} {y-22} {x+16} {y-20}Q{x+8} {y-10} {x+12} {y}Z','#4f6f88') or E(x+2,y+1,20,3,'#e4f7fb') for x,y in((736,470),(774,482))]
# paragliders: the yellow one of the photo and a red one far off
def pg(x,y,s,c,c2,f=1):
    G(x,y,s,f);P('M-74 0Q-50 -52 8 -54Q60 -50 76 -8Q44 -32 4 -32Q-40 -30 -74 0Z',c);P('M-30 -44Q0 -56 34 -48L26 -30Q4 -34 -20 -28Z',c2);[L(f'M{a} {b}L2 58','#5a4a40',1.6) for a,b in((-66,-6),(-34,-24),(0,-32),(34,-28),(66,-14))];C(2,56,7,'#c9302f');R(-6,60,16,20,'#2f4a6a','rx="6"');L('M8 76L24 82','#2d3340',6);Z()
pg(296,440,.92,'#f7c62a','#fff3c0');pg(486,356,.52,'#d9452b','#fff',-1)
# ---- the wooden ramp in front
RP='M0 676Q240 660 470 690T970 772L1160 900H0Z';GP(RP,'#a08d7d','#7d695a');rk=len(o);A(f'<clipPath id="rp{rk}"><path d="{RP}"/></clipPath><g clip-path="url(#rp{rk})">')
for j in range(26):
    y=664+j*11+j*j*.18;c=r.choice(('#b39f8c','#8f7a69','#a5917e','#77655a','#bda996','#6f8a94' if j%7==3 else '#9a8674'));P(f'M-10 {y+34-j*.3:.0f}Q420 {y+4:.0f} 1000 {y+126:.0f}V{y+136+j*.2:.0f}Q420 {y+15:.0f} -10 {y+45-j*.3:.0f}Z',c);L(f'M-10 {y+34-j*.3:.0f}Q420 {y+4:.0f} 1000 {y+126:.0f}','#54463d',2)
for x,y in((130,706),(330,716),(520,740),(230,790),(440,800),(640,820),(90,850),(330,870),(560,880)):L(f'M{x} {y}l22 3','#d9c6b0',3,'opacity=".7"');C(x+40,y+5,2.4,'#3f342d')
Z()
[scr(x,y,q) for x,y,q in((840,770,20),(884,800,26),(800,748,14),(760,734,12),(892,856,24))] if 0 else None
with evergreen():
    for x,y,q,w in((724,738,15,2),(764,746,17,0),(806,762,19,4),(850,778,22,1),(892,802,26,3)):scr(x,y,q,w)
# little warning flag on its pole as in the photo
L('M700 742V664','#c9302f',4);P('M702 664q14 -5 28 0v18q-14 4 -28 0Z','#d9362b')
# walkers with rucksacks looking out, a picnic, a dog, chestnut-brown leaves of the scrub blown over the boards
def walk(x,y,h,top,leg,hair,pack,**k):back(x,y,h,top,leg,hair,**k);G(x,y,h/150);R(-15,-114,30,40,pack,'rx="8"');R(-11,-92,22,16,'#000','rx="4" opacity=".18"');L('M-10 -114V-120M10 -114V-120',pack,4);Z()
walk(108,846,168,'#c9702f','#4a4f3f','#4a3426','#2f5f7a',arms=[(UP,None),(DNR,None)],hat='flat');walk(196,858,160,'#7a4a7f','#3f4a5a','#8a5a2c','#e0a83a',arms=[(DN,None),(DNR,None)],bun=True);L('M236 762L250 862','#8d5a36',4)
dog(304,876,.72,'#fff','#8a5a36')
person(470,884,140,'#2f6a8f','#5a4a3a','#cfcac2',SKIN[1],hat='flat',neck='#c9452f',beard='#d8d4cc',arms=[(HOLD,None),(DNR,None)]);person(548,890,136,'#a5452f','#4a4a6a','#b9b4ad',SKIN[0],skirt=True,neck='#f3e2c0',bun=True,arms=[(DN,None),(UPR,None)])
G(682,866,1);P('M-74 0L-52 -34H70L92 0Z','#e6d9bd');P('M-74 0L-52 -34H-30L-46 0Z','#c9452f','opacity=".75"');P('M10 0L16 -34H40L44 0Z','#c9452f','opacity=".75"');Z();basket(652,862,.62,'bread');wine(700,858,.42,'#2b3a2a');G(732,858,.9);E(0,0,18,6,'#fff');E(0,-7,15,8,'#f0cd72');R(-15,-7,30,7,'#f8f5ee');Z()
litter(0,900,780,894,16,1.3,('#d9822b','#b5652f','#e0a83a'))
