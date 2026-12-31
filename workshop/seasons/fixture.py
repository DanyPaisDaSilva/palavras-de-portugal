"""A copy of the game with stand-in levels, only for testing before the real ones exist."""
import json,os,shutil,subprocess,sys
sys.path.insert(0,'/home/claude/work/seasons')
from plan_places import *
SRC='/home/claude/palavras-de-portugal';OUT=sys.argv[1]
shutil.rmtree(OUT,ignore_errors=True);shutil.copytree(SRC,OUT,ignore=shutil.ignore_patterns('__pycache__'))
D=json.loads(subprocess.check_output(['node','-e',"const s=require('fs').readFileSync('levels.js','utf8');console.log(JSON.stringify(new Function(s+';return{STOPS,SEASONS,DISTRICTS}')()))"],cwd='/home/claude/palavras-de-portugal'))
S=json.load(open('/home/claude/work/seasons/sets.json'))['s7'];second={**S,'letters':'DAMORANA' if S['letters']!='DAMORANA' else S['letters'][::-1]}
R={x[3]:x for x in SUMMER_NEW};stops=[];base={}
for s in D['STOPS']:
    if s['id'] in R:x=R[s['id']];base[s['id']]=s;s={**s,'replaces':s['id'],'id':x[2],'name':x[4],'title':x[5]}
    base[s['id']]=s;stops.append(s)
Z=D['SEASONS'][1];au=autumn()
for d in Z['route']:
    for q in [q for q in au if q['district']==d]:
        b=base.get(q['base'],next(s for s in stops if s['district']==d))
        stops.append({'id':q['id'],'season':'outono','district':d,'place':q['place'],'name':q['name'] or b['name'],'title':q['title'] or b['title'],'picture':b['picture'],'fact':b['fact'],'sets':[S,second]})
j=lambda x:json.dumps(x,ensure_ascii=False)
open(OUT+'/levels.js','w').write(f'const DISTRICTS = {j(D["DISTRICTS"])};\nconst SEASONS = {j(D["SEASONS"])};\nconst STOPS = {j(stops)};\n')
print(len(stops),'levels')
