"""Explore monomial strings on the six-cycle presentation (133)."""
from itertools import product
from math import gcd
from collections import Counter

def segments(l):
    x = 0
    d = []
    for i, a in enumerate(l):
        if i%2:
            x = (x-a)%6
        d.append((x,a))
        if i%2==0:
            x += a
        x=(x+3)%6
    return d, x

def interlace(pair, others, L):
    x,a=pair
    for y,b in others:
        for i in range((y-x)%6 or 6,a,6):
            if a<i+b<L: return True
        for i in range((x-y)%6 or 6,b,6):
            if b<i+a<L: return True
    return False

def words(L, maxN):
    allowed = [j for j in range(1,L-1) if min(L-j,j)<=6]
    def go(l,d,x):
        if len(l)%2==0 and l and not x%6:
            if min(l[i:]+l[:i] for i in range(0,len(l),2))==l:
                if not any(len(l)%i==0 and l[:i]*(len(l)//i)==l for i in range(2,len(l),2)):
                    yield (l,d)
        if len(l)>=maxN: return
        sign=1-2*(len(l)%2)
        for a in allowed:
            if l and sign>0 and a<l[0]: continue
            b=(x+min(0,sign*a))%6
            if interlace((b,a),d,L): continue
            yield from go(l+(a,),d+((b,a),),(x+3+sign*a)%6)
    yield from go((),(),0)

def rank(edges,n):
    # kernel of a matrix with <=2 terms in each row.
    parent=list(range(n+1))
    wt=[0]*(n+1)
    def root(i):
        if i!=parent[i]:
            j=parent[i]
            parent[i]=root(j)
            wt[i]+=wt[j]
        return parent[i]
    r=0
    for eq in edges.values():
        assert len(eq)<=2
        if len(eq)==1: eq.append((n,0))
        (i,u),(j,v)=eq
        a,b=root(i),root(j)
        if a==b:
            if wt[i]+u==wt[j]+v:continue
            if a==root(n):continue
            parent[a]=root(n)
        else:
            parent[a]=b
            wt[a]=wt[j]+v-wt[i]-u
        r+=1
    return r

def hom(L,d,same=False):
    # build the target with distinct parameter classes in the two modules
    m=len(d); N=sum(t for _,t in d)
    arr={}; vs=[[] for i in range(3)]; ends=[]
    k=0
    for j,(x,t) in enumerate(d):
        a,b=(k,(k+t)%N) if j%2==0 else ((k+t)%N,k)
        ends.append((a,b))
        for h in range(t):
            y=(x+h)%6
            st=(a+(-1 if j%2 else 1)*h)%N
            en=(st+(-1 if j%2 else 1))%N
            arr[st,y]=(en,int(j==h==0))
            vs[(x+h+(j%2))%3].append(st if j%2==0 else en)
        k+=t
    top=[d[2*i][0]%3 for i in range(m//2)]
    soc=[sum(d[2*i])%3 for i in range(m//2)]
    def block(rev):
        dom=soc if rev else top
        bds=[0]
        for v in dom:bds.append(bds[-1]+len(vs[v]))
        eqs={}
        for j,(x,t) in enumerate(d):
            p,q=((j+1)//2)%(m//2),j//2
            if rev:x,t,p,q=(x+t)%6,L-t,q,p
            for k0,u in enumerate(vs[dom[p]]):
                w=int(j==0)*(-1 if rev else 1)*(-1 if same else -2*N-1)
                for h in range(t):
                    if (u,(x+h)%6) not in arr:break
                    u,g=arr[u,(x+h)%6];w+=g
                else:
                    eqs.setdefault((q,u),[]).append((bds[p]+k0,w))
        return bds[-1],rank(eqs,bds[-1])
    a,b=block(0);c,e=block(1)
    assert a==c
    return a-b-e

def stats(L,d):
    deg=[0]*6
    for i,(x,t) in enumerate(d):
        for j in range(t):
            deg[(x+j)%6]+=(-1)**i
    assert sum(deg)%6==0
    return (deg[3]-deg[5],deg[1]-deg[5],sum(deg)//3)

def main():
    import sys
    L=int(sys.argv[1]);m=int(sys.argv[2])
    counts=Counter(); examples=[]
    for l,d in words(L,m):
        counts[len(l),'nc']+=1
        u,v,z=stats(L,d)
        if gcd(u,v)!=1:continue
        counts[len(l),'prim']+=1
        if z%(L//3-1):
            counts[len(l),'shift']+=1
            if hom(L,d,True)==1 and not hom(L,d):
                counts[len(l),'shift brick']+=1
                if len(examples)<12: examples.append((l,(u,v,z)))
        elif hom(L,d,True)==1 and not hom(L,d):
            counts[len(l),'brick']+=1
    print(counts)
    print(examples)
if __name__=='__main__': main()
