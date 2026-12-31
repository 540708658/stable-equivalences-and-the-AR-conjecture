"""Endpoint Hom dimensions for the marked-point calculation. Pairs of types are ordered source, target."""
def nodes(b,p=0,d=0):
    p=p or b-3
    d=d or 2
    return ([('Af',0)]+[('Ai',i) for i in range(1,b+1)]+[('A*',0),('A0',0)]
      +[('CP',p),('CP',p+1)]+[('Ci',i) for i in range(1,b+1)]+[('C0',0)]
      +[('Bi',i) for i in range(1,b+1)]+[('Bd',d+1),('Bd',d)]+[('B0',i) for i in range(1,b+1)])
def G(b,x,y):
    a,i=x
    c,j=y
    if a[0]==c[0]:
        if x==y: return 1
        if a=='Af':return 2 if c=='A*' else 1
        if a=='Ai':return int(c in ['A*','A0'])
        if a=='A*':return 2 if c=='A0' else 0
        if a=='CP':
            if c=='CP':return max(0,j-i+1)
            return i if c=='C0' else 1
        if a=='Ci':return int(c=='C0')
        if a=='Bi':return int(c=='Bd' or (c=='B0' and i==j))
        if a=='Bd':
            if c=='Bd':return max(0,i-j+1)
            return int(c=='B0')
        return 0
    if a[0]=='A' and c[0]=='C':
        if c=='C0' or a=='Af':return 0
        if c=='Ci':return int(a!='Ai' or i==j)
        if a=='Ai':return 1
        return min(b,j+1+int(a=='A*'))
    if a[0]=='C' and c[0]=='B':
        if c=='B0' or (a=='CP' and i==1):return 0
        if c=='Bi':
            if a=='CP':return i-1
            return int(a!='Ci' or i!=j)
        if a=='CP':return (i-1)*(j-1)
        if a=='Ci':return j-1
        return j
    if a[0]=='B' and c[0]=='A':
        if c=='A0' or a=='Bi':return 0
        if a=='B0':return int(c!='Ai' or i!=j)
        return b-i+int(c=='Af')
    return 0
def mat(b,p=0,d=0,np=None):
    if np is None:import numpy as np
    L=nodes(b,p,d)
    return np.array([[G(b,x,y) for y in L] for x in L])

def rows(b):
    I=range(1,b+1)
    Q=lambda p:('CP',p)
    D=lambda p:('Bd',b-p)
    # Arrays here are tables of ordinary dimensions, with no reduction by projectives.
    for l in [nodes(b,1,b-2),nodes(b)]:
        for x in l:
            c=lambda y:G(b,x,y)
            h=lambda y:G(b,y,x)
            for y,z in [(('Af',0),('A0',0)),(D(1),('A*',0)),(Q(1),('C0',0)),(Q(2),('Bd',2))]+[(('Ai',i),('Ci',i)) for i in I]+[(('Bi',i),('B0',i)) for i in I]:
                assert h(y)==c(z)
            for i in I:
                assert c(('Ai',i))==h(D(1))-h(('B0',i))
                assert c(('Bi',i))==h(Q(2))-h(('Ci',i))
            assert c(('Af',0))==2*h(D(1))-h(D(2))
            assert c(('Bd',3))==2*h(Q(2))-h(('C0',0))
            assert c(Q(b-2))==sum(h(('Ai',i)) for i in I)-h(('A0',0))
            assert c(Q(b-3))==sum(h(('Ai',i)) for i in I)-h(('A*',0))
    for typ in [Q,D]:
        for j in range(2,b-1):
            for x in nodes(b,1,b-2):
                assert G(b,x,typ(j))==(j-1)*G(b,x,typ(2))-(j-2)*G(b,x,typ(1))
            for y in nodes(b):
                assert G(b,typ(j),y)==(j-1)*G(b,typ(2),y)-(j-2)*G(b,typ(1),y)
if __name__ == '__main__':
    for b in range(4,30):
        rows(b)
    print('dimension checks 4..29 ok')
