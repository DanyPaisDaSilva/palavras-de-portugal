start('day',73,400)
GR='grass';SK=2
sun(450,90,40);skyfill(0,150,skip=(2,3),seed=1);birds((330,190,1.1),(560,200,1))
ridge(330,14,'#a9bf8a',3);R(0,340,900,90,'#d9c46a')
for y,s,n in((352,.34,16),(376,.5,11),(410,.7,8)):
    for i in range(n):oak(900*(i+.5)/n+rnd(-10,10),y,s,i%2==0)
ground(410,'#dcc85a','#b59a3c')
for y in(430,480,540,620,720,820):tufts(0,900,y,y+40,30,('#a5882c','#ecd97a','#8f9a3a'))
def ck(x,y,s,n):oak(x,y,s,True);G(x+1*s,y-24*s,s);P('M-3 -7h6v14h-6Z','none');A(f'<text x="0" y="6" font-family="Arial" font-weight="700" font-size="16" fill="#fff" text-anchor="middle">{n}</text>');Z()
ck(150,600,1.9,'6');ck(740,590,1.9,'8');ck(450,520,1.2,'5')
# men taking off the cork with axes, ladder, stacks of cork
person(260,650,160,'#fff','#4a5a6a','#4a3426',SKIN[1],arms=[('M-18 -110Q-46 -118 -58 -132',None),('M18 -110Q-20 -120 -50 -116',None)],hat='straw');G(196,506,1,1,-30);R(-3,-6,6,70,'#8d5a36');P('M-20 -12Q0 -20 20 -12L16 6H-16Z','#c9d2d8');Z()
G(812,560,1);L('M-26 60L-6 -120M14 60L24 -120','#a5703f',7);[L(f'M{-22+i*3.2} {40-i*26}L{16+i*1.6} {40-i*26}','#a5703f',5) for i in range(6)];Z();person(820,560,140,'#d9362b','#5a4a40','#2b2b33',SKIN[2],arms=[('M-18 -110Q-34 -120 -44 -116',None)],hat='cap')
def cork(x,y,n,m):
    for j in range(m):
        for i in range(n-j):a=x+i*46+j*23;b=y-j*17;P(f'M{a} {b}q22 -14 46 0v-12q-24 -14 -46 0Z','#b5703f');P(f'M{a} {b-12}q22 -14 46 0l-4 -4q-20 -11 -38 0Z','#e0a56c');P(f'M{a} {b}v-12l4 -4v12Z','#8a4a26')
cork(470,700,6,5)
# mule with cork on its back, black pigs eating acorns
horse(420,820,1.15,'#8d7a68','#5a4a3c',1);G(420,820,1.15);[P(f'M{-44+j*4} {-88-j*15}q34 -16 70 0v-13q-36 -16 -70 0Z','#b5703f') for j in range(4)];[P(f'M{-44+j*4} {-101-j*15}q34 -16 70 0l-5 -4q-30 -13 -60 0Z','#e0a56c') for j in range(4)];L('M-20 -90V-46','#5a3d2c',4);Z()
person(560,840,170,'#2c7fd0','#5a4a40','#b9b4ad',SKIN[1],arms=[('M-18 -110Q-30 -100 -36 -112',None),(HIPR,None)],hat='wide',vest='#4a3a30')
def pig(x,y,s,f=1):
    G(x,y,s,f);E(0,0,50,6,'#000','opacity=".18"');[R(a,-18,9,18,'#2b2428') for a in(-30,-16,14,26)];P('M-42 -22Q-46 -52 -8 -54Q30 -54 40 -34Q40 -14 0 -14Q-36 -12 -42 -22Z','#3a3036');P('M28 -46Q46 -46 56 -28L62 -22L56 -14Q40 -12 30 -20Z','#3a3036');E(60,-19,5,6,'#6b5a60');P('M34 -48L46 -56L46 -40Z','#2b2428');C(46,-32,2,'#fff');L('M-42 -34Q-54 -40 -50 -48T-42 -46','#3a3036',4);P('M-30 -48Q0 -56 24 -48Q0 -50 -30 -48Z','#fff','opacity=".18"');Z()
pig(130,760,1.25);pig(240,810,1.2,-1);pig(90,860,1.35);pig(720,790,1.2,-1);pig(820,850,1.35)
for x,y in((190,770),(170,850),(300,850),(660,820),(700,868),(760,880),(40,790)):E(x,y,6,9,'#a5703f');P(f'M{x-7} {y-4}Q{x} {y-14} {x+7} {y-4}Z','#6b4a2c')
stand(640,470,.9,1,long=True);rock(320,640,24);daisies(480,640,870,894,12)
