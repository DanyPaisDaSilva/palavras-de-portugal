"""Building blocks for the pictures. Position (x,y) is the bottom centre of a thing, s its size, unless said otherwise."""
exec(open('/home/claude/drawing/lib.py').read())
rnd=random.uniform;pick=random.choice
SKY={'day':((0,'#3d9bdc'),(.6,'#a9dcf0'),(1,'#ffeec9')),'blue':((0,'#2f86d0'),(.6,'#7cc6ec'),(1,'#d8f1f7')),'dusk':((0,'#5b8fd6'),(.45,'#b9b4e6'),(.75,'#ffc7b0'),(1,'#ffe3b0')),
 'gold':((0,'#6fb0dc'),(.45,'#ffe0a6'),(1,'#ffb877')),'night':((0,'#141c4a'),(.6,'#2c3f86'),(1,'#5a63ae')),'grey':((0,'#7fa3bd'),(.6,'#bcd2dc'),(1,'#eef0e6')),'pink':((0,'#7a78cf'),(.5,'#e79ac0'),(1,'#ffd9a8')),'cold':((0,'#5aa0d8'),(.6,'#bfe0f2'),(1,'#f3f8fb'))}
def start(sky='day',seed=1,h=620,extra=()):
    random.seed(seed);gs=[grad('ks',*SKY[sky])]+[grad(n,*st) for n,*st in extra]
    o[:]=[o[0].replace('</defs>',''.join(gs)+'</defs>')];R(0,0,900,h,'url(#ks)')
def G(x,y,s=1,f=1,r=0,op=None):A(f'<g transform="translate({x:.1f} {y:.1f}) rotate({r}) scale({s*f:.3f} {s:.3f})"'+(f' opacity="{op}"' if op else '')+'>')
def Z():A('</g>')
def sun(x,y,r=46,c='#fff6c9',h='#fff3b0'):
    for k,a in((2.6,.18),(1.95,.28),(1.45,.45)):C(x,y,r*k,h,f'opacity="{a}"')
    C(x,y,r,c)
def moon(x,y,r=40):
    C(x,y,r*1.7,'#fff',' opacity=".12"');C(x,y,r,'#fff6d6');C(x-r*.3,y-r*.2,r*.18,'#ecdcae');C(x+r*.3,y+r*.3,r*.13,'#ecdcae');C(x+r*.1,y-r*.5,r*.1,'#ecdcae')
def stars(n,h=400):
    for _ in range(n):x,y,r=rnd(0,900),rnd(0,h),rnd(1.4,3.4);P(f'M{x} {y-r*2.4}L{x+r*.6} {y-r*.6}L{x+r*2.4} {y}L{x+r*.6} {y+r*.6}L{x} {y+r*2.4}L{x-r*.6} {y+r*.6}L{x-r*2.4} {y}L{x-r*.6} {y-r*.6}Z',pick(['#fff','#ffe9a8','#cfe0ff']))
def pc(x,y,s,c1='#fff',c2='#f3cfd6'):
    G(x,y,s)
    for dx,dy,r in((-90,6,24),(-50,-8,34),(0,-18,42),(52,-4,32),(94,10,20)):C(dx,dy+8,r,c2)
    R(-108,8,216,28,c2,'rx="14"')
    for dx,dy,r in((-90,6,24),(-50,-8,34),(0,-18,42),(52,-4,32),(94,10,20)):C(dx+3,dy,r,c1)
    R(-104,2,212,26,c1,'rx="13"');Z()
def birds(*ps,c='#2b4a6b'):
    for x,y,s in ps:L(f'M{x-16*s} {y-6*s}q{9*s} {-7*s} {16*s} {5*s}q{7*s} {-12*s} {16*s} {-5*s}',c,3.8*s)
def ridge(y,amp,c,seed=0,step=90,to=900,x0=0,x1=900):
    r=random.Random(seed*97+int(y));pts=[(x,y+r.uniform(-amp,amp)) for x in range(int(x0)-step,int(x1)+2*step,step)];d=f'M{pts[0][0]} {pts[0][1]:.0f}'
    for (a,b),(c_,d_) in zip(pts,pts[1:]):m=(a+c_)/2;d+=f'C{m:.0f} {b:.0f} {m:.0f} {d_:.0f} {c_} {d_:.0f}'
    P(d+f'V{to}H{pts[0][0]}Z',c);return lambda x:next((b+(d_-b)*(3*t*t-2*t**3) for (a,b),(c2,d_) in zip(pts,pts[1:]) if a<=x<=c2 for t in[(x-a)/(c2-a)]),y)
def peaks(y,h,c,cd,snow=None,seed=0,n=6,to=900):
    r=random.Random(seed)
    for i in sorted(range(n),key=lambda i:r.random()):
        x=(i+.5)*900/n+r.uniform(-40,40);w=r.uniform(130,210);k=h*r.uniform(.65,1.1);P(f'M{x-w} {to}V{y}L{x-w*.45} {y-k*.55}L{x-w*.3} {y-k*.6}L{x} {y-k}L{x+w*.28} {y-k*.62}L{x+w*.5} {y-k*.45}L{x+w} {y}V{to}Z',c)
        P(f'M{x} {y-k}L{x+w*.28} {y-k*.62}L{x+w*.5} {y-k*.45}L{x+w} {y}H{x+w*.1}L{x+w*.16} {y-k*.35}L{x-w*.05} {y-k*.6}Z',cd)
        if snow:P(f'M{x} {y-k}L{x+w*.2} {y-k*.73}L{x+w*.08} {y-k*.7}L{x} {y-k*.62}L{x-w*.1} {y-k*.72}L{x-w*.2} {y-k*.7}Z',snow)
def forest(y,n,r0=16,r1=30,cs=('#4b8f74','#569c7e','#447f69'),j=26,x0=0,x1=900):
    for _ in range(n):C(rnd(x0,x1),y+rnd(-j,j),rnd(r0,r1),pick(cs))
def ripples(y0,y1,n,c='#e4f7fb',x0=0,x1=900,op=.85):
    for _ in range(n):
        y=rnd(y0,y1);k=.5+(y-y0)/max(1,y1-y0);w=rnd(18,40)*k;x=rnd(x0,x1-w);L(f'M{x:.0f} {y:.0f}q{w/4:.0f} {-5*k:.1f} {w/2:.0f} 0t{w/2:.0f} 0',c,2.2+1.6*k,f'opacity="{op}"')
def sea(y,to=900,a='#8fd3e6',b='#2f86b5',n=60,rc='#e4f7fb'):
    i=f'w{len(o)}';A(f'<defs>{grad(i,(0,a),(1,b))}</defs>');R(0,y,900,to-y,f'url(#{i})');ripples(y+8,to-6,n,rc)
def ground(y,a,b,to=900):
    i=f'g{len(o)}';A(f'<defs>{grad(i,(0,a),(1,b))}</defs>');R(0,y,900,to-y,f'url(#{i})')
def GP(d,a,b):
    i=f'g{len(o)}';A(f'<defs>{grad(i,(0,a),(1,b))}</defs>');P(d,f'url(#{i})')
def tufts(x0,x1,y0,y1,n,cs=('#4a8f3a','#7fb84a')):
    for _ in range(n):x,y=rnd(x0,x1),rnd(y0,y1);c=pick(cs);L(f'M{x:.0f} {y:.0f}q-2 -8 -7 -12M{x:.0f} {y:.0f}v-15M{x:.0f} {y:.0f}q2 -8 7 -12',c,2.6)
def daisies(x0,x1,y0,y1,n,cs=('#fff','#ffd23f','#f58ac2'),r=5):
    for _ in range(n):
        x,y=rnd(x0,x1),rnd(y0,y1);c=pick(cs)
        for a in range(5):C(x+r*.8*math.cos(a*1.257),y+r*.8*math.sin(a*1.257),r*.62,c)
        C(x,y,r*.5,'#f4b41a' if c!='#ffd23f' else '#d9822b')
def stones(x0,x1,y0,y1,n,r0=8,r1=18,cs=('#b8b0a2','#cfc8ba','#a39b8d')):
    for _ in range(n):rock(rnd(x0,x1),rnd(y0,y1),rnd(r0,r1),pick(cs))
def rock(x,y,r,c='#b8b0a2',cd='#000'):
    q=[rnd(.8,1.12) for _ in range(6)];P(f'M{x-r*q[0]:.1f} {y}Q{x-r*q[1]:.1f} {y-r*.8:.1f} {x-r*.35:.1f} {y-r*q[2]:.1f}Q{x+r*.4:.1f} {y-r*1.15*q[3]:.1f} {x+r*.8*q[4]:.1f} {y-r*.55:.1f}Q{x+r*1.15:.1f} {y-r*.2:.1f} {x+r*q[5]:.1f} {y}Z',c)
    P(f'M{x-r*q[0]:.1f} {y}Q{x-r*q[1]:.1f} {y-r*.8:.1f} {x-r*.35:.1f} {y-r*q[2]:.1f}Q{x-r*.5:.1f} {y-r*.4:.1f} {x-r*.1:.1f} {y}Z',cd,'opacity=".16"');P(f'M{x-r*.2:.1f} {y-r*.92:.1f}Q{x+r*.4:.1f} {y-r*1.05:.1f} {x+r*.66:.1f} {y-r*.62:.1f}Q{x+r*.2:.1f} {y-r*.8:.1f} {x-r*.2:.1f} {y-r*.92:.1f}Z','#fff','opacity=".35"')
# trees
def cyp(x,y,h,c1='#1f5b45',c2='#2f7a52'):
    w=h*.13;R(x-3,y-h*.08,6,h*.08,'#6b4a34');P(f'M{x} {y-h}C{x+w*.9} {y-h*.65} {x+w*1.3} {y-h*.25} {x+w*.5} {y-h*.05}H{x-w*.5}C{x-w*1.3} {y-h*.25} {x-w*.9} {y-h*.65} {x} {y-h}Z',c1);P(f'M{x} {y-h}C{x+w*.9} {y-h*.65} {x+w*1.3} {y-h*.25} {x+w*.5} {y-h*.05}H{x+w*.1}C{x+w*.5} {y-h*.4} {x+w*.2} {y-h*.7} {x} {y-h}Z',c2)
def rt(x,y,s,cs=('#2f7a3f','#4c9c45','#86c052'),tr='#7a5a40'):
    P(f'M{x-7*s} {y}Q{x-4*s} {y-30*s} {x-5*s} {y-52*s}H{x+5*s}Q{x+4*s} {y-30*s} {x+8*s} {y}Z',tr);P(f'M{x-7*s} {y}Q{x-4*s} {y-30*s} {x-5*s} {y-52*s}H{x-1*s}Q{x-1*s} {y-30*s} {x-1*s} {y}Z','#000','opacity=".2"');bush(x,y-78*s,42*s,*cs)
def pine(x,y,s):
    P(f'M{x-6*s} {y}Q{x-2*s} {y-60*s} {x-4*s} {y-104*s}L{x-26*s} {y-128*s}L{x-20*s} {y-134*s}L{x} {y-114*s}L{x+20*s} {y-136*s}L{x+26*s} {y-130*s}L{x+5*s} {y-104*s}Q{x+4*s} {y-60*s} {x+7*s} {y}Z','#8a5a3c')
    for dx,dy,w,h,c in((0,-136,70,22,'#23643f'),(-34,-142,38,18,'#2c7a48'),(34,-144,40,18,'#2c7a48'),(0,-154,46,20,'#3a9152'),(22,-158,24,10,'#5fb060')):E(x+dx*s,y+dy*s,w*s,h*s,c)
def olive(x,y,s):
    P(f'M{x-14*s} {y}Q{x-2*s} {y-22*s} {x-10*s} {y-44*s}L{x-24*s} {y-60*s}L{x-16*s} {y-66*s}L{x-1*s} {y-48*s}L{x+14*s} {y-68*s}L{x+22*s} {y-62*s}L{x+8*s} {y-40*s}Q{x+4*s} {y-20*s} {x+16*s} {y}Z','#7d6a58');bush(x,y-82*s,40*s,'#6f8f6a','#8fac80','#b7cba0')
def oak(x,y,s,cork=False):
    t='#b5552f' if cork else '#7a5a40'
    P(f'M{x-13*s} {y}Q{x-6*s} {y-30*s} {x-9*s} {y-50*s}L{x-34*s} {y-78*s}L{x-24*s} {y-86*s}L{x-1*s} {y-60*s}L{x+26*s} {y-88*s}L{x+36*s} {y-80*s}L{x+10*s} {y-48*s}Q{x+7*s} {y-28*s} {x+15*s} {y}Z','#8d7a68')
    if cork:P(f'M{x-13*s} {y}Q{x-6*s} {y-30*s} {x-9*s} {y-48*s}L{x+10*s} {y-46*s}Q{x+7*s} {y-28*s} {x+15*s} {y}Z',t);P(f'M{x-13*s} {y}Q{x-6*s} {y-30*s} {x-9*s} {y-48*s}H{x-2*s}Q{x} {y-28*s} {x-4*s} {y}Z','#8c3c20')
    for dx,dy,r in((-42,-92,26),(40,-94,28),(0,-112,38)):bush(x+dx*s,y+dy*s,r*s,'#3f6f3c','#5d8f4a','#8db565')
def palm(x,y,s,f=1):
    G(x,y,s,f);P('M-6 0Q-10 -60 2 -120L10 -118Q2 -60 8 0Z','#a07a50')
    for i in range(9):L(f'M{-7+i*.6} {-10-i*12}l13 -3','#7d5c3a',2.6)
    for a,b,c in((-60,-104,'#2c7a48'),(62,-106,'#2c7a48'),(-52,-150,'#3a9152'),(56,-152,'#3a9152'),(-20,-172,'#5fb060'),(26,-172,'#5fb060'),(-66,-128,'#3a9152'),(70,-130,'#3a9152')):
        P(f'M6 -120Q{(a+6)*.5} {min(b,-120)-24} {a} {b}Q{(a+6)*.55} {min(b,-120)-4} 6 -114Z',c)
    C(2,-114,5,'#d98a2b');C(10,-112,5,'#e8a23c');Z()
def blossom(x,y,s,cs=('#f6b6cf','#ffd6e4','#fff')):
    P(f'M{x-8*s} {y}Q{x-2*s} {y-28*s} {x-6*s} {y-48*s}L{x-28*s} {y-70*s}L{x-22*s} {y-76*s}L{x} {y-54*s}L{x+22*s} {y-78*s}L{x+28*s} {y-72*s}L{x+7*s} {y-46*s}Q{x+4*s} {y-24*s} {x+10*s} {y}Z','#5f4438');bush(x,y-88*s,42*s,*cs)
    for _ in range(int(26*min(1.4,s)+6)):a=rnd(0,6.28);q=math.sqrt(random.random())*46*s;C(x+q*math.cos(a),y-88*s+q*.9*math.sin(a),2.6*s+1,pick(['#fff','#f08cb4','#ffe6ef']))
def hedge(x0,x1,y,r=18,cs=('#2e7a45','#4a9a4b','#7dbb52')):
    x=x0
    while x<x1:bush(x,y,r,*cs);x+=r*1.9
def pot(x,y,s,cs=('#d94fa0','#f58ac2'),c='#c5684a'):
    P(f'M{x-20*s} {y-34*s}H{x+20*s}L{x+14*s} {y}H{x-14*s}Z',c);P(f'M{x-20*s} {y-34*s}H{x-6*s}L{x-6*s} {y}H{x-14*s}Z','#000','opacity=".18"');R(x-23*s,y-40*s,46*s,9*s,c,'rx="2"');bush(x,y-54*s,20*s,'#2e7a45','#4a9a4b','#7dbb52')
    for _ in range(14):C(x+rnd(-22,22)*s,y-56*s+rnd(-18,14)*s,4.4*s,pick(cs))
# buildings
def win(x,y,w,h,fr='#fff',g='#41608a',sh=None):
    if sh:R(x-w*.62,y,w*.55,h,sh);R(x+w*1.07,y,w*.55,h,sh)
    R(x-2.5,y-2.5,w+5,h+5,fr);R(x,y,w,h,g);P(f'M{x} {y}H{x+w*.5}L{x} {y+h*.5}Z','#fff','opacity=".18"');R(x+w/2-1,y,2,h,fr);R(x,y+h*.45,w,2,fr)
def house(x,y,w,h,wall='#fff',roof='#d5623f',n=2,band=None,door=None,sh=None,rows=None,g='#41608a',fr='#fff'):
    """x is the left edge"""
    R(x,y-h,w,h,wall);R(x,y-h,w*.12,h,'#000','opacity=".08"')
    if band:R(x,y-h*.14,w,h*.14,band);R(x,y-h,5,h,band);R(x+w-5,y-h,5,h,band)
    rh=min(w*.26,h*.5);P(f'M{x-6} {y-h}L{x+w*.16} {y-h-rh}H{x+w*.84}L{x+w+6} {y-h}Z',roof);P(f'M{x-6} {y-h}L{x+w*.16} {y-h-rh}H{x+w*.28}L{x+w*.1} {y-h}Z','#000','opacity=".22"')
    for i in range(1,int(w//16)):L(f'M{x+i*16} {y-h-1}L{x+w*.16+(w*.68)*(i*16/w):.1f} {y-h-rh+2}','#000',1.6,'opacity=".14"')
    R(x-7,y-h-2,w+14,5,'#fff','opacity=".55"');rows=rows or max(1,int(h//46));ww=min(18,w/n*.42);wh=min(26,h/rows*.5)
    for i in range(n):
        for j in range(rows):
            a=x+w*(i+.5)/n-ww/2;b=y-h+h/rows*j+h/rows*.24
            if door and j==rows-1 and i==door-1:R(a-3,y-min(44,h/rows*.8),ww+6,min(44,h/rows*.8),fr);R(a,y-min(41,h/rows*.74),ww,min(41,h/rows*.74),'#7a4a32');C(a+ww-4,y-min(20,h/rows*.35),1.8,'#e5a823')
            else:win(a,b,ww,wh,fr,g,sh)
WALLS=['#fffaf0','#ffe7b5','#f9d0b4','#fff','#ffdccb','#f6e3c0','#dfeaf2'];ROOFS=['#d5623f','#c9553a','#e07a4c']
def cot(x,y,w,h,wall=None,roof=None,lit=0):
    """small far house; x is the left edge"""
    c=wall or pick(WALLS);f=roof or pick(ROOFS);R(x,y-h,w,h,c);R(x,y-h,w*.16,h,'#8a6a5a','opacity=".22"')
    if random.random()<.45:P(f'M{x-4} {y-h}L{x+w/2} {y-h-w*.34}L{x+w+4} {y-h}Z',f);P(f'M{x-4} {y-h}L{x+w/2} {y-h-w*.34}L{x+w*.4} {y-h}Z','#000','opacity=".2"')
    else:P(f'M{x-4} {y-h}L{x+w*.16} {y-h-w*.24}H{x+w*.84}L{x+w+4} {y-h}Z',f);P(f'M{x-4} {y-h}L{x+w*.16} {y-h-w*.24}H{x+w*.3}L{x+w*.12} {y-h}Z','#000','opacity=".2"')
    n=max(1,int(w//17));s_=w/n
    for i in range(n):
        for j in range(max(1,int(h//25))):
            a=x+s_*(i+.5)-4.5;b=y-h+7+j*23;R(a,b,9,14,'#ffe08a' if random.random()<lit else pick(['#41608a','#41608a','#5a4a6a']));R(a-1.5,b+14,12,2.6,'#fff')
def town(top,x0,x1,y0,y1,dy=30,wall=None,roof=None,lit=0,w0=34,w1=56,h0=36,h1=54):
    """houses tumbling down below the line top(x)"""
    y=y0
    while y<=y1:
        x=x0+rnd(-8,8)
        while x<x1-w0*.6:
            w=rnd(w0,w1);b=y+rnd(-5,5)
            if b-h0*.6>top(x+w/2) and x+w<x1+10:cot(x,b,w,rnd(h0,h1),pick(wall) if wall else None,roof,lit);x+=w+rnd(-3,5)
            else:x+=16
            if random.random()<.12 and b-h0*.6>top(x):bush(x+6,b-8,11,'#2e7a45','#4a9a4b','#7dbb52');x+=12
        y+=dy
STONE=('#d9c39a','#b89c6e','#efe0bd');GREY=('#b9b4a8','#928c80','#d6d2c6')
def merl(x,y,w,c,n=None,k=14):
    n=n or max(2,int(w/k/1.7));s=w/(2*n-1)
    for i in range(n):R(x+2*i*s,y-s*1.15,s,s*1.2,c[0]);R(x+2*i*s,y-s*1.15,s*.3,s*1.2,c[1])
def bricks(x,y,w,h,n,c,op=.5):
    for _ in range(n):a,b=rnd(x+4,x+w-20),rnd(y+6,y+h-8);R(a,b,rnd(10,18),5,c,f'opacity="{op}" rx="1.5"')
def wall(x,y,w,h,c=STONE,m=True,n=None):
    """castle wall; x left edge, y foot"""
    R(x,y-h,w,h,c[0]);bricks(x,y-h,w,h,int(w*h/900),c[1]);R(x,y-h,w,4,c[2])
    if m:merl(x,y-h+2,w,c,n)
def keep(x,y,w,h,c=STONE,slits=2,n=4,flag=None,door=False,roof=None):
    """square tower; x centre"""
    a=x-w/2;R(a,y-h,w,h,c[0]);R(a,y-h,w*.3,h,c[1],'opacity=".75"');bricks(a+w*.3,y-h,w*.7,h,int(w*h/800),c[1],.45);R(a-4,y-h,w+8,7,c[2]);R(a-4,y-h+7,w+8,4,c[1])
    if roof:P(f'M{a-8} {y-h}L{x} {y-h-w*.62}L{a+w+8} {y-h}Z',roof);P(f'M{a-8} {y-h}L{x} {y-h-w*.62}L{x-w*.1} {y-h}Z','#000','opacity=".2"')
    else:merl(a-4,y-h+1,w+8,c,n)
    for i in range(slits):b=y-h+h*(.22+i*.3);round_arch(x-w*.02,b,w*.16,w*.3,'#4a3a34')
    if door:round_arch(x-w*.2,y-w*.62,w*.4,w*.62,'#5a3d2c')
    if flag:L(f'M{x} {y-h-(w*.62 if roof else 10)}v-{w*.7}','#4c3a30',3);b=y-h-(w*.62 if roof else 10)-w*.7;P(f'M{x} {b}q{w*.2} -6 {w*.35} 2t{w*.3} 0v{w*.32}q-{w*.15} 4 -{w*.3} 0t-{w*.35} -2Z',flag)
def rtower(x,y,w,h,c=STONE,n=4):
    a=x-w/2;R(a,y-h,w,h,c[0]);R(a,y-h,w*.26,h,c[1],'opacity=".8"');R(a+w*.8,y-h,w*.2,h,c[2],'opacity=".8"');bricks(a+w*.25,y-h,w*.55,h,int(w*h/900),c[1],.45);R(a-5,y-h-3,w+10,12,c[2]);R(a-5,y-h+6,w+10,4,c[1]);merl(a-5,y-h-2,w+10,c,n);round_arch(x-5,y-h*.62,10,24,'#4a3a34')
def cross(x,y,s=1,c='#6d6257'):L(f'M{x} {y}v{-26*s}M{x-8*s} {y-17*s}h{16*s}',c,3.6*s)
def bell(x,y,s,w='#fffaf0',t=ST,top='dome'):
    """bell tower, 60 wide and 190 high at s=1"""
    G(x,y,s);R(-30,-150,60,150,w);R(-30,-150,16,150,'#000','opacity=".1"');R(-30,-150,6,150,t);R(24,-150,6,150,t);R(-35,-96,70,7,t);R(-35,-156,70,8,t);round_arch(-12,-140,24,42,'#5a4336');C(0,-112,7,'#e5a823');R(-3,-126,6,10,'#c98a1c')
    if top=='dome':P('M-30 -156Q-28 -190 0 -198Q28 -190 30 -156Z',t);P('M-30 -156Q-28 -190 0 -198Q-12 -180 -12 -156Z','#000','opacity=".18"');C(0,-200,5,LT);cross(0,-202,.8)
    else:P('M-34 -156L0 -206L34 -156Z','#d5623f');P('M-34 -156L0 -206L-6 -156Z','#a8432f');cross(0,-204,.8)
    pin(-32,-156,22,7);pin(32,-156,22,7);R(-9,-60,18,28,t);R(-6,-57,12,22,'#41608a');Z()
def church(x,y,s,w='#fffaf0',t=ST,towers=2,door='#7a3b2c',top='dome',az=False):
    """baroque front, 240 wide with two towers"""
    if towers:bell(x-92*s,y,s,w,t,top)
    if towers>1:bell(x+92*s,y,s,w,t,top)
    G(x,y,s);R(-64,-140,128,140,w);P('M-64 -140Q-58 -168 -34 -170Q-24 -200 0 -204Q24 -200 34 -170Q58 -168 64 -140Z',w);L('M-64 -140Q-58 -168 -34 -170Q-24 -200 0 -204Q24 -200 34 -170Q58 -168 64 -140',t,7);R(-64,-142,128,7,t);R(-64,-140,8,140,t);R(56,-140,8,140,t);cross(0,-204,1)
    if az:
        for i in range(8):
            for j in range(4):R(-54+i*13.5,-132+j*13,12,11.5,pick(['#5d8fe0','#1f4fbf','#8fb6ef']),'opacity=".75"')
    C(0,-168,13,t);C(0,-168,9,'#41608a');R(-15,-64,30,64,t);P('M-22 -64Q0 -86 22 -64Z',t);R(-11,-58,22,58,door);R(-1,-58,2,58,'#000','opacity=".3"')
    for a in(-40,22):R(a-3,-120,24,36,t);win(a,-117,18,30)
    R(-13,-124,26,38,t);win(-9,-120,18,30);Z()
def steps(x,y,w,h,n,c=STONE):
    for i in range(n):a=w*(1-.45*i/n);b=h/n;R(x-a/2,y-(i+1)*b,a,b+1,c[0]);R(x-a/2,y-(i+1)*b,a,b*.3,c[2]);R(x-a/2,y-(i)*b-b*.12,a,b*.14,c[1])
def lamp(x,y,s,c='#2f3a44'):
    G(x,y,s);R(-3.5,-130,7,130,c);R(-10,-8,20,8,c,'rx="2"');P('M-14 -158L-9 -132H9L14 -158Z','#fff3c0');R(-15,-162,30,5,c);P('M-12 -162L0 -176L12 -162Z',c);R(-10,-134,20,4,c);Z()
def tilefloor(y,a='#e9dcc0',b='#cdb98f',ln='#b7a27a',vx=450,to=900,n=9):
    ground(y,a,b,to)
    for i in range(-n,n+1):L(f'M{vx+i*50} {y}L{vx+i*50*3.6} {to}',ln,2.2,'opacity=".7"')
    q=y;d=14
    while q<to:L(f'M0 {q}H900',ln,2.2,'opacity=".7"');q+=d;d*=1.42
def calcada(y,to=900,a='#f3efe6',b='#5a6068'):
    ground(y,a,'#ddd6c8',to);q=y+16;k=.5
    while q<to+40:
        w=90*k;d=f'M{-w} {q}'
        for i in range(int(1000/w)+2):d+=f'q{w/4} {-18*k} {w/2} 0t{w/2} 0'
        L(d,b,9*k);q+=40*k;k*=1.28
def bunting(x0,y0,x1,y1,sag=40,n=14,cs=('#d9362b','#f4b41a','#1b8a4b','#2c7fd0','#e2618a')):
    L(f'M{x0} {y0}Q{(x0+x1)/2} {(y0+y1)/2+sag*2} {x1} {y1}','#5a4a40',2.4)
    for i in range(n):
        t=(i+.5)/n;x=(1-t)**2*x0+2*t*(1-t)*(x0+x1)/2+t*t*x1;y=(1-t)**2*y0+2*t*(1-t)*((y0+y1)/2+sag*2)+t*t*y1;P(f'M{x-9} {y}H{x+9}L{x} {y+20}Z',cs[i%len(cs)])
# people. k: extra strings of svg drawn on top
def person(x,y,h,top='#3f8fd0',leg='#2d3340',hair='#4a3426',skin=None,skirt=False,arms=None,hat=None,apron=None,f=1,bun=False,scarf=None,vest=None,beard=None,topd=None,long=False,smile=True):
    skin=skin or SKIN[0];G(x,y,h/150,f);E(0,0,30,7,'#000','opacity=".18"')
    if skirt:
        if long:P('M-20 -72L-34 -6H34L20 -72Z',leg);P('M-20 -72L-34 -6H-14L-6 -72Z','#000','opacity=".14"');E(-10,-3,9,4,'#4a3426');E(12,-3,9,4,'#4a3426')
        else:P('M-20 -72L-29 -28H29L20 -72Z',leg);P('M-20 -72L-29 -28H-12L-6 -72Z','#000','opacity=".14"');R(-13,-30,9,26,skin);R(5,-30,9,26,skin);E(-9,-3,11,5,'#4a3426');E(12,-3,11,5,'#4a3426')
    else:P('M-19 -74L-17 -4H-3L0 -52L4 -4H18L20 -74Z',leg);P('M-19 -74L-17 -4H-11L-8 -74Z','#000','opacity=".18"');E(-9,-3,11,5,'#3a2a20');E(12,-3,11,5,'#3a2a20')
    P('M-22 -66Q-26 -112 -12 -120H12Q26 -112 22 -66Z',top);P('M-22 -66Q-26 -112 -12 -120H-3Q-12 -100 -11 -66Z','#000','opacity=".15"')
    if vest:P('M-21 -68Q-25 -110 -12 -119L-3 -84L-6 -68ZM21 -68Q25 -110 12 -119L3 -84L6 -68Z',vest)
    if apron:P('M-15 -72H15L19 -32H-19Z',apron)
    R(-5,-126,10,10,skin);C(0,-136,14,skin);C(-5,-137,1.7,'#2b2320');C(6,-137,1.7,'#2b2320');L('M-4 -130Q1 -126 6 -130','#9c4a3a',1.8)
    if beard:P('M-13 -134Q-12 -120 0 -118Q12 -120 13 -134Q6 -126 0 -127T-13 -134Z',beard)
    P('M-15 -134Q-17 -154 0 -154Q17 -154 15 -134Q8 -146 0 -145T-15 -134Z',hair)
    if long and skirt:P('M-15 -138Q-20 -116 -12 -112L-10 -134ZM15 -138Q20 -116 12 -112L10 -134Z',hair)
    if bun:C(0,-155,7,hair)
    if scarf:P('M-17 -130Q-20 -156 0 -157Q20 -156 17 -130L20 -112Q10 -118 0 -116Q-10 -118 -20 -112L-17 -130Q-12 -146 0 -147T17 -130',scarf);P('M-13 -124Q0 -114 13 -124L10 -110H-10Z',scarf);E(0,-135,11.5,13,skin);C(-5,-137,1.7,'#2b2320');C(5,-137,1.7,'#2b2320');L('M-4 -130Q1 -126 5 -130','#9c4a3a',1.8)
    if hat=='wide':E(0,-146,27,6,'#2b2b33');P('M-14 -147Q-13 -164 0 -164Q13 -164 14 -147Z','#2b2b33');R(-14,-151,28,4,'#8a2f2f')
    elif hat=='straw':E(0,-146,27,6,'#e8c667');P('M-14 -147Q-13 -164 0 -164Q13 -164 14 -147Z','#f0d584');R(-14,-151,28,4,'#c0392b')
    elif hat=='cap':P('M-16 -143Q-16 -158 0 -158Q16 -158 16 -143Z','#4a5a6a');R(4,-146,20,4.5,'#3a4856','rx="2"')
    elif hat=='green':P('M-15 -144Q-17 -160 4 -160Q22 -158 24 -134L17 -138L15 -146Z','#1b8a4b');R(-15,-148,30,6,'#d9362b','rx="2"');C(22,-134,4,'#d9362b')
    elif hat=='top':R(-13,-184,26,38,'#1b1b22');R(-20,-149,40,6,'#1b1b22','rx="3"')
    elif hat=='beret':E(2,-151,19,8,'#2b2b33')
    if arms:
        for d,c in arms:L(d,c or top,10)
    if arms:
        for d,c in arms:
            t=d.replace('Q',' ').replace('M',' ').split();C(float(t[-2]),float(t[-1]),6,skin)
    Z()
UP='M-18 -110Q-34 -122 -36 -146';UPR='M18 -110Q34 -122 36 -146';HIP='M-18 -110Q-34 -94 -18 -78';HIPR='M18 -110Q34 -94 18 -78';DN='M-19 -110Q-27 -90 -24 -72';DNR='M19 -110Q27 -90 24 -72';FW='M18 -108Q36 -98 48 -100';FWL='M-18 -108Q-36 -98 -48 -100';HOLD='M-18 -110Q-26 -88 -4 -88';HOLDR='M18 -110Q26 -88 4 -88'
# animals (facing right; f=-1 turns them)
def horse(x,y,s,c='#8a5432',m='#3a2418',f=1,rider=None):
    G(x,y,s,f);E(0,0,62,7,'#000','opacity=".18"')
    for a,b in((-38,-34),(-24,-22),(26,30),(38,46)):P(f'M{a-6} -52L{b-5} 0H{b+6}L{a+9} -52Z',c if a in(-38,38) else m);R(b-6,-6,13,6,'#2b2018')
    P('M-52 -60Q-54 -92 -22 -90Q8 -84 34 -94Q52 -92 48 -62Q30 -40 -4 -46Q-44 -40 -52 -60Z',c);P('M30 -92Q42 -124 62 -134L84 -112Q88 -100 76 -100L62 -106Q56 -84 48 -66Z',c);P('M58 -134L62 -148L68 -132Z',c);P('M26 -92Q34 -130 60 -140Q48 -118 44 -88Z',m);C(68,-120,2.4,'#1b1513');P('M-50 -78Q-74 -70 -66 -24Q-58 -36 -52 -58Z',m);P('M-52 -60Q-44 -40 -4 -46Q30 -40 48 -62Q20 -54 -10 -56T-52 -60Z','#000','opacity=".16"')
    if rider:rider()
    Z()
def cow(x,y,s,c='#1f1a1a',f=1,horns=True,patch=None):
    G(x,y,s,f);E(0,0,66,7,'#000','opacity=".18"')
    for a in(-42,-28,26,40):R(a-6,-40,12,40,c);R(a-6,-6,12,6,'#3a332c')
    P('M-58 -52Q-60 -88 -30 -88L36 -92Q60 -92 56 -58Q40 -32 0 -36Q-48 -30 -58 -52Z',c)
    if patch:E(-22,-66,18,13,patch);E(16,-74,14,10,patch)
    P('M44 -90Q58 -104 76 -98L92 -72Q92 -62 80 -62L62 -66Q50 -68 46 -80Z',c);E(84,-68,9,7,'#c9a08a' if patch else '#4a3f3a');C(72,-86,2.4,'#fff');C(72.6,-86,1.4,'#111');P('M56 -94L44 -100L50 -88Z',c)
    if horns:L('M62 -98Q60 -116 76 -118M72 -98Q82 -106 92 -114','#efe6d0',4.6)
    L('M-57 -74Q-72 -58 -66 -26',c,5);C(-66,-24,5,c);P('M-58 -52Q-48 -30 0 -36Q40 -32 56 -58Q30 -46 0 -48T-58 -52Z','#fff','opacity=".08"');Z()
def sheep(x,y,s,f=1,c='#f6f0e2',face='#4a3f3a'):
    G(x,y,s,f);E(0,0,34,5,'#000','opacity=".18"')
    for a in(-18,-8,10,20):R(a-3,-20,6,20,face)
    for a,b,r in((-22,-32,14),(-8,-40,16),(10,-40,16),(24,-32,13),(0,-28,20),(-12,-26,14),(14,-26,14)):C(a,b,r,c)
    for a,b,r in((-8,-24,10),(10,-22,10),(-22,-26,8)):C(a,b,r,'#d9cfba')
    P('M26 -44Q42 -48 48 -32Q46 -22 38 -24Q28 -28 26 -44Z',face);C(38,-37,1.8,'#fff');P('M28 -44L18 -40L28 -36Z',face);C(28,-46,7,c);Z()
def goat(x,y,s,f=1,c='#a8794e'):
    G(x,y,s,f);E(0,0,36,5,'#000','opacity=".18"')
    for a in(-20,-10,14,22):R(a-3,-26,6,26,c);R(a-3,-5,6,5,'#3a2a20')
    P('M-28 -34Q-28 -50 -10 -49L18 -50Q30 -50 28 -34Q20 -22 -4 -24Q-24 -22 -28 -34Z',c);P('M18 -48L26 -68Q38 -74 48 -60Q48 -54 42 -54L34 -54L28 -38Z',c);L('M30 -70Q26 -86 14 -86M34 -71Q34 -86 24 -92','#5a4636',4);C(37,-63,1.8,'#111');P('M42 -54L40 -42L36 -54Z','#e9dcc4');P('M-28 -44L-38 -52L-30 -36Z',c);P('M-28 -34Q-24 -22 -4 -24Q20 -22 28 -34Q10 -30 -28 -34Z','#000','opacity=".15"');Z()
def dog(x,y,s,c='#d9a866',cd='#7a5636',f=1):
    G(x,y,s,f);E(0,0,40,6,'#000','opacity=".18"');P('M-34 -2Q-40 -46 -8 -58L18 -52Q28 -24 24 0H8L6 -26L-6 0Z',c);P('M-34 -2Q-40 -46 -8 -58Q-22 -28 -14 0Z',cd,'opacity=".55"');E(-20,-3,16,5,c);E(18,-3,11,5,c)
    C(12,-70,23,c);E(26,-62,14,11,cd);C(36,-66,4.4,'#1b1513');P('M-6 -86Q-20 -76 -14 -52Q-2 -56 2 -74Z',cd);P('M22 -90Q34 -88 32 -70L20 -78Z',cd);C(16,-74,2.8,'#1b1513');L('M22 -56Q28 -52 34 -56','#1b1513',2);P('M24 -53q4 12 8 0Z','#e2618a');L('M-32 -10Q-54 -14 -50 -36',cd,9);R(-2,-54,26,6,'#d9362b','rx="3" transform="rotate(12)"');Z()
def gull(x,y,s,f=1):G(x,y,s,f);P('M0 0Q-22 -30 -58 -22Q-30 -8 -14 8Z','#dfe8ee');P('M4 0Q22 -34 60 -30Q36 -10 20 8Z','#fff');P('M-24 8Q0 -8 30 4L42 2L32 12Q4 20 -24 8Z','#fff');P('M42 3L52 6L42 9Z','#f4a51a');C(35,4,1.8,'#111');P('M-58 -22L-46 -23L-40 -16ZM60 -30L47 -29L44 -20Z','#3a4856');Z()
def stand(x,y,s,f=1,body='#fff',wing='#9fb0bc',leg='#f08a24',beak='#f08a24',long=False):
    """standing gull (long=False) or stork (long=True)"""
    G(x,y,s,f)
    if long:
        L('M-4 -44V0M8 -44V0','#d9442b',3.6);P('M-34 -56Q-20 -82 14 -72L24 -58Q8 -38 -18 -44Z',body);P('M-40 -50Q-16 -76 6 -62Q-10 -46 -40 -50Z','#1f1f26');L('M16 -68Q30 -84 24 -108',body,10);C(25,-112,8,body);P('M31 -114L66 -104L31 -107Z','#d9442b');C(27,-113,1.8,'#111')
    else:L('M-3 -14V0M5 -14V0',leg,2.8);P('M-30 -18Q-10 -36 14 -30L18 -20Q6 -8 -12 -12Z',body);P('M-34 -16Q-12 -32 4 -22Q-8 -12 -34 -16Z',wing);C(16,-34,8.5,body);P('M23 -36L35 -32L23 -30Z',beak);C(18,-36,1.6,'#111')
    Z()
def dolphin(x,y,s,f=1,r=-18):G(x,y,s,f,r);P('M-78 26Q-58 -34 10 -34Q46 -32 62 -10L84 -4Q86 4 72 6L56 8Q20 30 -30 10Q-52 14 -66 34L-96 44Q-86 32 -78 26Z','#5f86a6');P('M56 8Q20 30 -30 10Q10 6 40 -2L84 -2Q86 4 72 6Z','#e3edf3');P('M-8 -32Q-18 -56 -36 -56Q-28 -42 -26 -29Z','#4c7191');P('M14 6Q4 26 -12 30Q-6 14 -4 4Z','#4c7191');C(50,-10,2.6,'#142030');Z()
def cat(x,y,s,c='#e08a3a',cd='#b9682a',f=1):G(x,y,s,f);P('M-24 0Q-32 -44 -6 -56Q22 -54 24 0Z',c);P('M-24 0Q-32 -44 -6 -56Q-14 -30 -10 0Z',cd);C(-4,-66,18,c);P('M-20 -72L-19 -92L-6 -82ZM2 -82L14 -92L13 -72Z',c);P('M-8 -60h8l-4 5Z','#d9627a');C(-11,-68,2.6,'#2b2320');C(3,-68,2.6,'#2b2320');L('M20 -4Q46 -4 42 -30Q38 -44 48 -48',c,8);L('M-12 -44Q-4 -40 6 -44M-14 -32Q-4 -27 10 -32',cd,3.4);E(2,-14,11,13,'#ffe3c2');Z()
def fish(x,y,s,c='#8fb0c4',cd='#5d7f98',f=1,r=0):G(x,y,s,f,r);P('M-46 0Q-16 -20 26 -10Q44 -4 48 2Q40 10 22 14Q-16 20 -46 0Z',c);P('M-46 0Q-16 -20 26 -10Q44 -4 48 2Q0 -6 -46 0Z',cd);P('M-42 0L-66 -14L-60 0L-66 14Z',cd);C(34,-1,3.4,'#fff');C(35,-1,1.8,'#111');L('M22 -8Q16 2 22 12',cd,2.4);Z()
def duck(x,y,s,f=1):G(x,y,s,f);P('M-34 -2Q-30 -16 -4 -14Q14 -14 24 -4Q18 10 -8 10Q-28 10 -34 -2Z','#c9b38f');P('M-22 -8Q-4 -16 12 -4Q-4 6 -22 -8Z','#8a6a48');C(24,-16,9,'#1b7a4b');R(18,-10,12,4,'#fff');P('M32 -18L44 -14L32 -11Z','#f4b41a');C(26,-18,1.7,'#111');Z()
# boats
def rowboat(x,y,s,c='#d9362b',c2='#fff',f=1,cabin=False):
    G(x,y,s,f);P('M-70 -22Q0 -8 74 -34L58 4Q0 16 -54 6Z',c);P('M-70 -22Q0 -8 74 -34L71 -26Q0 0 -67 -13Z',c2);P('M-54 6Q0 16 58 4L60 -2Q0 10 -57 0Z','#000','opacity=".22"')
    if cabin:R(-24,-52,40,34,'#fff');R(-28,-56,48,6,c);R(-18,-46,12,12,'#41608a');R(0,-46,12,12,'#41608a')
    Z()
def sail(x,y,s,c='#fff',hull='#7a4a2c',f=1,mark=None):
    G(x,y,s,f);R(-2,-150,5,130,'#5a3d2c');P('M6 -146Q66 -90 60 -34H6Z',c);P('M6 -146Q36 -90 30 -34H6Z','#000','opacity=".08"');P('M-6 -130Q-44 -80 -44 -34H-6Z',c)
    if mark:mark()
    P('M-60 -24Q0 -12 66 -30L50 4Q0 14 -44 4Z',hull);P('M-60 -24Q0 -12 66 -30L64 -24Q0 -4 -57 -17Z','#f4b41a');Z()
# table
def cloth(y,c1='#fff',c2='#d9362b',n=11,to=900):
    R(0,y,900,to-y,c1);v=y;d=(to-y)/11
    for i in range(-14,15,2):P(f'M{450+i*62} {y}L{450+i*62*1.8} {to}H{450+(i+1)*62*1.8}L{450+(i+1)*62} {y}Z',c2,'opacity=".45"')
    k=0;q=y;h=22
    while q<to:
        if k%2==0:R(0,q,900,h,c2,'opacity=".45"')
        q+=h;h*=1.2;k+=1
def wood(y,a='#b97a48',b='#8a5230',ln='#6f3f22',to=900):
    ground(y,a,b,to);q=y;d=26
    while q<to:L(f'M0 {q}H900',ln,2.6,'opacity=".6"');[L(f'M{x} {q+4}v{d-6}',ln,2.4,'opacity=".6"') for x in(rnd(60,300),rnd(360,560),rnd(620,860))];[L(f'M{x} {q+d*.5}q{rnd(20,40)} -5 {rnd(50,90)} 0',ln,1.8,'opacity=".35"') for x in(rnd(0,300),rnd(300,600),rnd(560,800))];q+=d;d*=1.25
def plate(x,y,r,c='#fff',rim='#2c5fb8',k=.36):
    E(x+5,y+8,r,r*k,'#000','opacity=".2"');E(x,y,r,r*k,c);E(x,y,r*.93,r*k*.93,'none',f'stroke="{rim}" stroke-width="{max(3,r*.035):.1f}"');E(x,y+1,r*.72,r*k*.7,'#000','opacity=".06"');E(x,y-1,r*.7,r*k*.68,c)
def wine(x,y,s,c='#2f4f33',lab='#fff6df',cap='#8a1f2c'):
    G(x,y,s);E(5,0,24,6,'#000','opacity=".2"');P('M-19 0V-78Q-18 -98 -8 -106V-140H8V-106Q18 -98 19 -78V0Q0 5 -19 0Z',c);P('M-19 0V-78Q-18 -98 -8 -106V-140H-3V-104Q-11 -96 -11 -76V2Z','#fff','opacity=".16"');R(-9,-142,18,20,cap,'rx="2"');R(-19,-66,38,42,lab);R(-19,-60,38,3,cap);R(-12,-50,24,3,'#b89c6e');R(-9,-43,18,3,'#b89c6e');P('M-8 -28Q0 -38 8 -28Z',cap);Z()
def glass(x,y,s,c='#8a1f3c'):
    G(x,y,s);E(3,0,17,4,'#000','opacity=".2"');E(0,-2,16,4,'#d6e8ef');R(-1.7,-40,3.4,38,'#d6e8ef');P('M-19 -84Q-22 -44 0 -38Q22 -44 19 -84Z','#e4f2f7','opacity=".85"');P('M-19.500 -68Q-20 -44 0 -39Q20 -44 19.500 -68Z',c);E(0,-68,19.5,4,c);E(0,-68,19.5,4,'#fff','opacity=".2"');L('M-12 -78V-54','#fff',2.6,'opacity=".7"');Z()
def bread(x,y,s,c='#d9954a',f=1):G(x,y,s,f);E(4,1,52,8,'#000','opacity=".2"');P('M-50 0Q-56 -34 -20 -40Q20 -46 46 -26Q58 -8 48 0Z',c);P('M-50 0Q-56 -34 -20 -40Q-40 -22 -34 0Z','#a5622a');L('M-22 -32Q-14 -22 -18 -10M2 -38Q12 -26 6 -12M26 -34Q34 -24 30 -10','#f7dca4',5);Z()
def orange(x,y,r):C(x,y,r,'#f08a1c');C(x,y,r*.84,'#ffe0a8');[P(f'M{x} {y}L{x+r*.74*math.cos(a)} {y+r*.74*math.sin(a)}A{r*.74} {r*.74} 0 0 1 {x+r*.74*math.cos(a+.65)} {y+r*.74*math.sin(a+.65)}Z','#f9a23a') for a in(0,.785,1.57,2.356,3.14,3.927,4.71,5.5)]
def grapes(x,y,s,c=('#5a2a6a','#7a3f8c','#a36ab4'),leaf=True):
    if leaf:P(f'M{x-4*s} {y-62*s}l-26 -12 6 14 -14 6 18 8 4 14 14 -12 16 8 2 -16 12 -8 -16 -4 -4 -14Z'.replace('l','l'),'#5a9a3a')
    for j,n in enumerate((5,5,4,3,2,1)):
        for i in range(n):a=x+(i-(n-1)/2)*15*s;b=y-52*s+j*12.5*s;C(a,b,8.6*s,c[0]);C(a+1*s,b-1*s,7*s,c[1]);C(a+2.4*s,b-3*s,2.4*s,c[2])
def panel(x,y,w,h,draw=None,fr='#1f4fbf'):
    """blue tile panel; x,y top left"""
    R(x-5,y-5,w+10,h+10,fr);R(x,y,w,h,'#fff')
    for i in range(int(w//18)+1):L(f'M{x+i*18} {y}V{y+h}','#d5e2f7',1)
    for i in range(int(h//18)+1):L(f'M{x} {y+i*18}H{x+w}','#d5e2f7',1)
    if draw:draw()
AZ='#1f4fbf';AZ2='#5d8fe0';AZ3='#8fb6ef'
def azulejo(x,y,w,h,s=36):
    """wall of patterned tiles; x,y top left"""
    a0=len(o);A(f'<clipPath id="c{a0}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#c{a0})">');R(x,y,w,h,'#f7fbff')
    for i in range(int(w//s)+1):
        for j in range(int(h//s)+1):
            a,b=x+i*s,y+j*s;R(a,b,s,s,'none','stroke="#c7d8f2" stroke-width="1"')
            for q,w_ in((a,b),(a+s,b),(a,b+s),(a+s,b+s)):C(q,w_,s*.26,AZ);C(q,w_,s*.14,'#f7c948')
            P(f'M{a+s/2} {b+s*.18}L{a+s*.82} {b+s/2}L{a+s/2} {b+s*.82}L{a+s*.18} {b+s/2}Z',AZ2);C(a+s/2,b+s/2,s*.12,'#fff')
    Z()
def vines(x0,x1,y,h,n,c1='#4a8f3a',c2='#7dbb52',gr=True,post=True):
    """one row of vines"""
    if post:L(f'M{x0} {y-h*.72}H{x1}','#8a7a66',1.8)
    for i in range(n):
        x=x0+(x1-x0)*(i+.5)/n;w=(x1-x0)/n
        if post:R(x-1.5,y-h*.8,3,h*.8,'#7a5a40')
        for dx,dy,r in((-.3,.55,.2),(.3,.55,.2),(0,.7,.24),(-.15,.42,.18),(.2,.42,.17)):C(x+dx*w,y-dy*h,r*max(w,h),pick([c1,c2,c1]))
        if gr and random.random()<.6:
            for q in range(5):C(x+rnd(-.2,.2)*w,y-h*rnd(.22,.42),h*.07,'#5a2a6a')
def fireworks(x,y,r,c,n=14):
    for i in range(n):a=i*6.283/n;L(f'M{x+r*.25*math.cos(a):.0f} {y+r*.25*math.sin(a):.0f}L{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f}',c,4);C(x+r*1.12*math.cos(a),y+r*1.12*math.sin(a),4,'#fff')
    C(x,y,5,'#fff')
def lantern(x,y,s,c):G(x,y,s);L('M0 -34V-22','#5a4a40',2);E(0,0,18,22,c);E(-7,0,5,20,'#000','opacity=".12"');E(6,-4,5,13,'#fff','opacity=".35"');R(-8,-25,16,5,'#5a4a40');R(-8,20,16,4,'#5a4a40');L('M0 24v12','#f4b41a',3);Z()
def save(id):
    p=f'/home/claude/drawing/scenes/{id}.svg';finish(p);return p
def kite(x,y,s,c='#d9362b',c2='#f4b41a',f=1):G(x,y,s,f);P('M0 -44L30 0L0 52L-30 0Z',c);P('M0 -44L30 0H0Z',c2);P('M0 52L-30 0H0Z',c2);L('M0 52Q-20 80 4 100T-10 146','#5a4a40',2);[P(f'M{a-9} {b-5}L{a+9} {b+5}V{b-5}L{a-9} {b+5}Z',c) for a,b in((-9,76),(3,100),(-6,126))];Z()
def balloon(x,y,s,cs=('#d9362b','#f4b41a','#2c7fd0')):
    G(x,y,s);P('M-44 -20A46 46 0 1 1 44 -20Q36 14 12 34H-12Q-36 14 -44 -20Z',cs[0]);P('M-24 -30A26 46 0 0 1 24 -30Q20 14 8 34H-8Q-20 14 -24 -30Z',cs[1]);P('M-8 -38A9 46 0 0 1 8 -38Q8 10 3 34H-3Q-8 10 -8 -38Z',cs[2]);P('M-44 -20A46 46 0 0 1 -10 -76Q-34 -40 -12 34Q-36 14 -44 -20Z','#000','opacity=".12"');L('M-11 34L-9 52M11 34L9 52','#5a4a40',2);R(-11,50,22,16,'#a5622a','rx="3"');Z()
def skyfill(y0,y1,skip=(),seed=0,white='#fff',shade='#cfe6f2',g=True):
    """puts something different in every 150 px cell of the sky. skip: columns, or (column,row)"""
    r=random.Random(seed);k=seed
    cl=lambda x,y,s:pc(x,y,s,white,shade)
    for j in range(int(y0//150),int(y1//150)):
        for i in range(6):
            if i in skip or (i,j) in skip:continue
            x,y=i*150+75,j*150+75;q=k%7;k+=1
            if q==0:cl(x+6,y+14,.6)
            elif q==1:birds((x-38,y-26,1.3),(x+8,y-6,1.1),(x+42,y-34,.95),(x-6,y+34,1.2));cl(x+50,y+46,.3)
            elif q==2:cl(x-34,y-34,.36);cl(x+34,y+32,.42)
            elif q==3:
                if g:gull(x,y,1.05,1 if i%2 else -1)
                else:cl(x-10,y-30,.62)
            elif q==4:cl(x+40,y+34,.62)
            elif q==5:cl(x-40,y+36,.4);birds((x+30,y-20,1.3),(x-6,y-44,1))
            else:cl(x+10,y-36,.56);birds((x-30,y+36,1.1),(x+28,y+44,.9))
SK=2;GR='grass'          # a scene can say how many rows are sky, and what its ground is: grass, sea, floor, table, night
def pigeon(x,y,s,f=1,c='#9aa4b4'):G(x,y,s,f);P('M-26 -8Q-8 -24 14 -14Q20 -4 6 2Q-14 6 -26 -8Z',c);C(16,-20,7,'#6a7690');P('M22 -21l8 2l-8 3Z','#f08a24');C(18,-21,1.4,'#111');L('M-2 2v8M6 2v8','#d9442b',2.4);Z()
def butterfly(x,y,s,c):G(x,y,s,1,-20);[E(a,b,15,11,c) for a,b in((-14,-8),(14,-8))];[E(a,b,10,8,c) for a,b in((-11,9),(11,9))];[C(a,b,4,'#fff','opacity=".7"') for a,b in((-15,-8),(15,-8))];R(-2,-12,4,26,'#2b2b33','rx="2"');Z()
def rabbit(x,y,s,f=1,c='#b08a62'):G(x,y,s,f);E(0,0,26,5,'#000','opacity=".18"');E(-4,-15,24,17,c);C(-27,-12,7,'#fff');C(18,-28,12,c);E(13,-48,4.5,14,c);E(22,-47,4.5,14,c);C(22,-30,2,'#111');Z()
def bust(x,y,h,*a,**k):
    """a person seen only above y: sitting in a boat, behind a counter"""
    n=len(o);A(f'<clipPath id="b{n}"><rect x="{x-h}" y="{y-h*2}" width="{h*2}" height="{h*2}"/></clipPath><g clip-path="url(#b{n})">');person(x,y+h*.42,h,*a,**k);Z()
def deco(r,c,k):
    x,y=c*150+75+[-14,16,0,22][k%4],r*150+75+[10,-14,22,-4][k%4];n=r*7+c*3+k;col=pick([('#d9362b','#f4b41a','#2c7fd0'),('#1b8a4b','#fff','#d9362b'),('#8a5ad0','#f4b41a','#e2618a')])
    if globals().get('IN') and r<3:
        def pl():C(x+3,y+4,40,'#000','opacity=".15"');C(x,y,40,'#fffaf0');C(x,y,37,col[0]);C(x,y,28,'#fffaf0');[C(x+13*math.cos(i*1.047),y+13*math.sin(i*1.047),8.5,col[2]) for i in range(6)];C(x,y,7,'#f4b41a')
        def al():L(f'M{x} {y-60}V{y+40}','#d9c08a',5);[(C(x+a,y-34+i*17,12,'#fffaf0'),C(x+a-3,y-36+i*17,5,'#e2c9d9'),L(f'M{x+a} {y-46+i*17}l{-a*.5} -5','#d9c08a',3)) for i in range(5) for a in(-13,13)]
        def er():L(f'M{x} {y-62}v22','#8d5a36',4);[P(f'M{x} {y-40}Q{x+a*.5-8} {y} {x+a} {y+44}Q{x+a*.6+8} {y} {x} {y-40}Z',pick(['#6f9a4a','#4a7a3a','#8fae5a'])) for a in(-34,-20,-6,8,22,36)];R(x-9,y-38,18,9,'#d9362b')
        def re():C(x+3,y+4,40,'#000','opacity=".15"');C(x,y,40,'#7a4a2c');C(x,y,33,'#fffaf0');[L(f'M{x+26*math.cos(i*.5236):.0f} {y+26*math.sin(i*.5236):.0f}L{x+30*math.cos(i*.5236):.0f} {y+30*math.sin(i*.5236):.0f}','#4a3a30',3) for i in range(12)];L(f'M{x} {y}V{y-22}M{x} {y}l14 8','#2b2b33',4);C(x,y,4,'#d9362b')
        def qu():R(x-44,y-34,88,68,'#a5733a');R(x-37,y-27,74,54,'#a9dcf0');P(f'M{x-37} {y+27}V{y+4}Q{x-10} {y-14} {x+10} {y+4}T{x+37} {y}V{y+27}Z','#7dad52');C(x+18,y-12,8,'#ffe08a');cot(x-24,y+18,22,18,'#fff')
        [pl,al,er,re,qu][n%5]();return
    if r<SK:
        if GR=='night':
            for i in range(3):a,b,s=x+rnd(-50,50),y+rnd(-50,50),rnd(7,15);P(f'M{a} {b-s}L{a+s*.25} {b-s*.25}L{a+s} {b}L{a+s*.25} {b+s*.25}L{a} {b+s}L{a-s*.25} {b+s*.25}L{a-s} {b}L{a-s*.25} {b-s*.25}Z','#ffe9a8')
            if n%2:pc(x,y,.42,'#4a5aa0','#38488c')
        else:[lambda:pc(x,y,.7,'#fff','#d5e6ee'),lambda:birds((x-36,y-24,1.8),(x+22,y-4,1.6),(x-10,y+34,1.5),(x+44,y+44,1.3),(x-50,y+30,1.1)),lambda:gull(x,y,1.35,1 if c%2 else -1),lambda:(pc(x-26,y-32,.42,'#fff','#d5e6ee'),pc(x+26,y+32,.46,'#fff','#d5e6ee')),lambda:balloon(x,y,1,col)][n%5]()
        return
    if r==2:                                          # the band between sky and foreground
        if GR in('sea','lake'):[lambda:sail(x,y+40,.55,pick(['#fff','#f4b41a','#d9362b'])),lambda:gull(x,y,1.2),lambda:birds((x-36,y-24,1.8),(x+22,y-4,1.6),(x-10,y+34,1.5)),lambda:sail(x,y+44,.6,'#fff',f=-1)][n%4]()
        else:[lambda:rt(x,y+70,1),lambda:cot(x-34,y+60,68,56,'#fff'),lambda:birds((x-36,y-24,1.8),(x+22,y-4,1.6),(x-10,y+34,1.5)),lambda:cyp(x,y+72,140)][n%4]()
        return
    y+=34
    if GR=='sea':[lambda:sail(x,y+18,.62,pick(['#fff','#f4b41a','#d9362b'])),lambda:rowboat(x,y,.95,pick(['#d9362b','#2c7fd0','#1b8a4b'])),lambda:dolphin(x,y-10,.8),lambda:gull(x,y-20,1.2)][n%4]()
    elif GR=='lake':[lambda:sail(x,y+18,.62,pick(['#fff','#f4b41a','#d9362b'])),lambda:(duck(x-24,y-20,1.25),duck(x+26,y+14,1.25,-1)),lambda:rowboat(x,y,.95,pick(['#d9362b','#2c7fd0','#1b8a4b'])),lambda:([E(x+a,y+b,24,9,'#4a9a4b') for a,b in((-24,0),(22,-14),(18,16))],[C(x+a,y+b,8,'#f58ac2') for a,b in((-20,-6),(24,-20))])][n%4]()
    elif GR in('floor','night'):[lambda:pot(x,y+26,1.45,pick([('#d9362b','#ff8a7a'),('#f4b41a','#fff'),('#8a5ad0','#c3a5ee'),('#e2618a','#fff')])),lambda:(pigeon(x-30,y,1.1),pigeon(x+30,y+22,1.1,-1,'#e8ecf0'),pigeon(x+20,y-28,.9)),lambda:cat(x,y+24,1.05,*pick([('#e08a3a','#b9682a'),('#fff','#c9c2b6'),('#4a4a55','#2f2f38')])),lambda:dog(x,y+24,.95,*pick([('#d9a866','#7a5636'),('#fff','#8a5a36')])),lambda:(C(x,y,24,'#d9362b'),P(f'M{x-23} {y-7}Q{x} {y+12} {x+23} {y-7}L{x+24} {y+3}Q{x} {y+24} {x-24} {y+3}Z','#fff'))][n%5]()
    elif GR=='table':[lambda:(E(x,y,44,17,'#fff'),E(x,y-1,34,12,'#dfe8f7'),[C(x+a,y-5+b,7.5,pick(['#5a7a2a','#3a2a3a'])) for a,b in((-14,0),(0,-3),(14,0),(-6,5),(9,6))]),lambda:bread(x,y+14,1),lambda:(C(x-14,y,20,'#d9362b'),C(x+18,y+6,19,'#a5c83a'),L(f'M{x-14} {y-16}v-12M{x+18} {y-11}v-11','#6b4a34',3)),lambda:orange(x,y,25),lambda:grapes(x,y+20,.95)][n%5]()
    elif GR=='none':return
    else:[lambda:(bush(x,y,27,'#2e7a45','#4a9a4b','#7dbb52'),daisies(x-26,x+26,y-24,y+12,9,('#fff','#f4b41a'))),lambda:(rock(x-14,y+16,27),rock(x+24,y+20,18,'#cfc8ba'),tufts(x-50,x+50,y+14,y+30,5)),lambda:rabbit(x,y+16,1.15,1 if c%2 else -1),lambda:(daisies(x-50,x+50,y-36,y+36,13,pick([('#d9362b','#ff8a7a'),('#8a5ad0','#c3a5ee'),('#fff','#ffd23f')]),7)),lambda:(butterfly(x-20,y-20,1.3,'#f4b41a'),butterfly(x+26,y+16,1.1,'#e2618a'),tufts(x-40,x+40,y+20,y+40,5))][n%5]()
def save(id):
    import os
    for a in json.loads(os.environ.get('EXTRA','[]')):deco(*a)
    p=f'/home/claude/drawing/scenes/{id}.svg';finish(p);return p
def mas(x,y,w,h,c,sh=.22,n=None):
    """plain stone block; x left, y foot"""
    R(x,y-h,w,h,c[0]);R(x,y-h,w*sh,h,c[1],'opacity=".8"');bricks(x+w*sh,y-h,w*(1-sh),h,n if n is not None else int(w*h/900),c[1],.45)
def poly(ps,f,e=''):P('M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z',f,e)
def pbricks(ps,c,n,op=.45):
    k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';xs=[p[0] for p in ps];ys=[p[1] for p in ps];A(f'<clipPath id="q{k}"><path d="{d}"/></clipPath><g clip-path="url(#q{k})">');bricks(min(xs),min(ys),max(xs)-min(xs),max(ys)-min(ys),n,c,op);Z()
def smerl(x0,y0,x1,y1,c,n,k=9,pt=False):
    """merlons along a sloping wall top"""
    for i in range(n):
        t=(i+.5)/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t
        if pt:P(f'M{x-k*.55} {y+3}V{y-k}L{x} {y-k*1.7}L{x+k*.55} {y-k}V{y+3}Z',c[0]);P(f'M{x-k*.55} {y+3}V{y-k}L{x} {y-k*1.7}V{y+3}Z',c[1],'opacity=".5"')
        else:R(x-k*.55,y-k*1.1,k*1.1,k*1.1+4,c[0]);R(x-k*.55,y-k*1.1,k*.4,k*1.1+4,c[1])
def checker(y,to=900,a='#efe9dc',b='#5d5a5a',vx=450,n=11,z=3.2):
    ground(y,a,'#d9d2c2',to);rows=[y];d=13
    while rows[-1]<to:rows.append(rows[-1]+d);d*=1.32
    X=lambda i,yy:vx+i*46*(1+(z-1)*(yy-y)/(to-y))
    for j in range(len(rows)-1):
        for i in range(-n,n):
            if (i+j)%2:p,q=rows[j],rows[j+1];P(f'M{X(i,p):.0f} {p:.0f}L{X(i+1,p):.0f} {p:.0f}L{X(i+1,q):.0f} {q:.0f}L{X(i,q):.0f} {q:.0f}Z',b)
def rooster(x,y,s,c='#c9d2d8'):G(x,y,s);P('M-18 0Q-26 -16 -14 -22Q-6 -14 4 -16Q8 -28 16 -26L22 -22L16 -20Q18 -4 6 0Z',c);P('M-14 -22Q-30 -34 -34 -20Q-28 -10 -18 -6Z',c);P('M12 -27l2 -7l4 5l4 -4l-1 8Z','#d9362b');R(-3,0,3,12,c);Z()
