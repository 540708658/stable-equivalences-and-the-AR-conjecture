"""Finite checks for the local algebra and tame weak SMS notes.

Pure Python 3.10+.  Matrices act by columns.  The tests concern relations,
filtrations and ranks, and do not use the classification of local algebras.
"""
from itertools import product


def image(P,V):
    return [apply(P,v) for v in V]


def apply(P,x):
    return [sum(a*b for a,b in zip(row,x)) for row in P]


def diag(n):
    return [[int(i==j) for i in range(n)] for j in range(n)]


def compose(P,Q):
    return list(map(list,zip(*image(P,list(zip(*Q))))))


def zero(m,n):
    return [[0]*n for _ in range(m)]


def rank(rows,p):
    basis={}
    for r in rows:
        r=[x%p for x in r]
        for j in range(len(r)):
            if r[j]:
                if j in basis:
                    r=[(x-r[j]*y)%p for x,y in zip(r,basis[j])]
                else:
                    scale=pow(r[j],-1,p)
                    basis[j]=[x*scale%p for x in r]
                    break
    return len(basis)


def check_quaternion(l,primes):
    xy='xy'*l
    yx='yx'*l
    words=['']+[w[:j] for j in range(1,2*l) for w in (xy,yx)]+[xy]
    length=len(words)
    def mul(a,b):
        if a is None or b is None:
            return None
        if a==b and len(a)==1:
            return (yx if a=='x' else xy)[:-1]
        word=a+b
        if 'xx' in word or 'yy' in word or len(word)>2*l:
            return None
        return xy if len(word)==2*l else word
    for a,b,c in product(words,repeat=3):
        assert mul(mul(a,b),c)==mul(a,mul(b,c))
    def left(a):
        return [[int(mul(a,w)==v) for w in words] for v in words]
    X,Y=left('x'),left('y')
    A,B=left(xy[:-2]),left(yx[:-2])
    d1=[x+y for x,y in zip(X,Y)]
    d2=[x+[-j for j in b] for x,b in zip(X,B)]+[[-j for j in a]+y for a,y in zip(A,Y)]
    d3=X+Y
    assert compose(d1,d2)==zero(length,2*length)
    assert compose(d2,d3)==zero(2*length,length)
    for p in primes:
        assert [rank(D,p) for D in (d1,d2,d3)]==[length-1,length+1,length-1]
    return length


def check_c(p):
    s,t=0,1
    for alpha in {1,p-1}:
        X,Y=zero(13,13),zero(13,13)
        a,b,c,d,e,f,u=0,2,4,6,8,10,12
        for j in range(2):
            for i,k in ((a,c),(c,e),(b,d),(d,f)):
                Y[k+j][i+j]=1
            X[c+j][b+j]=1
            X[e+j][d+j]=alpha
            X[f+j][a+j]=(s,t)[j]
            X[e+j][u]=1
        assert compose(X,X)==zero(13,13)
        assert compose(Y,compose(Y,Y))==zero(13,13)
        assert compose(Y,compose(Y,X))==zero(13,13)
        assert compose(X,Y)==[[alpha*a for a in r] for r in compose(Y,X)]
        assert rank(compose(Y,X),p)==2


def check_d(p):
    # W=k^2, U=<1,1>, T=diag(0,1).
    dims=[8,6,2,4,8,8,4,1,2,6,4]
    n=sum(dims)
    pos=[sum(dims[:i]) for i in range(len(dims)+1)]
    X,Y=zero(n,n),zero(n,n)
    def block(A,i,j,M):
        assert len(M)==dims[j-1] and len(M[0])==dims[i-1]
        for k,row in enumerate(M):
            for l,value in enumerate(row):
                A[pos[j-1]+k][pos[i-1]+l]=value
    DI=zero(4,8)
    for i in range(2):
        DI[i][4+i]=DI[i+2][6+i]=1
        DI[i][i]=DI[i][2+i]=DI[i+2][i]=-1
        DI[i+2][2+i]=-i
    block(X,1,5,diag(8))
    block(X,2,6,zero(2,6)+diag(6))
    block(X,3,7,zero(2,2)+diag(2))
    block(X,4,10,diag(4)+zero(2,4))
    block(X,5,11,DI)
    block(Y,1,6,diag(8))
    block(Y,2,7,diag(6)[:4])
    block(Y,3,8,[[1,-1]])
    block(Y,4,9,diag(4)[2:])
    block(Y,5,10,diag(8)[2:])
    block(Y,6,11,DI)
    assert compose(X,Y)==zero(n,n)
    assert compose(X,X)==compose(Y,Y)
    for a,b,c in product((X,Y),repeat=3):
        assert compose(a,compose(b,c))==zero(n,n)
    basis=diag(n)
    def eq(V,i):
        assert all(all(a%p==0 for a in v[:pos[i]]) for v in V)
        assert rank(V,p)==n-pos[i]
    def pre(i,j):
        Q=X[:pos[i]]
        assert rank(Q,p)==pos[j]
        assert all(not any(r[pos[j]:]) for r in Q)
    eq(image(X,basis)+image(Y,basis),4)
    eq(image(Y,basis),5)
    pre(5,1)
    eq(image(Y,basis[pos[1]:]),6)
    pre(6,2)
    eq(image(Y,basis[pos[2]:]),7)
    eq(image(compose(Y,X),basis)+image(compose(X,X),basis),9)
    pre(9,3)
    eq(image(Y,basis[pos[3]:]),8)
    eq(image(compose(X,X),basis),10)


if __name__=='__main__':
    primes=(2,3,5,101)
    for l in range(2,10):
        n=check_quaternion(l,primes)
        print('Quaternion parameter',l,'ranks',n-1,n+1,n-1)
    for p in primes:
        check_c(p)
        check_d(p)
        print("Ringel (c) and (d) passed in characteristic",p)
