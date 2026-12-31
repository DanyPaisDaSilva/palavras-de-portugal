"""Puts the new levels into content/levels.json. Stand-ins until a real picture or fact exists: python3 assemble.py [--strict]"""
import json,os,sys,collections;sys.path.insert(0,'/home/claude/work/seasons')
from plan_places import *
P='/home/claude/palavras-de-portugal/';STRICT='--strict' in sys.argv
old={q['id']:q for q in json.load(open('/home/claude/online/palavras-de-portugal/content/levels.json'))};sets=json.load(open('/home/claude/work/seasons/sets-new.json'))
facts=json.load(open('/home/claude/work/seasons/facts.json')) if os.path.exists('/home/claude/work/seasons/facts.json') else {}
import glob,shutil
B='/home/claude/work/seasons/better/';os.makedirs(B,exist_ok=True)                      # summer pictures that were corrected: drawn as <id>-novo or <id>-verde, used as <id>.webp
for f in glob.glob(P+'pictures/*-novo.webp')+glob.glob(P+'pictures/*-verde.webp'):shutil.move(f,B+os.path.basename(f).replace('-novo','').replace('-verde',''))
better={os.path.basename(f)[:-5] for f in glob.glob(B+'*.webp')};[shutil.copy(B+i+'.webp',P+'pictures/') for i in better]
gone={x[3] for x in SUMMER_NEW};out=[];miss=collections.defaultdict(list)
def pic(i,stand):
    f=f'pictures/{i}.webp'
    if os.path.exists(P+f):return f
    miss['picture'].append(i);return stand
def fact(i,stand):
    if i in facts:return facts[i]['fact']
    miss['fact'].append(i);return stand
for i,q in old.items():
    if i in gone:continue
    q={**q,'season':'verao'};
    if i in better:q['picture']=pic(i,q['picture'])
    out.append(q)
N={x[2]:x for x in SUMMER_NEW}
for d,p,i,r,n,t in SUMMER_NEW:out.append({'id':i,'season':'verao','district':d,'place':p,'name':n,'title':t,'replaces':r,'picture':pic(i,old[r]['picture']),'fact':fact(i,old[r]['fact']),'sets':sets[i]})
for q in autumn():
    b=old.get(q['base']);s=N.get(q['base']);o=b or (old[s[3]] if s else next(x for x in old.values() if x['district']==q['district']))
    out.append({'id':q['id'],'season':'outono','district':q['district'],'place':q['place'],'name':q['name'] or (b['name'] if b else s[4]),'title':q['title'] or (b['title'] if b else s[5]),'picture':pic(q['id'],o['picture']),'fact':fact(q['id'],o['fact']),'sets':sets[q['id']]})
KEYS=('id','season','district','place','name','title','replaces','picture','fact','sets')
def line(q):
    head=', '.join(f'"{k}": {json.dumps(q[k],ensure_ascii=False)}' for k in KEYS if k in q and k not in('fact','sets'))
    return ' {'+head+',\n  "fact": '+json.dumps(q['fact'],ensure_ascii=False)+',\n  "sets": [\n'+',\n'.join('   {"letters": "%s",\n    "grid": "%s",\n    "hints": "%s"}'%(s['letters'],s['grid'],s['hints']) for s in q['sets'])+'\n  ]}'
open(P+'content/levels.json','w',encoding='utf8').write('[\n'+',\n'.join(map(line,out))+'\n]\n')
open(P+'content/old-ids.txt','w').write(' '.join(sorted(gone))+'\n')
print(len(out),'levels, still without a picture:',len(miss['picture']),'without a fact:',len(miss['fact']))
if STRICT and any(miss.values()):sys.exit(str(dict(miss)))
if STRICT:
    used={q['picture'] for q in out};old_=[f for f in glob.glob(P+'pictures/*') if 'pictures/'+os.path.basename(f) not in used];[os.remove(f) for f in old_];print('removed',len(old_),'pictures that no level uses')
print(len(better),'corrected summer pictures:',' '.join(sorted(better)))
