# from the photo: men close together in a slanting row, arms linked, mouths open: black felt hats, brown or black jackets, dark waistcoats, white collarless shirts, grey hair, glasses, moustaches; two of them are young. In a tavern in the Alentejo on an autumn evening, with new wine, chestnuts and cheese
skyf('fall',633,900);GR='table';IN=1;SK=2;FALL=False
r=random.Random(4)
R(0,0,900,900,'#f6e7c6');GP('M0 0H900V420H0Z','#e9c98f','#f9ecd0')
[E(x,y,w,h,'#fff6df','opacity=".5"') for x,y,w,h in((120,260,120,70),(470,190,150,60),(700,330,100,90))]
# beams, shelf with jugs and bottles, hams and sausages, garlic, lamp
R(0,0,900,26,'#6b4229');R(0,26,900,6,'#4a2c1a');[(R(x,0,34,44,'#7d4f31'),R(x,0,8,44,'#5a3720'),R(x,40,34,5,'#4a2c1a')) for x in(66,240,424,602,782)]
def ham(x,y,s=1):G(x,y,s);L('M0 -30V-6','#d9c08a',4);P('M-6 -8Q-10 10 -24 34Q-40 74 -8 90Q30 92 28 52Q26 24 8 -8Z','#a5452f');P('M-6 -8Q-10 10 -24 34Q-34 62 -20 80Q-14 40 2 -8Z','#7a2c20');P('M4 30Q22 36 24 58Q18 80 0 82Q14 60 4 30Z','#e0b07a','opacity=".75"');Z()
def garlic(x,y,s=1):G(x,y,s);L('M0 -34V52','#d9c08a',5);[(C(a,b,11,'#fffaf0'),C(a-3,b-2,5,'#dcc6da')) for b in(-10,8,26,44) for a in(-11,11)];Z()
def saus(x,y,s=1):G(x,y,s);L('M-30 -34H30','#6b4229',5);[P(f'M{a-6} -32Q{a-13} 10 {a} 48Q{a+13} 10 {a+6} -32Z',c) for a,c in((-22,'#8f3a28'),(0,'#b5502f'),(22,'#7a2c20'))];Z()
ham(34,66,.95);saus(166,74,1);garlic(224,66,.62)
R(300,96,250,10,'#8d5a36');R(300,106,250,5,'#5f3a22')
for x,c in((318,'#2f4f33'),(344,'#5a2a2c'),(530,'#2f4f33')):G(x,96,.5);P('M-19 0V-78Q-18 -98 -8 -106V-130H8V-106Q18 -98 19 -78V0Z',c);R(-19,-62,38,38,'#fff6df');R(-9,-134,18,12,'#8a1f2c');Z()
def jug(x,y,s,c='#b5603a',cd='#8a4428',band='#f3e6c4'):G(x,y,s);L('M24 -60Q58 -56 26 -18','#8a4428',8);P('M-16 -74H18L24 -56Q40 -20 20 0H-18Q-38 -20 -22 -56Z',c);P('M-16 -74H-4L-8 -54Q-22 -20 -6 0H-18Q-38 -20 -22 -56Z',cd);R(-18,-78,38,8,cd,'rx="3"');L('M-26 -34Q0 -24 28 -34',band,3.4);Z()
jug(388,96,.72);jug(442,96,.62,'#fffdf6','#d9d2c2','#1f4fbf');jug(492,96,.7,'#c98a4a','#9a6430','#5a7a35')
garlic(586,70,.8);ham(666,62,.9);saus(718,62,.72)
# window on the village street in the evening
R(764,112,150,218,'#fffdf6');R(776,124,130,194,'#8d5a36');R(784,132,120,178,'url(#wn)');A('<defs>'+grad('wn',(0,'#5a5fae'),(.5,'#d98fa0'),(1,'#ffc98a'))+'</defs>');moon(872,164,14);R(784,232,120,78,'#d9c29a');cot(782,290,56,60,'#fffdf6','#d5623f',1);cot(850,284,60,50,'#fff6e4','#c9553a',1);R(784,290,120,20,'#b99a6a');G(838,300,.62);ft(0,0,1,'gold');Z();litter(790,900,296,308,9,.7);R(840,132,6,178,'#8d5a36');R(784,214,120,6,'#8d5a36');R(758,318,150,14,'#e6d3a8');cat(796,320,.62,'#8d8a90','#6a6870')
# lamp with warm light
def man(x,y,s,j,hair,sk,mouth=1,glas=False,mus=None,beard=None,young=False,arm=True,nj=None,tilt=2):
    jd={'#9a6a3c':'#7a5029','#343743':'#22242d','#7f5a38':'#5f4228','#3f4250':'#2b2d38'}[j];jl={'#9a6a3c':'#b98552','#343743':'#4c5060','#7f5a38':'#9a7248','#3f4250':'#565a6a'}[j];skd='#b9805c' if sk!=SKIN[0] else '#d1976e'
    G(x,y,s)
    # jacket, waistcoat, shirt
    P('M-34 56Q-104 72 -124 132L-140 560H146L132 140Q114 82 54 60Z',j);P('M-34 56Q-104 72 -124 132L-140 560H-96L-86 140Q-70 86 -34 56Z',jd,'opacity=".7"')
    P('M-24 54L52 56L66 118L50 214L16 134Z','#fffdf6');P('M-24 54L10 72L30 170L16 134Z','#d9dbe0','opacity=".8"');L('M36 84L48 200','#cfd3da',2.4);[C(38+i*3,100+i*24,2.6,'#b9bfc9') for i in range(4)]
    P('M-8 104L46 216L70 106L88 140L104 560H24L0 250Z','#454957' if j in('#9a6a3c','#7f5a38') else '#5b5f70');L('M46 216L62 560','#23252e',2.6);[C(56+i*2.4,240+i*38,4,'#c9b98a') for i in range(6)]
    P('M-34 54L-58 74L-66 122L-42 134L20 330L2 160L-22 72Z',jl);P('M56 60L80 76L92 122L76 140L92 300L68 120Z',jl);L('M-42 134L20 330L36 560M76 140L96 340L116 560',jd,3)
    if arm:                                  # arm bent across the chest, hand on the own lapel; beside it the hand of the neighbour
        P('M130 138Q160 210 154 270Q148 300 116 292L96 280L100 244L114 250Q112 200 108 150Z',j);P('M114 250Q112 200 108 150L118 150Q124 210 126 256Z',jd,'opacity=".8"');L('M100 244L114 250',jd,4);P('M100 242L112 248L108 288L92 280Z','#fffdf6');E(80,258,20,21,sk);[L(f'M{62} {247+i*9}q9 -3 16 0',skd,2.4) for i in range(4)]
        P('M-124 132Q-150 200 -146 262Q-140 306 -96 308L8 292L4 246L-84 248Q-82 200 -84 150Z',j);L('M-84 150Q-82 200 -84 248L4 246',jd,4);P('M-146 262Q-140 306 -96 308L8 292L7 280L-90 292Q-130 292 -146 262Z',jd,'opacity=".7"');P('M2 244L20 242L24 292L6 294Z','#fffdf6');E(40,266,23,21,sk);[L(f'M{44} {254+i*9}q10 -2 17 1',skd,2.4) for i in range(4)];C(34,250,8,sk)
    # neck, collar band, head
    P('M-22 20L-26 60Q10 86 46 58L38 30Z',skd);P('M-32 46Q-28 60 10 74Q44 72 54 50L60 64Q50 90 12 94Q-30 84 -40 62Z','#fffdf6');L('M12 74V94','#cfd3da',2)
    P('M-48 -46Q-52 6 -34 34Q-14 64 16 64Q42 62 48 34Q54 10 52 -46Z',sk);P('M-48 -46Q-52 6 -34 34Q-14 64 16 64Q-16 46 -24 10Q-28 -20 -26 -46Z',skd,'opacity=".55"')
    P('M-52 -46Q-56 -10 -46 14L-34 12Q-38 -14 -26 -20L-24 -46Z',hair);E(-40,6,9,14,sk);L('M-42 0Q-36 4 -40 12',skd,2.4)
    if beard:P('M-38 18Q-34 60 14 70Q46 66 50 26Q44 34 36 22Q22 14 8 24Q-14 40 -38 18Z',beard)
    [P(f'M{a} -17q10 -9 20 1',"none",f'stroke="{hair if not young else "#2b2320"}" stroke-width="4.6" stroke-linecap="round"') for a in(-6,26)];C(6,-2,3.7,'#2b2320');C(36,-2,3.7,'#2b2320');L('M24 -4Q34 10 33 15Q28 20 19 17',skd,3.4);E(-10,20,9,6,'#d9705a','opacity=".35"');E(44,20,5,6,'#d9705a','opacity=".35"')
    a,b=((14,9),(12,14),(15,12))[mouth];E(22,38,a,b,'#5a1a1a');P(f'M{22-a*.75:.0f} {38-b*.62:.0f}Q22 {38-b*1.05:.0f} {22+a*.75:.0f} {38-b*.62:.0f}Q22 {38-b*.4:.0f} {22-a*.75:.0f} {38-b*.62:.0f}Z','#fffaf0');E(22,38+b*.55,a*.6,b*.34,'#d9626a')
    L('M4 30Q0 40 6 50M42 30Q46 40 40 48',skd,2.4)
    if mus:P('M0 27Q10 16 22 21Q34 16 46 26Q34 30 22 27Q12 32 0 27Z',mus)
    if glas:[C(q,-1,12,'none','stroke="#2b2b33" stroke-width="3"') for q in(6,37)];L('M18 -2h7M-6 -2L-34 -4','#2b2b33',3)
    # black felt hat with its band
    A(f'<g transform="rotate({tilt} 0 -46)">');P('M-46 -48Q-50 -104 -30 -114Q-2 -100 26 -116Q54 -110 54 -48Z','#2a2b33');P('M-46 -48Q-50 -104 -30 -114Q-20 -108 -14 -108Q-28 -84 -24 -48Z','#17181e');P('M-30 -114Q-2 -100 26 -116Q14 -96 -2 -96Q-18 -98 -30 -114Z','#17181e');P('M-47 -70Q4 -60 54 -70V-46H-46Z','#4b4e5c');E(4,-46,86,15,'#2a2b33');P('M-82 -46Q4 -76 90 -46Q4 -64 -82 -46Z','#4b4e5c');P('M-66 -40Q4 -26 74 -40Q4 -38 -66 -40Z','#121318');Z();Z()
B,K,B2,K2='#9a6a3c','#343743','#7f5a38','#3f4250';W,GH,DH='#e6e2da','#a9a6a0','#33251c'
# second row
for a in((676,250,.74,B2,GH,SKIN[1],2,True,None,None),(542,244,.82,K2,DH,SKIN[0],1,False,None,None,True),(392,240,.9,B,W,SKIN[1],0,False,W,None),(216,236,1.0,K2,GH,SKIN[0],2,False,None,GH)):man(*a,arm=False,tilt=r.choice((-3,1,4)))
# front row, the nearest at the left
F=[(858,382,.74,B,DH,SKIN[2],1,False,None,None,True),(742,384,.82,K,GH,SKIN[0],2,True,None,GH),(612,386,.92,K2,W,SKIN[1],1,True,None,None),(466,390,1.03,B,DH,SKIN[2],2,False,None,DH,True),(302,396,1.15,B,GH,SKIN[0],1,True,GH,None),(116,406,1.28,K,W,SKIN[1],0,False,None,None)]
for i,a in enumerate(F):man(*a,tilt=(-3,3,-2,2,4,1)[i])
# notes in the air
for x,y,s,c in((744,158,.9,'#8a3a28'),(20,232,1.2,'#2f5f8a'),(478,152,.9,'#8a3a28'),(96,196,.9,'#8a3a28')):G(x,y,s);E(0,0,9,7,c);L('M8 -1V-34L26 -28',c,4.4);Z()
# table: new wine, bread, cheese, olives, roasted chestnuts
i='tb';A(f'<defs>{grad(i,(0,"#b5743f"),(1,"#8a5230"))}</defs>');P('M0 772H900V900H0Z',f'url(#{i})');R(0,766,900,10,'#d9995c');[L(f'M0 {y}Q300 {y-4} 900 {y+2}','#6f3f22',2,'opacity=".5"') for y in(806,842,880)]
def cone(x,y,s=1):G(x,y,s);P('M-34 -56L34 -60L6 4Z','#f3ead2');P('M-34 -56L-10 -57L6 4Z','#cfc3a4');[nut(a,b,1.05,q) for a,b,q in((-22,-60,-20),(-4,-66,10),(16,-64,30),(6,-78,-10),(-12,-76,25),(26,-60,0))];Z()
jug(74,874,1.35);glass(150,868,.95,'#a5304a');bread(262,860,1.05);cone(378,880,1.1);[nut(x,y,1.1,q) for x,y,q in((420,880,20),(446,866,-30),(430,846,60))]
plate(530,858,62,'#fffaf0','#1f4fbf');G(530,846,1);P('M-38 0V-20Q-36 -34 0 -34Q38 -34 38 -20V0Q36 12 0 12Q-36 12 -38 0Z','#e8b84a');E(0,-20,38,13,'#f7dc8a');P('M0 -20L38 -14V4Q30 10 20 11Z','#fff3c4');Z()
glass(622,872,.95,'#a5304a');E(700,862,44,17,'#8a4428');E(700,857,38,12,'#5a2c1a');[C(700+r.uniform(-28,28),853+r.uniform(-6,5),6.4,r.choice(('#5a6a35','#7a8a3f','#3a2a3a'))) for _ in range(20)];glass(776,884,.95,'#a5304a')
[leaf(x,y,1.5,c,q,'maple') for x,y,c,q in((206,886,'#c9553a',30),(592,888,'#e0a83a',-20),(16,884,'#d9822b',10))]
