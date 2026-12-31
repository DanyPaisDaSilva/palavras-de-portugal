start('dusk',12,420)
sun(450,250,40,'#ffeeb0');pc(150,96,.6);pc(690,70,.7);balloon(400,86,1);balloon(540,120,.7,('#1b8a4b','#fff','#d9362b'));birds((290,60,1.1),(620,140,1))
def st(x,w,h,c,s,n=2,sh=None):house(x,452,w,h,c,n=n,rows=3,door=1,sh=sh)
house(-40,470,170,300,'#ffe7b5',n=2,rows=3,door=2,sh='#2f7a52');house(130,452,110,220,'#fff',n=2,rows=3,door=1,band='#2c6fd0');house(240,436,84,160,'#f7c9b0',n=2,rows=2,door=2);house(324,424,62,110,'#dfeaf2',n=2,rows=2)
house(772,470,170,310,'#f9d0b4',n=2,rows=3,door=1,sh='#2c5fb8');house(660,452,112,230,'#fff6e2',n=2,rows=3,door=2,band='#f4b41a');house(578,436,82,164,'#dfeaf2',n=2,rows=2,door=1);house(514,424,64,112,'#fff',n=2,rows=2)
bunting(120,190,780,200,34,20);bunting(100,120,470,250,20,12);bunting(800,120,440,256,20,12);bunting(238,300,662,300,18,16)
P('M330 420H570L900 640V900H0V640Z','#8f8a94');P('M330 420H570L590 432H310Z','#a5a0aa');P('M0 600L330 424L300 424L0 560Z','#d9cfc0');P('M900 600L570 424L600 424L900 560Z','#d9cfc0')
# crowd on both sides
for i in range(24):
    t=i/24;y=470+t*130;x=250-t*250+rnd(-14,14);h=60+t*60
    person(x,y,h,pick(['#d9362b','#2c7fd0','#f4b41a','#1b8a4b','#8a5ad0','#e2618a','#fff']),pick(['#2d3340','#5a4a40','#3b4f8f']),pick(['#4a3426','#2b2b33','#c98a4a','#b9b4ad']),pick(SKIN),arms=[(UP,None)] if i%3==0 else None,hat=pick([None,None,'cap','straw']))
    person(900-x,y+3,h,pick(['#d9362b','#2c7fd0','#f4b41a','#1b8a4b','#8a5ad0','#e2618a','#fff']),pick(['#2d3340','#5a4a40','#3b4f8f']),pick(['#4a3426','#2b2b33','#c98a4a','#b9b4ad']),pick(SKIN),arms=[(UPR,None)] if i%3==1 else None,hat=pick([None,None,'cap','straw']))
# float with a giant sun face
G(450,600,1.02);E(0,6,190,20,'#000','opacity=".2"');R(-170,-70,340,70,'#8a5ad0','rx="10"');[C(-150+i*30,-36,11,['#f4b41a','#fff','#e2618a'][i%3]) for i in range(11)];R(-178,-80,356,14,'#f4b41a','rx="7"');R(-170,-8,340,14,'#5a3590')
for i in range(16):a=i*6.283/16;P(f'M{96*math.cos(a-.17):.0f} {-176+96*math.sin(a-.17):.0f}L{138*math.cos(a):.0f} {-176+138*math.sin(a):.0f}L{96*math.cos(a+.17):.0f} {-176+96*math.sin(a+.17):.0f}Z','#f07a1c' if i%2 else '#d9362b')
C(0,-176,98,'#f4b41a');C(0,-176,84,'#ffd23f');C(-30,-194,11,'#2b2320');C(30,-194,11,'#2b2320');C(-27,-198,4,'#fff');C(33,-198,4,'#fff');P('M-44 -160Q0 -110 44 -160Q0 -140 -44 -160Z','#a8261c');C(-52,-164,12,'#f58a5a');C(52,-164,12,'#f58a5a');L('M-42 -214Q-30 -224 -18 -214M18 -214Q30 -224 42 -214','#8a4a12',5)
Z()
def samba(x,y,h,c,c2,skin,f=1):
    G(x,y,h/150,f);
    for i in range(9):a=-2.75+i*.29;P(f'M0 -146Q{40*math.cos(a)-8:.0f} {-146+50*math.sin(a):.0f} {66*math.cos(a):.0f} {-146+78*math.sin(a):.0f}Q{46*math.cos(a)+12:.0f} {-146+44*math.sin(a):.0f} 0 -146Z',c if i%2 else c2);C(64*math.cos(a),-146+75*math.sin(a),4,'#fff')
    Z()
    person(x,y,h,c,c,'#3a2418',skin,skirt=True,long=True,arms=[('M-18 -110Q-44 -112 -50 -140',skin),('M18 -110Q44 -112 50 -140',skin)],f=f)
    G(x,y,h/150,f);P('M-15 -146Q0 -166 15 -146L12 -140H-12Z','#f4b41a');C(0,-151,4,'#d9362b')
    for j in range(3):
        for i in range(5+j):C((i-(4+j)/2)*10,-58+j*17,4.6,c2)
    L('M-16 -92Q0 -82 16 -92','#f4b41a',4);Z()
samba(300,730,190,'#2c9fd0','#fff',SKIN[2]);samba(600,730,190,'#1b8a4b','#ffd23f',SKIN[1],-1);samba(450,790,220,'#e2418a','#ffd23f',SKIN[2])
# drummer and jester
person(140,800,200,'#fff','#d9362b','#2b2b33',SKIN[1],arms=[(HOLD,None),(HOLDR,None)],hat='straw');G(140,690,1.1);R(-34,-14,68,48,'#2c7fd0');E(0,34,34,10,'#1f5a9c');E(0,-14,34,10,'#fff6e2');[L(f'M{-30+i*12} -10L{-24+i*12} 34','#f4b41a',2.4) for i in range(6)];Z()
person(760,800,200,'#f4b41a','#8a5ad0','#2b2b33',SKIN[0],arms=[('M-18 -110Q-46 -110 -54 -136',None),('M18 -110Q46 -110 54 -136',None)]);G(760,800,200/150);P('M0 -114H22Q24 -88 20 -68H0Z','#8a5ad0');P('M-16 -142Q-40 -176 -44 -140Q-30 -156 -14 -136ZM16 -142Q40 -176 44 -140Q30 -156 14 -136ZM-10 -148Q0 -190 10 -148Z','#d9362b');[C(a,b,4.6,'#f4b41a') for a,b in((-44,-138),(44,-138),(0,-176))];[C(-14+i*7,-117,4.4,'#fff') for i in range(5)];Z()
G(760,800,1);[C(70+18*math.cos(a),-200+18*math.sin(a),5,'#fff') for a in()];Z()
for _ in range(150):x,y=rnd(0,900),rnd(210,900);A(f'<rect x="{x:.0f}" y="{y:.0f}" width="9" height="6" fill="{pick(["#d9362b","#f4b41a","#2c7fd0","#1b8a4b","#e2618a","#fff","#8a5ad0"])}" transform="rotate({rnd(0,180):.0f} {x:.0f} {y:.0f})"/>')
G(300,880,1.2);P('M-60 0Q-10 -40 50 -20L66 -50Q80 -10 40 10Z','#f4b41a');P('M-60 0Q-10 -40 50 -20L40 10Z','#d9362b','opacity=".5"');Z();person(60,890,120,'#d9362b','#2c7fd0','#4a3426',SKIN[0],arms=[(UPR,None)],hat='green');person(620,896,112,'#8a5ad0','#f4b41a','#c98a4a',SKIN[1],skirt=True,arms=[(UP,None)]);dog(850,890,.8);
for x,y,c in((190,860,'#e2618a'),(480,866,'#2c9fd0'),(720,870,'#1b8a4b')):L(f'M{x-50} {y}q12 -26 25 0t25 0t25 0t25 0',c,6)
