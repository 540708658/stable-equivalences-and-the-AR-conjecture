"""Check local calculations used in the weighted surface deformation.

Python 3.10+, standard library.  This tests finite cases, not flatness or AR.
We use arbitrarily labelled connected gluings with face sizes 1 and 3.
For speed, at each first visit to a new face we fix its first half-edge.
This can leave isomorphic copies. Both short and long orbits are allowed.
"""
import argparse
from collections import Counter


def surfaces(n):
    for h in range(2*n%3, (n+6)//2+1, 3):
        faces = (2*n-h)//3
        if faces+h > n+1:
            continue
        f = list(range(2*n))
        for i in range(0,3*faces,3):
            f[i:i+3]=[i+1,i+2,i]
        mate=[-1]*(2*n)
        def extend(todo,r,s):
            if not todo:
                if r==faces and s==h:
                    yield f,tuple(mate)
                return
            i=todo[0]
            for a,j in enumerate(todo[1:],1):
                mate[i]=j
                mate[j]=i
                yield from extend(todo[1:a]+todo[a+1:],r,s)
            if r<faces:
                j=3*r
                mate[i]=j
                mate[j]=i
                yield from extend(todo[1:]+[j+1,j+2],r+1,s)
            if s<h:
                j=3*faces+s
                mate[i]=j
                mate[j]=i
                yield from extend(todo[1:],r,s+1)
        yield from extend([0,1,2],1,0)


def cycles(g):
    unused=set(range(len(g)))
    while unused:
        i=min(unused)
        orb=[]
        while i in unused:
            orb.append(i)
            unused.remove(i)
            i=g[i]
        yield tuple(orb)


def check_graph(f,b):
    n=len(b)//2
    g=[b[i] for i in f]
    orbs=list(cycles(g))
    vertex={k:j for j,i in enumerate(i for i,x in enumerate(b) if i<x) for k in (i,b[i])}
    owner={x:i for i,o in enumerate(orbs) for x in o}
    unpaired=set(range(n))
    mon=[x for x in range(len(b)) if f[x]==x]
    folded=[x for x in range(len(b)) if g[x]==x]
    for x in folded:
        i,j=vertex[x],vertex[f[b[x]]]
        unpaired.remove(i)
        unpaired.remove(j)
        assert len(orbs[owner[b[x]]])>=4
    for x in mon:
        assert vertex[x] in unpaired and len(orbs[owner[x]])>=3
    T=[[0]*n for _ in range(n)]
    for x in range(2*n):
        i,j=vertex[x],vertex[f[x]]
        T[i][j]+=1
        T[j][i]-=1
    assert {i for i,row in enumerate(T) if not any(row)}=={vertex[x] for x in folded}
    def rank(p):
        basis={}
        for row in T:
            a=[v%p for v in row]
            for i in range(n):
                if a[i]:
                    if i in basis:
                        a=[(x-a[i]*y)%p for x,y in zip(a,basis[i])]
                    else:
                        scale=pow(a[i],-1,p)
                        basis[i]=[x*scale%p for x in a]
                        break
        return len(basis)
    assert rank(2)==(2*n+2*len(mon))//3-2
    assert rank(101)==n-len(orbs)
    # Check all strict face subset inequalities, taking the largest possible
    # capacities 1/m with m*|O|>=2, without any virtual-arrow restrictions.
    ff=list(cycles(f))
    cover={i:1<<j for j,F in enumerate(ff) for i in F}
    need=[0]*(1<<len(ff))
    for o in orbs:
        mask=0
        for i in o:
            mask|=cover[i]
        need[mask]+=3 if len(o)==1 else 6
    for i,F in enumerate(ff):
        for mask in range(1<<len(ff)):
            if mask&(1<<i):
                need[mask]+=need[mask^(1<<i)]
    for mask in range(1,len(need)):
        assert need[mask]<sum(2*len(F) for j,F in enumerate(ff) if mask>>j&1)
    genus=(n+2-len(ff)-len(orbs))//2
    return g,vertex,orbs,mon,folded,genus


def check_simple(f,b,data,p,heavy):
    g,v,orbs,mon,folded,_=data
    n=len(b)//2
    # heavy: m=3 everywhere with a repeated root; otherwise all minimal weights.
    q=[2 if heavy else int(len(o)==1) for o in orbs]
    theta=3%p
    c=5%p
    lam,mu=0,1
    if p>3:
        lam,mu=2,4
    def plus(X,Y,a=1):
        T=X.copy()
        for ij,t in Y.items():
            T[ij]=(T.get(ij,0)+a*t)%p
            if not T[ij]:
                del T[ij]
        return T
    def mul(X,Y):
        T={}
        for (i,j),x in X.items():
            for (jj,k),y in Y.items():
                if j==jj:
                    T[i,k]=(T.get((i,k),0)+x*y)%p
                    if not T[i,k]:
                        del T[i,k]
        return T
    def test(where,R,rooto):
        E=[{} for _ in range(n)]
        for j,i in enumerate(where):
            E[i][j,j]=1
        for a,ra in enumerate(R):
            assert ra==mul(E[v[a]],mul(ra,E[v[f[a]]]))
        for r,o in enumerate(orbs):
            for l,a in enumerate(o):
                Q=E[v[f[a]]]
                for i in o[l+1:]+o[:l]:
                    Q=mul(Q,R[i])
                P=mul(R[a],Q)
                assert sum(x for (i,j),x in P.items() if i==j)%p==(theta if r==rooto else 0)
                D=mul(R[f[a]],R[f[f[a]]])
                if a==f[a]:
                    D=plus(plus(D,R[a],-lam-mu),E[v[a]],lam*mu)
                for _ in range(q[r]):
                    Q=plus(mul(Q,P),Q,-theta)
                assert not plus(D,Q,-c), (f,b,a,D,Q,p,heavy,rooto)
        # Span the image algebra by multiplying basis rows by arrow matrices.
        d=len(where)
        rows={}
        stack=[r for r in E if r]
        while stack:
            M=stack.pop()
            while M and (ij:=min(M)) in rows:
                M=plus(M,rows[ij],-M[ij])
            if not M:
                continue
            a=pow(M[ij],-1,p)
            M={k:(u*a)%p for k,u in M.items()}
            rows[ij]=M
            stack.extend(mul(M,N) for N in R if N)
        assert len(rows)==d*d
    def empty():
        return [{} for _ in g]
    fixed={v[a]:a for a in mon}
    folds={v[x]:x for x in folded}
    eta=c*pow(-theta,2 if heavy else 1,p)%p
    for i in range(n):
        R=empty()
        if i in fixed:
            for z in (lam,mu):
                R[fixed[i]]={(0,0):z} if z else {}
                test([i],R,None)
        elif i in folds:
            x=folds[i]
            R[b[x]]={(0,1):1}
            R[f[b[x]]]={(1,0):eta}
            test([i,v[f[b[x]]]],R,None)
        else:
            test([i],R,None)
    count=n+len(mon)
    for r,o in enumerate(orbs):
        if not q[r]:
            continue
        R=empty()
        if len(o)==1:
            R[o[0]]={(0,0):theta}
        else:
            pos={a:j for j,a in enumerate(o)}
            a0=next(a for a in o if v[a]!=v[f[a]] and b[a] not in folded)
            for a in o:
                R[a][pos[a],pos[g[a]]]=theta if a==a0 else 1
                if a in mon:
                    if lam:
                        R[a][pos[a],pos[a]]=lam
                    R[a][pos[g[a]],pos[g[a]]]=mu
            for x in folded:
                if b[x] in pos:
                    R[f[b[x]]][pos[g[b[x]]],pos[b[x]]]=eta
        test([v[i] for i in o],R,r)
        count+=1
    return count


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-n',type=int,default=9)
    parser.add_argument('--all',action='store_true',help='test all simple matrices instead of one case per profile')
    args=parser.parse_args()
    for n in range(7,args.max_n+1):
        stats=Counter()
        seen=set()
        total=0
        for f,b in surfaces(n):
            D=check_graph(f,b)
            g,v,orbs,mon,folded,genus=D
            stats[genus]+=1
            profile=tuple(sorted((len(o),sum(x in mon for x in o),sum(b[x] in folded for x in o)) for o in orbs))
            if not args.all and profile in seen:
                continue
            seen.add(profile)
            try:
                for p in (2,101):
                    for heavy in (False,True):
                        total+=check_simple(f,b,D,p,heavy)
            except AssertionError:
                print('Failure:',f,b,profile,p,heavy)
                raise
        print(n,'gluings by genus',dict(stats),'profiles',len(seen),'simple matrices',total,flush=True)

if __name__=='__main__':
    main()
