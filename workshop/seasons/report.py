"""The report of the full run as one page: python3 report.py results-folder -> report/index.html"""
import re,json,glob,html,sys,os,subprocess
R=sys.argv[1].rstrip('/');W='/home/claude/work/seasons/';G='/home/claude/palavras-de-portugal/';h=html.escape
plan=open('/home/claude/palavras-de-portugal/workshop/autumn-checks.md').read();a=plan.index('#### Proof');sec=[];cur=None
for l in plan[a:].splitlines():
    if l.startswith('#### '):
        cur=(l[5:],[]);sec.append(cur)
    m=re.match(r'- \*\*([A-Z]\d+)\.\*\* (.*)',l)
    if m:cur[1].append((m[1],re.sub(r'\s*\**\((report|look)[^)]*\)\**\.?','',m[2]).replace('*','').replace('`','')))
res={}
for l in open(R+'/list.txt'):
    m=re.match(r'(PASS|FAIL) ([A-Z]\d+)\. (.*)',l)
    if m and m[2] not in res and 'The older checks' not in l:
        t=m[3].strip();p=re.search(r'  \[(.*)\]$',t);res[m[2]]=(m[1],p[1] if p else '')
older=open(R+'/list.txt').read().split('The older checks:')[1]
MAN=json.load(open(W+'report/manual.json'))
for k,(ok,t) in MAN.items():res[k]=(ok,t)
res['U3']=(res['U3'][0],'186 pictures were downloaded and none of the unchanged ones. The 103 became 74, because 29 of them were corrected after a photo in this build (X12).')
looks={};old={}
for f in sorted(glob.glob(W+'looked/*.txt')):
    for l in open(f):
        l=l.strip()
        if l.startswith('OLD '):old[l[4:].split(' |')[0]]=l[4:]
        elif ' | ' in l:looks[l.split(' |')[0]]=l
L=json.load(open(G+'content/levels.json'));facts=json.load(open(W+'facts.json'))
WP=set(re.findall(r"(?m)^([a-z-]+)\t",open(W+"without-photo.txt").read()))
places={}
for b in open(G+'content/places.txt').read().split('\n== ')[1:]:
    i=b.split(' | ')[0];places[i]=dict(re.findall(r'(?m)^(\w+): (.*)$',b))
D={d['id']:d['name'] for d in json.load(open(G+'content/journey.json'))}
n=sum(1 for _,c in sec for i,_ in c);good=sum(1 for _,c in sec for i,_ in c if res.get(i,('FAIL',''))[0]=='PASS')
tick=lambda ok:f'<b class="{"ok" if ok=="PASS" else "no"}">{"Passed" if ok=="PASS" else "Failed"}</b>'
site=lambda u:re.sub(r'https?://(www\.)?','',u).split('/')[0]
def short(t):t=t.strip();return t if len(t)<520 else t[:510].rsplit(' ',1)[0]+' …'
o=[]
for name,c in sec:
    o.append(f'<h2 id="{h(name)}">{h(name)}</h2><div class="list">')
    for i,t in c:
        ok,p=res.get(i,('FAIL','no result'));o.append(f'<div class="c" id="{i}"><span class="id">{i}</span><div><p>{h(t)}</p>'+(f'<p class="m">{h(short(p))}</p>' if p else '')+f'</div>{tick(ok)}</div>')
    o.append('</div>')
o.append('<h2 id="pictures">The 151 pictures of the new levels (X1, X2, X3, X7)</h2><p>Each line says what shows the place, what shows the season, and that nothing is broken. Then the page with the photo and the page that confirms the fact.</p>')
seen=None
for q in L:
    i=q['id']
    if i not in facts:continue
    d=D[q['district']]+(' (summer)' if q['season']=='verao' else '')
    if d!=seen:o.append((('</div></details>') if seen else '')+f'<details><summary>{h(d)}</summary><div class="list">');seen=d
    x=looks[i].split(' | ',1)[1];pl=places[i];fp,says=pl['fact'].split(' | ',1)
    o.append(f'<div class="p"><p><b>{h(q["title"])}</b></p><p>{h(x)}</p><p class="m">Photo: <a href="{h(pl["page"])}">{h(site(pl["page"]))}</a>. Fact: <a href="{h(fp)}">{h(site(fp))}</a>, which says: {h(says)}</p></div>')
o.append('</div></details>')
o.append('<h2 id="older">The older summer pictures against photos (X12)</h2><details><summary>All 52 lines</summary><div class="list">')
for i in sorted(i for i in old if i in WP):
    q=next(x for x in L if x['id']==i);o.append(f'<div class="p"><p><b>{h(q["title"])}</b></p><p>{h(re.sub(r"^[^|]*[|] photo [^|]*[|] ","",old[i]+""))}</p></div>')
o.append('</div></details>')
o.append('<h2 id="words">200 random meanings, read again (X10)</h2><details><summary>All 200 lines</summary><p>'+'<br>'.join(f'<b>{h(w)}</b>: {h(m)}' for w,m in json.load(open(W+'x10.json')).items())+'</p></details>')
p3=subprocess.run([sys.executable,W+'p3.py',R+'/older.txt'],capture_output=True,text=True).stdout.strip().splitlines()[:-1]
o.append(f'<h2 id="p3">The older checks (P3)</h2><details><summary>All {len(p3)} lines</summary><div class="list">'+''.join(f'<div class="p"><p>{tick(l[:4])} {h(l[5:].split(" | ")[0])}</p><p class="m">{h(l.split(" | ",1)[1])}</p></div>' for l in p3)+'</div></details>')
intro=open(W+'report/intro.html').read().replace('{good}',str(good)).replace('{n}',str(n)).replace('{ten}',h(re.search(r'the ten lowest: (.*)',res['T11'][1])[1].replace('-outono','')))
open(W+'report/index.html','w').write('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Autumn: the test report</title><style>
:root{color-scheme:light dark;--bg:#fdf6ec;--card:#fff;--ink:#2b2119;--soft:#6d5d50;--line:#ead9c4;--ok:#1d6b3a;--no:#b3261e;--accent:#b5531a}@media(prefers-color-scheme:dark){:root{--bg:#1f1712;--card:#2a201a;--ink:#f5eadd;--soft:#c5b2a0;--line:#453529;--ok:#7fd3a0;--no:#ff9d94;--accent:#f2a56b}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}main{max-width:820px;margin:0 auto;padding:28px 18px 80px}h1{font-size:30px;line-height:1.15;margin:0 0 12px;text-wrap:balance}h2{font-size:20px;margin:36px 0 10px;text-wrap:balance}p{margin:0 0 6px}a{color:var(--accent)}ul{padding-left:20px;margin:8px 0}li{margin:4px 0}
.list{border-top:1px solid var(--line)}.c{display:grid;grid-template-columns:44px 1fr auto;gap:10px;padding:10px 0;border-bottom:1px solid var(--line)}.c>div{min-width:0}.id{font-weight:700;color:var(--accent)}.m{color:var(--soft);font-size:14px;overflow-wrap:anywhere}.ok{color:var(--ok)}.no{color:var(--no)}.p{padding:10px 0;border-bottom:1px solid var(--line);overflow-wrap:anywhere}
details{background:var(--card);border:1px solid var(--line);border-radius:10px;margin:8px 0;padding:0 14px}summary{padding:12px 0;font-weight:600;cursor:pointer}details .list{border-top:1px solid var(--line)}details[open]{padding-bottom:12px}.big{font-size:44px;font-weight:800;line-height:1;color:var(--ok);font-variant-numeric:tabular-nums}.figs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:18px}figure{margin:0}figcaption{line-height:1.35}img{max-width:100%;height:auto;border-radius:8px;display:block;margin:10px 0}</style></head><body><main>'''+intro+'\n'.join(o)+'</main></body></html>')
print(good,'of',n,'passed; no result:',[i for _,c in sec for i,_ in c if i not in res],len(looks),len([i for i in old if i in WP]),len(p3))
