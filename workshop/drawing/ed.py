import sys
def ed(f,*rs):
    s=open('/home/claude/drawing/scenes/'+f+'.py').read()
    for a,b in rs:
        if a=='+': s=s.rstrip('\n')+'\n'+b+'\n';continue
        assert a in s,(f,a[:70]);s=s.replace(a,b,1)
    open('/home/claude/drawing/scenes/'+f+'.py','w').write(s)
