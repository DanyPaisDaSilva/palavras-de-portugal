start('dusk',103,440)
GR='floor';SK=2
sun(450,250,50,'#fff4c6','#ffe9a0');pc(150,70,.7);pc(700,90,.8);birds((330,120,1.2),(370,146,1),(560,70,1));bunting(0,150,450,130,36,14);bunting(450,130,900,150,36,14)
ridge(350,10,'#b9a56a',3);[oak(x,366,rnd(.35,.5)) for x in range(280,640,50)];R(0,372,900,70,'#c9b56a')
house(-30,470,190,170,'#fffdf6','#d0613c',n=3,rows=2,band='#2c6fd0',door=1);house(150,460,130,120,'#fffdf6','#d0613c',n=2,rows=1,band='#e8b53a',door=0);house(740,470,190,170,'#fffdf6','#d0613c',n=3,rows=2,band='#2c6fd0',door=1);house(620,460,130,120,'#fffdf6','#d0613c',n=2,rows=1,band='#e8b53a',door=1)
R(196,300,28,50,'#fffdf6');R(192,294,36,8,'#e8b53a');R(806,250,30,56,'#fffdf6');R(802,244,38,8,'#2c6fd0');stand(820,244,.65,-1,long=True)
R(0,466,900,434,'#d9cbb0');ground(466,'#e6dcc6','#cdbf9f')
q=472;h=9
while q<900:                                     # plain village cobbles, not the waves of Lisbon
    x=-rnd(0,30);w=h*2.3
    while x<900:l=w*rnd(.8,1.25);R(x,q,l-3,h-2.5,pick(('#d6c8ab','#c9b996','#e0d5bb','#bfb08f','#d9ccb0')),'rx="3"');x+=l
    q+=h;h*=1.085
# two rows of singers, arm in arm: hats, waistcoats, red neck scarves and sheepskin jackets; singing with open mouths
def sg(x,y,h,k,hat='wide'):
    c=['#fff','#f4ead4','#fffdf6'][k%3];v=['#4a3a30','#2b2b33','#6b4a30','#3a4a3a'][k%4]
    person(x,y,h,c,['#5a4a40','#3a3a44','#6b5a48'][k%3],['#b9b4ad','#4a3426','#2b2b33','#d8d4cc'][k%4],SKIN[k%3],arms=[('M-20 -108Q-38 -86 -12 -84',None),('M20 -108Q38 -86 12 -80',None)],hat=hat,vest=v)
    s=h/150;G(x,y,h/150);P('M-14.200 -151H14.200V-146.500H-14.200Z','#4b4e5c');Z()
    G(x,y,s);P('M-13 -122Q0 -108 13 -122L15 -116Q0 -100 -15 -116Z','#d9281c');P('M-2 -110L-8 -92L4 -96L8 -108Z','#d9281c')
    if k%3==0:[C(a,b,7,'#efe6d2') for a,b in((-19,-112),(-21,-98),(-21,-84),(-20,-70),(19,-112),(21,-98),(21,-84),(20,-70))]
    E(0,-129.5,4.6,5.6,'#5a1a1a');Z()
for i in range(9):sg(74+i*94,660+8*(i%2),196,i+1)
for i in range(8):sg(70+i*108,800+8*(i%2),222,i*2+3)
# the one who starts the song, in front, with a sprig of wheat
person(450,886,236,'#fffdf6','#5a4a40','#b9b4ad',SKIN[1],arms=[(UPR,None),(HIP,None)],hat='wide',vest='#4a3a30');G(450,886,236/150);P('M-14.200 -151H14.200V-146.500H-14.200Z','#4b4e5c');Z();G(450,886,236/150);P('M-13 -122Q0 -108 13 -122L15 -116Q0 -100 -15 -116Z','#d9281c');E(0,-129.5,5,6,'#5a1a1a');[C(a,b,7,'#efe6d2') for a,b in((-19,-112),(-21,-98),(-21,-84),(19,-112),(21,-98),(21,-84))];Z()
for x,y,s in((330,250,1.2),(560,230,1.1),(420,410,1),(150,200,1),(700,200,1.1)):G(x,y,s);E(0,0,8,6,'#5a3a8a');L('M7 -1V-34L24 -28','#5a3a8a',4);Z()
G(90,890,1);R(-34,-46,68,46,'#c98a4a','rx="5"');[L(f'M{-30+i*12} -44V-2','#a5662a',2) for i in range(6)];[(L(f'M{-24+i*7} -44q{-4+i} -26 {-6+i*2} -52','#d9b03a',3),E(-30+i*9,-98,4,11,'#ecc85a')) for i in range(7)];Z()
wine(790,892,.75,'#5a2a2c');glass(840,890,.8);dog(250,892,.8)
