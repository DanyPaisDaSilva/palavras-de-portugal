start('blue',205,240)
GR='grass';SK=2
sun(560,80,38);pc(180,60,.6);pc(780,70,.6);birds((330,120,1.1),(370,142,.9),(660,130,1));gull(420,60,.9)
# steep dark mountains squeezing the valley (from photos)
P('M0 420V170L90 110L200 170L300 130L420 230L520 170L640 110L760 160L900 100V420Z','#8fa58f')
P('M0 560V230L120 190L210 260L330 300L440 420L520 560Z','#6f7f55');P('M900 560V180L790 210L690 290L610 390L520 470L500 560Z','#7a7f5f');random.seed(3)
for _ in range(80):
    x=rnd(0,440);y=230+x*.42+rnd(10,190);P(f'M{x} {y}l{rnd(8,20)} {rnd(-34,-14)}l{rnd(10,24)} {rnd(20,44)}l{rnd(-30,-10)} {rnd(6,20)}Z',pick(['#8a8470','#5f6a48','#a59d85','#4f5f3f','#75805a']))
    x=rnd(520,900);y=210+(900-x)*.62+rnd(10,190);P(f'M{x} {y}l{rnd(8,20)} {rnd(-34,-14)}l{rnd(10,24)} {rnd(20,44)}l{rnd(-30,-10)} {rnd(6,20)}Z',pick(['#a59d85','#6b7053','#8a8470','#5f6a48','#b5ac94']))
R(0,400,900,500,'#7f9a4a');P('M400 540Q470 420 520 440T560 540Z','#8fa58f');GP('M0 900V520Q160 470 300 520T560 500T900 520V900Z','#9cb855','#5f8a3f')
[pine(x,y,s) for x,y,s in((40,440,.6),(90,470,.7),(170,480,.6),(830,440,.7),(880,470,.8),(760,480,.6))]
# terraces, winding road coming down
for y in(560,600,640):L(f'M600 {y}Q740 {y-26} 900 {y+6}','#8f8573',8);L(f'M600 {y-6}Q740 {y-32} 900 {y}','#c9c06a',8)
L('M120 300Q240 330 180 380T60 440Q0 480 120 500T260 540','#d9c9a0',13);L('M120 300Q240 330 180 380T60 440Q0 480 120 500T260 540','#b5a272',2)
# little village of schist houses with roofs of slate slabs, wooden stairs, vines and flowers
S=('#8f7f6c','#5f5243','#b5a48e');SL=['#4f5862','#66707b','#434b54','#7a848f']
def hs(x,y,w,h,f=1,st=False):
    R(x,y-h,w,h,S[0]);bricks(x+3,y-h+4,w-6,h-6,int(w*h/170),S[1]);bricks(x+3,y-h+4,w-6,h-6,int(w*h/400),S[2])
    top=y-h;P(f'M{x-12} {top+8}L{x+w*.2} {top-w*.3}H{x+w*.8}L{x+w+12} {top+8}Z',SL[0]);random.seed(int(x+y))
    for j in range(5):
        yy=top+8-(j+1)*(w*.3+8)/5;a0=x-12+(w*.2+12)*(j)/5;a1=x+w+12-(w*.2+12)*j/5;n=max(4,int((a1-a0)/20));[P(f'M{a0+i*(a1-a0)/n:.0f} {yy+(w*.3+8)/5:.0f}h{(a1-a0)/n-1.5:.0f}l{-2} {-(w*.3+8)/5:.0f}h{-(a1-a0)/n+5:.0f}Z',pick(SL)) for i in range(n)]
    round_arch(x+w*.14,y-46,w*.2,46,'#5a3420');win(x+w*.5,y-h+16,22,26,'#c9803a','#ffe09a');win(x+w*.76,y-h+16,20,26,'#c9803a','#ffe09a')
    if st:[R(x+w+i*9,y-h*.5+i*h*.5/7,12,h*.5/7+2,S[2]) for i in range(7)];L(f'M{x+w} {y-h*.5-26}L{x+w+66} {y-30}','#8d5a36',5)
hs(330,540,90,64);hs(450,530,84,60);hs(250,580,96,70);hs(560,570,100,72);hs(390,610,120,84);hs(150,650,140,100);hs(560,680,150,108,st=True);hs(330,730,170,118,st=True)
hs(20,790,170,126)
P('M200 900Q260 800 320 740L520 744Q640 760 700 700L760 720Q700 840 640 900Z','#c2b49a');[rock(x,y,r,pick(['#a59d8a','#8f8573'])) for x,y,r in((250,850,14),(330,800,12),(560,800,14),(640,760,12),(480,860,16),(400,780,10),(600,860,14))]
[C(x+rnd(-26,26),y+rnd(-24,24),rnd(6,12),pick(['#d9187a','#f04a9c','#8a5ad0','#3a8a45','#5a9a4b'])) for x,y in((212,740),(530,690),(724,664),(34,700)) for _ in range(16)];pot(520,756,.8,('#d9281c','#ff8a7a'));pot(196,800,.9,('#f4b41a','#fff'))
# goats, old couple, cat on the steps, beehives, bread oven smoke
L('M400 584v-20','#5f5243',12);[C(400+i*8,552-i*15,9+i*3,'#fff','opacity=".7"') for i in range(4)];goat(780,790,1.4,-1);goat(850,840,1.5);goat(720,870,1.2,-1,'#efe6d6')
person(270,884,150,'#2b2b33','#5a4a40','#b9b4ad',SKIN[1],arms=[(HOLD,None),(UPR,None)],hat='wide',vest='#6b4a30');person(340,888,144,'#8a5ad0','#2b2b33','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(UPR,None)],scarf='#2b2b33',apron='#fff');person(560,880,150,'#d9362b','#2c5fb8','#4a3426',SKIN[1],arms=[(UP,None),(HIP,None)],hat='cap');cat(450,884,.9);[ (R(x,840,36,34,c),R(x-4,832,44,10,'#8d5a36'),R(x+12,862,12,6,'#2b2b33')) for x,c in((40,'#f4b41a'),(90,'#8fd3f0'),(140,'#fff'))];dog(650,890,.8);daisies(10,190,880,896,12);daisies(700,890,884,896,10,('#8a5ad0','#fff'))
