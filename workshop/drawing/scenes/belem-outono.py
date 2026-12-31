# from the photo: seen from the riverside promenade, the Tejo at the left, the low bastion with shield battlements, the tall tower at its right, low golden sun behind the trees and palms
skyf('fallgold',301,600);GR='floor';SK=4
lowsun(858,300,44)
def gc(x,y,s):pc(x,y,s,'#fff3dc','#e8b98a')
for x,y,s in((84,60,.7),(196,186,.5),(440,200,.6),(66,316,.56),(836,56,.5),(70,452,.44),(330,300,.0001)):gc(x,y,s)
vee(226,116,1.2,9);birds((300,44,1.7),(346,74,1.5),(290,100,1.4),(330,116,1.1),(668,34,1.4),(700,60,1.1),(664,78,1));blowing(4,276,368,150,236,1.35);blowing(6,398,500,20,112,1.5);gull(842,150,.95,-1);birds((846,276,1.5),(880,306,1.2),(836,322,1));blowing(3,800,880,196,236,1.1)
# the river to the horizon, a ship and sails far away
sea(540,900,'#c9c4b0','#3f7590',10,'#fff0d8');R(0,535,300,7,'#8a93a8','opacity=".8"')
for y,k in((560,.5),(584,.62),(612,.8),(646,1),(686,1.15),(730,1.3),(780,1.5)):L(f'M{-20-y%37} {y}'+''.join(f'q{12*k:.0f} {-13*k:.0f} {24*k:.0f} 0t{24*k:.0f} 0' for _ in range(8)),'#f3f8f6',3.2*k,'opacity=".8"')
sail(62,640,.62,'#fff6e2','#7a3f2c');rowboat(70,716,.62,'#2f6a8f','#fff',1,True)
G(128,540,.36);P('M-60 -18H70L56 6H-50Z','#7a3b3b');R(-44,-42,20,24,'#fff');[R(-18+i*16,-32,14,14,c) for i,c in enumerate(('#d9822b','#3f6f8f','#c9b04a','#3f7a52'))];Z()
# trees and palms on the shore behind, right of the tower
[ft(x,y,s,h) for x,y,s,h in((890,590,1.0,'gold'),)]
with evergreen():
    for x,y,s in((846,586,.8),):P(f'M{x-6*s} {y}V{y-60*s}H{x+6*s}V{y}Z','#5f4636');[E(x+a*s,y+b*s,w*s,h*s,c) for a,b,w,h,c in((0,-76,52,30,'#3f5a3a'),(-26,-84,30,20,'#4f6f45'),(24,-92,34,20,'#5a7a4a'),(4,-106,28,15,'#7a8f4f'))]
palm(834,588,.95);palm(884,586,.72,-1)
# ---- the tower, drawn in the measures of the photo
W='#f1e7d0';SD='#d3c19c';LG='#fff8e6';DK='#a8936c';HO='#4a3c36'
def bz(x,y0,w,b,foot=34,hole=1):
    """round lookout turret with a ribbed dome; x centre, y0 foot of the dome, b height of the drum"""
    a=x-w/2;P(f'M{a} {y0+b}H{a+w}L{x+w*.16} {y0+b+foot}H{x-w*.16}Z',W);P(f'M{a} {y0+b}H{x-w*.1}L{x-w*.05} {y0+b+foot}H{x-w*.16}Z',DK,'opacity=".6"')
    R(a,y0,w,b,W);R(a,y0,w*.3,b,SD);R(a-5,y0+b-9,w+10,11,LG);R(a-5,y0+b+1,w+10,4,DK)
    P(f'M{a-4} {y0}Q{a-6} {y0-w*.5} {x} {y0-w*.62}Q{a+w+6} {y0-w*.5} {a+w+4} {y0}Z',W);P(f'M{a-4} {y0}Q{a-6} {y0-w*.5} {x} {y0-w*.62}Q{x-w*.26} {y0-w*.36} {x-w*.2} {y0}Z',SD)
    [L(f'M{x+k*w*.5} {y0}Q{x+k*w*.52} {y0-w*.42} {x} {y0-w*.62}',DK,2.6) for k in(-.55,-.05,.45)];R(a-7,y0-4,w+14,9,LG);R(a-7,y0+4,w+14,4,DK)
    R(x-w*.07,y0-w*.8,w*.14,w*.2,W);C(x,y0-w*.84,w*.1,LG);L(f'M{x} {y0-w*.92}v{-w*.14}',DK,4)
    if hole:R(x+w*.02,y0+b*.3,w*.2,b*.4,HO)
def shield(x,y,w,h):
    """one battlement in the shape of a shield"""
    P(f'M{x-w*.5} {y}V{y-h}H{x-w*.2}V{y-h*.82}H{x+w*.2}V{y-h}H{x+w*.5}V{y}Z',W);P(f'M{x-w*.5} {y}V{y-h}H{x-w*.32}V{y}Z',SD);P(f'M{x-w*.3} {y-h*.72}H{x+w*.3}V{y-h*.36}Q{x+w*.24} {y-h*.12} {x} {y-h*.02}Q{x-w*.24} {y-h*.12} {x-w*.3} {y-h*.36}Z',LG,f'stroke="{DK}" stroke-width="2.6"');L(f'M{x} {y-h*.64}V{y-h*.16}M{x-w*.17} {y-h*.46}H{x+w*.17}','#a8936c',4)
def twin(x,y,w,h):R(x-w*.62,y-7,w*1.24,h+14,LG);[round_arch(x-w*.5+i*w*.54,y,w*.46,h,HO) for i in(0,1)];R(x-w*.7,y+h+3,w*1.4,6,DK)
A('<g transform="translate(150 24) scale(.56)">')
# wall behind the bastion: domes and little spires looking over the battlements
bz(66,760,56,40,0,0);bz(194,776,66,60,0,0);bz(404,776,66,60,0,0);[pin(x,800,a,16) for x,a in((380,104),(358,60),(508,62),(536,66),(596,60),(626,70))]
# visitors up on the terrace of the bastion
[person(x,836,112,c,'#2d3340',h,neck=n) for x,c,h,n in((470,'#c9301f','#4a3426','#fff6e2'),(530,'#2f5f7a','#8a5a2c','#e8b23a'),(582,'#8a4a8f','#2b2320','#fff6e2'))]
# set-back top storey
R(712,214,340,150,W);R(712,214,40,150,SD);P('M1052 214L1132 240V372H1052Z',SD);bricks(760,220,280,120,34,DK,.35);R(700,206,356,12,LG);R(700,217,356,5,DK);P('M1052 206L1140 232V246L1052 220Z',LG)
for i in range(9):x=790+i*25.5;R(x-8,176,16,32,W);R(x-8,176,6,32,SD);P(f'M{x-10} 178L{x} 156L{x+10} 178Z',LG);C(x,155,4,DK)
for i in range(3):x=1070+i*19;R(x-6,184+i*7,12,34,SD);P(f'M{x-8} {186+i*7}l8 -20l8 20Z',W)
L('M771 206V40','#6b5a4a',5);P('M771 42q30 -8 54 4t52 0v34q-26 6 -52 0t-54 0Z','#1b7a4b');P('M771 42q12 -4 22 -4v36q-12 -2 -22 2Z','#1b7a4b');P('M795 40q20 0 30 6t52 0v34q-26 6 -52 0t-30 -4Z','#c9301f');C(796,58,9,'#f4c02a')
bz(730,160,50,78,22);bz(1115,186,48,66,20);bz(1028,130,56,82,24);round_arch(852,306,40,68,HO)
# the main block
R(686,420,372,560,W);R(686,420,70,560,SD);P('M1058 420L1164 436V980H1058Z',SD);P('M1058 420L1086 424V980H1058Z',DK,'opacity=".4"');bricks(762,470,290,480,74,DK,.36);bricks(1088,470,70,480,16,DK,.5)
P('M688 560L650 584V676L688 706Z',W);P('M688 560L650 584V676L664 684V580Z',SD);round_arch(660,598,20,42,'#f7dcae');R(644,668,46,8,LG)
# gallery on its row of corbels
[P(f'M{x-9} 428H{x+9}V446L{x+3} 470H{x-3}L{x-9} 446Z',W if i%2 else LG) for i,x in enumerate(range(690,1056,22))];[R(x-13,432,5,30,DK) for x in range(690,1056,22)];[P(f'M{1072+i*17} {430+i*2.4:.0f}h9v22l-5 14l-4 -14Z',W) for i in range(6)]
R(660,392,404,38,W);R(660,392,404,8,LG);R(660,424,404,7,DK);P('M1064 392L1184 410V446L1064 430Z',SD);P('M1064 392L1184 410V418L1064 400Z',LG);P('M1064 424L1184 440V447L1064 431Z',DK)
[shield(684+i*47.5,396,42,54) for i in range(8)];[(P(f'M{1078+i*22} {396+i*3.3:.0f}V{350+i*3.3:.0f}h16v{48}Z',W),P(f'M{1078+i*22} {396+i*3.3:.0f}V{350+i*3.3:.0f}h6v{47}Z',DK,'opacity=".6"')) for i in range(5)]
# windows from top to bottom, the little stone balcony in the middle
twin(864,446,44,48);P('M822 572Q826 526 864 506Q902 526 906 572Z',W,f'stroke="{DK}" stroke-width="3"');C(864,498,8,LG);C(864,544,11,LG);C(864,544,6,DK);R(824,570,80,82,LG);[round_arch(832+i*34,578,30,44,HO) for i in(0,1)];R(816,616,96,34,W);R(816,612,96,8,LG);[R(823+i*13,622,6,22,DK) for i in range(7)];R(812,646,104,8,DK);[P(f'M{824+i*20} 654h14l-4 22h-6Z',SD) for i in range(4)]
round_arch(844,700,42,62,HO);R(836,764,58,8,LG);twin(1118,458,30,44);R(1094,566,54,72,LG);round_arch(1102,574,18,42,HO);round_arch(1124,574,18,42,HO);R(1088,614,66,28,W);[R(1093+i*11,618,5,20,DK) for i in range(6)];R(1086,640,70,7,DK);P('M1096 566Q1100 538 1121 530Q1142 538 1146 566Z',W,f'stroke="{DK}" stroke-width="3"');round_arch(1104,706,24,58,HO)
P('M686 840H1058L1164 846V858L1058 852H686Z',LG);P('M686 851H1058L1164 857V863L1058 857H686Z',DK)
bz(1175,710,44,90,40);bz(1046,706,78,96,40)
# the bastion: low wall reaching into the river, square gun holes
R(30,850,770,132,W);R(30,850,60,132,SD);bricks(100,866,690,110,60,DK,.4);R(120,822,660,30,W);R(20,846,790,10,LG);R(20,856,790,6,DK);[shield(162+i*49.6,826,43,54) for i in range(11)]
[(R(x-21,922,42,36,LG),R(x-16,926,32,30,HO)) for x in(184,276,380,478,582)];R(30,966,1136,18,SD);R(30,966,1136,5,DK,'opacity=".6"')
bz(80,752,96,96,60);bz(702,742,78,86,46)
Z()
# the black rocks that once were a small island, with surf
with evergreen():[rock(x,y,r,c) for x,y,r,c in((150,584,20,'#5f5a5a'),(128,600,17,'#4a4648'),(176,590,16,'#6d6768'),(160,608,13,'#565153'),(196,598,13,'#6d6768'))]
[C(x+rnd(-7,7),y+rnd(-4,4),rnd(4,9),pick(('#fff','#eef6f7'))) for x,y in((112,606),(132,614),(156,618)) for _ in range(5)]
# quay: pale slabs running to the tower, dark road with a white kerb at the right
QD='M170 574H900V900H0V846Q90 820 150 748Q214 664 176 590Z';GP(QD,'#e0caa2','#f6ead2');qk=len(o);A(f'<clipPath id="q{qk}"><path d="{QD}"/></clipPath><g clip-path="url(#q{qk})">')
[L(f'M{x0} 574L{x1} 900','#bfa67c',2.2,'opacity=".8"') for x0,x1 in((190,-80),(250,60),(310,200),(370,340),(430,480),(490,620),(550,760),(610,900))]
q=584;d=11
while q<900:L(f'M0 {q:.0f}H{min(900,640+(q-574)*1.1):.0f}','#bfa67c',2,'opacity=".7"');q+=d;d*=1.3
Z();GP('M640 574H900V776Q790 670 640 574Z','#9a8f8c','#7f7775');L('M636 574Q786 670 900 782','#fff8e6',9);L('M636 579Q784 676 900 788','#bfa67c',3);[L(f'M{690+i*42} {588+i*12}l22 6','#e6dccb',3) for i in range(5)]
# low parapet along the water
L('M184 592Q222 664 158 748Q96 822 -8 852','#c9b48c',20);L('M182 586Q220 658 156 742Q94 816 -8 846','#fff6e0',13);[L(f'M{x} {y}l{a} {b}','#bfa67c',2.6) for x,y,a,b in((196,622,14,-3),(196,664,13,3),(178,706,11,7),(146,746,8,9),(106,782,7,10),(58,812,4,11))]
# splashes over it and gulls that wait on it
for x,y in((118,740),(36,804)):
    [C(x+rnd(-26,16),y-rnd(0,52),rnd(3,9),pick(('#fff','#e6f1f4'))) for _ in range(20)]
stand(206,636,1.0,1);stand(98,796,1.25,-1)
gull(120,250,.8)
# small visitors near the tower, coats and scarves
person(262,622,62,'#2f5f7a','#4a3a30',neck='#e8b23a',hat='wool');person(296,624,60,'#8f3a4a','#3f3a44','#8a5a2c',neck='#fff6e2');person(400,614,60,'#5a4a6a','#2d3340',arms=[(UPR,None),(DN,None)]);kite(452,318,1.0,'#2c7fd0','#fff6e2',-1);L('M452 318Q430 470 412 556','#8a7a66',1.8);person(520,618,60,'#6f7f3a','#4a3f38','#b9b4ad',hat='flat');back(554,620,58,'#c9762f','#3f5f8f','#8a5a2c',bun=True);person(776,630,62,'#a5452f','#2d3340','#4a3426',SKIN[1],neck='#e8dcc0');person(812,636,64,'#3f7a7a','#6a4a7a','#c98a4a',skirt=True,neck='#e0a83a')
G(852,706,.72);C(-34,-22,21,'none','stroke="#2f3a44" stroke-width="4"');C(34,-22,21,'none','stroke="#2f3a44" stroke-width="4"');L('M-34 -22L-12 -56H22L34 -22M-12 -56L4 -22H-34M4 -22L22 -56L20 -68H32M-16 -64H-4','#c9452f',4.5);Z();person(852,708,86,'#e0a83a','#3f4f6a','#4a3426',SKIN[0],hat='cap',arms=[(HOLDR,None),(DN,None)])
# telescope on its post, as in the photo
R(240,656,10,70,'#3f6f6a');E(245,728,16,5,'#2f5652');G(246,652,1,-1,14);R(-22,-12,46,17,'#4f8a82','rx="7"');R(20,-15,9,23,'#2f5652','rx="3"');Z()
# puddles after the rain with a bit of gold sky, leaves from the park
for x,y,w in((430,694,60),(640,800,78),(250,852,60)):puddle(x,y,w,'#f3d2a0')
litter(60,900,640,892,56,1.5)
# child with a kite in the autumn wind; the family in front
kite(252,330,1.05,'#c9301f','#f4c02a');L('M252 330Q330 520 366 685','#8a7a66',1.8);
person(336,808,126,'#e0a83a','#3f5f8f','#4a3426',SKIN[1],neck='#c9452f',hat='wool',hatc='#2f6a8f',arms=[(UPR,None),(DN,None)])
person(470,872,176,'#8a3f4a','#3a3f4f','#8a5a2c',SKIN[0],neck='#f3e2c0',arms=[(HOLD,None),(DNR,None)],hat='wool',hatc='#d9762f');person(556,876,184,'#2f4a5f','#4a4038','#3a2a20',SKIN[1],neck='#c9452f',arms=[(DN,None),(UPR,None)],beard='#3a2a20')
umbrella(600,694,1.15,'#c9452f','#f3d9a4',12)
# the lady with the long coat and the shoulder bag, seen from behind as in the photo
back(772,886,196,'#7f93a8','#2f4a3f','#3a2a22',arms=[(DN,None),(DNR,None)]);P('M738 800Q744 768 772 766Q802 768 806 800L812 846H730Z','#7f93a8');L('M744 742Q770 780 800 812','#3f5a3a',5);R(784,808,40,34,'#3f5a3a','rx="6"');R(784,808,40,12,'#2f4630','rx="6"')
dog(170,884,.95);stand(236,800,.9,-1);pigeon(676,862,1.15);pigeon(690,884,1,-1,'#e8ecf0')
