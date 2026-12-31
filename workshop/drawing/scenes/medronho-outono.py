# from the photo: open hand full of round grainy fruits, red, orange and yellow; around it the serra de Monchique with medronho trees that carry ripe fruit and white bell flowers at the same time, pickers with baskets
RK=('#c99a68','#8f6440','#e8c594','#b07f50','#d9ae7c')
def crag(pts,cs=RK,seed=1,dens=900,k0=16,k1=46,bed=0,bc='#7a5232',e=''):
    """cliff of broken stone; bed: number of layers"""
    q=random.Random(seed);d='M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'Z';P(d,cs[0],e);xs=[p[0] for p in pts];ys=[p[1] for p in pts];k=len(o);A(f'<clipPath id="k{k}"><path d="{d}"/></clipPath><g clip-path="url(#k{k})">')
    for _ in range(int((max(xs)-min(xs))*(max(ys)-min(ys))/dens)):
        x,y=q.uniform(min(xs)-20,max(xs)),q.uniform(min(ys),max(ys));w=q.uniform(k0,k1);P(f'M{x:.0f} {y:.0f}l{w*.4:.0f} {-w*.5:.0f}l{w*.4:.0f} {w*.4:.0f}l{-w*.1:.0f} {w*1.1:.0f}l{-w*.5:.0f} {w*.2:.0f}Z',q.choice(cs[1:]),f'opacity="{q.uniform(.35,.7):.2f}"')
    for i in range(bed):
        y=min(ys)+(i+.6)*(max(ys)-min(ys))/bed+q.uniform(-4,4);x=min(xs)
        while x<max(xs):w=q.uniform(40,120);L(f'M{x:.0f} {y:.0f}q{w*.5:.0f} {q.uniform(-6,6):.0f} {w*.85:.0f} {q.uniform(-4,4):.0f}',bc,q.uniform(1.6,3.2),f'opacity="{q.uniform(.3,.6):.2f}"');x+=w
    Z()
def foam(x,y,w,s=1,seed=1):
    q=random.Random(seed)
    for i in range(int(w/(9*s))):t=i/(w/(9*s));C(x+w*t,y+q.uniform(-4,5)*s+math.sin(t*3.14)*6*s,q.uniform(5,10)*s,q.choice(('#fff','#e4f3f4','#fff')))
def crest(x,y,w,s=1,c='#eef9f8',c2='#a9dbd8'):
    L(f'M{x} {y}q{w*.12} {-13*s} {w*.25} {-3*s}t{w*.25} 0t{w*.25} 0t{w*.25} 0',c,5*s);L(f'M{x+w*.06} {y+7*s}q{w*.12} {-9*s} {w*.24} {-2*s}t{w*.24} 0t{w*.24} 0',c2,3*s,'opacity=".8"')
skyf('fallgold',1123,460);GR='grass';SK=1
lowsun(436,86,40);pc(330,128,.01) if 0 else None;pc(560,60,.6,'#fff8ea','#f0cfa5');vee(330,56,1,9);birds((640,120,1.1),(350,150,1),(530,150,.9))
ridge(220,26,'#a5a9b5',4);ridge(262,20,'#8f9a7f',9)
P('M0 330Q120 236 300 262Q430 210 560 246Q720 216 900 300V600H0Z','#7f8a55');woods(300,40,12,22,34,0,900);random.seed(12)
with evergreen():[bush(x,y,r,'#3f6f45','#55854f','#7aa55f') for x,y,r in((90,322,24),(170,300,18),(620,280,18),(760,290,22),(850,320,26),(480,268,14))]
# white Monchique on the slope
town(lambda x:262+abs(x-430)*.18,300,590,300,372,24,wall=['#fffdf6','#fff','#fbf0dc'],w0=26,w1=42,h0=24,h1=36);bell(438,322,.42,'#fffdf6');smoke(520,290,90,14,.4)
P('M0 420Q160 350 330 380T640 384T900 400V900H0Z','#a59a52');[L(f'M{x} {y}q{w*.5} {-10} {w} 2','#cfb98a',5) for x,y,w in((20,430,240),(330,410,220),(600,420,280),(60,480,200),(640,476,230))];woods(396,18,9,16,8,0,900,cs=('#c98a2f','#b5653a','#e0b84a','#8f8a3a'))
GP('M0 500Q200 460 450 486T900 480V900H0Z','#9a8f4a','#6f6a35')
FR=('#d9281c','#e8391f','#f0702a','#f7a52a','#f2c23a')
def arb(x,y,r,c,dot=False,seed=1):
    """ripe medronho: round, with a skin of tiny bumps"""
    q=random.Random(seed);b=_h(c);dk=_x([v*.72 for v in b]);lt=_x([min(1,v*1.08+.12) for v in b])
    [L(f'M{x+r*.94*math.cos(a):.1f} {y+r*.94*math.sin(a):.1f}L{x+r*1.06*math.cos(a):.1f} {y+r*1.06*math.sin(a):.1f}',dk,1.6) for a in(i*6.283/54 for i in range(54))]
    C(x,y,r,dk);C(x-r*.03,y-r*.04,r*.95,c);n=int(r*2.6)
    for i in range(n):
        t=math.sqrt((i+.5)/n)*.92*r;a=i*2.39996;px,py=x+t*math.cos(a),y+t*math.sin(a);C(px+.8,py+1,r*.05,dk,'opacity=".7"');C(px-.4,py-.5,r*.042,lt)
    E(x-r*.34,y-r*.4,r*.26,r*.17,'#fff','opacity=".28" transform="rotate(-35 %d %d)"'%(x-r*.34,y-r*.4))
    if dot:C(x+dot[0]*r,y+dot[1]*r,r*.12,'#5a2a18');C(x+dot[0]*r,y+dot[1]*r,r*.05,'#f0d2a0')
def lf(x,y,s,r,c='#2f6a3c',c2='#4f8f4a'):
    """leathery leaf with fine teeth"""
    G(x,y,s,1,r);P('M0 0L6 -10L5 -12L11 -22L9 -24L15 -36L12 -38L15 -52L11 -54L10 -66L0 -84L-10 -66L-11 -54L-15 -52L-12 -38L-15 -36L-9 -24L-11 -22L-5 -12L-6 -10Z',c);P('M0 0L6 -10L5 -12L11 -22L9 -24L15 -36L12 -38L15 -52L11 -54L10 -66L0 -84Z',c2);L('M0 4V-76','#d9c98a',1.8);[L(f'M0 {-14-i*12}l{8} -8M0 {-14-i*12}l-8 -8','#a9c07a',1,'opacity=".6"') for i in range(5)];Z()
def bells(x,y,s,n=9,seed=1):
    """hanging bunch of small white bell flowers"""
    q=random.Random(seed);L(f'M{x} {y}q{4*s} {20*s} 0 {46*s}','#a5502f',2.4*s)
    for i in range(n):
        a=x+q.uniform(-24,24)*s*(1-.05*i);b=y+(8+i*6.5)*s;L(f'M{x+2*s} {b-9*s}L{a} {b-4*s}','#b5653a',1.6*s);P(f'M{a-7*s} {b}Q{a-8*s} {b+13*s} {a-3.5*s} {b+16*s}H{a+3.5*s}Q{a+8*s} {b+13*s} {a+7*s} {b}Q{a} {b-8*s} {a-7*s} {b}Z','#fffaf0');P(f'M{a-7*s} {b}Q{a-8*s} {b+13*s} {a-3.5*s} {b+16*s}H{a-1*s}Q{a-5*s} {b+6*s} {a-3*s} {b-4*s}Z','#e3dcc4');R(a-4.6*s,b+15*s,9.2*s,2.8*s,'#f3c9b9')
def shrub(x,y,s,seed=1):
    """a strawberry tree: red-brown stems, dark leaves, fruit of three colours, white flowers"""
    q=random.Random(seed)
    [L(f'M{x+a*s} {y}Q{x+b*s} {y-50*s} {x+c_*s} {y-104*s}','#a5502f',w*s) for a,b,c_,w in((-6,-10,-44,9),(4,4,2,10),(10,24,48,8))]
    for a,b,r in((-62,-104,34),(60,-108,36),(-24,-140,42),(30,-146,40),(0,-108,44),(-46,-78,26),(48,-76,26)):bush(x+a*s,y+b*s,r*s,'#2f5f38','#417a45','#6a9f55')
    for _ in range(int(40*min(1.4,s))):a=q.uniform(0,6.283);t=math.sqrt(q.random());px,py=x+88*s*t*math.cos(a),y+(-112+66*t*math.sin(a))*s;C(px+1,py+1.4,6.4*s,'#6a2015','opacity=".5"');C(px,py,6*s,q.choice(FR));C(px-1.6*s,py-1.8*s,1.7*s,'#fff','opacity=".55"')
    for _ in range(int(12*min(1.4,s))):
        a=q.uniform(0,6.283);t=math.sqrt(q.random());px,py=x+80*s*t*math.cos(a),y+(-112+60*t*math.sin(a))*s;[C(px+u*s,py+v*s,3*s,'#fffaf0') for u,v in((0,0),(5,2),(-4,3),(1,6))]
with evergreen():
    shrub(300,520,.72,3);shrub(610,516,.7,4);shrub(100,560,1.05,5);shrub(790,566,1.12,6)
litter(0,900,520,600,20,1.2)
# pickers: a man with a tin bucket, a woman with a basket on her arm
person(212,680,196,'#3f6f8f','#5a4a3a','#8d8a86',SKIN[1],arms=[('M-18 -108Q-40 -122 -52 -146',None),(HOLDR,None)],hat='flat',neck='#c9452f');person(806,690,194,'#c9603a','#4a5a7a','#4a3426',SKIN[0],arms=[('M-18 -108Q-40 -122 -50 -146',None),(HOLDR,None)],scarf='#e8b23a',apron='#f3e6cd')
def med(x,y,s,handle=True):
    k=len(o);G(x,y,s);E(2,2,38,7,'#000','opacity=".2"')
    if handle:L('M-26 -28Q0 -84 26 -28','#8d5a30',5)
    q=random.Random(int(x));[C(q.uniform(-26,26),-32-q.uniform(0,14),7.5,q.choice(FR)) for _ in range(34)];[C(q.uniform(-24,24),-34-q.uniform(0,12),1.8,'#fff','opacity=".6"') for _ in range(12)];P('M-34 -30H34L25 0H-25Z','#c08a4a');[L(f'M{-31+i*2.2} {-22+i*7}H{31-i*2.2}','#8d5a30',2.2) for i in range(4)];[L(f'M{-26+i*13} -30L{-20+i*10} 0','#e0b06a',2) for i in range(5)];R(-36,-33,72,6,'#a5703a','rx="3"');Z();KEEP.append((k,len(o)))
med(250,690,.9);med(862,700,.9)
# ---- the big hand
W=lambda x,y:(x*1.06+176,y*1.06+522);SKN='#f0c09a';SKD='#d99a72';SKL='#ffdcbf'
def finger(a,b,w,c=SKN):
    (x0,y0),(x1,y1)=W(*a),W(*b);L(f'M{x0:.0f} {y0:.0f}L{x1:.0f} {y1:.0f}',SKD,w+7);L(f'M{x0:.0f} {y0:.0f}L{x1:.0f} {y1:.0f}',c,w);L(f'M{x0-w*.2:.0f} {y0:.0f}L{x1-w*.2:.0f} {y1+4:.0f}',SKL,w*.3,'opacity=".7"')
    for t in(.42,.72):x,y=x0+(x1-x0)*t,y0+(y1-y0)*t;L(f'M{x-w*.34:.0f} {y:.0f}q{w*.34:.0f} 8 {w*.68:.0f} 0',SKD,3)
P('M640 690Q712 720 700 790Q694 850 670 900H640Z',SKD)
finger((452,280),(500,38),64);finger((400,220),(436,-44),70);finger((330,210),(364,-78),72);finger((256,210),(276,-58),70)
x0,y0=W(118,250);x1,y1=W(180,66);L(f'M{x0:.0f} {y0:.0f}Q{x0+4:.0f} {y0-90:.0f} {x1:.0f} {y1:.0f}',SKD,85);L(f'M{x0:.0f} {y0:.0f}Q{x0+4:.0f} {y0-90:.0f} {x1:.0f} {y1:.0f}',SKN,78);L(f'M{x0-16:.0f} {y0:.0f}Q{x0-10:.0f} {y0-90:.0f} {x1-14:.0f} {y1:.0f}',SKL,20,'opacity=".7"')
P('M262 752Q246 792 214 836Q192 868 184 900H664Q690 850 696 790Q706 716 650 684L300 684Z',SKN);L('M262 762Q246 796 214 836Q192 868 184 900',SKD,4);E(440,800,190,96,SKD,'opacity=".45"');E(440,786,176,86,'#e0a47c','opacity=".6"');L('M276 794Q312 806 332 866M300 716Q300 760 268 800M640 720Q610 800 560 868',SKD,4)
for i,(x,y,r,c,d) in enumerate(((262,238,40,'#e0822a',False),(303,86,49,'#d9281c',(.42,.4)),(384,134,46,'#f0a832',False),(218,148,52,'#cf2318',False),(208,240,51,'#f0882a',False),(312,180,52,'#d9201a',False),(397,226,46,'#e0301c',(.3,-.22)),(318,282,46,'#e8b030',False),(255,312,46,'#f2bd35',False))):X,Y=W(x,y);C(X+4,Y+8,r*1.06,'#7a3a20','opacity=".3"');arb(X,Y,r*1.06,c,d,i)
# ---- branches in front, at the left and at the right
KB=len(o)
L('M-10 60Q80 96 150 70T250 120','#a5502f',9);L('M-10 190Q60 176 130 214','#a5502f',7);L('M910 40Q820 90 760 70T676 130','#a5502f',9);L('M910 210Q840 190 776 232','#a5502f',7)
for x,y,s,r in((30,70,1.1,-30),(70,84,1.1,20),(110,80,1.05,-12),(150,72,1.1,34),(200,92,1.05,8),(240,116,1.1,62),(60,92,1,150),(150,80,1,160),(206,104,.95,140),(20,190,1.1,10),(70,184,1.05,40),(120,206,1.05,70),(40,192,1,160),(100,200,1,196),
 (870,60,1.1,30),(830,78,1.1,-16),(780,72,1.05,14),(740,80,1.1,-34),(700,110,1.05,-60),(850,76,1,206),(760,78,1,196),(716,104,.95,220),(884,200,1.1,-10),(836,194,1.05,-40),(790,222,1.05,-70),(860,198,1,196),(806,214,1,166)):lf(x,y,s,r,*pick((('#2f6a3c','#4f8f4a'),('#27583a','#437f45'),('#3f7a3f','#66a552'))))
[bells(x,y,s,9,i) for i,(x,y,s) in enumerate(((96,92,1.2),(236,126,1.1),(16,206,1.15),(812,84,1.2),(690,128,1.1),(884,216,1.15)))]
for i,(x,y,r,c) in enumerate(((44,138,27,FR[0]),(148,142,30,FR[1]),(188,170,24,FR[3]),(78,262,27,FR[2]),(132,274,29,FR[0]),(182,254,22,FR[4]),(860,136,28,FR[1]),(752,142,30,FR[0]),(716,190,24,FR[2]),(828,268,28,FR[0]),(776,286,27,FR[3]),(872,300,20,FR[4]))):L(f'M{x} {y-r-16}V{y-r+3}','#a5502f',3);arb(x,y,r,c,False,i+20)
KEEP.append((KB,len(o)))
litter(0,190,700,890,10,1.6);litter(720,900,720,890,9,1.6)
# on the ground: full basket, fallen fruit, robin
med(92,878,1.7);med(808,884,1.65);robin(120,742,1.35);robin(760,760,.01) if 0 else None
[arb(x,y,r,c,False,i+50) for i,(x,y,r,c) in enumerate(((22,800,15,FR[0]),(176,846,15,FR[3]),(724,880,15,FR[1]),(884,812,15,FR[2]),(30,884,14,FR[4]),(872,806,.1,FR[3])))];squirrel(752,800,1.05,-1);shroom(40,716,1.2,'#b5652f')
