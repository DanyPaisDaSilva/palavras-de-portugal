start('blue',104,430)
GR='sea';SK=2
sun(130,100,42);skyfill(0,150,skip=(0,),seed=7);birds((600,200,1.1),(640,226,.9));pc(300,220,.6)
sea(360,900,'#7fcfe6','#1f78b0',60)
# dark layered cliffs (from photos of the west coast), grass on top
def cliff(d,top,c=('#8a6a5a','#6b4f44','#a98a74')):
    i=f'c{len(o)}';P(d,c[0]);A(f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">')
    for _ in range(70):x,y=rnd(0,900),rnd(300,900);L(f'M{x} {y}l{rnd(50,120)} {rnd(-70,-30)}',pick([c[1],c[2],'#7a5c4e']),rnd(5,14))
    Z();P(top,'#8fb04a')
cliff('M620 900Q600 760 640 660T660 480Q680 400 720 380L900 350V900Z','M700 392Q720 372 760 366L900 342V372L760 392Q720 398 690 420Z')
cliff('M0 900V430L90 420Q170 420 190 460T230 580Q230 660 290 720T330 900Z','M0 416L96 404Q180 404 200 450Q180 436 90 438L0 446Z')
# white lighthouse building low with red-topped tower on the cliff (Cabo Sardao)
G(810,352,1);R(-70,-40,130,42,'#fffdf6');R(-70,-6,130,8,'#2c6fd0');P('M-78 -38L-60 -58H50L68 -38Z','#d5623f');[win(-56+i*26,-30,13,16) for i in range(5)];R(-20,-110,34,76,'#fffdf6');R(-20,-110,11,76,'#ddd3c0');R(-26,-116,46,8,'#d9362b');R(-15,-140,24,26,'#a9dcf0');[L(f'M{-15+i*8} -140v26','#d9362b',2.4) for i in range(4)];P('M-20 -138Q-3 -168 14 -138Z','#d9362b');L('M-3 -152v-14','#d9362b',3);Z()
# rock pillars with stork nests
def stack(x,y,w,h):
    d=f'M{x-w} {y}Q{x-w*.7} {y-h*.6} {x-w*.35} {y-h}H{x+w*.35}Q{x+w*.8} {y-h*.5} {x+w} {y}Z';i=f'c{len(o)}';P(d,'#8a6a5a');A(f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">');[L(f'M{x-w+rnd(0,w)} {y-rnd(0,h)}l{w*1.1} {-w*.7}',pick(['#6b4f44','#a98a74','#7a5c4e']),rnd(5,12)) for _ in range(int(h/12))];Z();E(x,y+4,w*1.25,12,'#e8f8fb')
def nest(x,y,s,n=2):
    if n>1:[stand(x+a*s,y-16*s,.95*s,f,long=True) for a,f in((-14,1),(24,-1))]
    else:stand(x,y-16*s,.95*s,1,long=True)
    E(x,y-6*s,52*s,15*s,'#7a5a3a');[L(f'M{x+rnd(-54,30)*s:.0f} {y-rnd(-2,16)*s:.0f}l{rnd(18,40)*s:.0f} {rnd(-8,8)*s:.0f}',pick(['#a5805a','#5a3f28','#c9a878']),3*s) for _ in range(22)]
    if n>2:[(C(x+a*s,y-20*s,7*s,'#fff'),P(f'M{x+(a+5)*s} {y-22*s}l{12*s} {-6*s}l{-10*s} {9*s}Z','#2b2b33')) for a in(-34,-2,40)]
stack(470,800,92,330);nest(470,470,1.45,3);stack(330,620,46,150);nest(330,470,.85);stack(570,600,40,130);nest(570,470,.75,1);stack(400,890,46,90)
nest(110,412,1.05);nest(690,400,.01,1);nest(780,560,.95,2)
# flying storks
def fly(x,y,s,f=1):G(x,y,s,f);P('M-6 0Q-34 -34 -92 -30L-80 -20L-86 -10L-70 -8Q-40 4 -14 14Z','#fff');P('M-92 -30L-80 -20L-86 -10L-70 -8Q-52 -2 -40 2Q-52 -22 -92 -30Z','#2b2b33');P('M10 0Q40 -44 96 -44L86 -32L92 -22L76 -18Q46 -4 20 12Z','#fff');P('M96 -44L86 -32L92 -22L76 -18Q58 -10 46 -4Q56 -32 96 -44Z','#2b2b33');E(4,8,34,11,'#fff');L('M34 6L66 2','#fff',7);C(68,1,7,'#fff');P('M74 -2L100 2L74 5Z','#d9442b');C(70,-1,1.7,'#111');L('M-28 10L-64 18','#d9442b',4);Z()
fly(420,210,1);fly(690,120,.85,-1);fly(330,320,.6);fly(600,330,.5,-1);[bush(x,y,r,'#5a7a35','#7f9f45','#b5c05a') for x,y,r in((60,560,26),(110,590,20),(200,640,18),(30,700,24),(760,470,22),(850,640,28),(700,700,20),(880,480,20),(820,740,22),(690,800,18))];stand(150,520,.7);stand(56,650,.8,-1);gull(130,700,.9);gull(830,560,.8,-1)
# waves around the rocks, dolphin, boats, flowers on the near cliff
[P(f'M{x-w} {y}Q{x-w*.5} {y-16} {x} {y-4}T{x+w} {y}Q{x} {y+12} {x-w} {y}Z','#fff','opacity=".9"') for x,y,w in((330,700,60),(620,720,50),(560,880,80),(350,820,40),(250,640,30),(640,820,40))]
sail(260,420,.4);rowboat(540,400,.35,'#d9362b','#fff');
daisies(0,110,425,440,14,('#e2618a','#f4b41a','#fff'));daisies(740,890,372,384,14,('#e2618a','#f4b41a','#fff'))
P('M0 900V800Q90 770 180 810T290 900Z','#7fa544');P('M0 900V830Q90 800 170 836T240 900Z','#6a9438');daisies(10,190,826,892,26,('#e2418a','#ffa5cc','#f4b41a'),6);person(90,880,140,'#2c7fd0','#e8dcc0','#4a3426',SKIN[1],arms=[(UPR,None)],hat='cap');R(112,770,28,12,'#2b2b33')
P('M900 900V790Q820 770 740 820T660 900Z','#7fa544');daisies(730,890,830,892,20,('#e2418a','#ffa5cc','#f4b41a'),6);person(800,884,130,'#d9362b','#fff','#c98a4a',SKIN[0],skirt=True,arms=[(UP,None)],hat='straw');rabbit(866,880,1)
