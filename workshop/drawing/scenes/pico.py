start('blue',134,470)
GR='grass';SK=2
sun(130,100,42);skyfill(0,150,skip=(0,2,3),seed=2);birds((700,190,1.2),(740,214,1),(220,220,1))
# the highest mountain of Portugal with its little tip, snow and ring of cloud
P('M60 500Q250 400 340 240Q390 150 430 130L446 92L466 128Q520 160 570 240Q680 410 900 480V500Z','#5a7fa0');P('M446 92L466 128Q520 160 570 240Q680 410 900 480V500H520Q540 300 446 92Z','#46688a');P('M374 184Q400 142 430 130L446 92L466 128Q500 146 528 178Q500 176 490 200Q470 178 452 206Q436 184 418 204Q400 180 374 184Z','#fff')
pc(300,320,.9);pc(620,340,1);pc(460,360,.7)
P('M0 500V440Q200 400 400 430T900 420V500Z','#5a9a55');town(lambda x:452,520,780,460,486,14,wall=['#fff'],roof='#d5623f',w0=20,w1=30,h0=16,h1=24)
# red windmill
G(150,490,1);P('M-34 0L-24 -90H24L34 0Z','#d9281c');P('M-34 0L-24 -90H-6L-10 0Z','#a81c12');P('M-32 -90L0 -128L32 -90Z','#d9281c');P('M-32 -90L0 -128L-8 -90Z','#a81c12');R(-8,-28,16,28,'#fff');R(-7,-70,14,16,'#fff');
for a in range(4):A(f'<g transform="translate(6 -98) rotate({22+a*90})">');L('M0 0V-84','#5a3a28',4);P('M2 -80H26V-22H2Z','#fff');[L(f'M2 {-80+i*14}H26','#8d5a36',2) for i in range(5)];Z()
C(6,-98,6,'#5a3a28');Z()
# black lava walls making little pens for the vines (from photos of the World Heritage vineyards)
GP('M0 900V496Q200 480 450 490T900 480V720Q700 760 620 900Z','#6f7a45','#5a5f3a')
LV=['#3a3836','#4a4744','#2b2928','#5a5653']
def lw(x0,y0,x1,y1,r):
    d=math.hypot(x1-x0,y1-y0);n=max(2,int(d/(r*1.25)))
    for i in range(n+1):
        t=i/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t
        for j in range(3):P(f'M{x-r+rnd(-2,2):.0f} {y-j*r*.95:.0f}q{r*.2:.0f} {-r*1.1:.0f} {r:.0f} {-r*1.1:.0f}q{r*.9:.0f} 0 {r:.0f} {r*1.1:.0f}Z',pick(LV))
def vine(x,y,s):[C(x+a*s,y+b*s,r*s,c) for a,b,r,c in((-24,-14,18,'#4a8f3a'),(4,-24,22,'#6fae45'),(28,-12,18,'#4a8f3a'),(0,-8,16,'#8fc95a'))];[C(x+a*s,y+b*s,5*s,c) for a,b,c in((-14,-4,'#cfd05a'),(-8,2,'#b5b83a'),(-20,3,'#cfd05a'),(18,0,'#cfd05a'),(12,5,'#b5b83a'),(24,6,'#cfd05a'))]
rows=[(530,.5),(590,.72),(670,1),(772,1.35),(890,1.7)]
for k,(y,s) in enumerate(rows):
    lim=900 if k<3 else (700 if k==3 else 600);w=130*s;n=int(lim/w)+1;off=(k%2)*w*.5
    for i in range(-1,n+1):
        x=i*w+off
        if x<lim-w*.3:vine(x+w*.5,y-6*s,s)
    lw(-20,y+16*s,lim,y+16*s,9*s)
    if k<4:
        for i in range(n+1):
            x=i*w+off
            if x<lim:lw(x,y+16*s,x-6,y+16*s+(rows[k+1][0]-y)*.8,8*s)
# sea in front on the right with a sperm whale, boat with wine barrels
P('M900 720Q760 730 700 790T620 900H900Z','#2f8fc0');P('M900 720Q760 730 700 790T620 900','none','stroke="#fff" stroke-width="7"');ripples(760,890,10,x0=720,x1=880)
G(800,860,1);P('M-74 6Q-78 -34 -30 -40Q30 -44 60 -14L84 -34L96 -28L82 -4L62 6Z','#4a6078');P('M-74 6Q-60 -8 -40 -2T62 6Z','#8fa8ba');C(-46,-10,3,'#fff');L('M-40 -42q-10 -20 -24 -22M-40 -42q4 -24 16 -28','#d5eef8',5);E(6,8,96,8,'#e4f7fb');Z()
person(250,850,170,'#fff','#5a4a40','#4a3426',SKIN[1],arms=[(FW,None),(HIP,None)],hat='straw');G(306,776,1);P('M-26 -10H26L18 20H-18Z','#c98a4a');[C(-16+i*8,-14-(i%2)*6,7,'#cfd05a') for i in range(5)];Z();person(470,770,130,'#e2618a','#5a4a40','#c98a4a',SKIN[0],skirt=True,arms=[(UP,None),(HOLDR,None)],hat='straw')
