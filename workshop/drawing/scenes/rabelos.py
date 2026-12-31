start('blue',165,330)
GR='lake';SK=2
sun(140,96,42);skyfill(0,150,skip=(0,),seed=3);birds((620,190,1.2),(660,212,1),(330,200,1))
# Porto on the far bank, long red roofs of the wine cellars in Gaia on the right
P('M0 380V230Q130 180 280 220T560 270V380Z','#a59a80');town(lambda x:250+x*.05,-10,560,270,380,24,wall=['#f7c98b','#e88f6a','#fff','#f2dcae','#d96a5a','#7fb0d0'],roof='#c9502f',w0=32,w1=48,h0=34,h1=50)
S=('#c2b196','#968669','#dfd2ba');G(150,250,.62);[ (R(-w/2,-y1,w,y1-y0,S[0]),R(-w/2,-y1,w*.3,y1-y0,S[1]),R(-w/2-5,-y1,w+10,6,S[2])) for w,y0,y1 in((52,0,90),(44,90,150),(36,150,200))];P('M-16 -200Q-18 -222 0 -236Q18 -222 16 -200Z',S[0]);cross(0,-234,.8);[round_arch(-7,-y,14,26,'#4a4038') for y in(76,140,192)];Z()
P('M560 380V290Q700 240 900 220V380Z','#8fa06a')
def cel(x,y,w,t):R(x,y-48,w,48,'#fffdf6');P(f'M{x-8} {y-46}L{x+18} {y-78}H{x+w-18}L{x+w+8} {y-46}Z','#c9502f');[L(f'M{x+i*18} {y-47}L{x+20+i*(w-40)/(w/18):.0f} {y-77}','#a03a20',2) for i in range(int(w/18)+1)];[round_arch(x+12+i*34,y-32,18,32,'#1b5a3a') for i in range(int((w-14)/34))];A(f'<text x="{x+w/2}" y="{y-82}" font-family="Georgia,serif" font-weight="700" font-size="22" fill="#fff" stroke="#8a1f2c" stroke-width="5" paint-order="stroke" text-anchor="middle">{t}</text>') if t else None
cel(620,320,150,'VINHO');cel(780,300,140,'');cel(560,384,170,'');cel(740,384,170,'PORTO')
sea(384,900,'#7fc9e0','#2470a0',56)
SK3=['#5f6f7a','#8a9aa5'];
# rabelo boats: flat bottom, long steering oar at the back with a high platform, barrels, big square sail (from photos)
def rab(x,y,s,f=1,sl='#fff6df',t='',c='#6b3a22',n=5,m='#d9281c'):
    G(x,y,s,f);E(0,34,190,11,'#e4f7fb','opacity=".85"');R(-8,-250,9,246,'#8d5a36')
    if sl:P('M-104 -240H96Q112 -150 88 -64H-92Q-116 -150 -104 -240Z',sl);P('M-104 -240H-60Q-74 -150 -52 -64H-92Q-116 -150 -104 -240Z','#000','opacity=".08"');L('M-112 -240H104','#8d5a36',7);C(-4,-168,32,'none',f'stroke="{m}" stroke-width="7"');[P(f'M-4 -168l{26*math.cos(a):.0f} {26*math.sin(a):.0f}l{-9*math.sin(a):.0f} {9*math.cos(a):.0f}Z',m) for a in(0,1.57,3.14,4.71)]
    P('M-180 -40Q-160 30 -90 34H80Q150 28 190 -62L176 -66Q130 -8 40 -6T-180 -40Z',c);P('M-180 -40Q-100 -8 40 -6T176 -66L190 -62L184 -48Q130 6 40 8T-174 -26Z','#f4b41a');P('M-160 4Q-140 32 -90 34H80Q130 30 160 0Q60 26 -160 4Z','#000','opacity=".2"')
    for i in range(n):a=-122+i*36;E(a,-24,19,18,'#b97a48');E(a,-24,19,18,'none','stroke="#5a3420" stroke-width="3.4"');E(a,-24,11,10,'none','stroke="#8a5230" stroke-width="1.6"');C(a,-24,3,'#5a3420')
    for i in range(n-1):a=-104+i*36;E(a,-54,19,18,'#c98a4a');E(a,-54,19,18,'none','stroke="#5a3420" stroke-width="3.4"');C(a,-54,3,'#5a3420')
    [L(f'M{a} -30V-92','#7a4a2c',6) for a in(92,140)];R(82,-98,70,9,'#a5673a');L('M126 -112L260 34','#8d5a36',8);P('M236 4L274 44L262 54L226 18Z','#a5673a');Z()
    person(x+118*s*f,y-96*s,128*s,'#fff','#2b2b33','#4a3426',SKIN[1],hat='wide',arms=[(FW,None),(FWL,None)],vest='#8a1f2c')
rab(250,560,.82);rab(690,520,.62,-1,'#fff','', '#4a2a1a',4,'#1f5fb8');rab(560,730,1.12,1,'#fff6df','','#5a2f1c',5,'#8a1f2c')
R(-10,830,300,22,'#c98a55');R(-10,852,300,8,'#8a5230');[R(x,856,14,60,'#7a4a2c') for x in(30,130,230)];[L(f'M{x} 830v22','#8a5230',2) for x in range(10,290,28)]
def bar(x,y,s):G(x,y,s);E(2,2,34,7,'#000','opacity=".2"');P('M-28 -70H28Q38 -35 28 0H-28Q-38 -35 -28 -70Z','#b97a48');[L(f'M{-14+i*14} -70Q{-18+i*18} -35 {-14+i*14} 0','#8a5230',2) for i in range(3)];[P(f'M{-31-(1 if j else 0)} {-58+j*38}H{31+(1 if j else 0)}v8H{-31-(1 if j else 0)}Z','#4a4e56') for j in(0,1)];E(0,-70,28,8,'#d9a05f');Z()
bar(40,834,1.05);bar(108,834,1.05);bar(74,768,1.05);person(200,836,170,'#1b6a45','#5a4a40','#b9b4ad',SKIN[1],arms=[(HIP,None),(UPR,None)],hat='cap',apron='#8a5230');cat(262,832,.8);wine(150,832,.6,'#2b2b33')
duck(400,870,1.1);duck(470,886,1.1,-1);gull(420,440,1);fish(800,860,.8);fish(330,890,.7,'#f4b41a','#d98a1c',-1);rowboat(820,640,.8,'#d9281c','#fff',-1);sail(60,.1,.01)
