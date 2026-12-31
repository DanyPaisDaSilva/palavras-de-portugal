"""Words that still need a line, with a first proposal from Wiktionary."""
import re,sys,json,subprocess;sys.path.insert(0,'/home/claude/palavras-de-portugal/tools')
from words import *
t=open('/tmp/build.txt',encoding='utf8').read();need=re.findall(r'PROBLEM: "([^"]+)" has no meaning',t)
BR=re.compile(r'\b(trem|ônibus|fato|gênero|homem?|econômic|acadêmic|fenômen|eletrôn|Antôn|patrimôn|harmôn|gên|tônic|colônia|você|xícara|geladeira)\b',re.I)
def short(g):
    g=re.sub(r'^\([^)]*\)\s*','',g).strip(' .;');g=re.split(r'[;.]',g)[0].strip();g=re.sub(r'\s+',' ',g);return g
out=[]
for w in need:
    s=SENSES.get(w,[]);c=[(short(g),tg,g) for _,tg,g in s];fit=[x for x in c if 3<len(x[0])<=42 and not re.search(r'vulgar|gíria|obsol|arca|brasil|chulo',x[1],re.I)]
    out.append((w,fit[0][0] if fit else '', [x[0][:70] for x in c[:4]]))
json.dump(out,open('/home/claude/work/seasons/need.json','w'),ensure_ascii=False)
print(len(out),'with a proposal',sum(bool(x[1]) for x in out),'nothing in Wiktionary',sum(not x[2] for x in out))
