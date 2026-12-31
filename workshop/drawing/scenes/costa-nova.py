start('blue',9,520)
sun(770,104,42);cloud(150,90,.85);cloud(660,80,.6);gull(520,96,1.1,-1);birds((236,150,1.2),(280,176,1),(690,190,1));kite(330,70,.8)
def strp(x,w,h,c,k,vert=True,n=9,gable=True,two=True,c2='#fff'):
    y=640;A(f'<clipPath id="h{x}"><path d="M{x} {y}V{y-h}L{x+w/2} {y-h-w*.42}L{x+w} {y-h}V{y}Z"/></clipPath><g clip-path="url(#h{x})">');R(x,y-h-w*.5,w,h+w*.5,c2)
    if vert:
        s=w/(2*n+1)
        for i in range(n+1):R(x+2*i*s,y-h-w*.5,s,h+w*.5,c)
    else:
        s=15
        for i in range(int((h+w*.5)//s)):
            if i%2==0:R(x,y-i*s-s,w,s,c)
    R(x,y-h-w*.5,w*.08,h+w,'#000','opacity=".12"');Z()
    L(f'M{x-9} {y-h+7}L{x+w/2} {y-h-w*.42}L{x+w+9} {y-h+7}','#fff',11);L(f'M{x-9} {y-h+2}L{x+w/2} {y-h-w*.42-6}L{x+w+9} {y-h+2}',c,4)
    ww=w*.17
    for i in(0,1):
        a=x+w*(.2+.42*i);R(a-6,y-h+18,ww+12,h*.24+10,'#fff');win(a,y-h+24,ww,h*.24,'#fff')
    C(x+w/2,y-h-w*.16,w*.07,'#fff');C(x+w/2,y-h-w*.16,w*.045,'#41608a')
    # balcony
    b=y-h*.46;R(x-6,b,w+12,8,'#fff');R(x-6,b-26,w+12,5,'#fff')
    for i in range(int(w//11)+1):R(x-4+i*(w+4)/int(w//11),b-24,3.4,24,'#fff')
    R(x-6,b+8,w+12,4,'#000','opacity=".18"')
    a=x+w*.14;R(a-6,y-h*.36,w*.22+12,h*.36,'#fff');R(a,y-h*.33,w*.22,h*.33,k);C(a+w*.18,y-h*.16,3,'#f4b41a');R(a+w*.05,y-h*.29,w*.12,h*.1,'#a9dcf0')
    a=x+w*.52;R(a-6,y-h*.34,w*.32+12,h*.24,'#fff');win(a,y-h*.32,w*.32,h*.2,'#fff')
R(0,560,900,90,'#dcd3c0')
strp(-34,150,360,'#2c7fd0','#1f5a9c',True,7);strp(128,158,392,'#d9362b','#a8261c',True,8);strp(298,138,336,'#1b8a4b','#14663a',False);strp(448,160,402,'#f4b41a','#c98a1c',True,8);strp(620,138,346,'#2c5fb8','#1f4486',False);strp(770,160,378,'#d9362b','#a8261c',True,7)
for x in(122,292,442,614,764):R(x-4,540,10,100,'#fff');R(x-4,540,3,100,'#cfd8de')
# pavement in Portuguese stone, fence, flowers, bicycles, people
R(0,640,900,12,'#efe7d6');ground(652,'#f3efe6','#d8cfbd')
for k in range(4):
    y=690+k*58;d=f'M-40 {y}'
    for i in range(12):d+=f'q{24+k*4} {-16-k*4} {48+k*8} 0t{48+k*8} 0'
    L(d,'#5a6068',9+k*2.5)
for x,c in((30,('#d94fa0','#f58ac2')),(300,('#f4b41a','#fff')),(600,('#d9362b','#ff9a8a')),(872,('#8a5ad0','#c3a5ee'))):pot(x,684,1.05,c)
def bike(x,y,s,c):
    G(x,y,s)
    for a in(-44,44):C(a,-30,29,'none','stroke="#2b2b33" stroke-width="5"');C(a,-30,3,'#2b2b33');[L(f'M{a} -30l{27*math.cos(q)} {27*math.sin(q)}','#8a929a',1.2) for q in(0,1.05,2.1,3.14,4.2,5.2)]
    L('M-44 -30L-14 -66H30L-4 -30H-44L-14 -66M-4 -30L-18 -78M44 -30L28 -78L44 -84',c,6);R(-32,-84,28,7,'#4a3426','rx="3"');R(34,-72,30,22,'#c98a4a','rx="3"');bush(49,-74,10,'#2e7a45','#d94fa0','#f58ac2');Z()
bike(196,736,1.1,'#1b8a4b')
person(420,770,168,'#e2618a','#fff','#6b3f22',SKIN[0],skirt=True,arms=[(HOLDR,None)],hat='straw');G(446,664,1);P('M-10 0L0 30L10 0Z','#d9954a');C(0,-6,12,'#ffe3b8');C(3,-18,9,'#e2618a');Z()
person(500,784,112,'#f4b41a','#2c7fd0','#4a3426',SKIN[1],arms=[(UPR,None)]);G(527,668,1);P('M-7 0L0 22L7 0Z','#d9954a');C(0,-5,9,'#fff');Z()
dog(640,800,.95,'#fff','#8a5a36',-1)
person(720,752,160,'#2c7fd0','#e8dcc0','#b9b4ad',SKIN[0],arms=[(HIP,None)],hat='cap')
G(130,850,1);R(-70,-34,150,10,'#2f7a52','rx="3"');R(-70,-56,150,9,'#2f7a52','rx="3"');R(-70,-74,150,9,'#2f7a52','rx="3"');R(-58,-34,7,34,'#1b4a34');R(60,-34,7,34,'#1b4a34');Z();cat(100,816,.62,'#4a4a55','#2f2f38')
stand(330,860,1.3);stand(832,846,1.4,-1)
P('M560 900Q590 852 660 862T760 900Z','#e8d29a');fish(690,882,.0001)
for x,y,c in((590,884,'#f7b8a0'),(640,876,'#fff'),(690,886,'#f4c98a')):P(f'M{x-16} {y+6}Q{x-18} {y-16} {x} {y-18}Q{x+18} {y-16} {x+16} {y+6}Z',c);[L(f'M{x} {y+4}L{x+a} {y-13}','#b5785a',1.8) for a in(-10,-4,4,10)]
