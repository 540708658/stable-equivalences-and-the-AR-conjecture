"""Threshold examples for the arithmetic conditions in 15-thresholds.md.
These are matrices, not constructed algebras. Python 3.9+, no dependencies.
"""
from collections import Counter
from functools import lru_cache
from independent import certified_smith
from check_covers import numbers


def mat(n):
    return [[0]*n for _ in range(n)]


def gram(r,t=8):
    g=mat(r+t)
    for i in range(r):
        for j in range(r):
            g[i][j]=(1+int(i==j)) if max(i,j)<r-1 else (-2 if i!=j else 4)
    return g


def add_col(M,i,j,x):
    # Shear basis: add x copies of vector i to vector j.
    for row in M:row[j]+=x*row[i]
    for k in range(len(M)):M[j][k]+=x*M[i][k]


def pair(G,x,y):
    return sum(G[i][j] for i in range(len(G)) for j in range(len(G))
               if (x>>i)&(y>>j)&1)


def lift_permutation_basis(columns,n):
    a=[[(x>>i)&1 for x in columns] for i in range(n)]
    ops=[]
    for j in range(n):
        k=next(i for i in range(j,n) if a[i][j])
        if k!=j:
            ops.append((j,k,0))
            a[j],a[k]=a[k],a[j]
        for i in range(n):
            if i!=j and a[i][j]:
                ops.append((j,i,1))
                a[i]=[u^v for u,v in zip(a[i],a[j])]
    for j,k,s in reversed(ops):
        if s:a[k]=[u+v for u,v in zip(a[k],a[j])]
        else:a[j],a[k]=a[k],a[j]
    return a


def split_gram(r,need_even):
    G=gram(r)
    h=r-2
    if need_even:
        @lru_cache(None)
        def b(x,y):return pair(G,x,y)%4
        vs=list(range(1,1<<h))
        cols=[]
        for i in range(h//2):
            x,y=next((x,y) for x in vs for y in vs
                     if not b(x,x) and not b(y,y) and b(x,y)%2)
            cols.extend([x,y])
            vs=[v for v in vs if not b(x,v)%2 and not b(y,v)%2]
    else:
        vs=list(range(1,1<<h))
        cols=[]
        for i in range(h//2):
            x,y=next((x,y) for x in vs for y in vs if pair(G,x,y)%2)
            cols.extend([x,y])
            vs=[v for v in vs if not pair(G,x,v)%2 and not pair(G,y,v)%2]
    cols += [(1<<(r-1))-1,1<<(r-1)]
    U=lift_permutation_basis(cols,r)
    A=mat(r+8)
    for i in range(r):
        for j in range(r):
            A[i][j]=sum(U[k][i]*G[k][l]*U[l][j] for k in range(r) for l in range(r))
    if need_even:
        assert all(A[i][i]%4==0 for i in range(r))
    for i in range(0,r-2,2):
        for j in range(i+2,r):
            assert A[i][j]%2==A[i+1][j]%2==0
            if A[i][j]%4:add_col(A,i+1,j,2)
            if A[i+1][j]%4:add_col(A,i,j,2)
            assert A[i][j]%4==A[i+1][j]%4==0
    assert A[r-2][r-1]%4==2
    return A


def trans(X):
    return [list(x) for x in zip(*X)]


def avg(X,Y,sign=1):
    assert all((x+y)%2==0 for r,s in zip(X,Y) for x,y in zip(r,s))
    return [[(x+sign*y)//2 for x,y in zip(r,s)] for r,s in zip(X,Y)]


def lift(q,r):
    n=r+8
    G=split_gram(r,q==4)
    Z=mat(n)
    for i in range(0,r-2,2):
        Z[i][i+1]=1 if G[i][i+1]%4==1 else -1
        Z[i+1][i]=-Z[i][i+1]
    Z[r][r+1]=2
    Z[r+1][r]=-2
    X=avg(G,Z)
    if q==1:terms=[G]
    if q==2:terms=[X,trans(X)]
    if q==4:
        Y=mat(n)
        for i in range(0,r-2,2):Y[i][i+1]=1
        for i in (r-2,r):
            Y[i][i+1]=Y[i+1][i]=1
        for i in range(r+2,n,2):Y[i][i+1]=2
        A=avg(X,Y);B=avg(X,Y,-1)
        terms=[A,trans(A),B,trans(B)]
    for i in range(n):
        for j in range(n):
            assert sum(M[i][j] for M in terms)==G[i][j]
    C=[[terms[(i//n-j//n)%q][i%n][j%n] for j in range(n*q)] for i in range(n*q)]
    assert all(C[i][j]==C[j][(i-n)%(n*q)] for i in range(n*q) for j in range(n*q))
    # All Smith calculations precede the final, large, unimodular change.
    full=Counter(certified_smith(C))
    folded=Counter(certified_smith(G))
    assert folded==Counter({0:8,1:r-2,2:2})
    if q>=2:assert full==Counter({0:16,1:n*q-16})
    if q==4:
        C2=[[C[i][j]+C[i+2*n][j] for j in range(n*2)] for i in range(n*2)]
        assert Counter(certified_smith(C2))==Counter({0:16,1:2*r})
    for T in terms:
        assert T[0][0]>0
        for j in range(1,n):add_col(T,0,j,1024)
        assert all(min(row)>0 for row in T)
    print("q",q,"r",r,"size",q*n,"Smith",dict(full),"folded",dict(folded),
          "positive",min(x for T in terms for row in T for x in row))


if __name__=="__main__":
    for w,q in [('AA',2),('BB',2),('AA',4)]:
        full,folded,minus,k,weights,C,Q=numbers(w,q)
        n=len(C)//q
        assert full==Counter({0:16,1:len(C)-16})
        if q==4:
            C2=[[C[i][j]+C[i+2*n][j] for j in range(n*2)] for i in range(n*2)]
            assert Counter(certified_smith(C2))==Counter({0:16,1:8})
    for q,r in [(1,8),(2,8),(2,6),(4,8)]:lift(q,r)

