# from the photos: the wool carpet laid out before the shop door in Arraiolos: grey-green border with looped ribbon and coral flowers, cream field with symmetric stems and medallion, fringe; bright blue wall, white frame, marble step, big basket with balls of wool; at the wall a second carpet with the star lattice of the close-up photo; the embroiderer works in the doorway
skyf('fall',741,40);GR='none';SK=0;FALL=False
from PIL import Image as PI_,ImageDraw as PD_
def lerp(p,q,t):return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
# ---------- the carpet is designed as in a pattern book: a sheet of 1000 x 1168 of which each 8 x 8 square is one stitch
CO={'f':'#f5e8d0','b':'#a7b5a6','o':'#6f6238','g':'#a9b596','k':'#c2b878','t':'#b8937a','r':'#a8473c','p':'#f0cdb8','c':'#ef9f82','d':'#c9282d','u':'#8badbd','y':'#f3c79a','m':'#93a59c','e':'#4f5a45'}
KY=list(CO);IM=PI_.new('L',(1000,1168),KY.index('f'));DR=PD_.Draw(IM);ix=KY.index
def qb(a,c,b,n=26):return [((1-t)**2*a[0]+2*t*(1-t)*c[0]+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*c[1]+t*t*b[1]) for t in(i/n for i in range(n+1))]
def ln(ps,c,w=9):DR.line([tuple(p) for p in ps],fill=ix(c),width=max(5,round(w*.74)),joint='curve')
def lf_(a,c,b,w,f,lw=9):
    p=qb(a,c,b);L1=[];L2=[]
    for i,(x,y) in enumerate(p):
        q,s=p[min(i+1,26)],p[max(i-1,0)];dx,dy=q[0]-s[0],q[1]-s[1];n=math.hypot(dx,dy) or 1;h=w*(math.sin(math.pi*min(1,.06+(i/26)*.94)**.75)**.8);L1.append((x-dy/n*h,y+dx/n*h));L2.append((x+dy/n*h*.7,y-dx/n*h*.7))
    q=L1+L2[::-1];DR.polygon(q,fill=ix(f));ln(q+[q[0]],'o',lw)
def el(x,y,a,b,f,out=None,lw=9):
    lw=max(5,round(lw*.74));DR.ellipse((x-a,y-b,x+a,y+b),fill=ix(f) if f else None,outline=ix(out) if out else None,width=lw)
def star(x,y,r0,r1,n,f,a0=0,out=None):q=[(x+(r1 if i%2 else r0)*math.cos(a0+i*math.pi/n),y+(r1 if i%2 else r0)*math.sin(a0+i*math.pi/n)) for i in range(2*n)];DR.polygon(q,fill=ix(f));out and ln(q+[q[0]],out,8)
def spiral(x,y,r,a0,d,n=2.0):ln([(x+r*(1-t*.86)*math.cos(a0+d*t*6.283*n),y+r*(1-t*.86)*math.sin(a0+d*t*6.283*n)) for t in(i/60 for i in range(61))],'o',9)
def lily(x,y,f=1):
    DR.polygon([(x+f*a,y+b) for a,b in((44,-6),(28,-34),(10,-24),(-14,-52),(-22,-24),(-52,-36),(-44,-8),(-78,4),(-46,14),(-58,40),(-22,30),(-6,56),(10,28),(32,30))],fill=ix('c'));ln([(x+f*a,y+b) for a,b in((44,-6),(28,-34),(10,-24),(-14,-52),(-22,-24),(-52,-36),(-44,-8),(-78,4),(-46,14),(-58,40),(-22,30),(-6,56),(10,28),(32,30),(44,-6))],'y',7);DR.polygon([(x+f*a,y+b) for a,b in((26,0),(10,-20),(-14,-14),(-18,6),(-4,20),(14,18))],fill=ix('d'));el(x+f*4,y,7,7,'p')
# one quarter of the field, lower left; then mirrored to the top and to the right
DR.rectangle((0,0,1000,1168),fill=ix('f'))
for w,c in((22,'o'),):pass
ln(qb((386,706),(396,800),(384,832))+qb((384,832),(350,884),(268,934)),'o',11);lf_((386,712),(420,712),(486,676),20,'g');lf_((388,712),(300,712),(262,662),26,'g');lf_((282,652),(214,580),(292,524),26,'t');lf_((272,648),(214,590),(140,634),25,'k');lf_((268,652),(140,630),(176,722),26,'g');lf_((262,656),(206,650),(198,698),15,'t');lf_((384,824),(392,746),(494,778),25,'g');lf_((378,832),(404,800),(450,806),17,'g');lf_((328,886),(318,820),(236,836),25,'k');lf_((334,872),(246,776),(314,722),25,'g');lf_((390,780),(440,776),(432,720),14,'k');lf_((330,672),(366,664),(344,620),14,'k')
ln([(380,790),(352,772)],'o',8);el(340,770,20,13,'k','o');ln([(384,760),(364,742)],'o',8);el(352,736,18,12,'k','o');spiral(402,652,34,1.2,1,1.4);spiral(300,612,22,2.4,-1,1.2)
ln([(256,776),(288,776)],'o',9);lily(212,776);ln(qb((178,812),(140,850),(136,802)),'o',8);el(160,856,16,24,'k','o');star(186,540,46,14,6,'u',.3);[lf_(a,b,c,12,'k',8) for a,b,c in(((176,470),(150,470),(140,442)),((186,474),(200,450),(180,430)))]
# medallion, quarter
DR.polygon([(500,468),(362,500),(338,560),(346,594),(400,600),(470,574),(500,500)],fill=ix('m'));ln([(500,468),(362,500),(338,560),(346,594),(400,600),(470,574),(500,500)],'e',9);el(384,548,18,16,'c','p',8);el(416,566,14,12,'y');el(366,570,12,11,'p');el(412,524,16,12,'k','o',8);ln(qb((492,480),(450,500),(436,540)),'e',9)
star(452,494,16,8,4,'k',.4)
DR.polygon([(500,468),(466,530),(468,592),(500,612)],fill=ix('m'));ln([(490,480),(466,530),(468,592),(500,612)],'e',9);el(486,560,10,10,'p');DR.polygon([(500,600),(470,606),(454,634),(478,630),(484,656),(500,644)],fill=ix('m'));ln([(470,606),(454,634),(478,630),(484,656),(500,644)],'o',8)
DR.polygon([(500,468),(400,446),(340,440),(316,468)],fill=ix('m'));DR.polygon([(500,468),(400,492),(340,496),(316,468)],fill=ix('m'));ln([(480,474),(400,494),(340,496),(320,484),(286,504),(300,468)],'o',8);el(366,468,14,14,'u','p',7)
for x,y,c in((332,536,'c'),(328,566,'u'),(342,612,'c'),(380,622,'u'),(418,614,'c')):DR.rectangle((x-11,y-11,x+11,y+11),fill=ix(c))
Q=IM.crop((0,468,500,936));IM.paste(Q.transpose(PI_.FLIP_TOP_BOTTOM),(0,0))
# lower part of the field: ribbons with three loops, blue flowers, coral bells, little middle plant
def ring(x,y,a,b):el(x,y,a,b,'p','r',9);el(x,y,a-14,b-14,'f','r',8)
DR.rectangle((130,884,262,1042),fill=ix('f'));ring(204,918,48,42);ring(196,990,58,46);ring(286,980,44,46);[DR.polygon(q,fill=ix('p')) or ln(q+[q[0]],'r',8) for q in([(246,940),(150,930),(168,946)],[(246,944),(238,1040),(264,1024)])];el(246,944,14,14,'p','r',8)
ln(qb((262,936),(330,882),(420,912))+[(424,950)],'o',10);spiral(356,926,24,0,1,1.3);[(star(x,y,24,11,5,'u',.4)) for x,y in((406,872),(452,926))];DR.polygon([(424,944),(396,944),(370,970),(340,996),(366,1000),(360,1036),(390,1022),(412,1000),(434,980)],fill=ix('c'));DR.polygon([(424,944),(394,950),(376,980),(396,992),(410,972),(430,976)],fill=ix('d'));[el(x,y,7,8,'p') for x,y in((400,962),(384,1006),(408,986))]
ln([(500,880),(500,960)],'o',10);lf_((500,922),(470,922),(462,886),13,'k');DR.polygon([(500,806),(484,834),(452,846),(470,862),(484,858),(488,880),(500,880)],fill=ix('c'));el(500,850,9,12,'d')
for i in range(6):a=i*math.pi/3+math.pi/6;el(500+34*math.cos(a),996+32*math.sin(a),19,18,'y','c',8)
el(500,996,14,14,'c')
# border at the left and below: grey-green, wavy ribbon with bows, red middle line, tulips
DR.rectangle((0,0,122,1168),fill=ix('b'));DR.rectangle((0,1044,500,1168),fill=ix('b'));ln([(122,0),(122,1044),(500,1044)],'g',6);ln([(0,1160),(500,1160)],'e',9);ln([(5,0),(5,1168)],'e',9)
def ribbon(ps):ln(ps,'r',25);ln(ps,'p',11)
def tulip(x,y,f=1,c='c',v=1):
    ln([(x,y+10*v),(x+f*18,y+50*v),(x+f*30,y+86*v)],'o',8);lf_((x+f*26,y+74*v),(x+f*60,y+66*v),(x+f*56,y+40*v),10,'k',7);el(x,y,26,24,c);DR.polygon([(x-10,y-8*v),(x+14,y-22*v),(x+16,y+8*v)],fill=ix('d'));lf_((x+f*22,y+66*v),(x-f*4,y+70*v),(x-f*10,y+48*v),9,'g',7)
ys=(-20,236,456,676,882)
for i in range(4):a,b=ys[i],ys[i+1];s=(1,1,-1,1)[i];x=60;ribbon(qb((60,a),(60+s*64,a+34),(60+s*46,(a+b)/2))+qb((60+s*46,(a+b)/2),(60+s*64,b-34),(60,b)))
ribbon(qb((60,882),(128,940),(104,1010))+qb((104,1010),(92,1070),(70,1104)))
for (x,y,f,c,v) in((34,372,1,'c',-1),(30,540,1,'c',1),(92,762,-1,'y',1),(36,952,1,'c',1),(88,120,-1,'y',1)):tulip(x,y,f,c,v)
ln([(60,0),(60,1104),(500,1104)],'r',8)
for y in ys[1:]:ribbon([(60,y)]+[(28+24*math.cos(t),y+17*math.sin(t)) for t in(k*.42 for k in range(16))]+[(60,y)]);ribbon([(60,y)]+[(92+22*math.cos(math.pi+t),y+17*math.sin(math.pi+t)) for t in(k*.42 for k in range(16))]+[(60,y)])
ribbon(qb((70,1100),(180,1046),(316,1104)));ribbon(qb((316,1104),(420,1160),(500,1118)));ribbon([(38+26*math.cos(t),1090+20*math.sin(t)) for t in(k*.4 for k in range(17))]);ribbon([(92+20*math.cos(t),1130+22*math.sin(t)) for t in(k*.4 for k in range(17))]);[ribbon([(316+19*math.cos(t),y+20*math.sin(t)) for t in(k*.4 for k in range(17))]) for y in(1080,1128)]
el(236,1132,28,18,'c');DR.polygon([(214,1090),(236,1080),(230,1106)],fill=ix('d'));DR.polygon([(226,1126),(250,1118),(250,1138)],fill=ix('d'));ln([(150,1120),(210,1128)],'o',8);lf_((180,1124),(160,1096),(130,1104),9,'k',7);lf_((170,1122),(170,1150),(140,1150),9,'g',7);el(452,1072,32,18,'y');el(434,1078,10,8,'c');ln([(420,1076),(372,1090)],'o',8);lf_((390,1086),(380,1060),(356,1062),9,'g',7);lf_((400,1090),(420,1108),(444,1104),8,'k',7)
IM.paste(IM.crop((0,0,500,1168)).transpose(PI_.FLIP_LEFT_RIGHT),(500,0))
# ---------- room for it: blue wall, door, paving
R(0,0,900,372,'#22a2e4');[R(rnd(0,900),rnd(0,330),rnd(20,60),rnd(3,6),'#4ab6ee','opacity=".5" rx="2"') for _ in range(60)];R(0,322,900,50,'#1a8ccb')
ground(352,'#8f959c','#6f757d');random.seed(3)
def pv(u,v):y=352+548*v**1.35;return (450+(u-.5)*(1100+1500*v),y)
for j in range(7):
    for i in range(12):
        a=(j%2)*.045;p=[pv(i/12+a,j/7),pv((i+1)/12+a,j/7),pv((i+1)/12+a,(j+1)/7),pv(i/12+a,(j+1)/7)];poly([(round(x),round(y)) for x,y in p],pick(('#8b9198','#969ca3','#7e848c','#a0a5aa','#848a92')),'stroke="#565b63" stroke-width="3"')
[C(rnd(0,900),rnd(360,890),rnd(1,2.2),pick(('#c2c6ca','#5d626a'))) for _ in range(260)]
# door: white frame, warm shop inside
R(228,0,392,300,'#f7f4ee');R(228,0,12,300,'#c9ced6');R(608,0,12,300,'#dfe2e6');R(258,0,332,286,'#6b4632');R(258,0,332,120,'#7d543b');[R(x,0,8,286,'#5a3826','opacity=".5"') for x in(300,360,430,500,560)]
R(262,60,96,8,'#a5703f');R(262,128,96,8,'#a5703f');R(494,60,92,8,'#a5703f');R(494,128,92,8,'#a5703f')
for x0,y,cs in((272,60,('#c9452f','#e0a83a','#f0e2c4')),(272,128,('#2f6a8f','#7f9a5a','#c9452f')),(504,60,('#7f9a5a','#8a4a8f','#e0a83a')),(504,128,('#f0e2c4','#c9452f','#2f6a8f'))):
    for i,c in enumerate(cs):C(x0+i*30,y-14,14.5,c);L(f'M{x0-11+i*30} {y-18}q11 -8 22 0M{x0-11+i*30} {y-10}q11 7 22 0M{x0-4+i*30} {y-27}q-5 13 3 26','#000',1.6,'opacity=".25"')
C(425,30,46,'#ffe9a8','opacity=".35"');C(425,30,28,'#ffe9a8','opacity=".55"');P('M398 34L410 6H440L452 34Z','#f4b41a');R(422,0,6,8,'#4a3426')
R(262,176,92,110,'#5a3826');[(R(268+i*21,184,18,102,c),C(277+i*21,184,9,c),C(277+i*21,184,4.5,'#f5e8d0')) for i,c in enumerate(('#c9614a','#a7b5a6','#e0b04a','#6f86b5'))];R(500,176,86,110,'#5a3826');[(R(504,y,78,17,c,'rx="8"'),[C(516+q*13,y+8,3.4,'#f5e8d0') for q in range(5)]) for y,c in((266,'#6f86b5'),(248,'#c9614a'),(230,'#a7b5a6'),(212,'#e0b04a'),(194,'#8a3f5a'))]
P('M226 288H622L638 318H210Z','#f0ddd0');P('M210 318H638V350H210Z','#dcc3b5');R(210,314,428,8,'#fbf1ea');[L(d,'#b58f84',2.6,'opacity=".7"') for d in('M250 292q30 14 80 10t70 14','M430 290q-20 16 40 18t90 -10','M590 294q-10 12 30 20','M260 326q40 18 90 8t80 10','M470 330q40 14 90 4t60 8')]
# window with autumn flowers at the left, vine over the door
R(36,44,136,128,'#fff');R(46,54,116,108,'#41608a');P('M46 54H120L46 128Z','#fff','opacity=".2"');R(100,54,7,108,'#fff');R(46,100,116,6,'#fff');R(26,172,156,12,'#e6e0d6');[pot(x,176,.72,c) for x,c in((62,('#e0a83a','#f7d66a')),(104,('#c9452f','#e8764a')),(146,('#e0a83a','#f7d66a')))]
L('M0 26Q90 6 200 18T420 0M560 0Q640 30 700 12T900 20','#6d4c38',6);r=random.Random(5)
for x,y in [(i*17,14+10*math.sin(i*.8)) for i in range(0,24)]+[(566+i*18,14+9*math.sin(i*.9)) for i in range(19)]:leaf(x+r.uniform(-5,5),y+r.uniform(-9,12),r.uniform(1.3,2.1),r.choice(('#c9553a','#d9822b','#e8b23a','#b5452f','#a9b03f')),r.uniform(-60,60),'maple')
grapes(204,72,.55)
# second carpet at the wall: the lattice of the close-up photo in violet blue, orange, navy and cream
BX,BY,BW,BH=664,58,216,236;R(BX-14,BY-12,BW+28,9,'#5a3420');[C(x,BY-8,7,'#c98a4a') for x in(BX-16,BX+BW+16)];[L(f'M{BX+4+i*8} {BY+BH}v13','#f5e8d0',3) for i in range(27)]
R(BX,BY,BW,BH,'#6a74b5');k=len(o);A(f'<clipPath id="bb"><rect x="{BX+6}" y="{BY+6}" width="{BW-12}" height="{BH-12}"/></clipPath><g clip-path="url(#bb)">');R(BX,BY,BW,BH,'#f7d9a5');cz=61
for j in range(-1,5):
    for i in range(-1,5):
        x=BX+18+i*cz;y=BY+26+j*cz;e=(i+j)%2
        for a,b in((-1,-1),(1,-1),(-1,1),(1,1)):P(f'M{x} {y}L{x+a*25} {y+b*8}L{x+a*22} {y+b*22}L{x+a*8} {y+b*25}Z','#6a74b5','stroke="#3f4a8a" stroke-width="2"');P(f'M{x+a*8} {y+b*8}L{x+a*18} {y+b*10}L{x+a*16} {y+b*17}L{x+a*9} {y+b*17}Z','#ef7f22' if e else '#1d2348')
        P(f'M{x-6} {y}L{x} {y-7}L{x+6} {y}L{x} {y+7}Z','#1d2348' if e else '#ef7f22')
        if e:L(f'M{x+22} {y-20}H{x+cz-22}M{x+22} {y+20}H{x+cz-22}','#6a74b5',5);R(x+cz/2-7,y-12,14,24,'#1d2348')
        else:L(f'M{x-20} {y+22}V{y+cz-22}M{x+20} {y+22}V{y+cz-22}','#6a74b5',5);R(x-10,y+cz/2-6,20,12,'#1d2348')
Z();[L(f'M{BX} {y}h{BW}','#000',.8,'stroke-dasharray="3 2" opacity=".16"') for y in range(BY,BY+BH,4)]
# big basket with wool on its side and the lid against the wall
E(104,404,100,13,'#000','opacity=".28"');C(150,240,36,'#a5744a');C(150,240,30,'#c0905f');[C(150,240,q,'none','stroke="#8d5a36" stroke-width="2.4" stroke-dasharray="5 3"') for q in(24,17,10)];E(150,240,11,7,'#7a4a2c')
P('M8 296Q10 256 60 246L150 244Q200 262 204 330Q206 380 150 398L70 402Q14 390 8 296Z','#b5824f');P('M34 300Q40 262 84 258L142 262Q178 278 178 330Q176 372 134 382L78 382Q34 366 34 300Z','#7d5433');[L(d,'#8d5f38',3,'stroke-dasharray="7 4"') for d in('M20 300Q22 266 64 254L150 252Q190 268 194 330Q194 374 146 390L74 392Q26 380 20 300','M28 300Q32 264 74 256L146 257Q184 272 186 330Q184 372 140 386L76 387Q30 372 28 300')]
def ball(x,y,q,c,cd):C(x,y,q,c);[L(d,cd,1.8,'opacity=".75"') for d in(f'M{x-q*.85:.0f} {y-q*.3:.0f}Q{x} {y-q*1.0:.0f} {x+q*.85:.0f} {y-q*.3:.0f}',f'M{x-q*.95:.0f} {y+q*.1:.0f}Q{x} {y-q*.5:.0f} {x+q*.95:.0f} {y+q*.1:.0f}',f'M{x-q*.8:.0f} {y+q*.45:.0f}Q{x} {y} {x+q*.8:.0f} {y+q*.45:.0f}',f'M{x-q*.4:.0f} {y-q*.85:.0f}Q{x-q*.9:.0f} {y+q*.2:.0f} {x-q*.1:.0f} {y+q*.9:.0f}',f'M{x+q*.5:.0f} {y-q*.8:.0f}Q{x+q*.1:.0f} {y+q*.2:.0f} {x+q*.6:.0f} {y+q*.75:.0f}')]
for a in((104,300,27,'#2f5f9a','#1d3f6a'),(150,316,27,'#df8f9f','#b5606f'),(66,328,28,'#e0a52f','#a97518'),(134,356,24,'#6f8a4a','#4a6030'),(94,364,26,'#a9b9cf','#6f86a5')):ball(*a)
# ---------- the big carpet in perspective, stitch by stitch
SR=[(0,0),(1,0),(1,1),(0,1)];DS=[(256,346),(596,346),(838,846),(58,852)]
def homog(s,d):
    M=[]
    for (x,y),(u,v) in zip(s,d):M.append([x,y,1,0,0,0,-u*x,-u*y,u]);M.append([0,0,0,x,y,1,-v*x,-v*y,v])
    for i in range(8):
        p=max(range(i,8),key=lambda q:abs(M[q][i]));M[i],M[p]=M[p],M[i];M[i]=[a/M[i][i] for a in M[i]]
        for q in range(8):
            if q!=i:f=M[q][i];M[q]=[a-f*b for a,b in zip(M[q],M[i])]
    return [m[8] for m in M]
H_=homog(SR,DS)
def mp(u,v):w=H_[6]*u+H_[7]*v+1;return ((H_[0]*u+H_[1]*v+H_[2])/w,(H_[3]*u+H_[4]*v+H_[5])/w)
P('M'+'L'.join(f'{mp(u,v)[0]+8:.0f} {mp(u,v)[1]+12:.0f}' for u,v in((-.03,0),(1.03,0),(1.03,1.035),(-.03,1.035)))+'Z','#000','opacity=".25"')
r=random.Random(8)
for i in range(112):
    v=(i+.5)/112;a=mp(0,v);b=mp(1,v);k_=.5+v*.6;L(f'M{a[0]:.1f} {a[1]:.1f}l{-15*k_:.1f} {r.uniform(-2,4):.1f}',r.choice(('#f5e6d0','#e6cfb5','#fff4e2')),3.2*k_);L(f'M{b[0]:.1f} {b[1]:.1f}l{15*k_:.1f} {r.uniform(-2,4):.1f}',r.choice(('#f5e6d0','#e6cfb5','#fff4e2')),3.2*k_)
for i in range(132):u=(i+.5)/132;a=mp(u,1);L(f'M{a[0]:.1f} {a[1]-1:.1f}l{r.uniform(-3,3)+(u-.5)*6:.1f} 17',r.choice(('#f5e6d0','#e6cfb5','#fff4e2')),3.8)
NX,NY=166,194;px=IM.load()
for j in range(NY):
    row=[]
    for i in range(NX):
        ct={}
        for a in(1,3,5):
            for b in(1,3,5):q=px[i*6+a+2,j*6+b];ct[q]=ct.get(q,0)+(1.25 if KY[q] in 'ored' else 1)
        row.append(max(ct,key=ct.get))
    i=0
    while i<NX:
        e=i
        while e<NX and row[e]==row[i]:e+=1
        p=[mp(i/NX,j/NY),mp(e/NX,j/NY),mp(e/NX,(j+1)/NY),mp(i/NX,(j+1)/NY)];P(f'M{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]+.3:.1f} {p[1][1]:.1f}L{p[2][0]+.3:.1f} {p[2][1]+.3:.1f}L{p[3][0]:.1f} {p[3][1]+.3:.1f}Z',CO[KY[row[i]]]);i=e
for j in range(1,NY,1):a=mp(0,j/NY);b=mp(1,j/NY);s=(b[0]-a[0])/NX;L(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}','#5a4a38',.5+j/NY*.5,f'stroke-dasharray="{s*.55:.2f} {s*.45:.2f}" stroke-dashoffset="{(j%2)*s*.5:.2f}" opacity=".3" style="stroke-linecap:butt"')
# ---------- the embroiderer in the doorway with a new carpet on her knees
G(424,300,1.32);R(-40,-64,9,64,'#6b3f28');R(31,-64,9,64,'#6b3f28');R(-42,-70,84,10,'#8d5a36');R(-42,-136,8,70,'#6b3f28');R(34,-136,8,70,'#6b3f28');R(-42,-138,84,9,'#8d5a36');P('M-24 -66Q-30 -118 -13 -124H13Q30 -118 24 -66Z','#8a3f5a')
P('M-13 -125Q-40 -112 -38 -74L-24 -70Q-22 -96 -6 -110ZM13 -125Q40 -112 38 -74L24 -70Q22 -96 6 -110Z','#e0a83a');[L(f'M{s*a} {b}l{s*-3} 9','#fff4d5',2) for s in(-1,1) for a,b in((34,-88),(28,-104),(18,-116))]
R(-5,-130,10,10,SKIN[0]);C(0,-141,15.5,SKIN[0]);P('M-16 -139Q-19 -161 0 -161Q19 -161 16 -139Q9 -152 0 -151T-16 -139Z','#d8d4cc');C(0,-163,8.5,'#d8d4cc');C(-6,-141,1.9,'#2b2320');C(6,-141,1.9,'#2b2320');[C(a,-141,6,'none','stroke="#5a4a40" stroke-width="1.6"') for a in(-6,6)];L('M0 -141h0','#5a4a40',1.6);L('M-5 -133Q0 -128 5 -133','#9c4a3a',2)
P('M-40 -74Q0 -88 44 -72L56 -10Q10 2 -48 -8Z','#a7b5a6');P('M-33 -68Q0 -80 37 -66L46 -17Q10 -7 -40 -15Z','#f5e8d0');[(C(a,b,5.4,c),C(a,b,2.2,'#c9282d')) for a,b,c in((-22,-54,'#ef9f82'),(2,-60,'#e0b04a'),(26,-54,'#ef9f82'),(-26,-30,'#8badbd'),(0,-34,'#ef9f82'),(28,-30,'#8badbd'))];[L(d,'#6f7a45',2.6) for d in('M-16 -46q8 -8 12 -2','M8 -48q8 -6 12 0','M-20 -26q8 -7 14 0','M8 -26q8 -7 14 0','M-2 -20q6 4 12 0')];[L(f'M{-46+i*10} -7v7','#f5e6d0',2.6) for i in range(11)]
L('M-22 -112Q-40 -92 -16 -78','#8a3f5a',11);L('M22 -112Q42 -96 22 -82','#8a3f5a',11);C(-14,-77,6.2,SKIN[0]);C(20,-81,6.2,SKIN[0]);L('M20 -86L34 -104','#e6ecef',2.2);L('M34 -104Q58 -92 46 -66Q30 -50 6 -56','#c9282d',1.7);Z()
# cat with a ball of wool, visitor in a warm coat, chestnuts, leaves
L('M94 560Q150 600 118 640T60 660Q20 650 40 700','#c9452f',2.8);ball(96,548,20,'#c9452f','#8f2f22');cat(52,520,1.02,'#e08a3a','#b9682a');KK=len(o)
person(812,640,258,'#3f6f8f','#4a3a4a','#8a5a2c',SKIN[1],skirt=True,neck='#e8b23a',hat='wool',hatc='#c9452f',arms=[(HOLD,None),(HOLDR,None)]);R(796,508,38,34,'#8d5a36','rx="4"');L('M802 510Q815 486 828 510','#6b3f28',4)
basket(58,770,.95,'chestnuts');for_=[leaf(x,y,q,c) for x,y,q,c in((150,470,1.5,'#d9822b'),(196,520,1.2,'#e0a83a'),(24,610,1.5,'#c9553a'),(690,410,1.3,'#e0a83a'),(738,446,1.4,'#c9553a'),(870,430,1.4,'#d9822b'),(860,690,1.6,'#e0a83a'),(884,790,1.5,'#b5452f'),(30,830,1.6,'#e0a83a'),(876,868,1.7,'#d9822b'),(120,700,1.3,'#b5452f'),(690,360,1.1,'#d9822b'),(640,372,1,'#c9553a'))]
robin(850,756,.9,-1);nut(22,868,1.2,15);nut(40,886,1.1,-20);nut(860,880,1.1,30)
