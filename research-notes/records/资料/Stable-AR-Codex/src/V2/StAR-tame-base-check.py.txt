"""Check the face lists, covering degrees, skew ranks and folded Cartan data."""
from fractions import Fraction
from collections import Counter
from itertools import combinations
def rank(A,p=0):
    M=[[Fraction(x) if not p else x%p for x in row] for row in A]
    r=0
    for j in range(len(A[0])):
        i=next((i for i in range(r,len(A)) if M[i][j]),None)
        if i is None:continue
        M[i],M[r]=M[r],M[i]
        q=M[r][j]
        for i in range(r+1,len(M)):
            if M[i][j]:
                t=M[i][j]/q if not p else (M[i][j]*pow(q,-1,p))%p
                M[i]=[x-t*y if not p else (x-t*y)%p for x,y in zip(M[i],M[r])]
        r+=1
    return r
def first(L,k,p=0):
    for cols in combinations(range(len(L)),k):
        if rank([[L[u][v] for v in cols] for u in cols],p)==k:
            return ''.join(V[i] for i in cols)
def compute(lst,*weights):
    global V
    faces=lst.split()
    V=tuple(dict.fromkeys(''.join(faces)))
    arrows=[(i,j) for i,F in enumerate(faces) for j in range(len(F))]
    source=lambda a:faces[a[0]][a[1]]
    by={v:[a for a in arrows if source(a)==v] for v in V}
    assert all(len(pair)==2 for pair in by.values())
    f={(i,j):(i,(j+1)%len(faces[i])) for i,j in arrows}
    bar={a:pair[1-i] for pair in by.values() for i,a in enumerate(pair)}
    g={a:bar[f[a]] for a in arrows}
    cycles=[]
    done=set()
    for a in arrows:
        if a in done:continue
        c=[]
        while a not in done:
            done.add(a)
            c.append(a)
            a=g[a]
        assert a==c[0] and len(c)>=3
        cycles.append(c)
    print('faces',lst,'order',''.join(V))
    print('cycles',*[''.join(map(source,c)) for c in cycles])
    for q,w in weights:
        assert len(w.replace(' ',''))==len(arrows)
        z=dict(zip(arrows,map(int,w.replace(' ',''))))
        assert all((z[a]+z[f[a]]+z[f[f[a]]])%q==1 for a in arrows)
        assert all(sum(z[a] for a in c)%q==1 for c in cycles)
        print('grading',q,'OK')
    M=[Counter(map(source,c)) for c in cycles]
    C=[[sum(d[x]*d[y] for d in M) for y in V] for x in V]
    Q=[[sum(source(f[a])==y for a in by[x]) for y in V] for x in V]
    L=[[v-Q[j][i] for j,v in enumerate(row)] for i,row in enumerate(Q)]
    assert all(sum(row[j]*C[j][i] for j in range(len(V)))==0 for row in L for i in range(len(V)))
    assert (rank(C),rank(C,2))==(len(V)-8,len(V)-10)
    assert (rank(L),rank(L,2))==(8,6)
    print('Cartan ranks',rank(C),rank(C,2),'skew ranks',rank(L),rank(L,2))
    print('principal blocks',first(L,8),first(L,6,2))
if __name__=='__main__':
    compute('xyz xyw pqw p01 q20 z67 186 278',
            (2,'010 010 001 010 001 010 001 100'),
            (4,'230 010 001 010 001 010 001 100'))
    compute('xyz xyw pqw 0 p01 6 q67 z17',
            (2,'100 010 001 1 100 1 001 010'))

