from itertools import product,combinations,permutations
from collections import Counter,defaultdict
from math import gcd
from functools import reduce,lru_cache

def psd(M):
    while M:
        x=M[0][0]
        if x<0:return False
        if x==0:
            if any(M[0]):return False
            M=[r[1:] for r in M[1:]]
        else:
            n=len(M)
            M=[[x*M[i][j]-M[i][0]*M[0][j] for j in range(1,n)] for i in range(1,n)]
            if len(M)>2:
                g=reduce(gcd,(v for r in M for v in r))
                if g>1:M=[[v//g for v in r] for r in M]
    return True
def tr(Q):
    return list(zip(*Q))
def opp(d,Q):
    return [[Q[j][i]*d[j]//d[i] for j in range(len(d))] for i in range(len(d))]
def norm(d,Q,limit=2):
    n=len(d)
    M=[[d[i]*limit**2*(i==j)-sum(d[k]*Q[k][i]*Q[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    return psd(M)
def mul(Q,T):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*T)] for row in Q]
def offset(d,Q):
    n=len(d)
    O=opp(d,Q)
    return [[max(x-y,0) for x,y in zip(r,s)] for r,s in zip(mul(Q,Q),O)]
def cheap(d,Q):
    for T in (Q,opp(d,Q)):
        for i,r in enumerate(T):
            if sum(x*x*d[i]*(2//w) for x,w in zip(r,d))>8:return False
    return True
def isok(d,Q):
    return cheap(d,Q) and norm(d,Q)
def det(u,v):
    return u[1]*v[2]-u[2]*v[1]
def maxd(c,d,e):
    if c==1:
        return 2 if min(d,e)==1 else 4
    return 2 if d==e==2 else 1
def okpair(c,u,v):
    x=abs(c*det(u,v))
    if x>c*maxd(c,u[0],v[0]):return False
    return x%(4 if u[0]==v[0]==2 else max(u[0],v[0]))==0
def build(c,V):
    d=[v[0] for v in V]
    return d,[[max(c*det(x,y),0)//x[0] for y in V] for x in V]
def transform(c,V,x,y):
    return tuple(sorted((v[0],det(v,y),det(x,v)) for v in V))
def canon(c,V):
    return min(transform(c,V,x,y) for x,y in permutations(V,2) if x[0]==c and y[0]==1 and det(x,y)==1)
def cores(c):
    root=[(c,1,0),(1,0,1)]
    opts=[(d,x,y) for d in [1,2] for x in range(-2,3) for y in range(-2,3) if (x or y) and all(okpair(c,u,(d,x,y)) for u in root)]
    seen=set()
    def search(V,opts):
        d,Q=build(c,V)
        n=len(V)
        if not isok(d,Q):return
        if min(map(sum,Q)) and min(map(sum,tr(Q))):
            # positive balance iff the nonzero rays span without a closed halfplane
            C=canon(c,V)
            if C not in seen:
                seen.add(C)
                yield C
        if n>=9:return
        for i,w in enumerate(opts):
            yield from search(V+[w],[v for v in opts[i:] if okpair(c,w,v)])
    yield from search(root,opts)
if __name__=='__main__':
 for c in [1,2]:
    B=list(cores(c))
    print(c,len(B),Counter((len(V)-sum(v[0]==2 for v in V),sum(v[0]==2 for v in V)) for V in B))
    for V in B:
        if sum(v[0]==2 for v in V)%2==c%2:
            print(c,V)

