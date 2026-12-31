start('day',43,10)
GR='none'
azulejo(0,0,900,430,60);R(0,430,900,14,'#7a4a2c')
def nat(x,y,s):
    G(x,y,s);E(4,6,54,24,'#000','opacity=".18"');P('M-52 -12Q-50 18 -34 26H34Q50 18 52 -12Z','#d98f3a')
    n_=len(o);A(f'<clipPath id="n{n_}"><path d="M-52 -12Q-50 18 -34 26H34Q50 18 52 -12Z"/></clipPath><g clip-path="url(#n{n_})">')
    for i in range(6):yy=-10+i*6;L(f'M-54 {yy}Q-28 {yy+15} 0 {yy+13}T54 {yy}',('#f0c078','#c47f35','#eab968')[i%3],3)
    [L(f'M{a} {b}q10 4 22 1','#a5622a',1.6,'opacity=".8"') for a,b in((-40,8),(-14,14),(14,10),(-26,18),(8,21))];Z()
    E(0,-13,54,23,'#e8a94e');E(0,-13,54,23,'none','stroke="#c47a2c" stroke-width="3"');E(0,-13,44,17.5,'#ffd23f');E(0,-12,40,15,'#ffdf6a')
    for a,b,w,h in((-16,-16,13,5),(12,-19,11,4),(20,-8,12,5),(-4,-7,10,4),(-26,-7,6,3),(2,-14,5,2.4)):E(a,b,w,h,'#8a4a18','opacity=".85"');E(a+1,b-1,w*.55,h*.5,'#5a2c10','opacity=".7"')
    E(-10,-21,16,3,'#fff','opacity=".35"');Z()
# window to the street with a yellow tram
R(270,40,360,300,'#7a4a2c');A('<clipPath id="w"><rect x="284" y="54" width="332" height="272"/></clipPath><g clip-path="url(#w)">');R(284,54,332,272,'#a9dcf0');cloud(340,90,.4);cloud(560,80,.34)
for x,w,h,c in((280,70,150,'#f9d0b4'),(350,60,130,'#fff'),(540,80,160,'#dfeaf2')):house(x,250,w,h,c,n=2,rows=3)
house(410,250,130,110,'#ffe7b5',n=4,rows=2);R(284,250,332,80,'#c9c2b6');[L(f'M284 {262+i*16}H616','#aaa294',2) for i in range(5)];L('M284 306H616M284 318H616','#5a6068',4)
R(346,190,210,96,'#f4b41a','rx="10"');R(346,238,210,8,'#fff');R(340,178,222,16,'#fff6e2','rx="6"');[R(358+i*39,200,31,34,'#41608a','rx="3"') for i in range(5)];C(362,262,8,'#fff6c9');C(540,262,8,'#fff6c9');[C(x,292,13,'#2b2b33') for x in(390,424,480,514)];L('M450 178L480 120M430 120H640','#2b2b33',3);R(430,250,44,20,'#fff');Z()
R(444,54,10,272,'#7a4a2c');R(258,336,384,16,'#8d5a36');pot(300,338,.8,('#d9362b','#ff8a7a'));pot(600,338,.8,('#e2618a','#fff'))
# lamps and shelf of jars, coffee machine
for x in(130,770):L(f'M{x} 0V60','#2b2b33',4);P(f'M{x-44} 100Q{x-40} 60 {x} 56Q{x+40} 60 {x+44} 100Z','#d9362b');E(x,100,44,8,'#ffe9a0');C(x,106,10,'#fff6c9')
R(20,280,210,12,'#8d5a36')
for x,c in((50,'#8a4a18'),(100,'#f0cf6a'),(150,'#fff6df'),(200,'#5a3420')):R(x-20,226,40,54,'#dff0f5','rx="6" opacity=".95"');R(x-17,240,34,38,c,'rx="4"');R(x-20,218,40,10,'#d9362b','rx="3"')
R(690,250,190,176,'#c9d2d8','rx="10"');R(690,250,190,40,'#d9362b','rx="10"');R(690,274,190,16,'#a8261c');[C(724+i*40,330,13,'#fff') for i in range(4)];[L(f'M{724+i*40} 330l5 -8','#2b2b33',2.4) for i in range(4)];R(710,360,150,8,'#8a929a');[P(f'M{730+i*54} 372h22l-4 18h-14Z','#fff') for i in range(3)];R(700,416,170,10,'#8a929a')
wood(444,'#a5673a','#7a4526')
# three-tier stand of tarts
for y,r,n in((470,96,3),(570,130,4)):
    pass
def tier(x,y,r,k=.34):E(x+4,y+8,r,r*k,'#000','opacity=".18"');E(x,y,r,r*k,'#fff');E(x,y,r*.95,r*k*.93,'none','stroke="#2c5fb8" stroke-width="4"')
R(444,430,12,250,'#d9c9a6');tier(450,680,250);[nat(450+190*math.cos(a),672+58*math.sin(a),.86) for a in sorted([i*6.283/8 for i in range(8)],key=lambda a:math.sin(a))]
tier(450,560,160);[nat(450+108*math.cos(a),552+36*math.sin(a),.76) for a in sorted([.4+i*6.283/6 for i in range(6)],key=lambda a:math.sin(a))];tier(450,462,84);nat(420,456,.6);nat(480,456,.6);nat(450,466,.66)
# coffee, cinnamon, one tart with a bite
plate(150,800,120,'#fff','#2c5fb8');P('M84 740H216Q214 800 178 812H122Q86 800 84 740Z','#fff');P('M84 740H110Q110 796 130 812H122Q86 800 84 740Z','#dfe6ea');E(150,740,66,17,'#fff');E(150,741,57,13,'#5a3018');E(142,739,30,6,'#a5703f');L('M214 752Q250 750 240 780T200 792','#fff',10);[L(f'M{x} 712q-12 -20 0 -38t0 -36','#fff',5,'opacity=".6"') for x in(130,166)]
R(206,812,60,8,'#c9d2d8','rx="4" transform="rotate(-14 206 812)"')
plate(720,810,140,'#fff','#2c5fb8');nat(690,806,1.25);nat(776,816,1.05)
G(480,850,1);P('M-30 0L-24 -70H24L30 0Q0 10 -30 0Z','#dff0f5');P('M-27 -4L-23 -46H23L27 -4Q0 6 -27 -4Z','#a55a24');P('M-26 -70Q0 -104 26 -70Z','#c9d2d8');[C(a,b,2.4,'#5a6068') for a,b in((-8,-80),(0,-86),(8,-80),(0,-77))];Z()
for a,b,r in((330,850,-20),(360,866,8)):G(a,b,1,1,r);R(-50,-7,100,14,'#a5622a','rx="7"');L('M-46 0H46','#7a4018',3);Z()
for _ in range(60):C(rnd(540,900),rnd(730,890),1.8,'#8a4a18')
for _ in range(50):C(rnd(300,620),rnd(760,890),2,'#e8b45a')

# on the table: orange juice, single tarts on little plates, summer flowers
G(78,580,1.1);E(3,0,28,8,'#000','opacity=".2"');P('M-22 -76H22L16 -3Q0 3 -16 -3Z','#e9f3f5','opacity=".9"');P('M-21 -62H21L16 -4Q0 1 -16 -4Z','#f9a23a');E(0,-62,21,5,'#ffc56a');L('M4 -60L22 -104','#d9362b',5);C(20,-74,13,'#f08a1c');C(20,-74,9.5,'#ffe0a8');Z()
plate(212,560,62,'#fff','#2c5fb8');nat(212,552,.74);plate(690,556,62,'#fff','#2c5fb8');nat(690,548,.74)
pot(828,592,1.35,('#f4b41a','#fff'),'#2c5fb8');orange(806,700,27);orange(850,684,23)
