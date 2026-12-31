"""The second reading of the new meanings: words that were shown as a verb form although they are a word of their own."""
import json,re,sys;sys.path.insert(0,'/home/claude/palavras-de-portugal/tools')
P='/home/claude/palavras-de-portugal/content/'
src=open('/home/claude/work/seasons/apply_mean.py',encoding='utf8').read()
from words import SENSES,DICT,plain
import glob
ns={'SENSES':SENSES,'re':re,'plain':plain}
a=src.index("low=lambda"); b=src.index("wide=["); exec(src[a:b],ns); based=ns['based']
M={}
for f in sorted(glob.glob('/home/claude/work/seasons/mean2/*.txt')):
    for l in open(f,encoding='utf8'):
        if '=' in l:
            w,m=l.strip().split('=',1)
            if w in M and M[w]!=m:print('twice',w,M[w],m)
            M[w]=m
print(len(M),'too long',[(w,len(m)) for w,m in M.items() if len(m)>42],'unknown',[w for w in M if w not in DICT])
L=open(P+'meanings.tsv',encoding='utf8').read().rstrip('\n').split('\n');have={l.split(' |')[0]:i for i,l in enumerate(L) if not l.startswith('#')};n=new=ch=0
for w,m in M.items():
    b=based(w,m);n+=b!='-';line=f'{w} | {b} | {m}'
    if w in have:
        if L[have[w]]!=line:ch+=1
        L[have[w]]=line
    else:L.append(line);new+=1
open(P+'meanings.tsv','w',encoding='utf8').write('\n'.join(L)+'\n')
print(new,'new,',ch,'changed,',n,'based on a dictionary entry')
