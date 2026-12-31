start('day',83,10)
GR='none'
# workshop: rugs hanging on a white wall, women embroidering
R(0,0,900,520,'#fffaf0');R(0,470,900,50,'#2c6fd0');R(0,0,900,34,'#7a4a2c');[R(x,0,26,54,'#8d5a36') for x in(120,430,740)]
def rug(x,y,w,h,b,f,c1,c2,k=0,sk=None):
    """x,y top left"""
    m=min(w,h);[L(f'M{x+i*8+4} {y+h}v13','#efe0bd',3) for i in range(int(w//8))];[L(f'M{x+i*8+4} {y}v-9','#efe0bd',3) for i in range(int(w//8))]
    R(x,y,w,h,b);R(x+m*.05,y+m*.05,w-m*.1,h-m*.1,c1);R(x+m*.08,y+m*.08,w-m*.16,h-m*.16,b);R(x+m*.22,y+m*.22,w-m*.44,h-m*.44,c1);R(x+m*.25,y+m*.25,w-m*.5,h-m*.5,f)
    def fl(a,q,r,c,d):[C(a+r*math.cos(t),q+r*math.sin(t),r*.62,c) for t in[i*1.047 for i in range(6)]];C(a,q,r*.62,d)
    nx=max(3,int(w/(m*.16)));ny=max(3,int(h/(m*.16)));r=m*.032
    for i in range(nx+1):
        a=x+m*.15+(w-m*.3)*i/nx;[(fl(a,q,r,c1,c2) if i%2==0 else P(f'M{a} {q-r*1.7}L{a+r*1.7} {q}L{a} {q+r*1.7}L{a-r*1.7} {q}Z',c2)) for q in(y+m*.15,y+h-m*.15)]
    for j in range(1,ny):
        q=y+m*.15+(h-m*.3)*j/ny;[(fl(a,q,r,c1,c2) if j%2==0 else P(f'M{a} {q-r*1.7}L{a+r*1.7} {q}L{a} {q+r*1.7}L{a-r*1.7} {q}Z',c2)) for a in(x+m*.15,x+w-m*.15)]
    cx,cy=x+w/2,y+h/2
    if k==0:
        P(f'M{cx} {cy-h*.22}Q{cx+w*.06} {cy-h*.08} {cx+w*.2} {cy}Q{cx+w*.06} {cy+h*.08} {cx} {cy+h*.22}Q{cx-w*.06} {cy+h*.08} {cx-w*.2} {cy}Q{cx-w*.06} {cy-h*.08} {cx} {cy-h*.22}Z',b);fl(cx,cy,m*.06,c1,c2);[fl(cx+a*w*.12,cy+q*h*.0,m*.028,c2,c1) for a in(-1,1) for q in(0,)]
        for s in(-1,1):
            for t in(-1,1):a,q=cx+s*w*.17,cy+t*h*.18;fl(a,q,m*.04,c2,c1);L(f'M{a} {q}q{s*w*.05:.0f} {t*h*.04:.0f} {s*w*.02:.0f} {t*h*.08:.0f}','#4a8a4a',m*.014)
    elif k==1:
        for i in range(3):
            for j in range(3):a=cx+(i-1)*w*.16;q=cy+(j-1)*h*.17;(fl(a,q,m*.045,c2,c1) if (i+j)%2==0 else (P(f'M{a} {q+m*.06}q{-m*.09:.0f} {-m*.02:.0f} {-m*.05:.0f} {-m*.1:.0f}q{m*.05:.0f} {m*.02:.0f} {m*.05:.0f} {m*.1:.0f}q0 {-m*.08:.0f} {m*.05:.0f} {-m*.1:.0f}q{m*.04:.0f} {m*.08:.0f} {-m*.05:.0f} {m*.1:.0f}Z','#4a8a4a'),C(a,q-m*.04,m*.028,c1)))
    else:
        for s in(-1,1):G(cx+s*w*.13,cy,m*.0035,s);P('M-30 14Q-34 -12 0 -16Q18 -34 34 -26Q46 -14 34 -6Q30 14 0 20Q-20 22 -30 14Z',c2);P('M-28 12Q-60 -10 -72 14Q-50 26 -28 18Z',c1);C(34,-18,3.4,'#fff');P('M42 -18l14 4l-14 4Z','#e2a03a');L('M-4 20v16M8 18v16','#e2a03a',4);Z()
        fl(cx,cy-h*.17,m*.05,c1,c2);fl(cx,cy+h*.17,m*.05,c1,c2);L(f'M{cx} {cy-h*.12}V{cy+h*.12}','#4a8a4a',m*.02)
rug(40,70,240,370,'#1f3f7a','#f4e3bf','#d9a43a','#c0392b',0);rug(330,70,240,370,'#a8332a','#f7ead0','#e8c05a','#2c5fb8',1);rug(620,70,240,370,'#2f6a4a','#f4e3bf','#e8c05a','#c0392b',2)
for x in(40,330,620):R(x-10,52,260,10,'#5a3420');[C(a,57,7,'#c98a4a') for a in(x-12,x+252)]
# floor of red tiles and a long rug
ground(520,'#d98a5a','#b5623a');[L(f'M{450+i*50} 520L{450+i*180} 900','#9c4f2c',2.4,'opacity=".7"') for i in range(-10,11)];q=520;d=16
while q<900:L(f'M0 {q}H900','#9c4f2c',2.4,'opacity=".7"');q+=d;d*=1.36
def roll(x,y,w,c1,c2,c3):
    E(x+w/2,y+3,w*.55,8,'#000','opacity=".18"');R(x,y-44,w,46,c1);[R(x+a*w,y-44,w*.07,46,c2) for a in(.1,.3,.5,.7)];[C(x+w*b,y-21,8,c3) for b in(.235,.435,.635)];E(x+w,y-21,13,23,c2);E(x+w,y-21,9,16,c1);E(x+w,y-21,4,8,c2)
roll(4,584,128,'#a8332a','#f7ead0','#e8c05a');roll(24,540,104,'#1f3f7a','#e8c05a','#f7ead0')
G(226,590,1);R(-56,-60,112,60,'#8d5a36','rx="5"');P('M-60 -58Q0 -92 60 -58Z','#a56a40');R(-56,-42,112,5,'#6b3f28');R(-10,-50,20,18,'#e8b53a','rx="3"');[C(a,-18,9,'#c0392b') or C(a,-18,4,'#f4d57a') for a in(-36,36)];Z()
def fold(x,y,cs):[(R(x-50+i*3,y-16*(i+1),100-i*6,15,c,'rx="6"'),[C(x-34+i*3+q*17,y-8-16*i,3.4,'#f7ead0') for q in range(5)]) for i,c in enumerate(cs)]
R(318,560,130,12,'#7a4a2c');R(326,572,10,34,'#5a3420');R(430,572,10,34,'#5a3420');fold(383,560,('#2f6a4a','#c0392b','#1f3f7a','#e8a02c'))
G(530,600,1);L('M-34 0L-12 -52M34 0L18 -52','#7a4a2c',7);L('M-40 -48L40 -56','#8d5a36',9);C(20,-88,40,'none','stroke="#8d5a36" stroke-width="8"');[L(f'M20 -88L{20+38*math.cos(a):.0f} {-88+38*math.sin(a):.0f}','#a56a40',3) for a in[i*.785 for i in range(8)]];C(20,-88,7,'#5a3420');L('M-30 -52V-100','#8d5a36',6);E(-30,-94,9,15,'#f7ead0');L('M-30 -84Q0 -60 20 -54','#f7ead0',2);Z()
pot(690,600,1.4,('#d9362b','#ff8a7a'));roll(764,596,110,'#2f6a4a','#e8c05a','#f7ead0');roll(780,552,90,'#e8a02c','#fff','#c0392b')
G(826,740,1);R(-34,-92,9,92,'#6b3f28');R(26,-44,8,44,'#6b3f28');R(-34,-48,70,10,'#8d5a36');R(-36,-94,13,8,'#8d5a36');[R(-30,-86+i*14,0,0,'#000') for i in range(1)];E(4,-50,34,9,'#d9a43a');P('M-26 -54Q4 -80 34 -54Z','#c0392b');[C(-10+i*14,-62,4,'#f7ead0') for i in range(3)];Z()
def wsit(x,y,s,top,sk,hair,skin,rg,f=1,bun=True):
    """a woman sitting with a rug on her knees"""
    G(x,y,s,f);R(-34,-60,8,60,'#6b3f28');R(24,-60,8,60,'#6b3f28');R(-36,-66,72,9,'#8d5a36');R(-38,-130,8,70,'#6b3f28');R(-38,-130,8,6,'#8d5a36');Z();n=len(o)
    A(f'<clipPath id="ws{n}"><rect x="{x-90*s}" y="{y-230*s}" width="{180*s}" height="{165*s}"/></clipPath><g clip-path="url(#ws{n})">');person(x,y,150*s,top,sk,hair,skin,skirt=True,f=f,bun=bun,arms=[('M-18 -108Q-32 -90 -14 -80',None),('M18 -108Q34 -96 20 -84',None)]);Z()
    G(x,y,s,f);P('M-30 -72Q10 -84 50 -70L60 -8Q10 8 -34 -4Z',rg[0]);P('M-24 -66Q10 -76 44 -64L52 -16Q10 -4 -28 -12Z',rg[1]);[(C(a,b,5.5,rg[2]),C(a,b,2.2,'#fff')) for a,b in((-12,-54),(10,-58),(32,-52),(-14,-32),(10,-36),(36,-30),(12,-16))];[L(f'M{a} {b}q6 -8 12 -2','#4a8a4a',2.6) for a,b in((-6,-44),(16,-46),(-4,-22),(18,-24))];C(-14,-80,6,skin);C(20,-84,6,skin);L('M20 -86L36 -104','#c9d2d8',2);L('M36 -104Q50 -90 24 -70',rg[2],1.6);R(-32,-10,14,12,'#2b2b33','rx="4"');R(30,-6,14,10,'#2b2b33','rx="4"');Z()
wsit(170,800,1.5,'#2c7fd0','#5a4a40','#b9b4ad',SKIN[0],('#a8332a','#f7ead0','#2c5fb8'))
wsit(410,840,1.55,'#e2618a','#5a4a40','#4a3426',SKIN[1],('#1f3f7a','#f4e3bf','#c0392b'),-1)
wsit(660,800,1.5,'#1b8a4b','#5a4a40','#c98a4a',SKIN[0],('#2f6a4a','#f7ead0','#d9a43a'),-1)
# baskets of wool
def wool(x,y,s,cs):G(x,y,s);E(0,2,56,10,'#000','opacity=".2"');P('M-50 -34H50L40 0H-40Z','#c98a4a');[L(f'M{-46+i*12} -32l3 30','#a5662a',2) for i in range(8)];L('M-46 -20H46','#a5662a',2);[(C(a,b,19,c),L(f'M{a-15} {b-4}q15 -10 30 0M{a-14} {b+5}q14 8 28 0M{a-6} {b-17}q-6 16 4 34','#000',1.6,'opacity=".22"')) for a,b,c in zip((-32,0,32,-16,16),(-40,-44,-40,-62,-62),cs)];Z()
wool(540,860,1.15,('#c0392b','#e8c05a','#2c5fb8','#2f6a4a','#f7ead0'));wool(820,850,1.2,('#2c7fd0','#d9a43a','#a8332a','#8a5ad0','#fff'));wool(60,880,1.1,('#e8c05a','#c0392b','#2f6a4a','#f7ead0','#2c5fb8'));cat(290,884,.95,'#fff','#c9c2b6');C(340,872,14,'#c0392b');L('M340 872Q300 900 250 880','#c0392b',2.4)
