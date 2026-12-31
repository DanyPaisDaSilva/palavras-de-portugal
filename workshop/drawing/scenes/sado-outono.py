# from the photo: two bottlenose dolphins of the Sado side by side, swimming to the left, seen from a boat; dark grey-brown shining backs, short thick beak, round forehead, one with the tail out of the water, spray and foam; green-blue ripples. Autumn: grey-blue water, low light through clouds, few boats, visitors in jackets and woollen hats
skyf('mist',461,300);GR='sea';SK=2;FALL=False
[P(d,'#fff3cf','opacity=".32"') for d in('M250 70L130 230H230Z','M262 70L250 230H340Z','M270 70L370 230H470Z')]
lowsun(262,58,36);pc(120,74,.74,'#fdf8f0','#b9bcc9');pc(352,92,.6,'#fdf8f0','#b9bcc9');pc(520,52,.8,'#fdf8f0','#b9bcc9');pc(700,90,.5,'#fdf8f0','#b9bcc9');pc(826,48,.72,'#fdf8f0','#b9bcc9');gull(620,130,.9,-1);birds((430,136,1.1),(466,158,.9),(32,140,1),(74,120,.8));vee(862,122,1.05,7)
# Arrabida with autumn patches, Setubal's fort hill and houses, the sandspit
P('M0 256V178Q70 132 160 150T330 176Q430 186 520 226L600 256Z','#8d9ba5');P('M0 262V214Q120 176 230 196T430 236L520 262Z','#6f8468')
r=random.Random(4)
for _ in range(110):x=r.uniform(0,470);t=204+max(0,(x-160))*.13;y=r.uniform(t+4,252);bush(x,max(y,t+6),r.uniform(5,9),*r.choice((('#4a6a45','#64845a','#8fa86a'),('#5a7348','#768f55','#a5b56a'),('#a5662f','#cf8a3c','#ecb866'),('#8f4a2f','#b8633a','#dd8f55'))))
random.seed(8);town(lambda x:234+6*math.sin(x/30),30,330,246,262,14,wall=['#fff','#fbeed8','#f8dccb','#e9eef2'],roof='#cf5f42',w0=20,w1=30,h0=18,h1=27)
R(560,250,340,14,'#eadab0')
with evergreen():[pine(x,254,rnd(.24,.36)) for x in range(606,900,27)]
i='sd';A(f'<defs>{grad(i,(0,"#b9d0d0"),(.18,"#5f9aa5"),(.55,"#2c6f83"),(1,"#17506a"))}</defs>');R(0,260,900,640,f'url(#{i})')
[E(262+a,y,w,3.4,'#fff0c6','opacity=".75"') for a,y,w in((0,272,70),(-8,288,50),(12,304,64),(-4,322,40),(10,342,48))]
# ripples as in the photo: broad soft lens shapes, light and dark
for _ in range(210):
    y=280+640*r.random();q=.35+(y-260)/420;x=r.uniform(-40,900);w=r.uniform(40,86)*q;c,op=r.choice((('#8fc4c8',.55),('#1b4d63',.42),('#d3e8e8',.5),('#3f8799',.6),('#174a60',.4)));P(f'M{x:.0f} {y:.0f}Q{x+w*.35:.0f} {y-9*q:.1f} {x+w:.0f} {y-2*q:.1f}Q{x+w*.5:.0f} {y+3*q:.1f} {x:.0f} {y:.0f}Z',c,f'opacity="{op}"')
# ---- boat with visitors, on the right behind the dolphins
E(664,430,236,13,'#cfe4e4','opacity=".6"');G(664,424,1.02)
R(-54,-146,190,10,'#2c5f8a','rx="3"');[R(x,-138,5,90,'#e8edf0') for x in(-48,8,66,126)];R(80,-104,50,58,'#fff');R(88,-98,34,26,'#8fc4d8')
for x,c,h,nk,hc,hr in((-150,'#c9452f','wool','#fff6e2','#e0a83a','#8a5a2c'),(-104,'#2f6a8f','flat','#e0a83a',None,'#b9b4ad'),(-60,'#e0a83a','wool','#3f7a52','#c9452f','#4a3426'),(-14,'#7a4a8f',None,'#f3e2c0',None,'#8a5a2c'),(30,'#3f7a52','wool','#c9452f','#fff6e2','#2b2320')):
    k={'hatc':hc} if hc else {};bust(x,-34,74 if x!=-60 else 60,c,'#2d3340',hr,pick(SKIN),neck=nk,hat=h,arms=[(UP,None),(HOLDR,None)] if x in(-150,-60) else None,**k)
bust(104,-34,72,'#f3efe6','#2d3340','#4a3426',SKIN[1],hat='cap')
P('M-214 -52Q-60 -34 190 -46L176 0Q0 16 -160 4Q-196 -14 -214 -52Z','#fdfbf5');P('M-214 -52Q-60 -34 190 -46L187 -36Q-60 -22 -208 -40Z','#2c5f8a');P('M-186 -16Q-100 -2 180 -14L176 0Q0 16 -160 4Q-176 -4 -186 -16Z','#c9452f');[C(x,-22,5,'#8fc4d8') for x in(-120,-80,-40,0,40,80)];L('M-206 -54V-78M-206 -78L-160 -62','#8a97a5',3);Z()
# old fishing boat near the shore, sail far away
rowboat(120,356,.92,'#2f7a5a','#f4d03a',1,True);E(120,364,66,6,'#cfe4e4','opacity=".6"');sail(392,344,.44,'#fff6e2','#7a3f2c')
# ---- the two dolphins, in the coordinates of the photo
A('<defs>'+grad('dk',(0,'#6f7480'),(.28,'#9aa0a8'),(.55,'#5f636e'),(1,'#3d424d'))+grad('dk2',(0,'#646a76'),(.3,'#8f959e'),(.6,'#555b67'),(1,'#36505c'))+'</defs>')
def foam(x,y,w,h,n,seed,cs=('#fff','#eaf5f5','#d3e9ea')):
    q=random.Random(seed)
    for _ in range(n):C(x+q.uniform(-w,w),y+q.uniform(-h,h),q.uniform(2,7.5),q.choice(cs))
A('<g transform="translate(-128 352) scale(1.04)">')
# far one: whole back out, tail bent up at the right
E(640,262,330,20,'#16465a','opacity=".5"')
P('M806 196Q850 182 878 164Q904 150 950 156Q938 168 914 178Q930 190 944 208Q910 206 890 196Q872 220 830 240Z','#565c68');P('M878 164Q904 150 950 156Q924 162 900 178Q880 190 862 206Q864 184 878 164Z','#7f8590')
P('M384 232Q388 216 424 214Q426 196 452 182Q500 166 590 176Q700 186 830 196L864 216Q830 252 720 262Q560 268 470 246Q400 262 384 232Z','url(#dk)')
P('M424 214Q426 196 452 182Q500 166 590 176Q700 186 830 196Q700 200 600 190Q500 180 460 196Q436 206 424 214Z','#b3b8be','opacity=".8"')
P('M384 232Q392 246 430 244Q470 240 510 252Q560 264 640 264Q540 276 468 252Q400 266 384 232Z','#c9ced2');L('M388 230Q420 236 448 230Q462 226 470 232','#2f333d',2.6);C(476,220,4.4,'#1d2028');C(475,218.500,1.4,'#fff')
P('M640 180Q664 132 716 116Q704 150 716 188Z','#4a505c');P('M640 180Q664 132 716 116Q684 142 664 182Z','#7f8590');[C(r.uniform(560,820),r.uniform(188,236),r.uniform(1.6,4),'#fff','opacity=".85"') for _ in range(46)]
L('M452 182q10 -6 18 -2','#2f333d',2)
# near one: beak out in front, white water running over its head, body just under the surface
P('M250 330Q300 306 380 326Q520 346 640 344Q760 330 830 344Q900 366 960 352Q900 400 780 408Q700 440 560 420Q420 420 340 386Z','#3f6f7f');P('M560 336L604 268Q616 300 660 346Z','#4a505c');P('M560 336L604 268Q592 306 596 344Z','#7f8590')
P('M194 340Q196 324 222 328Q242 334 250 332Q262 316 292 314Q330 314 352 334Q450 346 560 340Q660 336 760 350Q700 392 560 392Q420 398 340 382Q290 372 250 356Q206 354 194 340Z','url(#dk2)')
P('M250 332Q262 316 292 314Q330 314 352 334Q450 346 560 340Q660 336 740 346Q600 352 470 354Q370 352 330 338Q290 324 250 332Z','#aeb4bb','opacity=".75"');P('M194 340Q206 354 250 356Q290 372 330 380Q300 384 262 366Q206 366 194 340Z','#d6dadc');L('M198 340Q226 346 252 344Q266 340 274 346','#2f333d',2.6);C(288,342,4.6,'#1d2028');C(287,340.500,1.5,'#fff');P('M400 384Q420 420 470 448Q490 460 500 466Q486 430 460 390Z','#35586a')
P('M430 350Q560 372 700 366Q800 360 880 372Q800 400 660 404Q520 404 430 372Z','#4f93a0','opacity=".65"')
[L(f'M{x} {y}q{w*.5} -8 {w} 0t{w} 0','#e6f4f4',4,'opacity=".85"') for x,y,w in((430,372,46),(560,386,52),(700,376,54),(520,404,40),(640,412,46),(800,392,44))]
Z()
A('<g transform="translate(-128 352) scale(1.04)">');foam(382,250,26,14,26,3);foam(500,262,70,8,34,4);foam(640,270,90,7,30,5);foam(400,326,54,13,44,6);foam(222,362,30,9,20,7);foam(330,392,60,8,22,8);foam(770,190,34,10,18,9);foam(880,232,46,10,24,10)
q=random.Random(21)
for _ in range(120):a=q.uniform(-1.0,1.0);d=q.random();C(690+a*170*d,190-d*150*(1-abs(a)*.4),q.uniform(1.4,4.2)*(1.2-d*.5),'#fff',f'opacity="{.95-d*.35:.2f}"')
Z()
# a mother with her calf far off, cormorant and gulls, fish and jellyfish down in the clear water
for x,y,s in((250,470,.62),(314,484,.42)):G(x,y,s,-1);P('M-70 8Q-40 -26 10 -24Q50 -20 78 8Z','#646a76');P('M-16 -22Q-26 -48 -46 -52Q-36 -36 -36 -18Z','#4a505c');P('M-70 8Q-40 -26 10 -24Q-30 -14 -52 8Z','#8f959e');E(0,9,92,8,'#e6f4f4','opacity=".85"');Z()
gull(66,470,.98);gull(846,474,.72,-1);G(60,610,1);P('M-38 4Q-30 -12 0 -10Q22 -10 30 2Q20 12 -10 12Q-32 12 -38 4Z','#2f3340');L('M22 -2Q36 -10 32 -32','#2f3340',8);C(34,-36,6.5,'#2f3340');P('M39 -40L60 -36L39 -33Z','#e0b04a');C(36,-38,1.6,'#fff');E(0,12,46,4,'#cfe4e4','opacity=".6"');Z()
fish(150,852,1.0,'#a5bcc4','#5f8296');fish(236,880,.8,'#a5bcc4','#5f8296');fish(80,882,.7,'#a5bcc4','#5f8296')
def med(x,y,s,c='#e9c9d6'):G(x,y,s);P('M-30 0Q-30 -34 0 -34Q30 -34 30 0Q20 -6 10 0Q0 -6 -10 0Q-20 -6 -30 0Z',c,'opacity=".85"');[L(f'M{a} 0q{b} 14 0 26t0 22',c,3.4,'opacity=".7"') for a,b in((-18,6),(-6,-6),(6,6),(18,-6))];P('M-20 -10Q-18 -26 0 -28Q-10 -18 -12 -8Z','#fff','opacity=".6"');Z()
med(420,858,.95);med(556,874,.7,'#f3dfc0');fish(700,872,1.05,'#c9b48a','#8f7a55',-1);fish(800,846,.85,'#c9b48a','#8f7a55',-1);fish(860,884,.7,'#c9b48a','#8f7a55',-1)
