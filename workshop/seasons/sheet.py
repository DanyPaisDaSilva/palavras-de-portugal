"""python3 sheet.py <district>: the drawn pictures of a district next to their photos, two sheets /tmp/look-<d>-1.png, -2.png (4 pairs each, 480 px)"""
import sys,os,re
from PIL import Image,ImageDraw
P='/home/claude/work/seasons/photos/';G='/home/claude/palavras-de-portugal/pictures/'
for d in sys.argv[1:]:
    ids=[]
    for l in open(f'/home/claude/work/seasons/lists/{d}.txt'):
        i=re.match(r'- ([a-z-]+)',l)
        if not i:continue
        i=i[1];i=i+'-verde' if 'GREEN' in l else i+'-novo' if 'CHECK ONLY' in l else i
        if os.path.exists(G+i+'.webp') and i not in ids:ids.append(i)
    for n in range(0,len(ids),6):
        part=ids[n:n+6];im=Image.new('RGB',(3*620,2*640),'white');D=ImageDraw.Draw(im)
        for k,i in enumerate(part):
            x,y=k%3*620,k//3*640;im.paste(Image.open(G+i+'.webp').convert('RGB').resize((600,600),Image.LANCZOS),(x,y+16));D.text((x+2,y+2),i,fill='black')
            q=P+i.replace('-verde','').replace('-novo','')+'.png'
            if os.path.exists(q):t=Image.open(q).convert('RGB');t.thumbnail((190,150));im.paste(t,(x+600-t.width,y+16))
        im.save(f'/tmp/look-{d}-{n//6+1}.png')
    print(d,len(ids),ids)
