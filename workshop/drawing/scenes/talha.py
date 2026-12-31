start('day',106,10)
GR='floor';IN=1
# old cellar: whitewashed walls, brick arches, beams (from photos of adegas in Vidigueira)
R(0,0,900,900,'#efe2c8');[R(0,y,900,18,'#7a4a2c') for y in(0,)];[R(x,0,18,64,'#8d5a36') for x in range(20,900,96)];R(0,60,900,12,'#6b3f28')
for x in(-10,300,610):
    w=300;P(f'M{x} 560V270A{w/2} {w/2} 0 0 1 {x+w} 270V560Z','#b5623a');[L(f'M{x+w/2+(w/2-26)*math.cos(a):.0f} {270+(w/2-26)*math.sin(a):.0f}L{x+w/2+w/2*math.cos(a):.0f} {270+w/2*math.sin(a):.0f}','#e8c9a0',3) for a in [math.pi+math.pi*i/16 for i in range(17)]];P(f'M{x+26} 560V270A{w/2-26} {w/2-26} 0 0 1 {x+w-26} 270V560Z','#5a4436');P(f'M{x+26} 560V270A{w/2-26} {w/2-26} 0 0 1 {x+w-26} 270V300A{w/2-26} {w/2-40} 0 0 0 {x+26} 310Z','#000','opacity=".18"')
[lantern(x,128,1.1,'#ffd87a') for x in(140,450,760)];[C(x,128,60,'#ffe9a0','opacity=".18"') for x in(140,450,760)]
ground(556,'#c98a5a','#9a5f3a');[L(f'M{450+i*60} 556L{450+i*190} 900','#7f4a2c',2.4,'opacity=".7"') for i in range(-9,10)];q=556;d=14
while q<900:L(f'M0 {q}H900','#7f4a2c',2.4,'opacity=".7"');q+=d;d*=1.36
def talha(x,y,s,c=('#c47a4a','#99562f','#e0a274'),t='',tap=True):
    """the big clay jars where the wine ferments"""
    G(x,y,s);E(6,2,64,14,'#000','opacity=".25"');P('M-34 0Q-104 -90 -92 -170Q-84 -236 -34 -250V-272H34V-250Q84 -236 92 -170Q104 -90 34 0Z',c[0]);P('M-34 0Q-104 -90 -92 -170Q-84 -236 -34 -250V-272H-16V-250Q-52 -220 -56 -160Q-60 -70 -10 0Z',c[1]);P('M40 -230Q78 -210 78 -160Q80 -120 66 -90Q66 -190 40 -230Z',c[2],'opacity=".7"');E(0,-272,42,10,c[2]);E(0,-273,32,7,'#4a2a18');L('M-91 -180Q0 -152 91 -180',c[1],4);L('M-88 -196Q0 -168 88 -196',c[1],3)
    A(f'<text x="6" y="-112" font-family="Georgia,serif" font-weight="700" font-size="40" fill="#fff6df" text-anchor="middle">{t}</text>') if t else None
    if tap:R(-6,-46,12,12,'#6b3f28');L('M0 -40L24 -30','#8d5a36',9);R(12,-44,5,12,'#5a3420')
    Z()
for x,y,s,t in((140,560,1.02,'1889'),(450,548,.96,'1902'),(760,560,1.02,'1876')):talha(x,y,s,('#a5653c','#7d4626','#c98a5c'),t,False)
talha(60,740,1.3,t='XII',tap=False);talha(300,720,1.12,('#cf8652','#a35f36','#ecb184'),'VII');talha(850,740,1.3,('#cf8652','#a35f36','#ecb184'),'IX',False)
# the wine falling from the tap into a clay bowl, the wine maker filling a glass
G(330,730,1);P('M-6 -44Q4 -40 4 0','none','stroke="#8a1f3c" stroke-width="6"');P('M-44 -4H44Q40 40 16 44H-16Q-40 40 -44 -4Z','#a5562c');E(0,-4,44,10,'#e0a274');E(0,-3,36,7,'#8a1f3c');Z()
person(470,800,250,'#fff','#5a4a40','#b9b4ad',SKIN[1],arms=[('M-18 -110Q-50 -96 -62 -78',None),('M18 -110Q44 -110 46 -134',None)],hat='wide',vest='#4a3a30',beard='#d8d4cc');glass(538,610,.8);person(640,800,220,'#1b8a4b','#8a5ad0','#4a3426',SKIN[0],skirt=True,arms=[(UPR,None),(HIP,None)],apron='#fff');glass(690,632,.8)
# table with bread, cheese, olives, sausage and grapes
P('M90 800H560L600 900H50Z','#fffaf0');[L(f'M{130+i*62} 800L{98+i*74} 900','#d9362b',4,'opacity=".6"') for i in range(8)];[L(f'M{88-(y-800)*.4:.0f} {y}H{562+(y-800)*.4:.0f}','#d9362b',4,'opacity=".6"') for y in(826,862)]
bread(170,850,1.2);G(290,870,.8);E(0,0,60,14,'#dfe8ee');P('M-40 -4Q-44 -40 0 -42Q44 -40 40 -4Q0 8 -40 -4Z','#f4d57a');P('M0 -42L30 -36L24 2L0 4Z','#fff3cf');Z();G(400,872,1);P('M-40 -18H40Q36 10 0 12Q-36 10 -40 -18Z','#a5562c');[C(-28+i*11,-20-(i%2)*6,8,('#5a7a35','#2f3a24')[i%2]) for i in range(6)];Z();glass(480,872,1.1);L('M520 880q20 -20 44 0','#8f2a1c',14)
grapes(690,850,1.3);grapes(780,860,1.35,('#8fb03a','#a9c64a','#d3e47a'));cat(860,888,.9);G(730,884,1);Z()
