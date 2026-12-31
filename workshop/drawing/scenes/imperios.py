start('blue',136,480)
GR='grass';SK=2
sun(780,100,42);skyfill(0,150,skip=(5,),seed=9);birds((190,190,1.2),(230,214,1));bunting(0,250,300,200,30,11);bunting(600,200,900,250,30,11)
P('M0 480V350Q160 300 320 340T640 350T900 330V480Z','#7fb06a');[L(f'M{x} {y}q80 -14 170 0','#4a7f45',4) for x,y in((20,380),(180,400),(560,380),(700,400),(60,430),(640,440))];[cow(x,y,.32,'#1f1a1a',f,False,'#fff') for x,y,f in((90,410,1),(230,430,-1),(700,420,1),(820,440,-1))]
R(0,470,900,100,'#8fbf5a');house(-30,560,170,110,'#fff','#d5623f',n=3,rows=1,band='#5a5a60',fr='#5a5a60');house(770,560,170,110,'#ffe7b5','#d5623f',n=3,rows=1,band='#5a5a60',fr='#5a5a60')
# the "imperio": a tiny bright chapel, three arched windows, stairs, curly top with the crown and the dove (like the ones on Terceira)
Y=('#f7c93a','#d9a01f','#ffe28a');R_='#d9281c';BL='#2c5fb8';W='#fffdf6'
G(450,600,1);P('M-176 0V-240H176V0Z',Y[0]);P('M-176 0V-240H-140V0Z',Y[1]);[R(x-14,-240,28,240,R_) or R(x-14,-240,8,240,'#a81c12') for x in(-170,-60,60,170)];[(R(x-20,-256,40,18,W),R(x-20,-12,40,14,W),P(f'M{x-14} -256L{x} -286L{x+14} -256Z',W),C(x,-290,8,BL)) for x in(-170,-60,60,170)]
R(-190,-252,380,13,W)
P('M-160 -252Q-140 -262 -130 -290Q-100 -282 -86 -316Q-60 -312 -50 -340Q-20 -346 0 -380Q20 -346 50 -340Q60 -312 86 -316Q100 -282 130 -290Q140 -262 160 -252Z',Y[2]);L('M-160 -252Q-140 -262 -130 -290Q-100 -282 -86 -316Q-60 -312 -50 -340Q-20 -346 0 -380Q20 -346 50 -340Q60 -312 86 -316Q100 -282 130 -290Q140 -262 160 -252',R_,8)
C(0,-306,30,W);C(0,-306,26,BL);P('M-16 -296H16L18 -314L9 -306L0 -320L-9 -306L-18 -314Z','#f4d03a');[C(a,b,3,'#fff') for a,b in((-18,-316),(0,-322),(18,-316))];[(C(x,-268,9,c),C(x,-268,4,W)) for x,c in((-110,BL),(-76,R_),(76,R_),(110,BL))]
# crown with the white dove on the very top
P('M-26 -380H26L32 -412L14 -400L0 -424L-14 -400L-32 -412Z','#f4d03a');[C(a,b,5,'#fff6c9') for a,b in((-32,-414),(0,-428),(32,-414))];P('M0 -446Q-24 -474 -52 -462Q-36 -450 -26 -442Q-12 -430 0 -436Q12 -430 26 -442Q36 -450 52 -462Q24 -474 0 -446Z','#fff');C(0,-446,7,'#fff');P('M-3 -452L0 -462L3 -452Z','#f4b41a')
for x in(-115,115):round_arch(x-34,-190,68,130,W);round_arch(x-26,-180,52,112,BL);[L(f'M{x+a} -170V-70',W,3) for a in(-9,9)];[L(f'M{x-26} {b}H{x+26}',W,3) for b in(-140,-105)];R(x-40,-60,80,8,W);[C(x-28+i*14,-54,9,pick([R_,'#e2618a','#8a5ad0','#fff'])) for i in range(5)]
round_arch(-44,-206,88,206,W);round_arch(-35,-194,70,194,'#7a1f1c');R(-24,-70,48,40,W);P('M-14 -72H14L18 -98L8 -90L0 -108L-8 -90L-18 -98Z','#e8edf0');C(0,-112,4,'#fff');[C(a,-150+abs(a)*.4,7,c) for a,c in((-24,'#fff'),(-12,'#e2618a'),(0,'#fff'),(12,'#e2618a'),(24,'#fff'))];L('M-18 -30V-60M18 -30V-60','#f4b41a',4)
Z()
GP('M0 900V560H270L250 600H650L630 560H900V900Z','#a5cf5a','#5f9f3a');steps(450,600,250,40,4);GP('M330 640H570L720 900H180Z','#e8d5ae','#cdb588')
# procession: little empress with a silver crown, red flag with the dove, people with baskets of bread
def crown(x,y,s):G(x,y,s);P('M-18 0H18L22 -22L10 -12L0 -28L-10 -12L-22 -22Z','#dfe8ee');P('M-18 0H18V5H-18Z','#aab8c2');[C(a,b,3.6,'#fff') for a,b in((-22,-24),(0,-31),(22,-24))];Z()
person(450,850,170,'#fff','#fff','#6b3f22',SKIN[0],skirt=True,long=True,arms=[(HOLD,None),(HOLDR,None)]);crown(450,692,1.2);P('M410 850Q450 830 490 850L520 890H380Z','#d9281c');[C(396+i*18,884,4,'#f4d03a') for i in range(7)]
person(330,860,210,'#2b2b33','#2b2b33','#4a3426',SKIN[1],arms=[(FW,None),(HIP,None)]);L('M392 736V520','#c9a05a',6);C(392,516,8,'#f4d03a');P('M388 530Q330 520 262 540V640Q330 620 388 632Z','#d9281c');P('M325 566q-20 -12 -36 -2q10 8 18 10q-8 8 -10 18l16 -8l12 14l12 -14l16 8q-2 -10 -10 -18q8 -2 18 -10q-16 -10 -36 2Z','#fff');L('M264 542V638','#f4d03a',5)
def cesto(x,y,s):G(x,y,s);P('M-40 -12H40L30 24H-30Z','#c98a4a');[L(f'M{-34+i*11} -10l2 32','#a5662a',2) for i in range(7)];[(C(a,b,14,'#d9954a'),L(f'M{a-7} {b-4}q7 -6 14 0','#f4d9a8',3)) for a,b in((-24,-18),(0,-24),(24,-18))];Z()
person(580,860,200,'#8a5ad0','#fff','#c98a4a',SKIN[0],skirt=True,arms=[('M-18 -110Q-34 -150 -22 -186',None),(HIP,None)]);cesto(580,680,.95);person(690,870,200,'#1b8a4b','#5a4a40','#b9b4ad',SKIN[1],arms=[(HOLD,None),(HOLDR,None)],hat='wide');crown(690,756,1);person(790,866,130,'#e2618a','#fff','#4a3426',SKIN[2],skirt=True,arms=[(UP,None)])
person(210,874,180,'#fff','#d9281c','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],scarf='#d9281c');G(210,790,.8);E(0,0,40,9,'#fff');P('M-30 -2Q0 -40 30 -2Z','#a5482c');Z();dog(100,880,1);daisies(20,170,700,800,18,('#5a7fe0','#a5b8f5','#fff'),7);daisies(760,890,690,770,16,('#5a7fe0','#a5b8f5','#fff'),7);cat(860,890,.9)
