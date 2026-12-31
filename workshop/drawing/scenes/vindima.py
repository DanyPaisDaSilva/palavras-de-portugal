start('day',173,330)
GR='grass';SK=2
sun(720,96,42);skyfill(0,150,skip=(4,),seed=2);birds((230,190,1.2),(270,214,1),(520,190,1))
ridge(280,30,'#a5b5a0',3);P('M0 420V300Q160 230 330 280T640 270T900 300V420Z','#9aa55a')
for i in range(5):L(f'M0 {318+i*20}Q200 {268+i*24} 420 {300+i*20}T900 {316+i*20}','#6f8a3f',6);[C(x,302+i*21+math.sin(x/90)*14,6,pick(['#8fae45','#c9a03a','#5f8a3a'])) for x in range(0,900,17)]
house(640,300,120,46,'#fffdf6','#d5623f',n=4,rows=1);cyp(630,304,70);cyp(776,304,80)
GP('M0 900V400Q300 370 560 400T900 390V900Z','#b59a62','#8f7340')
# rows of vines with dark bunches, stone posts of schist
def row(y,s,n):
    w=900/n
    for i in range(n):
        x=w*(i+.5);R(x-w*.5-4*s,y-86*s,8*s,92*s,'#6b645a');L(f'M{x-w*.5} {y-70*s}H{x+w*.5}','#8d8579',2);L(f'M{x} {y}Q{x-8*s} {y-30*s} {x+4*s} {y-54*s}','#6b4a34',8*s)
        for _ in range(16):C(x+rnd(-w*.46,w*.46),y-rnd(44,92)*s,rnd(11,18)*s,pick(['#4a8f3a','#6fae45','#8fbf4a','#c9a03a','#d98a3a','#5a9a3f']))
        for a in(-.26,.06,.32):[C(x+a*w+b*s,y+(c-40)*s,6.4*s,pick(['#4a2358','#6a3a7f','#8a55a0'])) for b,c in((-8,0),(0,0),(8,0),(-4,8),(4,8),(0,16))]
row(470,.62,9);row(560,.85,7);row(676,1.15,5)
# pickers: women with scissors and baskets, men with the tall baskets on their backs
def cesta(x,y,s,full=True):
    G(x,y,s);E(0,2,40,7,'#000','opacity=".18"');P('M-34 -34H34L26 2H-26Z','#c98a4a');[L(f'M{-29+i*10} -32l3 32','#a5662a',2) for i in range(7)];L('M-33 -20H33','#a5662a',2);L('M-30 -34Q0 -66 30 -34','#8d5a36',5)
    if full:[C(-26+i*7.4,-37-(i%2)*6-(4 if 1<i<6 else 0),7,pick(['#4a2358','#6a3a7f','#8a55a0'])) for i in range(8)]
    Z()
def tall(x,y,h,c,f=1):
    s=h/165;person(x,y,h,c,'#5a4a40','#4a3426',SKIN[1],arms=[(HIP,None),(HIPR,None)],hat='straw',f=f);G(x,y,s,f);P('M-64 -150H-6L-14 -62H-52Z','#c98a4a');[L(f'M{-60+i*9} -148L{-50+i*6} -64','#a5662a',2) for i in range(6)];[L(f'M-62 {-132+i*22}H-9','#a5662a',2) for i in range(3)];[C(-58+i*8,-153-(i%2)*6,8,pick(['#4a2358','#6a3a7f','#8a55a0'])) for i in range(7)];L('M-8 -150Q14 -136 16 -112','#8d5a36',5);Z()
person(120,700,180,'#e2618a','#2c5fb8','#8a5a2c',SKIN[0],skirt=True,arms=[(UPR,None),(HOLD,None)],scarf='#fff');person(330,690,170,'#fff','#8a5ad0','#4a3426',SKIN[1],skirt=True,arms=[(UP,None),(HOLDR,None)],hat='straw',apron='#d9362b');tall(560,710,190,'#d9362b');tall(700,716,186,'#2c7fd0');person(830,700,176,'#f4b41a','#5a4a40','#b9b4ad',SKIN[1],arms=[(UPR,None),(HIP,None)],hat='wide',vest='#4a3a30')
cesta(210,720,1.1);cesta(420,724,1.05)
# stone tank: treading the grapes with bare feet, accordion player
P('M40 780H640V900H40Z','#a59a8a');bricks(46,790,588,106,36,'#7f7566');R(270,812,140,72,'#d5ccbd');R(276,818,128,60,'#fff');[P(f'M{x} 818h12v12h-12Z','#2c5fb8') for x in range(276,400,24)];[P(f'M{x} 866h12v12h-12Z','#2c5fb8') for x in range(288,404,24)];grapes(340,866,.62)
for x in(130,540):R(x-34,812,68,72,'#b9ad9b');[C(x+a,842+b,8,'#8f8372') for a,b in((-12,0),(0,0),(12,0),(-6,11),(6,11),(0,21))];P(f'M{x-22} 830Q{x} 812 {x+22} 830Q{x} 838 {x-22} 830Z','#8f8372')
wine(214,898,.8,'#5a2a2c');wine(458,898,.8,'#5a2a2c')
R(24,764,632,24,'#c2b8a8');R(48,768,584,14,'#5a2a55');[C(60+i*17,770+(i%2)*4,7,pick(['#6a2f6a','#8a3f7f','#4a2358'])) for i in range(34)]
for i,(c,h) in enumerate((('#fff','straw'),('#2c7fd0',None),('#fff','cap'),('#1b8a4b','straw'),('#fff',None))):bust(120+i*108,772,190,c,hat=h,skin=SKIN[i%3],hair=pick(['#4a3426','#2b2b33','#b9b4ad']),arms=[('M-18 -110Q-34 -106 -46 -110',None),('M18 -110Q34 -106 46 -110',None)])
R(24,764,632,8,'#d5ccbd')
person(760,890,190,'#fff','#2b2b33','#b9b4ad',SKIN[1],arms=[('M-18 -110Q-36 -96 -34 -84',None),('M18 -110Q36 -96 34 -84',None)],hat='wide',vest='#8a1f2c');G(760,890,190/165);P('M-34 -108L-14 -102V-68L-34 -62Z','#c9281c');P('M34 -108L14 -102V-68L34 -62Z','#c9281c');[P(f'M{-14+i*7} -102l3.5 3l3.5 -3v34l-3.5 -3l-3.5 3Z',('#fff','#d9d2c4')[i%2]) for i in range(4)];[C(27,-100+i*8,2,'#fff') for i in range(4)];Z();cesta(860,892,1);dog(690,.1,.01)
