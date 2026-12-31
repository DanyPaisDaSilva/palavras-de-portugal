import re,json,sys
import xml.etree.ElementTree as ET
d=json.load(open(sys.argv[1]));t=''.join(q['text'] for q in d);j=json.JSONDecoder().raw_decode(t[t.index('{'):])[0]
x=j['data']['xml'];open('/tmp/spike/doc-last.xml','w').write(x);root=ET.fromstring(x)
def inl(e):
    s=e.text or ''
    for c in e:
        if c.tag=='date':s+=c.get('value','')
        elif c.tag=='mention':s+=c.get('name') or ''
        elif c.tag=='media':s+='[image: '+(c.get('alt') or '')+']'
        else:
            q=inl(c);s+={'bold':f'**{q}**','italic':f'*{q}*','code':f'`{q}`','link':f'[{q}]({c.get("href")})'}.get(c.tag,q)
        s+=c.tail or ''
    return re.sub(r'\*\*\*\*|(?<=\d)\*\*(?= de)','',s)
out=[]
def blk(e):
    for c in e:
        if c.tag=='paragraph':
            h=c.get('heading');out.append(('\n'+'#'*int(h)+' ' if h else '')+inl(c)+'\n')
        elif c.tag=='list':
            for i,li in enumerate(c):out.append((f'{i+1}. ' if c.get('kind')=='ordered' else '- ')+' '.join(inl(p) for p in li.iter('paragraph')))
            out.append('')
        elif c.tag=='table':
            for i,rw in enumerate(c):
                out.append('| '+' | '.join(' '.join(inl(p) for p in ce.iter('paragraph')) for ce in rw)+' |')
                if i==0:out.append('|'+' --- |'*len(rw))
            out.append('')
        elif c.tag=='embed':out.append(f'[diagram: {c.get("caption")}]\n')
        else:blk(c)
blk(root);open(sys.argv[2],'w').write('\n'.join(out));print(j.get('rev'),len('\n'.join(out)))
