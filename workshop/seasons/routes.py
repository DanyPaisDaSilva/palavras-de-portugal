import json,subprocess,re
M=json.loads(subprocess.check_output(['node','-e',"const s=require('fs').readFileSync('/home/claude/palavras-de-portugal/map.js','utf8');console.log(JSON.stringify(new Function(s+';return MAP')()))"]))
D=M['districts'];print(list(D)[:3],{k:str(v)[:80] for k,v in list(D.items())[:1]})
from shapely.geometry import Polygon,MultiPolygon
from shapely.ops import unary_union
def shape(d):
    P=[]
    for sub in re.split(r'(?=[Mm])',d):
        n=list(map(float,re.findall(r'-?\d+\.?\d*',sub)))
        if len(n)>=6:P.append((sub,n))
    return P
k0=next(iter(D));print(json.dumps(D[k0])[:300])
