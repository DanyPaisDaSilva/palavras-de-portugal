start('day',154,10)
GR='table';IN=1
R(0,0,900,900,'#f2dfc0');[L(f'M0 {y}H900','#e6cfa8',2) for y in range(12,900,14)]
def H(x,y,r,c):P(f'M{x} {y+r*.9}Q{x-r*1.4} {y-r*.1} {x-r*.62} {y-r*.72}Q{x-r*.1} {y-r*.9} {x} {y-r*.26}Q{x+r*.1} {y-r*.9} {x+r*.62} {y-r*.72}Q{x+r*1.4} {y-r*.1} {x} {y+r*.9}Z',c)
def F(x,y,r,c,c2='#f4b41a'):[C(x+r*.62*math.cos(a),y+r*.62*math.sin(a),r*.46,c) for a in[i*1.047 for i in range(6)]];C(x,y,r*.36,c2)
def bird(x,y,s,c,c2,f=1):G(x,y,s,f);P('M-30 8Q-30 -14 0 -16Q16 -32 32 -22Q40 -12 30 -4Q26 18 0 20Q-22 22 -30 8Z',c);P('M-28 6Q-56 -8 -66 14Q-46 24 -28 16Z',c2);P('M-10 -4Q4 -12 14 4Q0 14 -14 8Z',c2);C(27,-16,3,'#fff');P('M36 -16l12 4l-12 3Z','#f4b41a');L('M-4 20v12M8 19v12','#d98a1c',3);Z()
def vine_(d,c='#1b8a4b'):L(d,c,4,'stroke-dasharray="7 4"')
def text(x,y,t,sz,c):A(f'<text x="{x}" y="{y}" font-family="Georgia,serif" font-style="italic" font-weight="700" font-size="{sz}" fill="{c}" text-anchor="middle">{t}</text>')
def lenco(x,y,w,r,b1,b2,k,t):
    """an embroidered handkerchief, centre x,y"""
    h=w/2;G(x,y,1,1,r);R(-h+5,-h+7,w,w,'#000','opacity=".16"');n=int(w/15);[ (C(-h+w*(i+.5)/n,-h,7,'#fff'),C(-h+w*(i+.5)/n,h,7,'#fff'),C(-h,-h+w*(i+.5)/n,7,'#fff'),C(h,-h+w*(i+.5)/n,7,'#fff')) for i in range(n)];R(-h,-h,w,w,'#fffdf6')
    m=int(w/22);[ (H(-h+w*(i+.5)/m,-h+17,7,b1 if i%2 else b2),H(-h+w*(i+.5)/m,h-17,7,b1 if i%2 else b2),H(-h+17,-h+w*(i+.5)/m,7,b1 if i%2 else b2),H(h-17,-h+w*(i+.5)/m,7,b1 if i%2 else b2)) for i in range(m)]
    P(f'M{-h+32} {-h+32}H{h-32}V{h-32}H{-h+32}Z','none',f'stroke="{b1}" stroke-width="3.4" stroke-dasharray="8 5"');q=w/300
    if k==0:
        H(0,-6*q,56*q,'#d9281c');H(0,-6*q,44*q,'#fff');H(0,-6*q,34*q,'#d9281c');text(0,4*q,t,24*q,'#fff');bird(-78*q,-54*q,.8*q,'#2c5fb8','#f4b41a');bird(78*q,-54*q,.8*q,'#2c5fb8','#f4b41a',-1)
        for s in(-1,1):vine_(f'M{s*20*q} {80*q}Q{s*60*q} {90*q} {s*84*q} {40*q}');F(s*86*q,34*q,17*q,'#e2418a');F(s*56*q,82*q,14*q,'#8a5ad0');[E(s*a*q,b*q,9*q,4*q,'#1b8a4b') for a,b in((70,66),(40,90),(78,56))]
        F(0,84*q,17*q,'#f07a1c','#d9281c')
    elif k==1:
        P(f'M{-34*q} {90*q}L{-24*q} {40*q}H{24*q}L{34*q} {90*q}Z','#1f5fb8');[C((-20+i*10)*q,66*q,3.4*q,'#fff') for i in range(5)];vine_(f'M0 {40*q}V{-70*q}M0 {10*q}Q{-50*q} {0} {-70*q} {-44*q}M0 {10*q}Q{50*q} {0} {70*q} {-44*q}')
        for a,b,r2,c in((0,-78,24,'#d9281c'),(-72,-50,20,'#e2418a'),(72,-50,20,'#e2418a'),(-36,-14,15,'#f4b41a'),(36,-14,15,'#f4b41a')):F(a*q,b*q,r2*q,c,'#fff' if c=='#f4b41a' else '#f4b41a')
        [E(a*q,b*q,11*q,5*q,'#1b8a4b') for a,b in((-16,20),(16,20),(-54,-14),(54,-14),(12,-36),(-12,-36))];bird(-80*q,50*q,.7*q,'#d9281c','#f4b41a');bird(80*q,50*q,.7*q,'#d9281c','#f4b41a',-1);text(0,(108)*q,t,20*q,'#1f5fb8')
    else:
        [H(38*q*math.cos(a)*1.5,38*q*math.sin(a)*1.5,17*q,c) for a,c in zip([i*.785 for i in range(8)],['#d9281c','#e2418a']*4)];F(0,0,28*q,'#1f5fb8');[bird(sx*82*q,sy*78*q,.55*q,c,'#f4b41a',-sx) for sx,sy,c in((-1,-1,'#1b8a4b'),(1,-1,'#8a5ad0'),(-1,1,'#8a5ad0'),(1,1,'#1b8a4b'))];text(0,(100)*q,t,22*q,'#d9281c');[L(f'M0 {-104*q}q{s*16*q} {10*q} {s*34*q} 0','#1b8a4b',4) for s in(-1,1)];H(0,-98*q,12*q,'#d9281c')
    Z()
lenco(190,190,310,-7,'#d9281c','#1f5fb8',0,'Amor');lenco(560,170,270,6,'#1b8a4b','#d9281c',1,'Meu bem');lenco(800,360,250,-9,'#1f5fb8','#e2418a',2,'Saudade')
lenco(470,560,330,4,'#8a5ad0','#d9281c',2,'Para ti');lenco(150,540,250,8,'#e2418a','#1b8a4b',1,'Coração')
# hand embroidering in a hoop
C(730,680,158,'#000','opacity=".12"');C(724,672,150,'#fffdf6');H(724,664,70,'#d9281c');H(724,664,54,'#fffdf6');H(724,664,40,'#e2418a');bird(650,740,.9,'#1f5fb8','#f4b41a');bird(796,740,.9,'#1f5fb8','#f4b41a',-1);F(724,768,20,'#f4b41a','#d9281c');F(640,620,16,'#8a5ad0');F(806,620,16,'#8a5ad0');vine_('M640 640Q650 690 690 740M806 640Q796 690 758 740');C(724,672,150,'none','stroke="#c98a4a" stroke-width="15"');C(724,672,143,'none','stroke="#e8b87a" stroke-width="3"');R(712,508,24,20,'#d9a43a','rx="4"');L('M760 610L826 520','#aab8c2',5);C(828,517,5,'none','stroke="#aab8c2" stroke-width="3"');L('M828 517Q880 560 860 640T880 760','#d9281c',3)
# wool threads, scissors, pin cushion, dried lavender
def nov(x,y,c,c2):R(x-13,y-46,26,46,c);[L(f'M{x-13} {y-42+i*8}l26 5',c2,2) for i in range(6)];R(x-18,y-54,36,10,'#c98a4a');R(x-18,y-4,36,10,'#a5673a')
[nov(60+i*56,850+(i%2)*14,*c) for i,c in enumerate((('#d9281c','#a81c12'),('#1f5fb8','#17458a'),('#1b8a4b','#12633a'),('#f4b41a','#c98a14'),('#e2418a','#b02a66')))]
G(410,810,1.1,1,28);C(-16,34,15,'none','stroke="#d9281c" stroke-width="8"');C(18,34,15,'none','stroke="#d9281c" stroke-width="8"');P('M-10 20L12 -60L4 4L14 22Z','#c9d2d8');P('M12 20L-10 -60L-2 4L-12 22Z','#aab8c2');C(1,4,4,'#5a6a74');Z()
G(500,850,1);E(3,6,44,16,'#000','opacity=".15"');P('M-40 0Q-44 -34 0 -36Q44 -34 40 0Q0 18 -40 0Z','#d9281c');F(0,-14,12,'#fff');[ (L(f'M{a} -26l{b} -24','#aab8c2',2.4),C(a+b,-51,5,c)) for a,b,c in((-22,-8,'#f4d03a'),(-6,-2,'#2c7fd0'),(12,4,'#fff'),(26,10,'#1b8a4b'))];Z()
[ (L(f'M{x} 890Q{x-10} 850 {x+a} 800','#5a8a4a',4),[C(x+a+rnd(-7,7),800-i*8,5,pick(['#8a6ad0','#b5a0ee'])) for i in range(7)]) for x,a in((590,-16),(600,0),(612,14),(622,28))]
