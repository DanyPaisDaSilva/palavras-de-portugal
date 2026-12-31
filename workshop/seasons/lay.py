import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/spike');sys.path.insert(0,'/tmp/spike/pdp/tools')
import re
src=open('/tmp/spike/mk.py').read();exec(src[:src.index('out={}')])
import collections,signal
from spec import L
class T(Exception):pass
def al(*a):raise T
signal.signal(signal.SIGALRM,al)
for n in('O1','O2','O3','I3','I4','P1','P2','P3','P4'):
    l=L[n][0];signal.alarm(45)
    try:pieces(collections.Counter(l),n,7 if sum(l)==49 else 8)
    except T:print(n,'no layout in 45 s')
    signal.alarm(0)
