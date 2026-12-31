"""Puts the new meanings into content/meanings.tsv, and the words that no dictionary confirms into content/words.txt."""
import glob,json,re,sys,unicodedata;sys.path.insert(0,'/home/claude/palavras-de-portugal/tools')
P='/home/claude/palavras-de-portugal/content/'
import shutil,os
O='/home/claude/online/palavras-de-portugal/content/'
if '--fresh' in sys.argv: shutil.copy(O+'meanings.tsv',P);shutil.copy(O+'words.txt',P)
from words import SENSES,DICT,plain
M={};no=[]
ONLY=[a for a in sys.argv[1:] if a.endswith('.txt')]
for f in ONLY or sorted(glob.glob('/home/claude/work/seasons/mean/*.txt')):
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if not l.strip():continue
        if '=' in l:w,m=l.split('=',1);M[w]=m
        elif l.endswith('-'):no.append(l[:-1])
        else:sys.exit('? '+l)
need=[(w,p) for w,p,_ in json.load(open('/home/claude/work/seasons/need.json'))];names={w for w,_ in need}
print('unknown words in my lists',[w for w in list(M)+no if w not in names][:20])
kept=[]
for w,p in need:
    if w not in M and w not in no:
        if not p:print('nothing for',w);continue
        M[w]=p[0].lower()+p[1:].rstrip(' :,;.');kept.append(w)
for w in list(M):
    if M[w].startswith('@'):M[w]=M[M[w][1:]] if M[w][1:] in M else sys.exit('no '+M[w]);
low=lambda s:plain(s.lower())
STOP=set('para como mais muito quem algo alguem pessoa coisa relativo relativa parte outro outra sobre entre mesmo serve onde grande pequeno'.split())
def based(w,m):
    ks={x[:5] for x in re.findall(r'[a-z]{4,}',low(m)) if x not in STOP};best=(0,None)
    for _,_,g in SENSES.get(w,[]):
        toks=re.findall(r'\S+',g)
        for i,t in enumerate(toks):
            c=re.sub(r'[^a-z]','',low(t))
            if len(c)>3 and c[:5] in ks:
                part=' '.join(toks[max(0,i-1):i+2]);
                if ' '.join(toks).find(part)<0 or part not in g or '|' in part or ': ' in part or part.endswith(':'):part=t.strip(' ,;.:()')
                if '|' in part or ': ' in part or part not in g:continue
                n=sum(1 for z in toks if re.sub(r'[^a-z]','',low(z))[:5] in ks and len(z)>3)
                if n>best[0]:best=(n,part.strip(' ,;.'))
    return best[1] or '-'
wide=[(w,len(m)) for w,m in M.items() if len(m)>42];print('too long',wide)
have={l.split(' |')[0] for l in open(P+'meanings.tsv',encoding='utf8') if not l.startswith('#')};new=[w for w in M if w not in have]
t=open(P+'meanings.tsv',encoding='utf8').read().rstrip('\n')+'\n';n=0
for w in new:b=based(w,M[w]);n+=b!='-';t+=f'{w} | {b} | {M[w]}\n'
open(P+'meanings.tsv','w',encoding='utf8').write(t)
t=open(P+'words.txt',encoding='utf8').read();old=set(re.findall(r'^- (\S+)',t,re.M));add=[w for w in no if w not in old]
if add:t=t.rstrip('\n')+'\n# autumn 2026: rare words without a good entry, or not nice in this game, left out\n'+''.join(f'- {w}\n' for w in add)
open(P+'words.txt','w',encoding='utf8').write(t)
print(len(new),'new lines,',n,'based on a dictionary entry,',len(add),'words left out, proposals kept',len(kept));print('KEPT:',' | '.join(f'{w}: {M[w]}' for w in kept))
