# from the photo: the old til trees of Fanal in the fog: the big one with a short, very thick knotted trunk, a wide crown and one long branch that bends down to the grass at the left; a second, smaller one behind at the right; short damp grass, no horizon; October: people in rain jackets, cows, a pool of rain, brown bracken
import re
skyf('mist',618,560,[('fg',(0,'#aebfca'),(.45,'#d3dde0'),(1,'#e6ebe4'))]);GR='none';SK=2;FALL=False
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
R(0,0,900,560,'url(#fg)');C(330,60,150,'#fff8e4','opacity=".35"');C(330,60,90,'#fffaf0','opacity=".5"');C(330,60,42,'#fffdf4','opacity=".9"')
def crown(cl,cs,seed,k=1,dens=1.25,hi=None):
    """dense small leaves: cl = clusters (x,y,r); cs = dark, middle..., light"""
    q=random.Random(seed)
    for x,y,r in cl:C(x,y,r*.80,cs[0])
    for x,y,r in cl:
        for _ in range(int(r*dens)):a=q.uniform(0,6.28);t=math.sqrt(q.random());u=x+r*1.08*t*math.cos(a);v=y+r*1.02*t*math.sin(a);s=q.uniform(4,8.5)*k;C(u,v,s,cs[1] if math.sin(a)>.25 else q.choice(cs[1:-1]))
    for x,y,r in cl:
        for _ in range(int(r*dens*.5)):a=q.uniform(3.3,6.1);t=math.sqrt(q.random());C(x+r*.95*t*math.cos(a),y+r*.95*t*math.sin(a),q.uniform(2.4,4.6)*k,cs[-1])
BIG=[(440,330,45),(500,312,46),(560,306,46),(620,320,42),(668,345,40),(700,362,22),(420,370,45),(480,372,50),(540,370,50),(600,372,50),(650,392,45),(462,418,44),(524,420,44),(584,416,38),(642,436,38),(690,440,26),(676,472,28),(425,412,32),(470,497,30),(606,470,26),(522,292,20)]
LFT=[(320,345,38),(285,362,35),(352,380,36),(245,392,35),(300,402,36),(220,440,38),(252,462,32),(176,460,35),(190,500,38),(140,500,38),(118,532,36),(160,546,34),(212,540,26),(100,540,20),(140,576,26),(300,450,30),(332,428,28),(350,470,26),(376,494,20),(230,490,26)]
def til(cs,tr,sd,moss=None,left=True):
    P('M530 630Q548 600 546 560Q540 530 548 500H606Q600 540 608 570Q618 606 656 626Q600 640 530 630Z',tr[0]);P('M530 630Q548 600 546 560Q540 530 548 500H566Q560 540 566 570Q566 610 552 634Z',tr[1]);[L(d,tr[1],3.4) for d in('M572 520Q566 560 580 590','M590 516Q584 550 600 588T630 624','M560 600Q580 590 600 606')];[E(x,y,6,8,tr[1]) for x,y in((584,548),(570,584))]
    if left:path_([(566,524),(524,474),(470,456),(410,452),(370,470),(335,505),(300,530),(282,570),(268,600),(240,582),(205,590),(168,608)],32,9,tr[0],tr[1],moss,1)
    for p,a,b in(([(562,512),(545,430),(520,350)],22,6),([(588,512),(612,440),(640,380)],22,6),([(598,520),(650,480),(694,446)],16,5),([(552,516),(508,486),(456,476)],14,5),([(576,510),(580,430),(570,350)],18,6)):path_(p,a,b,tr[0],tr[1])
    if left:
        for p,a,b in(([(335,505),(330,460),(300,396)],11,4),([(300,530),(250,498),(222,440)],11,4),([(240,582),(206,540),(156,500)],10,4),([(410,452),(372,420),(340,372)],10,4),([(205,590),(168,566),(120,540)],8,3),([(335,505),(352,520),(356,540)],6,3)):path_(p,a,b,tr[0],tr[1])
        crown(LFT,cs,sd+1)
    crown(BIG,cs,sd)
    if moss:q=random.Random(sd);[C(q.uniform(548,604),q.uniform(520,626),q.uniform(2,4),q.choice((moss,'#7f8f45','#6f7f3f'))) for _ in range(70)]
RT=[(790,480,30),(830,440,34),(870,420,36),(910,408,36),(950,420,30),(975,415,22),(900,450,34),(850,470,30),(1010,366,32),(1050,378,26),(1080,380,20),(990,388,20),(940,452,22)]
def til2(cs,tr,sd):
    P('M900 606Q916 580 906 552Q894 530 900 520H934Q936 550 944 570Q952 594 972 604Q940 612 900 606Z',tr[0]);P('M900 606Q916 580 906 552Q894 530 900 520H912Q916 560 922 608Z',tr[1])
    for p,a,b in(([(920,530),(960,518),(1000,498),(1034,462),(1048,412),(1060,384)],15,5),([(906,530),(870,548),(836,520),(806,486)],12,4),([(912,526),(900,480),(880,430)],14,5),([(922,526),(934,470),(942,420)],12,4),([(1000,498),(1014,440),(1010,380)],9,3)):path_(p,a,b,tr[0],tr[1])
    crown(RT,cs,sd)
# ---- trees that fade away in the fog
A('<g transform="translate(250 268) scale(.42 .42)" opacity=".55">');til(('#a5b8b5','#aebfba','#b5c6c0','#bccbc5'),('#a5b2b2','#9aa8a9'),5,None,False);Z()
A('<g transform="translate(-300 196) scale(.52 .52)" opacity=".6">');til2(('#a5b8b5','#aebfba','#b5c6c0','#bccbc5'),('#a5b2b2','#9aa8a9'),6);Z()
A('<g transform="translate(20 236) scale(.40 .46)" opacity=".7">');til2(('#93aaa4','#9db2ab','#a8bbb3','#b5c6bd'),('#96a5a3','#8a9a99'),8);Z()
# the grassy rise
GP('M-5 486Q160 462 340 474T640 478T905 466V905H-5Z','#a9b88f','#5f8040');mistband(486,60,.75,'#eef2ee')
# second tree, paler
A('<g transform="translate(112 66) scale(.72 .72)">');til2(('#5f7d6a','#6b8a74','#7d9b82','#9fb89a'),('#76706a','#625d58'),9);Z();mistband(440,90,.35,'#eef2ee')
# ---- the big tree
E(560,520,130,14,'#3f5a35','opacity=".35"');A('<g transform="translate(-86 -238) scale(1.12 1.2)">');til(('#31503c','#3f6648','#517b52','#8fae68'),('#6b5a4c','#4c3f36'),3,'#8fa04a');Z()
mistband(300,70,.16,'#fff');mistband(500,34,.35,'#eef2ee')
# ---- near branches with wet laurel leaves that hang into the picture
def spray(x,y,s,r,cs=('#2f6a3a','#4f8f45','#8fb85a')):
    G(x,y,s,1,r);L('M0 0Q24 -5 56 0','#5f4a38',3);[(E(a,b,13,5.4,cs[i%3],f'transform="rotate({c} {a} {b})"'),L(f'M{a-9*math.cos(math.radians(c)):.0f} {b-9*math.sin(math.radians(c)):.0f}L{a+9*math.cos(math.radians(c)):.0f} {b+9*math.sin(math.radians(c)):.0f}','#c9dba0',1,'opacity=".6"')) for i,(a,b,c) in enumerate(((12,-10,-40),(17,9,40),(30,-11,-36),(35,9,36),(48,-9,-30),(53,8,30),(66,0,0)))];Z()
path_([(910,20),(820,44),(730,40),(650,66),(590,58)],26,5,'#5f4a3c','#43342b','#8fa04a');path_([(820,44),(790,90),(740,120)],11,3,'#5f4a3c','#43342b');path_([(905,120),(860,150),(838,200)],12,3,'#5f4a3c','#43342b','#8fa04a');path_([(730,40),(700,14),(650,-6)],9,4,'#5f4a3c','#43342b')
path_([(-10,60),(60,56),(120,80),(180,74)],20,4,'#5f4a3c','#43342b','#8fa04a');path_([(60,56),(80,110),(70,150)],9,3,'#5f4a3c','#43342b')
random.seed(5)
for x,y,r in((590,58,170),(620,60,60),(650,66,110),(680,54,-60),(700,20,-120),(720,42,80),(750,40,-50),(740,120,140),(764,104,60),(790,90,20),(800,44,-70),(820,60,70),(860,30,-60),(870,40,50),(838,200,110),(846,176,30),(860,150,160),(884,134,70),(660,0,170),(776,46,30)):spray(x,y,rnd(.75,1),r+rnd(-12,12),pick((('#2f6a3a','#4f8f45','#8fb85a'),('#3a7540','#68a04c','#b5c95a'),('#2a5f38','#437f42','#7fa550'))))
for x,y,r in((180,74,-10),(160,78,60),(130,80,-70),(110,76,70),(80,60,-60),(50,56,-120),(30,58,60),(8,58,-60),(72,150,100),(78,120,20),(74,132,150)):spray(x,y,rnd(.75,1),r+rnd(-12,12),pick((('#2f6a3a','#4f8f45','#8fb85a'),('#3a7540','#68a04c','#b5c95a'))))
# laurel pigeon of Madeira on the branch, another flies in the fog
def pombo(x,y,s,f=1):
    G(x,y,s,f);L('M-2 -4V6M6 -4V6','#c9452f',3);P('M-30 -14Q-20 -40 6 -40Q24 -36 22 -18Q14 -4 -6 -4Q-22 -4 -30 -14Z','#5f6b80');P('M8 -40Q24 -36 22 -18Q18 -8 6 -6Q0 -24 8 -40Z','#a5738a');P('M-28 -14L-62 -4L-58 4L-20 -4Z','#4a5568');P('M-46 -9l8 -2l4 8l-10 2Z','#c9d0d9');C(16,-46,10,'#5f6b80');P('M8 -40Q16 -34 25 -38L24 -31Q16 -28 7 -33Z','#b9c9c4');P('M25 -48L35 -45L25 -42Z','#e8a52a');C(18,-48,2,'#f4d03a');C(18,-48,1,'#111');P('M-26 -16Q-8 -30 8 -16Q-8 -4 -26 -16Z','#4a5568');Z()
pombo(140,78,.95,1);birds((470,34,1.2),(510,54,1),(420,62,.9));birds((790,250,1),(746,270,1.1))
pombo(1000,1000,.1)
# ---- meadow
q=random.Random(7)
for _ in range(210):y=q.uniform(520,896);k=.4+(y-520)/500;x=q.uniform(0,900);c=q.choice(('#7f9a4f','#93ab5c','#5f7d3f','#a9b870'));L(f'M{x:.0f} {y:.0f}q{-3*k:.0f} {-8*k:.0f} {-8*k:.0f} {-13*k:.0f}M{x:.0f} {y:.0f}v{-17*k:.0f}M{x:.0f} {y:.0f}q{3*k:.0f} {-8*k:.0f} {8*k:.0f} {-13*k:.0f}',c,2+1.4*k)
P('M-5 640Q120 620 260 650Q200 690 60 690T-5 680Z','#8fa55f','opacity=".5"');P('M560 600Q720 580 905 600V640Q740 640 560 600Z','#93a866','opacity=".5"')
# the pool of rain: the tree upside down in it
E(470,744,196,52,'#5a6f42');pd='M284 744Q300 702 400 698Q520 690 610 710Q668 730 646 756Q600 788 470 790Q320 792 284 744Z';P(pd,'#bccbd0');clipd(pd)
A('<g transform="translate(-10 1066) scale(.86 -.62)" opacity=".72">');til(('#5f7a6a','#6b8a74','#7d9b82','#93ad8e'),('#7a6d62','#625750'),3);Z()
[L(f'M{x} {y}h{w}','#eef4f4',2.6,'opacity=".8"') for x,y,w in((310,740,40),(380,770,60),(520,776,70),(580,730,46),(440,712,40))];Z();[rock(x,y,r,'#93968a') for x,y,r in((290,760,18),(642,746,17),(604,776,13))]
[(L(f'M{x} {y}q-3 -20 -12 -32M{x} {y}v-38M{x} {y}q3 -20 12 -32',c,3)) for x,y,c in((300,790,'#7f9a4f'),(330,798,'#a9a85a'),(560,794,'#7f9a4f'),(620,790,'#a9a85a'))]
# cows of the plateau
cow(690,604,.74,'#9a5a34',-1,True);cow(116,600,.62,'#2f2a2a',1,True,'#f3ead8');cow(804,574,.46,'#e3d3b5',-1,True,'#9a5a34');cow(250,566,.40,'#9a5a34',1)
# walkers: umbrella, rain jackets, a photographer with a tripod
person(380,640,116,'#f4b41a','#3f4f6a','#4a3426',SKIN[1],hat='wool',hatc='#2f6a8f',arms=[(DN,None),(DNR,None)],neck='#c9452f');person(428,644,110,'#c9301f','#4a4f5a','#8a5a2c',SKIN[0],neck='#f3e6cd',arms=[(HOLD,None),(UPR,None)]);umbrella(454,538,.86,'#2c6fb0','#f3e6cd')
back(786,836,196,'#d9762f','#3f4a5a','#4a3426',SKIN[1],arms=[('M-18 -110Q-36 -116 -46 -126',None),('M18 -110Q24 -96 6 -92',None)]);G(786,836,1.307);P('M-15 -140Q-16 -162 0 -162Q16 -162 15 -140Z','#3f7a7a');R(-17,-146,34,8,'#f3e6cd','rx="4"');R(-14,-114,28,40,'#4a5a3f','rx="7"');R(-9,-98,18,18,'#38452f','rx="3"');Z()
G(714,846,1);L('M0 -170V-90M0 -120L-34 0M0 -120L34 0M0 -120L4 4','#3a3a42',6);R(-24,-196,44,28,'#2b2b33','rx="4"');R(-10,-202,18,8,'#2b2b33');R(-42,-191,20,18,'#4a4a55','rx="3"');C(12,-188,3,'#d9362b');Z()
# bracken turned brown, mossy stones, mushrooms, blackbird
for a in((70,846,150,7,4,3),(210,884,110,7,6,2),(884,880,120,7,3,3)):fernb(*a)
with evergreen():
    for x,y,r in((340,880,34),(384,888,24)):rock(x,y,r,'#93968a');[C(x+q.uniform(-r*.8,r*.7),y-r*.75+q.uniform(-5,7),q.uniform(4,7),q.choice(('#8fae4a','#a9c25a','#6f8f3f'))) for _ in range(12)]
shroom(436,884,1.15,'#c98a4a');shroom(464,890,.85,'#b5652f');shroom(410,892,.7,'#d9a35a')
def black(x,y,s,f=1):G(x,y,s,f);L('M-3 -4V6M4 -4V6','#8a6a2a',2.4);P('M-24 -14Q-14 -32 6 -32Q20 -32 18 -16Q12 -4 -6 -4Q-18 -6 -24 -14Z','#2b2b33');P('M-20 -14L-46 -10L-22 -20Z','#1f1f26');C(13,-30,9.5,'#2b2b33');P('M21 -32L33 -28L21 -26Z','#f08a24');C(15,-32,2.4,'#f0a524');C(15,-32,1.4,'#111');Z()
black(556,872,1.35,-1);P('M96 716Q100 698 130 700L250 676Q266 676 266 690Q266 704 252 704L132 734Q100 738 96 716Z','#6b5a4c');P('M100 706Q150 690 250 676Q266 676 266 688Q180 700 104 722Z','#8fa04a');E(112,718,14,16,'#b59a7c');E(112,718,8,9.5,'none','stroke="#8a6f55" stroke-width="2.4"');L('M210 700l22 26','#6b5a4c',8);shroom(154,704,.7,'#d9a35a');shroom(176,700,.55,'#c98a4a');black(226,674,1.0);dog(640,884,.84,'#f3ead8','#8a5a36');litter(480,700,820,896,8,1.2,('#a5622a','#8f8a3a','#c98a3a'))
for x,y,w in((180,520,200),(620,532,240),(860,520,140)):mist(x,y,w,.45)
