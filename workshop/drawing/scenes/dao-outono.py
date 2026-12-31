# from the photo: vine rows running uphill to a long low white winery with a band of glass, bare sandy slope below it, pines and eucalyptus on the skyline, clear blue sky; pickers and the tractor with the last grapes of October
skyf('fall',233,330);GR='grass';SK=1
lowsun(812,76,40);fc(120,66,.7);fc(330,50,.52);fc(560,92,.56);fc(262,150,.4);vee(470,60,1.1,9);birds((210,120,1.1),(650,60,1.2),(690,34,.9),(60,150,1),(700,140,1))
VY=215
ridge(250,16,'#8fa6bd',4,to=420);ridge(280,12,'#7f9a94',9,to=430)
W_=('#c98a2f','#d9a53f','#b5653a','#6f8a4a','#4f7a45','#5f8a4a')
def pineback(x,y,h):
    with evergreen():L(f'M{x} {y}V{y-h}','#7a5a44',2.6);[E(x+a*h*.2,y-h*b,h*.17,h*.11,c) for a,b,c in((-.6,.78,'#2f6a45'),(.6,.74,'#2a6040'),(0,.95,'#3f8050'),(-.2,.84,'#357548'),(.4,.9,'#4a8f58'))]
# wood behind the winery, thin tall trees along the skyline at the right
with evergreen():
    [C(x,y,r,c) for x,y,r,c in[(rnd(470,770),0,rnd(12,20),pick(('#2f6a45','#3f7a4a','#2a5c3c','#4f8a50'))) for _ in range(46)] for y in[236-44*math.sin(max(0,min(1,(x-440)/350))*math.pi)**.7+rnd(-4,16)]]
[pineback(x,254,h) for x,h in((792,54),(812,66),(836,50),(858,70),(880,58),(898,66),(770,60))];ft(746,256,.42,'gold')
# left: low wooded hills with a few golden oaks and a lone pine
woods(330,40,14,24,18,0,190,W_);woods(300,14,10,18,8,120,230,W_)
with evergreen():pine(64,322,.72);pine(118,318,.5)
house(14,352,58,26,'#fffdf6','#cf5a3a',n=3,rows=1)
# bare sandy slope
top=lambda x:392-(392-318)*min(1,x/300)**.8 if x<300 else (318-8*(x-300)/200 if x<500 else 310-50*((x-500)/300)**1.2 if x<800 else 260)
def edge(x0,x1,st=20):return [(x,top(x)) for x in range(x0,x1+1,st)]
def pg(ps,f,e=''):P('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in ps)+'Z',f,e)
pg([(96,372),(150,330),(176,262),(300,250),(560,240),(740,250),(860,262)]+list(reversed(edge(100,860))),'#ecd6b0');pg([(120,352),(230,300),(420,296),(640,276),(800,262)]+list(reversed(edge(100,800))),'#dcc193')
[rock(x,y,r,'#cdb899') for x,y,r in((214,300,10),(330,292,8),(420,302,11),(520,290,9),(610,284,8),(690,268,9),(270,318,9))];[bush(x,y,r,*c) for x,y,r,c in((206,276,15,('#5f7a3a','#8a9a45','#b5b25a')),(232,286,11,('#a5622a','#c98a2f','#e0b04a')),(296,284,9,('#6f7f3a','#9aa04a','#c0b85a')),(476,284,8,('#a5622a','#c98a2f','#e0b04a')),(576,276,9,('#6f7f3a','#9aa04a','#c0b85a')),(160,322,13,('#a5622a','#c98a2f','#e0b04a')))]
tufts(200,760,280,304,26,('#b59a5a','#9a8a45'))
# the winery: long curved white roof slab, glass all along
rf=lambda x:248-38*math.sin(math.pi*(max(0,(x-171)/570)**.85)*.97);bs=lambda x:rf(x)+12+44*max(0,math.sin(math.pi*(x-171)/570))**.8
xs=list(range(171,742,10))
pg([(x,rf(x)+6) for x in xs]+[(x,bs(x)) for x in reversed(xs)],'#f4f0e6')
for a,b in((214,376),(392,430),(452,716)):
    q=[x for x in range(a,b+1,6)];pg([(x,rf(x)+15) for x in q]+[(x,bs(x)-7) for x in reversed(q)],'#3f6a8f');pg([(x,rf(x)+15) for x in q]+[(x,(rf(x)+bs(x))/2+3) for x in reversed(q)],'#8fbcd6','opacity=".75"');[L(f'M{x} {rf(x)+15:.1f}V{bs(x)-7:.1f}','#f4f0e6',2.6) for x in range(a+18,b,18)]
L('M'+'L'.join(f'{x} {rf(x)+4:.1f}' for x in range(158,756,6)),'#fffdf8',11);L('M'+'L'.join(f'{x} {rf(x)+10:.1f}' for x in range(164,752,6)),'#b9b2a4',3);L('M'+'L'.join(f'{x} {bs(x):.1f}' for x in range(176,740,6)),'#d8d0c0',5)
person(440,262,30,'#c9452f','#3a3a44');person(410,263,28,'#2f6a8f','#3a3a44')
# the vineyard: rows meet far behind the hill. left still green and gold, in the middle yellow, right orange and red
pg(edge(0,900)+[(900,900),(0,900)],'#d2b071')
k=len(o)
ys=[];y=VY+44.
while y<812:ys.append(y);y=VY+(y-VY)*1.092
LE=('#6f7f35','#8a9440','#5a6f34','#a9a445','#c9a83f','#7a8a3a');MI=('#e0b23f','#c9b545','#efca58','#d99a35','#b5ad45','#e8bf4a');RI=('#d9702f','#c4502f','#e08f3a','#b5402f','#e8a545','#cf6035');FAR=('#c9753a','#d98f45','#b5603a','#c9853f')
r=random.Random(4)
for y in ys:
    q=y-VY
    for i in range(-24,52):
        x=361+i*.228*q
        if not -30<x<930 or y<top(max(0,min(900,x)))+q*.05 or i==1 and y>560 or i in(2,) and y>640:continue
        u=(x-361)/540+(i*.012);cs=RI if u>.42 else MI if u>-.08 else LE
        if y<300:cs=FAR
        if r.random()<.14:cs=r.choice((LE,MI,RI))
        E(x+q*.03,y+q*.012,q*.085,q*.022,'#6b4a2a','opacity=".32"');R(x-q*.006,y-q*.06,q*.012,q*.07,'#5f4232')
        for _ in range(6 if q>90 else 3):C(x+r.uniform(-.062,.062)*q,y-r.uniform(.035,.125)*q,r.uniform(.026,.046)*q,r.choice(cs))
        if q>240 and r.random()<.5:[C(x+a*q,y-b*q,q*.0095,pick(('#3a2350','#5a3a7a'))) for a,b in((0,.02),(.015,.028),(-.015,.028),(.006,.042),(-.008,.042))]
KEEP.append((k,len(o)))
# pickers between the rows
def pk(i,y,*a,**kw):x=361+i*.228*(y-VY);person(x,y,.215*(y-VY),*a,**kw);return x
pk(-2.5,520,'#c9452f','#3f5270','#b9b4ad',SKIN[1],arms=[(UP,None),(HIPR,None)],hat='cap');pk(4.5,480,'#f3e6c4','#4a5a7a','#4a3426',SKIN[0],arms=[(DN,None),(UPR,None)],hat='straw')
x=pk(-2.5,664,'#7a4a8a','#4a4a55','#8a5a2c',SKIN[0],arms=[(HOLD,None),(FW,None)],scarf='#e8b23a');crate(x+58,668,.46)
x=pk(4.5,640,'#2f6a8f','#5a4a40','#b9b4ad',SKIN[1],arms=[(FWL,None),(HOLDR,None)],hat='flat',beard='#d8d4cc');crate(x-46,646,.44,'white')
pk(-8.5,470,'#3f7a52','#3f5270','#4a3426',SKIN[2],arms=[(FW,None),(DN,None)],hat='wide')
# two friends coming down the wide middle row with a full crate between them
person(452,768,128,'#e0a83a','#4a5a7a','#4a3426',SKIN[2],arms=[(DN,None),('M18 -110Q30 -92 30 -74',None)],hat='cap');person(560,776,126,'#b5453a','#2f5f5a','#8a5a2c',SKIN[0],arms=[('M-18 -110Q-30 -92 -30 -74',None),(DNR,None)],hat='straw');crate(506,742,.72)
# track in front: tractor with a trailer of grapes, table for the pickers
GP('M0 900V806Q220 782 450 796T900 780V900Z','#d9bd86','#b08d55');[L(f'M{a} {b}q60 -8 130 0','#94713f',3,'opacity=".5"') for a,b in((330,846),(400,880),(230,826),(520,820))];litter(260,900,806,896,40,1.6)
G(716,878,1.06)
E(4,2,196,12,'#000','opacity=".22"');R(-30,-34,40,8,'#4a4a50')
P('M-176 -86H-34L-44 -30H-168Z','#c0392b');P('M-176 -86H-150L-146 -30H-168Z','#000','opacity=".18"');R(-180,-92,150,9,'#e05a45');[R(-164+i*24,-80,5,48,'#9c2a20') for i in range(5)]
[C(-172+rnd(0,134),-96-rnd(0,18)*math.sin(j/60*3.14),6.5,pick(('#3a2350','#5a3a7a','#4a2d66','#2b1a3f'))) for j in range(90)];[leaf(a,b,.9,c) for a,b,c in((-150,-108,'#e0a83a'),(-90,-114,'#c9553a'),(-56,-104,'#a9b03f'))]
C(-104,-18,19,'#2b2b30');C(-104,-18,8,'#d9d2c4')
P('M10 -88H64L72 -58H132V-26H6Z','#2f7fb5');P('M72 -58H132V-46H70Z','#4fa0d5');R(120,-54,8,22,'#e9e4da');R(100,-92,6,34,'#4a4a50');R(98,-98,10,7,'#4a4a50')
[L(d,'#2b2b30',5) for d in('M4 -88V-160H70','M70 -160V-88')];R(-4,-168,82,9,'#2f7fb5','rx="3"');P('M9 -154H65V-90H9Z','#bfe0ec','opacity=".5"');Z()
bust(752,776,84,'#6f7f3a',skin=SKIN[1],arms=[(HOLDR,None)],hat='flat',neck='#c9452f')
G(716,878,1.06);R(8,-92,62,8,'#26688f');C(24,-32,33,'#2b2b30');C(24,-32,27,'#3f3f46');C(24,-32,14,'#e8b23a');[C(24+20*math.cos(a*.785),-32+20*math.sin(a*.785),2.4,'#6a6a70') for a in range(8)];C(116,-20,20,'#2b2b30');C(116,-20,8,'#e8b23a');Z()
R(36,816,258,12,'#a5703a');R(36,824,258,5,'#7a4e28');[L(d,'#7a4e28',9) for d in('M66 828L52 892','M264 828L278 892')];P('M60 816H240L226 838H74Z','#fffaf0');[L(f'M{84+q*26} 817l{-3+q} 20','#c9452f',3,'opacity=".6"') for q in range(6)]
wine(96,818,.62,'#2b3a2a');glass(132,818,.6,'#7a1f3c');glass(222,818,.6,'#7a1f3c');bread(178,820,.62);P('M250 816a18 9 0 0 1 36 0v-10a18 9 0 0 0 -36 0Z','#f3e2a8');E(268,806,18,7,'#fff3c9');basket(170,894,.9,'grapes')
person(46,888,140,'#8a4a5a','#3a3a44','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(FW,None)],neck='#e8b23a',bun=True);dog(326,890,.78);robin(480,868,1.05)
