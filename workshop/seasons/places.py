"""Writes content/places.txt: for each of the 151 new levels the page with its photo, what makes the place recognisable, the page of the fact, and what changes in winter and spring."""
import json,re,sys
G='/home/claude/palavras-de-portugal/'
S=json.load(open(G+'content/levels.json'));facts=json.load(open('facts.json'))
levels=S if isinstance(S,list) else S.get('levels',S)
import glob
notes={}
for f in glob.glob('notes/*.txt'):
    for b in re.split(r'(?m)^(?=== )',open(f).read()):
        m=re.match(r'== ([\w-]+) \| (.*)',b)
        if m: notes[m[1]]=(m[2],{k:v.strip() for k,v in re.findall(r'(?m)^(\w+): (.*)$',b)})
order=[]
# the three summer places whose notes had no winter and spring yet
MORE={'canoagem':('strong brown river after rain, bare willows and poplars, mist, no canoes','high clear water, fresh light green trees, the first canoes'),
 'praia-nazare':('huge foaming waves, grey sky, empty sand without tents, people with cameras up on the cliff','fresh green on the cliff, a few walkers, fishing boats drawn up on the sand, no tents yet'),
 'loriga':('snow on the peaks and sometimes down to the pools, bare trees, ice at the edge of the water','the stream full of melted snow, bright green meadow, yellow broom, nobody bathing yet')}
for i,(a,b) in MORE.items(): notes[i][1].setdefault('winter',a); notes[i][1].setdefault('spring',b)
for q in levels:
    i=q['id']
    if i in facts and i not in order: order.append((i,q.get('title') or notes[i][0]))
clean=lambda t:re.sub(r'\s+',' ',t).strip()
out=['# Every level that came with autumn: where its photo is, what the drawing has to show, where the fact comes from, and what changes there in winter and in spring.',
'# The photos themselves are not kept here. page: the page with the photo. fact: the page of the fact | what it says. Used by tools/check-look.py (X13).','']
lack=[]
for i,t in order:
    n=notes[i][1]; f=facts[i]
    for k in ('page','details','winter','spring'):
        if not n.get(k): lack.append((i,k))
    out+=[f'== {i} | {t}','page: '+n.get('page','').split(' ')[0],'details: '+clean(n.get('details','')),'fact: '+f['page']+' | '+clean(f['says']),'winter: '+clean(n.get('winter','')),'spring: '+clean(n.get('spring','')),'']
open(G+'content/places.txt','w').write('\n'.join(out))
print(len(order),'entries, lacking',lack)
