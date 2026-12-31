# from the photo: the town seen from the wall walk (which runs up at the right), in the coordinates of the photo; church spire left, cypresses, castle towers on the skyline
skyf('fallgold',431,420);GR='none';SK=2;GREEN=.0
S0,X0,Y0=1.636,45,98
lowsun(572,86,40);pc(290,62,.72,'#fff8ea','#f0cfa5');pc(810,70,.8,'#fff8ea','#f0cfa5');pc(434,140,.46,'#fff8ea','#f0cfa5');birds((420,60,1.1),(456,86,.95),(700,150,1));starlings(150,150,.0001 and 0,1,1);starlings(800,150,24,54,20,4)
A(f'<g transform="translate({-X0*S0:.1f} {-Y0*S0:.1f}) scale({S0})">')
CS=('#b89f74','#8a7350','#d6bf92');W='#fdf8ee';WS='#d9d5dd';BR=('#b5653f','#7f4229','#d98a5a')
def tiles_(d,c,x0,x1,y0,y1,sl=0,st=6.5):
    """tiled roof: shape d, rows of tiles down the slope"""
    k=len(o);P(d,c[0]);A(f'<clipPath id="rf{k}"><path d="{d}"/></clipPath><g clip-path="url(#rf{k})">');x=x0-abs(sl)*(y1-y0)
    while x<x1+abs(sl)*(y1-y0)+st:L(f'M{x:.1f} {y0}L{x+sl*(y1-y0):.1f} {y1}',c[1],1.5,'opacity=".55"');L(f'M{x+st*.4:.1f} {y0}L{x+st*.4+sl*(y1-y0):.1f} {y1}',c[2],1,'opacity=".7"');x+=st
    Z()
def wn(x,y,w,h,fr='#a89a82',g='#4a5568'):R(x-2.5,y-2.5,w+5,h+5,fr);R(x,y,w,h,g);R(x+w/2-.6,y,1.2,h,'#fff');R(x,y+h*.33,w,1,'#fff');R(x,y+h*.66,w,1,'#fff')
def chim(x,y,h=13):R(x-3.5,y-h,7,h,W);R(x-3.5,y-h,2.4,h,WS);R(x-4.8,y-h-2,9.6,2.6,W);P(f'M{x-3.5} {y-h-2}L{x} {y-h-7}L{x+3.5} {y-h-2}Z',BR[0])
# castle hill with the wall and its towers
P('M250 262V244Q330 238 400 240L600 228V320H250Z','#a5964f');P('M262 250L330 243H600V262H262Z','#8f8a45')
def cw(x0,x1,y0,y1,h):P(f'M{x0} {y0}L{x1} {y1}V{y1+h}L{x0} {y0+h}Z',CS[0]);pbricks([(x0,y0),(x1,y1),(x1,y1+h),(x0,y0+h)],CS[1],int((x1-x0)/4),.4);smerl(x0,y0,x1,y1,CS,int((x1-x0)/6),2.8)
cw(362,426,229,229,17);cw(438,600,226,233,14)
def ct(x0,x1,y0,y1,n=4):R(x0,y0,x1-x0,y1-y0,CS[0]);R(x0,y0,(x1-x0)*.36,y1-y0,CS[1],'opacity=".7"');[R(rnd(x0+3,x1-6),rnd(y0+3,y1-4),4,1.6,CS[1],'opacity=".5"') for _ in range(9)];merl(x0-1,y0+1,x1-x0+2,CS,n)
ct(270,285,236,256,3);ct(339,364,219,246,5);ct(422,442,206,238,4);R(431,214,3,6,'#4a3a2f');R(349,228,3,6,'#4a3a2f')
P('M404 236h26v-7l-13 -4l-13 4Z',W);P('M402 230l15 -5l15 5Z',BR[0])
# autumn trees below the castle, some evergreen
for x,y,r,h in((352,250,11,'g'),(372,248,9,'o'),(391,248,12,'y'),(424,252,14,'g'),(442,250,12,'r'),(462,250,15,'y'),(478,254,10,'g'),(330,256,10,'o'),(498,248,8,'o'),(512,246,8,'g'),(410,258,10,'o')):
    c={'g':('#3f5f38','#567a45','#7f9a55'),'o':('#b5552f','#dd7f35','#f5a955'),'y':('#c98a1f','#e8b23a','#f7d66a'),'r':('#8f2f28','#c4452f','#e8764a')}[h]
    with evergreen():bush(x,y,r,*c)
# white houses tumbling down below the castle
random.seed(12)
for y,x0,x1 in((254,520,600),(262,470,596),(270,404,536),(279,398,536),(290,388,532)):
    x=x0
    while x<x1-12:
        w=rnd(20,31);h=rnd(13,18);yy=y+rnd(-2,2);R(x,yy-h,w,h,pick((W,'#fff','#f8ecd8')));R(x,yy-h,w*.2,h,WS);d=f'M{x-2:.1f} {yy-h:.1f}L{x+w*.2:.1f} {yy-h-w*.24:.1f}H{x+w*.85:.1f}L{x+w+2:.1f} {yy-h:.1f}Z';tiles_(d,pick((BR,('#c9603f','#8f3a24','#e8906a'),('#d6733f','#9a4a28','#f0a56a'))),x-2,x+w+2,yy-h-w*.24,yy-h,0,3.4)
        [(R(x+w*q-1.8,yy-h+4,3.6,5.500,'#4a5a78'),R(x+w*q-2.4,yy-h+9.5,4.8,1.1,'#c9b89a')) for q in((.3,.7) if w>24 else (.55,))]
        if random.random()<.3:chim(x+w*.7,yy-h-w*.16,6)
        x+=w+rnd(-1,3)
with evergreen():cyp(551,256,28);cyp(484,268,20)
# church of Santa Maria: long white nave with two roofs, tower with a pointed white spire
P('M136 236V194L212 176L268 192V250H136Z',W);tiles_('M134 190L214 170L216 177L136 198Z',BR,130,216,170,200,-.6,5);R(136,197,78,9,W);tiles_('M134 210L214 188L216 197L136 219Z',BR,130,216,186,220,-.6,5);P('M214 176L268 192V252H214Z','#efe9ec');P('M210 172L270 190L268 195L211 178Z',BR[0]);R(262,193,5,60,'#a89a82');[R(x,226,5,9,'#4a5568') for x in(150,166)];[round_arch(x,205,7,13,'#4a5568') for x in(232,246)]
tiles_('M136 228L176 217L200 229V234H136Z',BR,136,200,214,236,.2,5)
R(91,162,46,56,W);R(91,162,13,56,WS);P('M104 159L117 126L130 159Z',W);P('M104 159L117 126L116 159Z',WS);C(117,125,1.7,'#a89a82');L('M117 124V115M113.500 118.500h7','#6d6257',1.6);R(88,159,52,4.500,'#b9ab92');[P(f'M{x-2.4} 159V152L{x} 147L{x+2.4} 152V159Z',W) for x in(92,136)];[(round_arch(x,172,11,20,'#3a3540'),C(x+5.5,184,3,'#c99a3a')) for x in(97,119)];R(132,163,5,55,'#cfc4b2');R(90,196,48,2.4,'#cfc4b2')
# big tree by the church in autumn gold
ft(66,264,.86,'gold');ft(110,264,.5,'orange')
# upper left house
R(20,168,36,82,W);R(52,168,5,82,'#a89a82');tiles_('M20 156L64 168L62 174L20 164Z',BR,16,66,154,176,.3,5)
P('M200 250H352V346H200Z','#8f8a45');P('M204 312H262V346H204Z',WS);R(250,318,20,24,W)
# houses on the right, behind the cypress
tiles_('M262 262V249L290 250L294 262Z',BR,260,296,248,263,.1,5);R(262,262,30,8,W)
R(246,283,102,40,W);R(246,283,20,40,WS);tiles_('M250 268L334 273L350 287L246 285Z',('#a5482f','#6f2a1c','#cf7a55'),240,356,267,288,.6,5.5);[wn(x,291,w,13) for x,w in((283,9),(299,9),(314,6))];chim(322,275,12)
with evergreen():
    for x,yb,w,top in((309,272,20,206),):
        for i in range(26):t=i/25;y=yb-(yb-top)*t;q=math.sin(math.pi*min(1,.18+t*.86))*w;[C(x+rnd(-.7,.7)*q,y+rnd(-2,2),rnd(5,8),pick(('#1f4a35','#285c3f','#2f6a48'))) for _ in range(3)]
        [L(f'M{x+rnd(-5,11):.0f} {rnd(top+16,yb-8):.0f}q2 -4 1 -8','#4a8a5c',2.2) for _ in range(16)]
# tall cactus beside the garden wall
    [L(d,'#5a8a52',w) for d,w in(('M356 300V238',6),('M356 284Q346 284 346 270V256',5),('M356 278Q367 278 367 262V250',5),('M356 266Q350 264 350 250V244',4))];[L(d,'#86b06a',1.3) for d in('M357.500 298V241','M347 266V258','M368 262V252')]
    bush(376,298,13,'#3f5f38','#567a45','#7f9a55')
R(372,258,54,34,'#cfc8bd');P('M400 258L428 272V292H400Z',W);bush(446,290,13,'#b5552f','#dd7f35','#f5a955')
# long pinkish-white house over the passage
P('M36 262L70 236V330H36Z',W);R(62,256,152,56,'#fbeff0');P('M62 256H84V312H62Z',WS,'opacity=".55"')
tiles_('M66 234L206 247L214 262L172 260L62 246Z',BR,58,218,232,264,.35,5.500);R(130,240,2,14,BR[1]);wn(85,260,14,17);[chim(x,y,12) for x,y in((155,246),(183,244),(199,250))]
R(182,268,20,20,'#cfc4b2');[round_arch(x,270,7.5,17,'#3a3f4a') for x in(183.5,193)]
P('M66 350V318Q70 302 86 302Q104 303 106 320V360Z','#2f2a2b');P('M64 322Q68 299 86 299Q106 300 109 322','none','stroke="#b9ab92" stroke-width="3"')
R(103,312,9,46,WS)
# cobbled lane going down
P('M64 352H112L146 440L150 470H64Z','#8f867c');k=len(o);A(f'<clipPath id="ln{k}"><path d="M64 352H112L146 440L150 470H64Z"/></clipPath><g clip-path="url(#ln{k})">');[E(rnd(74,140),y,rnd(3,5),1.7,pick(('#a89f94','#756d64','#bdb4a8'))) for y in range(352,466,5) for _ in range(5)];Z()
# cottage with the bright orange roof
P('M108 284L131 306V420L144 432L112 372Z','#e6e1e8');R(130,304,74,40,W);tiles_('M108 281L181 282L206 305H131Z',('#e0662f','#a83f1c','#f59a5c'),70,210,280,306,.95,5.800);L('M108 281L131 306H206','#fff',1.6,'opacity=".6"');chim(139,300,13);R(143,309,13,24,'#3f3a40');R(141,307,17,2.6,'#a89a82');wn(177,309,11,14,'#cfc4b2');R(118,322,3,9,'#4a5568');R(120,356,3,8,'#4a5568')
with evergreen():
    for x,yb,w,top in((222,312,26,152),(247,300,21,194)):
        L(f'M{x} {yb+24}V{yb-20}','#6d5648',5)
        for i in range(44):t=i/43;y=yb-(yb-top)*t;q=min(1,.55+t*2.2)*min(1,(1.04-t)*2.1)**.8*w*.92;[C(x+rnd(-.72,.72)*q,y+rnd(-2,2),rnd(5.5,9),pick(('#1c4431','#24563a','#2c6544'))) for _ in range(4)]
        [L(f'M{x+rnd(-w*.3,w*.6):.0f} {rnd(top+22,yb-14):.0f}q2 -5 1 -10','#3f7d57',2.4) for _ in range(30)]
# red-pillared house with the hipped roof
P('M262 330H352V372H262Z',W);R(352,318,82,64,'#f1ece9');tiles_('M274 317L322 304L354 291L424 304L434 317Z',('#b5462f','#7a2a1b','#dd7a55'),270,440,290,318,.0,5.800);L('M354 291L352 316','#e0906a',2);R(276,317,76,22,W);R(276,317,76,2.5,'#cfc4b2')
R(262,338,78,52,'#f4f1f4');tiles_('M260 340H342V346H260Z',BR,260,344,340,347,0,4.500);P('M264 372L275 356L286 372H282L275 363L268 372Z','#e8b023');R(262,372,26,5,'#e8b023');wn(306,366,17,14,'#e8c35a');[pot(x,338,.24,(c,c)) for x,c in((284,'#d9622f'),(320,'#e8b23a'))]
R(351,314,15,68,'#b5281f');R(351,314,4,68,'#8a1c16');R(349,312,19,4,'#d9452f');R(337,342,16,40,'#b5281f');P('M337 342Q344 330 352 342Z','#d9452f');C(345,350,5,'#f3e6cd');C(345,350,2.4,'#b5281f');R(340,361,10,20,'#5a2a1f')
R(129,328,18,60,WS)
# white wall with the blue bands
R(143,346,119,88,W);R(143,346,8,88,WS);R(151,349,15,84,'#1f5fd0');R(151,349,4,84,'#164aa8');R(252,349,9,40,'#1f5fd0');[R(176+i*15,420,11,12,('#3f7ad9','#8fb0e8')[i%2],'opacity=".85"') for i in range(5)];tiles_('M140 340H264V348H140Z',BR,140,266,339,349,.15,5);R(186,410,22,24,'#cfc4b2');R(189,413,16,21,'#5a7ab0')
# left house with its hipped roof
R(20,316,56,112,'#eef0f6');R(70,316,6,112,WS);tiles_('M20 292L34 289L90 316H20Z',BR,16,92,288,318,.7,5.5);wn(48,338,13,24,'#a89a82');R(28,392,24,36,'#4a3a32');R(26,388,30,4,'#a89a82');P('M20 372V342H26V372Z','#a89a82')
lantern_=lambda x,y:(L(f'M{x-9} {y-10}h9v4','#2b2b33',1.8),P(f'M{x-4} {y-6}h8l-1.500 11h-5Z','#ffe08a'),R(x-5,y-8,10,2.4,'#2b2b33'));lantern_(94,340)
# grey-white old wall and the brick gable next to the walk
P('M392 400V322L456 306V272L468 262L510 280V330L540 300L548 452H392Z','#d9d0c2');P('M456 306V272L468 262L510 280V300Z','#c9a48a');pbricks([(456,306),(456,272),(468,262),(510,280),(510,300)],'#a5664a',34,.6);pbricks([(392,400),(392,322),(456,306),(510,330),(500,440)],'#b5aa98',50,.6);L('M392 322L456 306','#d6733f',4)
R(434,284,.01,.01,W)
# white gate over the walk
R(530,238,32,58,W);R(530,238,9,58,WS);tiles_('M527 240L545 231L566 240Z',BR,526,568,230,241,0,4);P('M543 276V252A6 7 0 0 1 555 252V276Z','#8a93a8');C(549,257,3.400,'#c99a3a')
P('M508 276L536 296V330L506 390Z','#b5aa98')
# wall walk: path of worn stone, parapet with merlons at the right
P('M533 298H556L600 352V640H378L470 440Z','#dcc49a');P('M536 298H555L566 312H531Z','#c9704a')
P('M556 292L600 246V400L556 306Z',CS[1]);pbricks([(556,292),(600,246),(600,400),(556,306)],'#6b5838',46,.7);pbricks([(556,292),(600,246),(600,400),(556,306)],CS[2],24,.5);[P(f'M{x} {y}v{-h}l{w} {-w*1.02}v{h}Z',c) for x,y,w,h,c in((556,293,5,8,CS[0]),(565,284,6,9,CS[0]),(576,272,7,11,CS[0]),(589,259,9,13,CS[0]))]
[P(f'M{x-a} {y}q{a} {-a*.42} {2*a} 0q{-a*.3} {a*.42} {-a} {a*.42}t{-a} {-a*.42}Z',pick(('#c9ab78','#eedcb8','#bfa06c'))) for y in range(318,470,9) for x,a in((rnd(max(505,533-(y-298)*.52),550+(y-298)*.4),rnd(3,4)+(y-300)*.03) for _ in range(3))]
Z()
# ruined wall with a little gate and tiles, garden below us with a persimmon tree
R0=[(282,456),(330,448),(420,452),(520,444),(566,452),(576,640),(276,640)]
P('M0 566Q90 548 190 560L300 556L600 560L640 900H0Z','#9a8f4a');poly(R0,'#b59a70');pbricks(R0,'#7d6546',150,.6);pbricks(R0,'#d9c39a',80,.6);tiles_('M330 446H420L414 460H336Z',BR,326,424,444,462,0,8);R(352,476,54,90,'#6b4a34');[L(f'M{x} 478v86','#4a3222',2) for x in(364,378,392)];R(344,468,70,9,'#8d6a48');P('M470 480h34v30h-34Z','#4a3f34')
GP('M0 640V588Q70 560 150 572Q260 590 330 566Q470 548 560 566L700 560L560 900H0Z','#b5a85a','#7f7038')
# the walk in front of us
A('<clipPath id="wk"><path d="M702 556H900V900H430Q560 720 702 556Z"/></clipPath><g clip-path="url(#wk)">');GP('M400 540H900V900H400Z','#dcc49a','#c2a26c')
r=random.Random(8);y=548;d=17
while y<910:
    x=380-r.uniform(0,60)
    while x<900:w=d*r.uniform(1.6,3.2);R(x,y,w-4,d-4,r.choice(('#cfb27e','#e6d2a8','#c4a671','#d9c08e','#b99a66')),f'rx="{d*.32:.1f}"');x+=w
    y+=d;d*=1.13
Z();L('M702 556Q560 720 430 900','#8f7347',7)
# reddening creeper on the edge of the walk
with evergreen():
    r=random.Random(3)
    for i in range(150):
        t=r.random();x=560+190*t+r.uniform(-34,30);y=640-185*t+r.uniform(-20,34);leaf(x,y,r.uniform(.8,1.35),r.choice(('#b5281f','#c9452f','#d9622f','#8f2a24','#e08a35','#7f8f3a')),r.uniform(0,360),'maple')
# persimmon tree: orange fruit on almost bare branches
bare(104,800,2.25,'#6d5648',26,('#c9553a','#e0a83a','#b5452f'))
for x,y in((26,560),(54,598),(66,520),(96,576),(120,520),(140,560),(176,540),(196,590),(150,610),(78,636),(40,640),(180,632),(112,486),(206,554),(14,604)):C(x,y,14.500,'#e8701f');C(x-4,y-4,5,'#ffb06a');P(f'M{x-7} {y-11}l7 -5l7 5l-7 4Z','#7a7a3a')
# vegetable garden: rows of cabbages and pumpkins, a barrow with leaves, the ladder in the tree
def couve(x,y,s):
    with evergreen():G(x,y,s);E(2,2,30,6,'#000','opacity=".2"');[E(20*math.cos(a),-14+9*math.sin(a),15,12,'#4f7f6a') for a in(3.1,2.4,.7,0,3.9,5.5)];[E(11*math.cos(a),-17+7*math.sin(a),12,10,'#6f9f84') for a in(2.6,.5,4.1,5.3)];C(0,-20,9,'#a9c9a5');[L(f'M0 -14Q{a*.6} {-18} {a} {b}','#cfe3c4',2) for a,b in((-26,-20),(26,-20),(-16,-4),(16,-4),(-12,-28),(12,-28))];Z()
for y,x0,n,q in((612,300,5,.62),(646,286,5,.74),(686,268,4,.88)):
    P(f'M{x0-26} {y+3}q{n*20} -9 {n*50*q+40} 0q-{n*20} 9 -{n*50*q+40} 0Z','#6d5236')
    for i_ in range(n):couve(x0+i_*62*q+4,y,q)
pumpkin(540,640,.62);pumpkin(478,686,.8);pumpkin(424,716,.95,('#b5752f','#d99a3f','#f0bf5f'))
barrow(452,822,1.15,1,'leaves');[L(d,'#edc98c',7) for d in('M196 806L148 566','M232 802L184 562')];[L(f'M{196-i_*9.6:.0f} {806-i_*48:.0f}l36 -4','#f7dfb0',5.5) for i_ in range(5)]
for x,y in((150,610),(196,590),(206,554)):C(x,y,14.500,'#e8701f');C(x-4,y-4,5,'#ffb06a');P(f'M{x-7} {y-11}l7 -5l7 5l-7 4Z','#7a7a3a')
litter(0,420,790,892,44,1.7);basket(206,858,1.15,'apples',True) if 0 else None;robin(232,700,1.1,1);crate(204,866,1.05,'persimmons');[(C(x,y,11,'#e8701f'),P(f'M{x-6} {y-8}l6 -4l6 4l-6 3Z','#7a7a3a')) for x,y in((268,858),(296,872))]
person(306,820,150,'#3f7a52','#5a4a50','#b9b4ad',SKIN[1],skirt=True,neck='#e0a83a',arms=[(FWL,None),(HIPR,None)],scarf='#c9452f') if 0 else person(318,836,160,'#3f6f8f','#5a4a50','#b9b4ad',SKIN[1],neck='#e0a83a',arms=[(FWL,None),(HIPR,None)],hat='straw');C(265,734,11,'#e8701f')
# a sip of ginja in chocolate cups on the wall, walkers in jackets
person(836,592,70,'#c9301f','#3a4a6a','#4a3426',SKIN[0],neck=True,hat='wool');person(806,612,78,'#e0a83a','#4a3a30','#4a3426',SKIN[1],neck=True);person(770,676,100,'#6a5a9a','#3a3f4a','#8a5a2c',SKIN[0],skirt=True,neck='#f3e6cd',hat='wool',hatc='#d9452b')
def cup(x,y,s=1):G(x,y,s);P('M-11 -18H11L8 0H-8Z','#5a2f1c');P('M-11 -18H-4L-3 0H-8Z','#3f1f12');E(0,-18,11,3.4,'#7a452a');E(0,-18,8,2.2,'#a51f2c');Z()
person(560,874,184,'#8a3f5f','#3f3a44','#b9b4ad',SKIN[0],skirt=True,neck='#e8b23a',bun=True,arms=[(UPR,None),(HIP,None)]);cup(606,692,1.25)
person(838,880,192,'#2f5f7a','#4a3f38','#b9b4ad',SKIN[1],neck='#c9452f',hat='flat',beard='#d8d4cc',arms=[(UP,None),(HIPR,None)]);cup(790,690,1.25)
R(622,800,150,12,'#8d5a36','rx="3"');R(622,800,150,4,'#b97a48','rx="2"');R(636,812,10,80,'#6b3f26');R(748,812,10,80,'#6b3f26');wine(664,800,.72,'#5a1a22','#f3e6cd','#a51f2c');[cup(x,800,1) for x in(702,728,753)];[(C(x,y,4.6,'#a51f2c')) for x,y in((686,796),(690,790))];cat(700,888,.72,'#e08a3a','#b9682a');litter(470,890,850,892,16,1.6)
