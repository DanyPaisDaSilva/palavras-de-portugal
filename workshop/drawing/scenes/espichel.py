start('blue',94,520)
GR='floor';SK=1
sun(110,90,38);skyfill(0,150,skip=(0,2,3),seed=6);birds((560,90,1.1),(600,116,.9));gull(700,190,1)
R(0,420,900,110,'#3f8fc4');ripples(430,480,14)
# church: white front, grey stone corners, two dark towers with little points (from photos)
S=('#8f8678','#6a6256','#b0a798')
def tow(x):
    R(x,250,58,250,'#f3ecdc');R(x,250,12,250,S[0]);R(x+46,250,12,250,S[0]);R(x,250,6,250,S[1]);R(x-5,244,68,10,S[2]);R(x+3,176,52,70,S[0]);R(x+3,176,14,70,S[1]);round_arch(x+18,190,22,48,'#2b2622');P(f'M{x+29} 214q10 4 9 18h-18q-1 -14 9 -18Z','#c9982c');R(x-3,168,64,9,S[2]);R(x+8,158,42,12,S[0])
    [P(f'M{a-5} 168L{a} 136L{a+5} 168Z',S[1] if k%2 else S[2]) for k,a in enumerate((x+1,x+15,x+29,x+43,x+57))]
    round_arch(x+20,300,18,34,'#7a2a24');L(f'M{x+29} 136V116M{x+22} 124H{x+36}','#4a443c',3)
R(378,236,144,264,'#fffaf0');tow(320);tow(522)
R(372,240,156,10,S[0]);P('M372 240Q396 236 404 204Q428 200 450 176Q472 200 496 204Q504 236 528 240Z','#fffaf0');L('M372 240Q396 236 404 204Q428 200 450 176Q472 200 496 204Q504 236 528 240',S[0],7);L('M450 176V142M439 154H461','#4a443c',5);C(450,216,11,S[0]);C(450,216,7,'#41608a')
R(376,346,148,8,S[0]);[(R(x-14,280,28,44,S[2]),R(x-10,284,20,36,'#7a2a24'),P(f'M{x-16} 280L{x} 266L{x+16} 280Z',S[0])) for x in(402,450,498)]
for x,w,h in((402,26,70),(450,36,96),(498,26,70)):R(x-w/2-6,500-h-6,w+12,h+6,S[2]);R(x-w/2,500-h,w,h,'#8a2f26');L(f'M{x} {500-h}V500','#5a1c18',2.4);P(f'M{x-w/2-9} {500-h-4}L{x} {500-h-22}L{x+w/2+9} {500-h-4}Z',S[0])
# the two long wings of pilgrims' rooms, arches below and small windows above, going towards the church
def wing(s):
    X=lambda t:450+s*(110+t*360);Y=lambda t,v:478+(v-478)*(.42+t*1.3)
    P(f'M{X(0):.0f} {Y(0,300):.0f}L{X(1):.0f} {Y(1,300):.0f}V{Y(1,560):.0f}L{X(0):.0f} {Y(0,540):.0f}Z','#f4ead4');P(f'M{X(0):.0f} {Y(0,300):.0f}L{X(1):.0f} {Y(1,300):.0f}L{X(1)+s*30:.0f} {Y(1,250):.0f}L{X(0)+s*10:.0f} {Y(0,262):.0f}Z','#b98a68');L(f'M{X(0):.0f} {Y(0,300):.0f}L{X(1):.0f} {Y(1,300):.0f}','#8a5a40',5)
    n=8;ts=[(i/n)**1.35 for i in range(n+1)]
    for a,b in zip(ts,ts[1:]):
        g=(b-a)*.2;a1,b1=a+g,b-g;m=(a1+b1)/2
        P(f'M{X(a1):.1f} {Y(a1,540):.1f}V{Y(a1,440):.1f}Q{X(m):.1f} {Y(m,392):.1f} {X(b1):.1f} {Y(b1,440):.1f}V{Y(b1,540):.1f}Z','#6b5a4c');P(f'M{X(a1):.1f} {Y(a1,540):.1f}V{Y(a1,440):.1f}Q{X(m):.1f} {Y(m,392):.1f} {X(b1):.1f} {Y(b1,440):.1f}','none',f'stroke="#c9b48c" stroke-width="{2+a*5:.1f}"')
        P(f'M{X(m-g*.8):.1f} {Y(m,322):.1f}L{X(m+g*.8):.1f} {Y(m,322):.1f}V{Y(m,360):.1f}H{X(m-g*.8):.1f}Z','#4a5a6a')
        q=X(b);P(f'M{q-3-a*5:.1f} {Y(b,268):.1f}h{6+a*10:.1f}v{-14-a*34:.1f}h{-6-a*10:.1f}Z','#fffaf0') if a<.8 else None
    P(f'M{X(0):.0f} {Y(0,536):.0f}L{X(1):.0f} {Y(1,540):.0f}V{Y(1,564):.0f}L{X(0):.0f} {Y(0,546):.0f}Z','#c9b48c')
ground(496,'#e8d2a0','#d9bd84');wing(-1);wing(1)
P('M0 640L322 504H578L900 640V900H0Z','#e8d2a0');P('M0 640L322 504H400L140 900H0Z','#dcc48c');stones(60,840,540,880,16,4,9);tufts(0,300,620,880,34,('#8fa04a','#b5b85a'));tufts(600,900,620,880,34,('#8fa04a','#b5b85a'))
# the big stone cross on its steps, pilgrims
G(210,800,1);E(0,4,118,18,'#000','opacity=".18"');[(R(-108+i*22,-20-i*20,216-i*44,20,('#cfc4b0','#b9ad98')[i%2]),R(-108+i*22,-20-i*20,216-i*44,5,'#e2d8c6')) for i in range(4)];R(-20,-118,40,40,'#b9ad98');R(-26,-126,52,10,'#e2d8c6');R(-9,-300,18,180,'#cfc4b0');R(-9,-300,6,180,'#a89c86');R(-58,-262,116,17,'#cfc4b0');R(-58,-250,116,5,'#a89c86');Z()
person(420,760,150,'#2c7fd0','#5a4a40','#b9b4ad',SKIN[1],arms=[(UPR,None)],hat='wide');person(480,768,144,'#e2618a','#8a5ad0','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],scarf='#fff');person(640,840,170,'#1b8a4b','#e8dcc0','#4a3426',SKIN[2],arms=[(FWL,None)],hat='straw');person(712,846,120,'#f4b41a','#d9362b','#6b3f22',SKIN[0],skirt=True,arms=[(UPR,None)]);dog(800,870,1);kite(840,300,.9)
goat(400,880,1);cat(540,884,.8,'#4a4a55','#2f2f38')
