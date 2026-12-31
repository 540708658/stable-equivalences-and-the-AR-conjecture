"""Exact, finite checks for the cover arguments. No files, network or imports from the archive."""
from itertools import combinations, product
from math import gcd
from fractions import Fraction

# Eisenstein integers x+y*w, w*w=-1-w. Work before normalizing by sqrt(Delta).
def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def times(n,a):
    return n*a[0],n*a[1]


def mul(a,b):
    x,y=a
    z,t=b
    return x*z-y*t, x*t+y*z-y*t


def w(c):
    return [(1,0),(0,1),(-1,-1)][c%3]


def rank_one(A):
    pairs=list(combinations(range(len(A)),2))
    return (any(x!=(0,0) for row in A for x in row)
            and all(mul(A[i][k],A[j][l])==mul(A[i][l],A[j][k])
                    for (i,j),(k,l) in product(pairs,repeat=2)))


def level_three():
    # Looped vertices have at least one rigid neighbor. In type II, the
    # two arrows from the short vertex have the same degree (T^h).
    print("degree assignments, rank one, rank one after nonzero triple products")
    for name,n,edges,loops in [
        ("triangle",3,[(0,1),(1,2),(2,0)],[]),
        ("plain path",3,[(0,1),(1,2)],[]),
        ("loop on middle",3,[(0,1),(1,2)],[1]),
        ("one looped leaf",3,[(0,1),(1,2)],[2]),
        ("both looped leaves",3,[(0,1),(1,2)],[0,2]),
        ("unequal lengths plain",2,[(0,1)],[]),
        ("unequal lengths loop",2,[(0,1)],[1])]:
        arcs=[a for i,j in edges for a in ((i,j),(j,i))]+[(i,i) for i in loops]
        multiplicity={a: 2 if n==2 and a==(1,0) else 1 for a in arcs}
        rank=survive=count=0
        for choice in product(range(3),repeat=len(arcs)):
            count+=1
            degree=dict(zip(arcs,choice))
            L=[[(0,0)]*n for _ in range(n)]
            for (i,j),c in degree.items():
                L[i][j]=times(multiplicity[i,j], add(w(-degree[j,i]),times(-1,w(c))))
            if not rank_one(L):
                continue
            rank+=1
            for i,j in edges:
                assert (degree[i,j]+degree[j,i])%3==0
            if all(any((degree[i,j]+degree[j,j]+degree[j,i])%3==0
                       for i in range(n) if i not in loops and (i,j) in degree)
                   for j in loops):
                survive+=1
        print(name,count,rank,survive)
        assert survive==0


def mod5plus():
    tested=0
    # x,y,z are the two edge entries and the loop diagonal in the one-loop case.
    # Each integer modulus is allowed, not just a prime.
    for H in range(5,201):
        if gcd(H,6)>1:
            continue
        inv2=pow(2,-1,H)
        inv3=pow(3,-1,H)
        for x in range(H):
            if (2+2*x-1)%H:
                continue
            for y in range(H):
                if (1+x+y)%H:
                    continue
                for z in range(H):
                    if (z+2*y+1-1)%H:
                        continue
                    tested+=1
                    assert ((x+inv2)%H,(y+inv2)%H,z)==(0,0,1)
                    det=(z-y*y-x*x*z)%H
                    assert det==inv2 and gcd(det-2*inv3,H)==1
    print("one-loop congruence systems",tested)


def cofactor_cases(B=4000):
    pairs=triples=ones=0
    for r in range(2,B+1):
        for s in range(2,B//r+1):
            b=r*s
            if gcd(b-3,6)!=1 or b==4:
                continue
            pairs+=1
            assert 3<r+s<b and (r+s-3)%(b-3)
    for a in range(1,B+1):
        for x in range(max(a,2),B//a+1):
            if gcd(a,x)!=1:
                continue
            for y in range(x,B//(a*x)+1):
                b=a*x*y
                if b==4 or gcd(b-3,6)!=1 or gcd(a*x,y)!=1:
                    continue
                triples+=1
                ones+=(a==1)
                assert (a*x+a*y+x*y-2*b)%(b-3)
    print("factor pairs, triples, triples with a=1 up to",B,pairs,triples,ones)


def lattice_checks():
    # Rational, so no rounding. Rank 1 through 3 in the order 8 check.
    for r in (1,2,3):
        good=any(((2*r-1)*x*x-1)%8==0 for x in (1,3,5,7))
        assert good==(r==1)
    norms=set()
    for t in product(range(1,4),repeat=3):
        length=sum(x*x for x in t)
        if length%2:
            norms.add(length%8)
            assert all((k*k*length-5)%16 for k in range(1,16,2))
    print("odd discriminant numerators mod 8",sorted(norms))
    assert norms=={1,3}
    for x,y in product(range(-6,7),repeat=2):
        assert 4*(x*x+x*y+y*y)!=2 and 6*x*x!=2
    assert {2-2*(-1)**a for a in range(2)}=={0,4}


def chain_check():
    # Basis z,w,Dw,...,D^(n-1)w and an unused copy of the two short/long chains.
    # Nonzero extra lambda/chi entries test both kernels with nontrivial projections.
    corrected=wrong=0
    for p,n in product((2,3,5,7,11,13),range(2,9)):
        for s in range(1,p):
            for v in range(p):
                m=2*n+2
                def e(i):
                    return [int(j==i) for j in range(m)]
                def diff(x,y,a):
                    return [(b-a*c)%p for b,c in zip(x,y)]
                def D(x):
                    return [0,0]+x[1:n]+[0,0]+x[n+2:2*n+1]
                t=diff(e(0),e(n),s)
                u=diff(e(n+1),e(2*n+1),s)
                def P(x,scale):
                    out=[0]*m
                    out[0]=(x[0]+v*x[n+1])%p
                    for j in range(n,0,-1):
                        out[j]=((x[n]+v*x[-1])*scale*pow(s,-1,p))%p
                        x=D(x)
                    return out
                proj=lambda x:P(x,s)
                assert proj(t)==t and proj(e(n))==e(n)
                assert proj(u)==[(v*i)%p for i in t]
                for j in range(m):
                    a=e(j)
                    assert proj(proj(a))==proj(a) and proj(D(a))==D(proj(a))
                corrected+=1
                old=P(t,pow(s,-1,p))
                assert (old==t)==(s*s%p==1)
                wrong+=(old!=t)
    print("corrected projection tests, failures of old coefficient",corrected,wrong)


def cartan_changes():
    # X is written by columns. G changes by Delta^{-1} X^t Delta G X.
    def mm(A,B):
        return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
    def transpose(A):
        return list(map(list,zip(*A)))
    delta=[[2,0],[0,1]]
    inv=[[Fraction(1,2),0],[0,1]]
    count=0
    for a,r,c in product(range(2,12),range(2,12),range(2,12)):
        G=[[a,r],[2*r,c]]
        for X,expected in [
            ([[1,1],[0,-1]],[[a,a-r],[2*(a-r),2*a-4*r+c]]),
            ([[-1,0],[2,1]],[[a-4*r+2*c,c-r],[2*(c-r),c]])]:
            H=mm(mm(mm(inv,transpose(X)),delta),mm(G,X))
            assert H==expected and mm(X,X)==[[1,0],[0,1]]
            count+=1
    print("weighted Cartan changes",count)


if __name__=="__main__":
    assert __debug__
    chain_check()
    lattice_checks()
    level_three()
    mod5plus()
    cofactor_cases()
    cartan_changes()
