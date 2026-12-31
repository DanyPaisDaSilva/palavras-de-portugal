start('night',24,520);GR='night'
stars(46,300);moon(700,96,44)
for x,y,s in((160,110,.7),(500,70,.5),(840,210,.5)):pc(x,y,s,'#4a5aa0','#38488c')
pc(60,250,.6,'#4a5aa0','#38488c');pc(330,50,.45,'#4a5aa0','#38488c');[L(f'M{x} {y}q-40 14 -70 40','#cfe0ff',3) for x,y in((330,110),)]
P('M790 60l4 10 11 1 -8 7 3 11 -10 -6 -10 6 3 -11 -8 -7 11 -1Z','#ffe9a8');P('M850 130l5 13 14 1 -11 9 4 14 -12 -8 -12 8 4 -14 -11 -9 14 -1Z','#fff');P('M200 200l4 10 11 1 -8 7 3 11 -10 -6 -10 6 3 -11 -8 -7 11 -1Z','#ffe9a8')
# old cathedral, like a fortress, lit from below
W=('#d9b06a','#a97f42','#efd090')
def sk(x,w,h):R(x,520-h,w,h,'#26306a');[R(x+8+i*18,520-h+12+j*26,9,13,'#ffd76a' if random.random()<.5 else '#3a4688') for i in range(int((w-10)//18)) for j in range(int((h-14)//26))];P(f'M{x-5} {520-h}L{x+w/2} {520-h-22}L{x+w+5} {520-h}Z','#1c2456')
ground(515,'#4a4a78','#4a4260');
for x,w,h in((-10,90,210),(76,70,170),(760,80,190),(834,80,230)):sk(x,w,h)
# old cathedral: plain fortress front with merlons, twin windows, deep window over a deep doorway (from photos)
mas(170,540,560,340,W,.08,170);smerl(164,202,736,202,W,17,14)
R(164,200,572,7,W[2])
for x in(170,700):R(x-14,216,52,324,W[0]);R(x-14,216,16,324,W[1]);R(x-18,210,60,8,W[2])
R(318,176,264,364,W[0]);R(318,176,26,364,W[1]);R(556,176,26,364,W[2],'opacity=".6"');bricks(350,184,200,340,60,W[1],.45);R(312,172,276,8,W[2]);smerl(314,172,586,172,W,9,14)
def deep(cx,y,r0,foot,cs,hole):
    for i,c in enumerate(cs):r=r0-i*11;P(f'M{cx-r} {foot}V{y}A{r} {r} 0 0 1 {cx+r} {y}V{foot}Z',c)
    r=r0-len(cs)*11;P(f'M{cx-r} {foot}V{y}A{r} {r} 0 0 1 {cx+r} {y}V{foot}Z',hole)
    [(R(cx+s*(r0-6-i*11)-3,y,6,foot-y,W[2]),R(cx+s*(r0-6-i*11)-5,y-5,10,7,W[2])) for s in(-1,1) for i in range(len(cs)-1)]
deep(450,256,78,340,(W[1],W[2],W[1],W[2]),'#ffcf6a');L('M450 226V340M422 262H478','#a5702c',3)
R(362,340,176,8,W[2]);[P(f'M{366+i*18} 348h10v8q-5 7 -10 0Z',W[1]) for i in range(10)]
deep(450,436,92,540,(W[1],W[2],W[1],W[2],W[1]),'#5a2f1c');R(449,404,3,136,'#3a1c10');[C(426+i*16,430+j*24,2.6,'#e5a823') for i in range(4) for j in range(5)]
for x in(232,640):[(R(x+d-3,262,16,56,W[2]),round_arch(x+d,264,10,52,'#ffcf6a')) for d in(0,18)]
for x in(262,628):round_arch(x-5,390,12,44,'#4a3a4a')
# steps
for i in range(7):y=540+i*20;R(110-i*16,y,680+i*32,20,('#c9a868','#b8965a')[i%2]);R(110-i*16,y,680+i*32,5,'#ecd49c')
ground(680,'#7a6a78','#4a4260')
for k in range(8):
    y=694+k*27
    for i in range(-1,18):P(f'M{i*56+(k%2)*28} {y}h50q4 0 4 6v10h-58v-10q0 -6 4 -6Z',pick(['#8a7a86','#94848e','#7d6d7c']))
lamp(96,640,1.5,'#1b1b2a');lamp(812,640,1.5,'#1b1b2a')
for x in(96,812):C(x,640-216,70,'#ffe9a0','opacity=".25"');C(x,640-216,40,'#ffe9a0','opacity=".3"')
# students in black capes
def stu(x,y,h,hair,skin,arms=None,f=1):
    person(x,y,h,'#1b1b24','#1b1b24',hair,skin,arms=arms,f=f);G(x,y,h/150,f);P('M-13 -120Q-38 -112 -36 -30Q-34 -4 -26 -4L-14 -60Z','#0f0f16');P('M13 -120Q38 -112 36 -30Q34 -4 26 -4L14 -60Z','#24242e');P('M-6 -119L0 -96L6 -119Z','#fff');P('M-2 -114h4l3 22l-5 6l-5 -6Z','#0f0f16');Z()
def git(x,y,s,f=1,pt=True):
    G(x,y,s,f,-24);L('M20 0H104','#4a2a18',9)
    if pt:P('M-46 0Q-46 -34 -10 -34Q18 -32 30 0Q18 32 -10 34Q-46 34 -46 0Z','#e0a04a');P('M-46 0Q-46 -34 -10 -34Q-30 -16 -28 0T-10 34Q-46 34 -46 0Z','#b87a2c');P('M102 -8Q130 -22 128 2Q126 20 102 8Z','#5a3420');[L(f'M108 0L{124+3*math.cos(a):.0f} {14*math.sin(a):.0f}','#e5c06a',1.8) for a in(-1,-.5,0,.5,1)]
    else:P('M-52 0Q-52 -30 -28 -30Q-14 -30 -8 -20Q4 -26 18 -20Q28 -10 28 0Q28 10 18 20Q4 26 -8 20Q-14 30 -28 30Q-52 30 -52 0Z','#c9803a');P('M-52 0Q-52 -30 -28 -30Q-40 -14 -38 0T-28 30Q-52 30 -52 0Z','#98582a');R(100,-7,22,14,'#4a2a18','rx="2"')
    C(2,0,8,'#3a2014');L('M-34 -3H100M-34 3H100','#f6e6b8',1.4);R(-38,-10,5,20,'#4a2a18');Z()
stu(170,820,220,'#3a2418',SKIN[0]);stu(730,820,216,'#b06a2c',SKIN[1]);stu(300,860,236,'#2b2320',SKIN[1],arms=[(HOLD,None),('M18 -110Q44 -104 40 -86',None)]);git(300,726,1.05)
stu(600,860,232,'#4a3426',SKIN[0],arms=[(HOLD,None),('M18 -110Q44 -104 40 -86',None)]);git(596,730,1.05,1,False)
stu(450,880,250,'#5a3a22',SKIN[0],arms=[('M-18 -110Q-44 -108 -44 -128',None),('M18 -110Q40 -100 30 -80',None)]);G(450,880,250/150);E(0,-128,3.4,3.6,'#7a2a22');Z()
# listener at the window and flowers
for x,y in((110,880),(820,886)):bush(x,y,34,'#235a40','#2f7a4a','#4a9a5a');daisies(x-30,x+30,y-34,y,9,('#fff','#f58ac2'))
for x,y,s in((230,560,.8),(560,120,.0001),(380,640,.9),(650,600,.8)):L(f'M{x} {y}v-26l16 -6v26',"#ffd76a",4*max(s,.1)) if s>.1 else None;(E(x-5,y,7,5,'#ffd76a'),E(x+11,y-6,7,5,'#ffd76a')) if s>.1 else None
cat(836,700,.9,'#2b2b38','#16161e',-1)
