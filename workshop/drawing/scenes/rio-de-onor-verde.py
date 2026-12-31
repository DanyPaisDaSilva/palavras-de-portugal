# July: the old summer picture with green trees and hills
start('blue',185,380)
GR='lake';SK=2
sun(720,96,42);skyfill(0,150,skip=(4,),seed=9);birds((230,170,1.1),(270,194,.9),(560,190,1))
P('M0 420V210Q130 150 280 210T500 330L560 420Z','#6f9a55');P('M900 420V280Q780 230 640 290T480 370V420Z','#8fb860');random.seed(3)
[C(rnd(0,400),rnd(230,350),rnd(18,32),pick(['#4a8f45','#6fae4f','#3f7a42','#86bb58','#5a9a4b'])) for _ in range(60)];[C(rnd(560,900),rnd(320,390),rnd(14,24),pick(['#4f9147','#7fb551','#8fc05a','#3f7f43','#6fa54a'])) for _ in range(40)]
# houses of dark schist with slate roofs and wooden verandas full of flowers, along the river (from photos)
S=('#a08f80','#75675a','#c2b2a2');SL=('#5a6470','#434c56','#75808c')
def hs(x,y,w,h,wall=None,ver=True):
    c=wall or S[0];R(x,y-h,w,h,c);bricks(x+4,y-h+6,w-8,h-10,int(w*h/300),S[1]) if not wall else None
    P(f'M{x-12} {y-h+6}L{x+w*.2} {y-h-40}H{x+w*.86}L{x+w+12} {y-h+6}Z',SL[0]);[L(f'M{x-8+j*8} {y-h-j*11}H{x+w+8-j*4}',SL[1],2) for j in range(4)];R(x+w*.68,y-h-62,16,34,S[1]);R(x+w*.66,y-h-66,24,6,SL[2])
    if ver:
        R(x+w*.06,y-h+18,w*.88,54,'#4a2f22');[R(x+w*.06+4+i*10,y-h+48,5,24,'#a5733a') for i in range(int(w*.88/10))];R(x+w*.03,y-h+70,w*.94,8,'#7a4a2c');R(x+w*.03,y-h+45,w*.94,5,'#7a4a2c');[R(x+w*q,y-h+14,6,58,'#7a4a2c') for q in(.05,.48,.9)];[C(x+w*.1+i*13,y-h+46-(i%2)*4,6,pick(['#d9281c','#ff7a6a','#e2418a','#3a8a45'])) for i in range(int(w*.8/13))]
    R(x+w*.14,y-52,w*.2,52,'#5a3420');win(x+w*.52,y-46,22,26,'#c2b2a2','#41608a')
R(0,440,560,70,'#8fae5a');hs(330,470,110,110,'#d9c4a8');hs(440,464,80,80);hs(200,490,150,150);hs(-30,510,230,190)
R(-10,500,540,40,S[1]);P('M-10 500H540L500 540H-10Z','#8d7f70');bricks(-6,504,510,34,50,'#5a4f44')
# meadow and mill on the other bank, stone bridge with one arch
P('M900 400Q760 392 640 420T560 480L900 560Z','#a5cf5a');
GP('M0 540H500Q560 440 640 420L700 430Q600 500 640 560T900 640V900H0Z','#7fc0d8','#2f7a9f');P('M700 430Q600 500 640 560T900 640V560Q720 520 740 470T900 420V400Q760 400 700 430Z','#9cc85a')
P('M470 470Q560 400 690 436V466Q640 452 610 500H530Q520 470 470 500Z',S[0]);L('M470 470Q560 400 690 436',S[2],8);[L(f'M{540+i*18} {446-i*2}v18',S[1],2) for i in range(6)];person(580,424,56,'#d9362b','#5a4a40',hat='straw')
[rt(x,y,s,cs) for x,y,s,cs in((760,500,.9,('#3f8a43','#63ab4c','#98cf5e')),(850,520,1.1,('#2f7a3f','#4c9c45','#86c052')),(700,.1,.01,('#fff','#fff','#fff')))]
# reflections, ducks, women washing on the stones, children with a paper boat
A('<g opacity=".28">');[P(f'M{x} 548h{w}v{h}h{-w}Z',c) for x,w,h,c in((0,190,150,S[0]),(210,130,110,S[0]),(340,100,80,'#d9c4a8'))];[P(f'M{x} {548+h}h{w}l{-w*.2} 30h{-w*.6}Z',SL[0]) for x,w,h in((0,190,150),(210,130,110),(340,100,80))];Z()
ripples(570,880,40,x0=10,x1=880);duck(420,620,1.1);duck(490,640,1.1,-1);duck(360,660,.8);fish(560,700,.9);fish(250,740,.8,'#f4b41a','#d98a1c',-1)
GP('M900 900V700Q760 690 660 740T500 900Z','#a5cf5a','#5f943a');GP('M0 900V800Q120 780 220 820T330 900Z','#a5cf5a','#5f943a')
[rock(x,y,r,'#b5a898') for x,y,r in((250,840,28),(300,870,24),(520,860,28),(580,810,24),(640,770,22))]
person(100,870,170,'#8a5ad0','#2b2b33','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],scarf='#2b2b33',apron='#fff');G(60,872,1);P('M-28 -28H28L22 6H-22Z','#c98a4a');P('M-24 -30Q-10 -50 4 -36Q18 -48 26 -30Z','#fff');Z()
person(190,884,120,'#d9362b','#2c7fd0','#4a3426',SKIN[1],arms=[(FW,None)]);G(330,800,1);P('M-26 -4H26L16 12H-16Z','#fff');P('M-14 -4L0 -30L14 -4Z','#f4f0e6');L('M-26 -4H26','#d5ccba',2);Z()
cow(740,820,1.15,'#a5672f',1);cow(840,770,.8,'#c98a4a',-1);person(640,880,170,'#1b6a45','#5a4a40','#b9b4ad',SKIN[1],arms=[(UPR,None),(HIP,None)],hat='wide',vest='#4a3a30');L('M682 730L690 880','#8d5a36',6);dog(560,890,.9,'#4a3f3a','#2b2320');sheep(850,884,1.1);daisies(700,890,840,870,12)
