import json,sys;sys.path.insert(0,'/home/claude/palavras-de-portugal/tools')
from words import DICT
o=json.load(open('/home/claude/work/seasons/need.json'));a,b=int(sys.argv[1]),int(sys.argv[2])
for w,p,c in o[a:b]:
    x=[y[:48] for y in c if y!=p][:2 if not p else 1];print(f'{w}{"" if DICT[w][0]>=2 else "~"}: {p}'+(' // '+' / '.join(x) if x else ''))
