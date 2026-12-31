"""One sheet with the photos of a district: python3 cover.py district"""
import sys,glob,os
from PIL import Image,ImageDraw
from plan_places import *
d=sys.argv[1];ids=[l[2:].split(' |')[0] for l in open(f'lists/{d}.txt')];fs=[f for i in ids for f in (f'photos/{i}.png',f'photos/{i}-2.png') if os.path.exists(f)]
print('missing',[i for i in ids if not os.path.exists(f'photos/{i}.png')])
W=460;H=350;im=Image.new('RGB',(W*4,(H+20)*((len(fs)+3)//4)),'white');g=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    p=Image.open(f).convert('RGB');p.thumbnail((W-8,H));x=i%4*W;y=i//4*(H+20);im.paste(p,(x,y+18));g.text((x,y+3),f[7:],fill='black')
im.save(f'/tmp/sheet-{d}.png')
