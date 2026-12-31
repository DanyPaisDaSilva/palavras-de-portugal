# from the photo: two women with rucksacks stand on the damp path and look along the levada: the narrow channel with fast white water curves down at their right, stone steps with thin metal posts and two wires climb beside it, twisted mossy branches arch over it, big ferns hang from the bank; the forest stays green in October, the light is golden
import re
skyf('fallgold',616,900);GR='none';SK=0;FALL=False
def crag(pts,cs,seed=1,dens=900,k0=16,k1=46,bed=0,bc='#7a5232',lean=0,e=''):
    """rock face of broken stone inside the outline pts; bed: number of layers, lean: how much the layers sink to the right"""
    q=random.Random(seed);d=pts if isinstance(pts,str) else 'M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'Z';P(d,cs[0],e);ns=[float(v) for v in re.findall(r'-?\d+\.?\d*',d)] if isinstance(pts,str) else [v for p in pts for v in p];xs=ns[0::2];ys=ns[1::2];k=len(o);A(f'<clipPath id="k{k}"><path d="{d}"/></clipPath><g clip-path="url(#k{k})">')
    for _ in range(int((max(xs)-min(xs))*(max(ys)-min(ys))/dens)):
        x,y=q.uniform(min(xs)-20,max(xs)),q.uniform(min(ys),max(ys));w=q.uniform(k0,k1);P(f'M{x:.0f} {y:.0f}l{w*.4:.0f} {-w*.5:.0f}l{w*.4:.0f} {w*.4:.0f}l{-w*.1:.0f} {w*1.1:.0f}l{-w*.5:.0f} {w*.2:.0f}Z',q.choice(cs[1:]),f'opacity="{q.uniform(.35,.7):.2f}"')
    for i in range(bed):
        y=min(ys)+(i+.6)*(max(ys)-min(ys))/bed+q.uniform(-4,4);x=min(xs)
        while x<max(xs):w=q.uniform(40,120);L(f'M{x:.0f} {y+(x-min(xs))*lean:.0f}q{w*.5:.0f} {q.uniform(-6,6):.0f} {w*.85:.0f} {w*.85*lean+q.uniform(-4,4):.0f}',bc,q.uniform(1.6,3.2),f'opacity="{q.uniform(.3,.6):.2f}"');x+=w
    Z()
def clipd(d):k=len(o);A(f'<clipPath id="z{k}"><path d="{d}"/></clipPath><g clip-path="url(#z{k})">')
def foam(x,y,w,s=1,seed=1,slope=0):
    q=random.Random(seed);n=max(2,int(w/(9*s)))
    for i in range(n):t=i/n;C(x+w*t,y+w*t*slope+q.uniform(-4,5)*s,q.uniform(4,9)*s,q.choice(('#fff','#e4f3f4','#fff')))
def crest(x,y,w,s=1,c='#eef9f8',c2='#a9dbd8'):
    L(f'M{x} {y}q{w*.12} {-13*s} {w*.25} {-3*s}t{w*.25} 0t{w*.25} 0t{w*.25} 0',c,5*s);L(f'M{x+w*.06} {y+7*s}q{w*.12} {-9*s} {w*.24} {-2*s}t{w*.24} 0t{w*.24} 0',c2,3*s,'opacity=".8"')
def para(x,y,s,c,c2='#fff'):G(x,y,s);E(6,0,34,6,'#000','opacity=".14"');L('M0 0L-6 -70','#8d5a36',4);P('M-52 -62Q-40 -104 -8 -108Q30 -106 42 -70Q-4 -84 -52 -62Z',c);P('M-24 -71Q-20 -100 -8 -108Q8 -100 14 -75Q-6 -80 -24 -71Z',c2);Z()
def towel(x,y,w,c,c2):P(f'M{x} {y}h{w}l{w*.22} {w*.34}h{-w}Z',c);[P(f'M{x+w*(.1+i*.24)} {y}h{w*.1}l{w*.22} {w*.34}h{-w*.1}Z',c2) for i in range(4)]
def along(pts,t):
    """point at the height y=t on the line pts (sorted by y)"""
    for a,b in zip(pts,pts[1:]):
        if a[1]<=t<=b[1]:return a[0]+(b[0]-a[0])*(t-a[1])/max(1e-6,b[1]-a[1])
    return pts[-1][0]
def frond(x,y,l,a0,bend,w=.24,cs=('#2f6b3a','#4f9447'),st='#5f7a3a',n=18):
    """one fern leaf from (x,y): starts at the angle a0 (0 right, -90 up) and bends by bend degrees"""
    a=math.radians(a0);px,py=x,y;pts=[(x,y,a)];d=l/n
    for i in range(n):a+=math.radians(bend)/n;px+=d*math.cos(a);py+=d*math.sin(a);pts.append((px,py,a))
    for s_ in(1,-1):
        for i,(u,v,b) in enumerate(pts[1:],1):
            q=l*w*math.sin(3.14*min(1,(i+1.2)/(n+1.6)))**.8;L(f'M{u:.0f} {v:.0f}l{q*math.cos(b+s_*1.05):.0f} {q*math.sin(b+s_*1.05):.0f}',cs[0] if s_*math.cos(b)>0 else cs[1],max(2,l*.036))
    L('M'+'L'.join(f'{u:.0f} {v:.0f}' for u,v,_ in pts),st,max(1.8,l*.02))
FC=(('#2f7a3a','#5fae45'),('#3f8a3f','#7fc04f'),('#2a6a38','#4f9a45'),('#5a9a3f','#a5cc55'))
FB=('#9a5a2a','#c98640')
def fernb(x,y,l,n=7,seed=1,brown=0,a0=-168,a1=-12,w=.24):
    """a whole fern plant"""
    q=random.Random(seed);ids=list(range(n));q.shuffle(ids)
    for k,i in enumerate(ids):a=a0+(a1-a0)*i/(n-1);b=(1 if a>-90 else -1)*(70-abs(abs(a+90)-60)*.4);frond(x,y,l*q.uniform(.8,1.08),a,b,w,FB if k<brown else FC[(k+seed)%4],'#6b7a35' if k>=brown else '#7a4a24',17)
def path_(pts,w0,w1,c,c2=None,moss=None,ms=-1):
    """a crooked branch: smooth line through pts, w0 thick at its start, w1 at its end"""
    n=len(pts);s=[]
    for i in range(n-1):
        p0,p1,p2,p3=pts[max(0,i-1)],pts[i],pts[i+1],pts[min(n-1,i+2)]
        for k in range(8):t=k/8;s.append(tuple(.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t**3) for j in(0,1)))
    s.append(pts[-1]);m=len(s)
    def off(q0,q1):
        a=[];b=[]
        for i,(x,y) in enumerate(s):
            u=s[min(m-1,i+1)];v=s[max(0,i-1)];d=math.hypot(u[0]-v[0],u[1]-v[1]) or 1;nx,ny=-(u[1]-v[1])/d,(u[0]-v[0])/d;W=(w0+(w1-w0)*(i/(m-1))**.8)/2;a.append((x+nx*W*q0,y+ny*W*q0));b.append((x+nx*W*q1,y+ny*W*q1))
        return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in a)+'L'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in reversed(b))+'Z'
    P(off(-1,1),c);C(s[-1][0],s[-1][1],w1/2,c)
    if c2:P(off(.25,1) if ms<0 else off(-1,-.25),c2)
    if moss:P(off(-1,-.45) if ms<0 else off(.45,1),moss)
    return s
GP('M0 0H900V900H0Z','#f3dd8a','#5f7a3a')
q=random.Random(3)
# light between the trees, soft leaves far away
for _ in range(200):x,y=q.uniform(-10,620),q.uniform(-10,560);C(x,y,q.uniform(10,30),q.choice(('#f7e79a','#e3d56a','#c9c955','#a9bd4f','#fdf3c0','#8fae4a')),'opacity=".6"')
for _ in range(130):x,y=q.uniform(-10,330),q.uniform(180,640);C(x,y,q.uniform(8,22),q.choice(('#6f9a3f','#8fb548','#4f8038','#a9c455','#5a8a3a')),'opacity=".75"')
for a,b in((250,60),(330,110),(150,10)):P(f'M{a} -10H{a+60}L{b+20} 640H{b-110}Z','#fff6c9','opacity=".28"')
# thin trunks of the tree heath at the left
for x,x1,w in((22,40,13),(58,44,10),(96,124,12),(150,138,8),(196,214,9),(262,246,7),(318,330,8)):
    path_([(x,-10),(x+(x1-x)*.3+6,170),(x+(x1-x)*.6-6,340),(x1,620)],w*.7,w,'#6b4a34','#8a6446')
    for k in range(4):y=60+k*100+x%40;d=(-1)**k;path_([(x+(x1-x)*y/620,y),(x+d*28,y-34),(x+d*46,y-76)],w*.4,2,'#6b4a34')
for _ in range(90):x,y=q.uniform(-6,350),q.uniform(0,420);leafc=q.choice(('#4f8a38','#7fae42','#a9c94f','#d9d565'));E(x,y,q.uniform(6,11),q.uniform(3,5),leafc,f'transform="rotate({q.uniform(-60,60):.0f} {x:.0f} {y:.0f})"')
# ---- bank at the right: dark earth and roots
P('M905 180Q760 220 650 250L590 300Q560 360 552 470Q548 560 580 650Q640 760 760 905H905Z','#4a3727')
for _ in range(120):x,y=q.uniform(560,900),q.uniform(240,900);w=q.uniform(12,34);P(f'M{x:.0f} {y:.0f}l{w:.0f} {-w*.4:.0f}l{w*.4:.0f} {w*.6:.0f}l{-w*.9:.0f} {w*.4:.0f}Z',q.choice(('#5f4833','#3a2a1e','#6f5640','#574029')),'opacity=".8"')
P('M632 392Q650 366 690 372Q716 392 700 420Q664 436 636 424Z','#1f1712');[rock(x,y,r,'#8a7a66') for x,y,r in((694,444,20),(640,452,15),(740,560,18))]
# back of the slope behind the steps
P('M250 640Q300 470 420 350L560 270H640L600 310L470 640Z','#7f8f3f');[bush(q.uniform(270,520),q.uniform(300,470),q.uniform(14,24),*q.choice((('#4f7a35','#7fa545','#b5c95a'),('#a58a35','#c9ad48','#e8d06a'),('#5f8a3a','#8fb54a','#c4d465')))) for _ in range(34)]
# damp path of earth
GP('M-5 905V760Q60 690 200 640L300 620L440 650Q470 760 620 905Z','#9a6f45','#6b4a30');clipd('M-5 905V760Q60 690 200 640L300 620L440 650Q470 760 620 905Z')
for _ in range(90):x,y=q.uniform(0,600),q.uniform(650,900);E(x,y,q.uniform(8,30),q.uniform(3,7),q.choice(('#7d5636','#b0835a','#5f4129','#a5764a')),'opacity=".6"')
Z();puddle(470,858,44,'#f3e3b0');[rock(x,y,r,'#a58c6c') for x,y,r in((214,748,46),(292,768,40),(330,744,30))]
# ---- steps beside the channel
N=15
for i in range(N):
    t=i/(N-1);k=1-t;y=668-352*t**.86;h=30*k+8;xl=330+182*t**.8;xr=430+(-4+134*t**1.25);w=xr-xl
    P(f'M{xl:.0f} {y:.0f}L{xl+6:.0f} {y-h:.0f}H{xr:.0f}V{y:.0f}Z','#8a6444');P(f'M{xl:.0f} {y:.0f}L{xl+3:.0f} {y-h*.5:.0f}H{xr:.0f}V{y:.0f}Z','#5a3f2a');P(f'M{xl+3:.0f} {y-h*.5:.0f}L{xl+10:.0f} {y-h*1.05:.0f}H{xr:.0f}V{y-h*.5:.0f}Z',('#c99c6c','#b98a5c','#d9b080')[i%3]);L(f'M{xl+8:.0f} {y-h*.92:.0f}H{xr-4:.0f}','#ecd0a0',2.4)
    L(f'M{xl+w*.45:.0f} {y-h*.45:.0f}v{h*.4:.0f}','#5a3f2a',2,'opacity=".6"')
# ---- the levada: water, concrete rims
LF=[(588,296),(556,350),(502,430),(452,510),(434,580),(441,650),(490,740),(552,812),(618,905)];RT=[(600,300),(586,400),(552,480),(541,560),(556,640),(612,722),(702,812),(764,905)]
def smooth(pts):
    s=[];n=len(pts)
    for i in range(n-1):
        p0,p1,p2,p3=pts[max(0,i-1)],pts[i],pts[i+1],pts[min(n-1,i+2)]
        for k in range(8):t=k/8;s.append(tuple(.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t**3) for j in(0,1)))
    return s+[pts[-1]]
A_=smooth(LF);B_=smooth(RT);J=lambda s:'L'.join(f'{x:.0f} {y:.0f}' for x,y in s)
OUT=[(x+4+ (y-296)*.085,y) for x,y in B_]
P('M'+J(B_)+'L'+J([(x+10+max(0,(y-300))*.16+(max(0,y-640)*.36),y) for x,y in reversed(B_)])+'Z','#6f6a50');P('M'+J([(x+6+max(0,(y-300))*.07,y) for x,y in B_])+'L'+J([(x+10+max(0,(y-300))*.16+(max(0,y-640)*.36),y) for x,y in reversed(B_)])+'Z','#4a4a35')
for x,y in B_[10:]:
    if q.random()<.75:[C(x+8+(y-300)*q.uniform(.02,.12)+max(0,y-640)*q.uniform(0,.2),y+q.uniform(-10,10),q.uniform(3,8),q.choice(('#8fae3f','#a9c44a','#6f8f35'))) for _ in range(3)]
wd='M'+J(A_)+'L'+J(list(reversed(B_)))+'Z';P(wd,'#a9c9d9');clipd(wd)
for i in range(210):
    t=q.uniform(0,.97);k=int(t*(len(A_)-2));v=q.uniform(.04,.96);kb=min(len(B_)-3,int(t*(len(B_)-2)));a=(A_[k][0]+(B_[kb][0]-A_[k][0])*v,A_[k][1]+(B_[kb][1]-A_[k][1])*v);k2=min(len(A_)-1,k+3);kb2=min(len(B_)-1,kb+3);b=(A_[k2][0]+(B_[kb2][0]-A_[k2][0])*v,A_[k2][1]+(B_[kb2][1]-A_[k2][1])*v);m=q.uniform(.4,1);L(f'M{a[0]:.0f} {a[1]:.0f}Q{(a[0]+b[0])/2+q.uniform(-4,4):.0f} {(a[1]+b[1])/2:.0f} {a[0]+(b[0]-a[0])*m:.0f} {a[1]+(b[1]-a[1])*m:.0f}',q.choice(('#fff','#eaf6fa','#fff','#7fb0c9','#5f97b5')),2+5*t,'opacity=".85"')
Z()
P('M'+J(A_)+'L'+J([(x-6-max(0,y-300)*.035,y) for x,y in reversed(A_)])+'Z','#b9ad8f');L('M'+J([(x-6-max(0,y-300)*.035,y) for x,y in A_]),'#6f6a50',4)
[C(x-3+q.uniform(-4,3),y,q.uniform(2.5,5),q.choice(('#8fae3f','#a9c44a'))) for x,y in A_[8:] for _ in range(2)]
# leaves that sail down the water
[leaf(x,y,.9,c,r,'oval') for x,y,c,r in((520,560,'#e0a83a',40),(500,640,'#c9752b',-20),(604,778,'#e8b23a',70),(566,470,'#d9822b',10),(690,868,'#c9553a',30))]
# posts and two wires of the railing
PS=[(312,484,606),(366,388,522),(426,340,436),(481,300,366),(524,284,326)]
for (a,b,c),(d,e,f) in zip(PS,PS[1:]):L(f'M{a} {b}Q{(a+d)/2} {(b+e)/2+6} {d} {e}M{a} {(b+c)/2}Q{(a+d)/2} {(b+c+e+f)/4+6} {d} {(e+f)/2}','#dfe8ea',3)
L('M312 484Q270 520 232 560M312 545Q270 580 236 604','#dfe8ea',3);[(L(f'M{x} {c}V{b}','#3f6a62',max(4,9-i)),L(f'M{x-1} {c}V{b}','#7fa59a',2)) for i,(x,b,c) in enumerate(PS)]
# ---- the big crooked branch and its twigs over the water
MB,MB2,MO='#6b4a3a','#4f3428','#9aae45'
for pts,w0,w1,mo in(([(905,92),(800,96),(690,84),(600,96),(500,130),(420,120),(330,150),(250,140)],20,4,None),([(900,40),(780,30),(680,46),(560,24),(450,40),(380,20),(300,30)],16,3,None),([(850,240),(760,252),(660,268),(560,262),(480,236),(400,250),(340,226)],20,4,MO),([(690,130),(610,150),(540,146),(470,170),(380,190),(300,250)],22,4,MO),([(560,146),(470,100),(400,50),(350,-6)],13,5,None),([(640,140),(560,196),(480,206),(410,226),(360,290)],12,3,None),([(480,60),(440,130),(400,176),(330,190)],8,2,None),([(430,-6),(470,60),(530,130),(600,150)],22,14,None),([(720,60),(640,20),(580,-10)],10,4,None),([(760,240),(790,290),(800,330)],9,3,None),([(660,268),(700,300),(716,336)],7,2,None)):path_(pts,w0,w1,MB,MB2,mo,1)
path_([(910,296),(850,262),(780,206),(700,154),(640,90),(590,20),(570,-20)],64,34,'#7a5646','#54382c',MO,1);[L(f'M{x} {y}l{a} {b}','#4a3026',2.6,'opacity=".7"') for x,y,a,b in((820,236,30,22),(760,190,30,22),(700,146,26,24),(860,272,26,16),(640,84,14,24),(790,206,22,16),(668,118,18,20))]
for x,y,a,b in((250,140,-40,-20),(250,140,-30,30),(300,30,-40,-16),(300,30,-34,20),(340,226,-40,-10),(340,226,-24,34),(300,250,-30,24),(300,250,-34,-8),(330,190,-34,10),(360,290,-10,34),(360,290,-34,20)):L(f'M{x} {y}q{a*.5} {b*.2} {a} {b}',MB,3)
for x in(420,520,470,610,360,560,660):y=(236,150,170,264,200,262,268)[(420,520,470,610,360,560,660).index(x)];[L(f'M{x+k*7} {y}q{-3+k} 14 {k-1} {22+k*5}',('#a9b85a','#c4cf74','#8f9f45')[k%3],2.6) for k in range(3)]
def spray(x,y,s,r,cs=('#3f7f35','#6fa53f','#a5c94f')):
    G(x,y,s,1,r);L('M0 0Q20 -4 44 0','#5f4a30',2.6);[E(a,b,10,4.6,cs[i%3],f'transform="rotate({c} {a} {b})"') for i,(a,b,c) in enumerate(((10,-8,-40),(14,7,40),(24,-9,-36),(28,7,36),(38,-8,-30),(42,6,30),(52,0,0)))];Z()
random.seed(8)
for x,y in [(rnd(560,890),rnd(-4,60)) for _ in range(24)]+[(rnd(700,890),rnd(90,250)) for _ in range(24)]+[(rnd(240,560),rnd(0,110)) for _ in range(16)]+[(rnd(200,330),rnd(100,280)) for _ in range(9)]:spray(x,y,rnd(.8,1.25),rnd(-60,60)+(180 if rnd(0,1)<.5 else 0),pick((('#3f7f35','#6fa53f','#a5c94f'),('#2f6a35','#4f8f3a','#7fae45'),('#8f9f3a','#c9c04a','#ece07a'))))
# ---- ferns on the bank, a few brown ones
for a in((640,330,96,7,3,0),(760,356,120,7,5,1),(870,330,120,7,8,0),(610,520,100,7,2,0),(726,500,140,8,4,1),(850,500,150,8,6,0),(650,640,110,7,9,2),(780,680,160,9,7,0),(886,700,150,8,3,1),(724,790,120,7,5,0),(850,872,170,9,2,2)):fernb(*a)
[C(720+q.uniform(-26,26),596+q.uniform(-12,12),q.uniform(5,10),q.choice(('#a9c94a','#8fb53f','#c4dc64'))) for _ in range(26)]
[shroom(x,y,s,c) for x,y,s,c in((792,896,.0001,'#d9862f'),(668,760,.62,'#e0a24a'),(690,768,.5,'#c98236'))]
def bis(x,y,s,f=1):
    """the firecrest of Madeira"""
    G(x,y,s,f);L('M-3 -4V7M5 -4V7','#4a3a30',2);P('M-24 -14Q-16 -34 6 -34Q20 -32 18 -16Q12 -3 -6 -3Q-18 -5 -24 -14Z','#7f9a45');P('M18 -22Q18 -4 -2 -3Q-8 -10 2 -16Q8 -24 18 -22Z','#e9e4d0');P('M-20 -14L-42 -8L-22 -20Z','#54663a');L('M-16 -16Q-6 -10 4 -14','#f3efda',2.4);L('M-18 -12Q-6 -6 4 -10','#2f3a2a',2.6);C(12,-32,10.5,'#8fa54a');P('M2 -37Q12 -46 22 -37L20 -34Q12 -40 3 -34Z','#1f1f1f');P('M5 -39Q12 -46 19 -39Q12 -41 5 -39Z','#f08a24');P('M8 -34h10v3h-9Z','#fff');C(15,-31,1.8,'#111');P('M21 -32L30 -29L21 -28Z','#2b2b2b');Z()
bis(716,230,1.25,-1)
# ---- the two walkers, drawn in the measures of the photo
sk=len(o);A('<g transform="translate(-140 -4)">')
E(330,872,150,14,'#000','opacity=".28"')
def boot(x,y,s,f=1,c='#4a4650',cd='#2f2c35',so='#8f8a80'):G(x,y,s,f);P('M-20 -44H18L22 -22Q46 -14 52 0V8H-24Z',c);P('M-20 -44H-4L-6 8H-24Z',cd);R(-26,4,80,11,so,'rx="5"');L('M22 -26l10 8M14 -30l10 8','#d9362b',3);R(-21,-48,40,8,'#d9d3c4','rx="3"');Z()
# left: orange jacket, blue rucksack, brown hair, woollen band
boot(244,836,.86);boot(276,812,.8);P('M232 570Q226 640 236 700L228 806Q246 814 262 806L272 700L292 610Z','#3f5a78');P('M260 580L300 600L294 700L286 790Q274 796 262 790L266 700Z','#324a64');P('M228 806Q246 814 262 806L272 700L278 660L262 640L250 700Z','#2c4058','opacity=".6"')
P('M246 440Q270 428 296 446Q312 470 306 520L300 590Q266 604 236 590L232 500Q234 456 246 440Z','#e8632f');P('M296 446Q312 470 306 520L300 590L284 594Q292 520 284 446Z','#b5461f')
P('M286 456Q306 470 312 510L322 556L306 566L290 520Z','#f07a40');C(316,562,9,SKIN[0])
R(262,424,24,24,SKIN[0]);E(288,404,28,31,SKIN[0]);P('M262 420Q250 378 284 374Q312 374 318 394Q296 392 288 404Q290 424 276 434Q264 432 262 420Z','#5a3a28');C(258,394,15,'#5a3a28');P('M258 396Q286 376 318 388L317 398Q286 388 262 408Z','#2fa5a5');P('M313 402L322 410L314 414Z',SKIN[0]);C(304,404,2,'#2b2320');L('M300 420q7 3 12 -1','#9c4a3a',2)
P('M186 466Q206 440 240 448Q258 470 256 520L254 584Q230 596 204 586Q182 560 182 510Z','#3f9fc9');P('M186 466Q182 500 182 510Q182 560 204 586L214 588Q198 540 206 454Z','#2c7fa5');P('M196 520Q212 508 238 516V570Q214 580 200 566Z','#2c7fa5');P('M190 478Q214 462 248 470L246 480Q214 474 192 490Z','#f4d03a');L('M216 520v44','#f4d03a',3);L('M244 450Q262 452 268 470','#2c7fa5',8);R(170,532,16,34,'#d9362b','rx="6"');R(172,526,12,8,'#2b2b33')
# right: blue jacket, plum rucksack, fair ponytail, walking pole
boot(318,866,.94);boot(404,868,.98);P('M296 590Q286 650 306 720L300 826Q320 836 344 826L350 720L356 660L402 640L404 590Z','#4a4f5a');P('M346 640Q354 690 358 720L380 828Q402 836 420 826L404 710Q408 650 402 590L350 600Z','#5a606d');P('M296 590Q286 650 306 720L300 826L314 831L318 720Q304 650 312 596Z','#363a44');L('M312 712q18 8 36 2M362 714q20 8 40 0M308 800q18 6 34 2M378 802q20 6 38 0','#363a44',2.6)
P('M330 462Q356 450 386 464Q404 480 404 520L402 600Q352 616 300 602L304 500Q312 470 330 462Z','#2f6fb0')
R(342,436,26,26,SKIN[1]);C(355,408,30,'#e3b35f');P('M326 410Q326 376 356 376Q386 378 386 412Q386 432 374 440H338Q326 430 326 410Z','#d9a24a');P('M348 400Q340 440 350 470Q360 476 366 466Q376 430 366 400Z','#f0c878');L('M352 408Q346 440 354 466M360 408Q366 436 360 464','#c98f3a',2.2);R(344,398,26,8,'#c9301f','rx="4"');P('M326 404Q326 372 356 372Q386 374 386 406Q356 392 326 404Z','#8a4a8f');P('M326 404Q356 392 386 406L386 398Q356 384 326 396Z','#f3e6cd');C(356,370,7,'#f3e6cd')
P('M276 478Q300 452 344 458Q372 470 374 520L372 598Q330 618 286 606Q264 580 264 530Z','#7a3a72');P('M276 478Q264 510 264 530Q264 580 286 606L302 609Q280 560 296 464Z','#5a2854');P('M284 540Q310 524 356 534V592Q312 606 288 592Z','#8f4a86');P('M280 492Q312 470 366 484L366 496Q314 484 280 506Z','#c47ab8');L('M320 536v58','#e3b0da',3);R(304,508,34,14,'#f3e6cd','rx="3"');L('M352 462Q376 462 384 486M368 596L396 588','#5a2854',9)
P('M386 466Q408 474 414 510L424 560Q424 580 416 592L400 586L398 540Z','#3f86c9');P('M386 466Q408 474 414 510L424 560L416 562Q404 510 386 480Z','#5f9fd9');C(412,592,11,SKIN[1]);L('M409 590L438 866','#c9d2d8',5.5);L('M409 590L416 654','#2b2b33',9);L('M438 866l1 8','#2b2b33',5);E(437,856,9,3.4,'#2b2b33')
Z();KEEP.append((sk,len(o)))
# plants at the lower left, fallen leaves of the laurel, a robin on the stone
for a in((26,720,120,7,4,1),(60,890,150,8,6,1)):fernb(*a)
for x,y,r in((14,600,30),(40,650,26),(8,800,26)):bush(x,y,r,'#3f7a35','#6fa545','#b5d05a')
litter(318,540,690,890,24,1.25,('#d9a23a','#c9752b','#a5622a','#8f9a3a'));robin(336,718,1.15);shroom(150,882,1.0,'#c9752b');shroom(176,890,.75,'#d9973a')
