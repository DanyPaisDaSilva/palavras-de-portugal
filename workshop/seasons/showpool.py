import sys,pickle;sys.path.insert(0,'/home/claude/palavras-de-portugal/tools')
from words import *
R=pickle.load(open('/home/claude/work/seasons/pool8.pkl','rb'))
rows={k:sorted([(SHOW[p],o['outono',k]) for p,o in R if o.get(('outono',k),0)>=.90],key=lambda x:-DICT[x[0]][0]) for k in range(3)}
a=set(w for w,_ in rows[2]);b=set(w for w,_ in rows[1])-a;c=set(w for w,_ in rows[0])-a-b
f=lambda s:' '.join(sorted(s,key=lambda w:-DICT[w][0]))
print('ROW3 (also)',len(a),f(a));print('ROW2',len(b),f(b));print('ROW1 only',len(c),f(c))
