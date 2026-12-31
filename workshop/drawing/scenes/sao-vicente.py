start('gold',115,470)
GR='sea';SK=2
sun(170,300,54,'#fff8d8','#ffe9a0');pc(130,90,.8,'#fff5e6','#f7cfa8');pc(380,60,.6,'#fff5e6','#f7cfa8');pc(420,190,.6,'#fff5e6','#f7cfa8');pc(820,70,.6,'#fff5e6','#f7cfa8');birds((270,140,1.2),(310,166,1),(60,190,1),(500,120,.9))
sea(400,900,'#e8c08a','#1f6a9a',60,'#fff0d0');[E(170+rnd(-8,8),420+i*22,70-i*3,4,'#fff3c9','opacity=".75"') for i in range(10)]
RC=('#a8825a','#7a5a3c','#cfa878','#8f6c48')
def cliff(d,x0,x1,y0,y1,n):
    i=f'c{len(o)}';P(d,RC[0]);A(f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">')
    for _ in range(n):x,y=rnd(x0,x1),rnd(y0,y1);w,h=rnd(14,34),rnd(50,130);P(f'M{x} {y}L{x+w*.5} {y-h*.2}L{x+w} {y+h*.2}L{x+w*.8} {y+h}L{x+w*.2} {y+h*.9}Z',pick(RC[1:]),'opacity=".8"')
    Z()
# the high cape with the red lighthouse, white houses and stone walls (from photos)
cliff('M340 760Q330 620 360 520Q356 440 400 392L480 372L700 352L900 336V900H620Q600 800 480 790Q420 800 340 760Z',340,900,340,860,130)
P('M396 396Q480 366 700 350L900 332V366L700 384Q500 396 410 420Z','#8fa04f');tufts(420,890,366,384,24,('#6f8a3a','#b5b85a'))
W=('#d9c3a0','#b09670','#efdfc2')
poly([(420,392),(424,346),(560,336),(900,316),(900,352),(700,364),(560,376)],W[0]);pbricks([(420,392),(424,346),(560,336),(900,316),(900,352),(700,364)],W,34,.6)
house(566,350,150,54,'#fffdf6','#d5623f',n=4,rows=1);house(716,342,130,48,'#fffdf6','#d5623f',n=4,rows=1);house(450,352,70,44,'#fffdf6','#d5623f',n=2,rows=1);R(840,300,40,44,'#fffdf6');P('M834 302L860 280L886 302Z','#d5623f');R(853,262,14,24,'#fffdf6')
R(512,196,62,156,'#fffdf6');R(512,196,21,156,'#ddd3c0');[round_arch(536,y,14,26,'#41608a') for y in(230,290)];R(500,184,86,14,'#fffdf6');[R(503+i*11,166,3,18,'#8a8f98') for i in range(8)];R(500,163,86,4,'#8a8f98')
R(518,100,50,84,'#d9281c');R(518,100,16,84,'#a81c12');R(524,112,38,50,'#ffe9a0');[L(f'M{524+i*9.5} 112V162','#a81c12',2.6) for i in range(5)];[L(f'M524 {y}H562','#a81c12',2.6) for y in(128,145)];P('M512 102Q518 60 543 56Q568 60 574 102Z','#d9281c');P('M512 102Q518 60 543 56Q528 70 530 102Z','#a81c12');C(543,52,6,'#d9281c');L('M543 48V26','#4a3a34',3)
P('M518 124L330 84V170Z','#fff3b0','opacity=".5"');P('M566 124L900 90V176Z','#fff3b0','opacity=".5"')
# sea stack, foam, boats and a caravel (it shows the way north)
cliff('M190 640Q196 560 220 520Q240 480 262 520Q290 540 292 600L306 640Z',180,310,480,640,26);[P(f'M{x-w} {y}Q{x-w*.5} {y-18} {x} {y-5}T{x+w} {y}Q{x} {y+13} {x-w} {y}Z','#fff','opacity=".9"') for x,y,w in((250,642,90),(400,770,110),(540,800,90),(640,890,60),(330,720,60))]
def car(x,y,s):
    G(x,y,s);P('M-110 -30Q-96 24 -56 28H60Q104 22 116 -40L84 -34V-14H-70V-34Z','#7a4a2c');P('M-102 -14Q-40 0 10 0T112 -20L108 -8Q60 12 0 12T-98 0Z','#a5703f')
    for a,h,w in((-52,130,58),(16,170,72),(74,110,44)):R(a-3,-h,6,h-12,'#5a3a28');P(f'M{a-w*.6} {-h+16}Q{a} {-h+4} {a+w*.6} {-h+16}Q{a+w*.74} {-h*.55} {a+w*.6} {-h*.32}Q{a} {-h*.42} {a-w*.6} {-h*.32}Q{a-w*.46} {-h*.6} {a-w*.6} {-h+16}Z','#fffaf0')
    G(18,-108,.9);P('M-6 -24H6L4 -6L22 -8V8L4 6L6 24H-6L-4 6L-22 8V-8L-4 -6Z','#d9281c');Z();P('M16 -170l26 7l-26 9Z','#1b8a4b');E(0,30,122,8,'#fff0d0');Z()
car(150,760,1.1);rowboat(420,870,1,'#d9362b','#fff');sail(330,520,.4);sail(60,500,.5,'#d9362b')
# compass rose stone, walkers and fishermen on the cliff on the right
GP('M620 900Q640 760 760 720T900 690V900Z','#9aa850','#6f8a3a');G(790,820,1);C(0,0,62,'#e8dcc0');C(0,0,62,'none','stroke="#b09670" stroke-width="5"');[P(f'M0 0L{10*math.cos(a+.8):.1f} {10*math.sin(a+.8):.1f}L{(52 if i%2==0 else 36)*math.cos(a):.1f} {(52 if i%2==0 else 36)*math.sin(a):.1f}L{10*math.cos(a-.8):.1f} {10*math.sin(a-.8):.1f}Z','#d9362b' if i==6 else ('#2c5fb8' if i%2==0 else '#e8b53a')) for i,a in enumerate([k*.785 for k in range(8)])];C(0,0,6,'#fff');Z()
person(690,860,150,'#1b8a4b','#5a4a40','#4a3426',SKIN[1],arms=[('M-18 -110Q-40 -124 -56 -136',None),(HIP,None)],hat='cap');person(860,740,110,'#e2618a','#fff','#c98a4a',SKIN[0],skirt=True,arms=[(UP,None)],hat='straw');gull(300,420,1);gull(560,620,1.1,-1);stand(248,484,.7);goat(850,600,1);goat(740,560,.9,-1,'#efe6d6');daisies(640,700,870,894,10,('#e2418a','#f4b41a'))
