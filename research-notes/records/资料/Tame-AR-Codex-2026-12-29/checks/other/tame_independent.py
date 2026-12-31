"""Independent direct rank-basis enumeration on binary alternating vector spaces."""
import itertools as it, math, time, sys, os
from collections import Counter
def adjacency(num,r):
    z=[0]*r
    for a,(i,j) in enumerate(it.combinations(range(r),2)):
        if num>>a&1:
            z[i]|=1<<j;z[j]|=1<<i
    return tuple(z)
def bases(r):
    ans=set()
    for n in range(1<<(r*(r-1)//2)):
        A=adjacency(n,r)
        # Expand the complete coordinate pairing by brute binary addition
        ax=[0]
        for a in A:ax+= [x^a for x in ax]
        if len(set(ax))!=2**r:continue
        d=[x.bit_count() for x in A]
        if d!=sorted(d):continue
        def generator():
            for p in it.permutations(range(r)):
                if all(d[p[i]]==d[i] for i in range(r)):
                    yield tuple(sum((1<<j) for j in range(r) if A[v]>>p[j]&1) for v in p)
        if A!=min(generator()): continue
        yield A,ax
def masks(r,mode):
    for A,ax in bases(r):
        # mode=+1 selects minimum edge basis, -1 maximum
        blocks=[]
        for u,x in enumerate(ax):
            if not u or u.bit_count()==1:continue
            if any(u>>i&1 and mode*((x & ~(1<<i)).bit_count()-A[i].bit_count())<0 for i in range(r)):continue
            blocks.append((u,x))
        yield A,ax,blocks
if __name__=='__main__':
    r=6
    for s in [1,-1]:
        stats=Counter()
        for A,ax,b in masks(r,s):
            stats[sum(x.bit_count() for x in A)//2,len(b)]+=1
        print(s,stats)


def connected_weak(G):
    t=1
    while True:
        b=t
        for i,x in enumerate(G):
            if t>>i&1:b|=x
        if b==t:return b==(1<<len(G))-1
        t=b

def elementary(G):
    # Witness on each row, pairs, Perron iteration on 4I-G
    n=len(G)
    a=[x.bit_count() for x in G]
    if max(a)>7 or sum(x*x for x in a)>16*n:return False
    for i in range(n):
        for j in range(i):
            t=(G[i]&G[j]).bit_count()-2*(G[i]>>j&1)
            if t>0 and t*t>(8-a[i])*(8-a[j]):return False
    for k in range(4):
        b=[sum(a[i] for i in range(n) if x>>i&1) for x in G]
        if sum(t*t for t in b)>16*sum(t*t for t in a):return False
        a=b
    return True
def joined(A,ax,b):
    r=len(A)
    standard=tuple(1<<i for i in range(r))
    exists=set(b)
    no={u:set() for u,x in b}
    degrees=[x.bit_count() for x in A]
    for (u,x),(v,y) in it.combinations(b,2):
        xy=(x&v).bit_count()%2
        for i,j in it.combinations(range(r),2):
            mask=(1<<i)+(1<<j)
            if not (u&mask) or not (v&mask) or (u&mask)==(v&mask):continue
            if (x&~mask).bit_count()+(y&~mask).bit_count()+xy > degrees[i]+degrees[j]-(A[i]>>j&1):
                no[u].add(v)
                break
    def visit(G,U,B):
        if not elementary(G):return
        if connected_weak(G):yield G
        for i,(u,x) in enumerate(B):
            H=tuple(a | (((x>>j)&1)<<len(G)) for j,a in enumerate(G))+(x,)
            rest=[(v,y|(((ax[u]&v).bit_count()%2)<<len(G))) for v,y in B[i+1:] if v not in no[u]]
            yield from visit(H,U+(u,),rest)
    yield from visit(A,standard,b)
def allseeds(r):
    for A,ax,b in masks(r,-1):
        yield from joined(A,ax,b)


def binaryrank(mat):
    r=0
    a=[x for x in mat if x]
    while a:
        x=max(a);a.remove(x)
        a=[min(t,t^x) for t in a if t!=x]
        r+=1
    return r
def pairforms(g,t,d):
    k=len(g)
    for i in range(k):
        for j in range(i):
            mask=g[i]&g[j]
            if mask==0:continue
            a=-2*(g[i]>>j&1)
            while mask:
                bit=mask&-mask
                a+=t[bit.bit_length()-1]
                mask-=bit
            if a>0 and a*a*t[i]*t[j]>(8-d[i]*t[i])*(8-d[j]*t[j]):
                return False
    return True
def expand_variants(r,g,cut):
    k=len(g)
    nb=[[j for j in range(k) if x>>j&1] for x in g]
    t=[1]*k
    d=[len(a) for a in nb]
    # grow every class, including the basis vertices, by actual copies
    indices=sorted(range(k),key=lambda i:-d[i])
    def grow(v):
        if v<k:
            i=indices[v]
            a=1
            while a*d[i]<=7 and all((d[j]+a-1)*t[j]<=7 for j in nb[i]):
                t[i]=a
                for j in nb[i]:d[j]+=a-1
                yield from grow(v+1)
                for j in nb[i]:d[j]-=a-1
                a+=1
            t[i]=1
            return
        if any(b==1 and a%2!=0 for a,b in zip(t,d)):return
        n=sum(t)
        if n+sum(a for a,b in zip(t,d) if b==2 or b==3)<cut:return
        rmbits=sum(1<<i for i in range(k) if d[i]==1)
        nrm=sum(t[i] for i in range(k) if d[i]==1)
        if nrm+binaryrank([g[i]&~rmbits for i in range(k) if d[i]!=1])>r+2:return
        if not pairforms(g,t,d):return
        # A vector constant on each twin group. Each D1 pair has an
        # obligatory double edge and both ends take the same value.
        # 4I-G test with group potential valued y_j, G moves by J.
        J=[[2*(i==j and d[i]==1)+t[j]*(g[i]>>j&1) for j in range(k)] for i in range(k)]
        pot=[sum(w) for w in J]
        y=[sum(u*v for u,v in zip(row,pot)) for row in J]
        if sum(a*(b*b-16*c*c) for a,b,c in zip(t,y,pot))>0:return
        cap=[min(t[i],(8-t[i]*d[i])*t[i]//4) if d[i] in (2,3) else 0 for i in range(k)]
        if n+sum(cap)<cut:return
        # partial bound on each possible attachment count using a sum over
        # all choices in each twin group
        def attach(i,left):
            if i==k:
                if left<=0:yield ()
                return
            for z in range(max(0,left-sum(cap[i+1:])),cap[i]+1):
                for b in attach(i+1,left-z):yield (z,)+b
        for p in attach(0,cut-n):
            if any(t[i]**2*sum(p[j] for j in nb[i])+4*p[i] > t[i]*(8-t[i]*d[i]) for i in range(k) if d[i]>=2):
                continue
            m=n+sum(p)
            if sum(t[i]*sum(J[i]) for i in range(k))+4*sum(p)>4*m:continue
            yield tuple(t),tuple(d),p
    yield from grow(0)
def graph(g,t,d,p):
    # each vertex represented by a dictionary with edges at their full weights
    by=[]
    G=[]
    for i,x in enumerate(t):
        grp=list(range(len(G),len(G)+x));by.append(grp)
        for j in grp:
            G.append({})
            for w in range(i):
                if g[i]>>w&1:
                    for u in by[w]:G[u][j]=1;G[j][u]=1
        if d[i]==1:
            for u,v in zip(grp[::2],grp[1::2]):
                G[u][v]=2;G[v][u]=2
    ext=[u for i,z in enumerate(p) for u in by[i][:z]]
    return G,ext

def testgraph(G,ext):
    n=len(G)
    rows=[tuple(x.items()) for x in G]
    def act(x):return [sum(c*x[v] for v,c in row) for row in rows]
    def judge(x):
        # Minimize over leaves first, then use a valid integer witness.
        y=act(x)
        loss=sum(4*x[i]*x[i]+max(0,y[i]-2*x[i])**2 for i in ext)
        return sum(8*a*a+2*a*b-b*b for a,b in zip(x,y)) >= loss
    if not judge([1]*n):return False
    for j in range(n):
        x=[0]*n;x[j]=1
        if not judge(x):return False
    H=[dict(w) for w in G]
    for u in ext:
        H[u][len(H)]=2;H.append({u:2})
    m=len(H)
    # Use the opposite sign D=H^2-2H-8I, integer ascent.
    D=[]
    for i,w in enumerate(H):
        row=[0]*m;row[i]=-8
        for j,a in w.items():
            row[j]-=2*a
            for k,b in H[j].items():row[k]+=a*b
        D.append(row)
    def certificate(a):
        return sum(v*sum(b*q for b,q in zip(a,row)) for v,row in zip(a,D))>0
    for seed in [-1]+list(range(m)):
        a=[96*int(seed==-1 or seed==i) for i in range(m)]
        p=[sum(x*y for x,y in zip(a,row)) for row in D]
        for _ in range(8):
            changed=False
            for j in range(m):
                q=max(-a[j],round(-p[j]/D[j][j]))
                if q:
                    a[j]+=q
                    p=[v+q*x for v,x in zip(p,D[j])]
                    changed=True
            if sum(x*y for x,y in zip(p,a))>0:
                assert min(a)>=0 and certificate(a)
                return False
            if not changed:break
    return True
def alternate(r,floor):
    t0=time.time()
    stat=Counter()
    passed=[]
    for g in allseeds(r):
        stat['cores']+=1
        for t,d,p in expand_variants(r,g,floor):
            stat['variants']+=1
            G,ext=graph(g,t,d,p)
            if testgraph(G,ext):
                passed.append((G,ext))
                stat['survive',len(G)+len(ext)]+=1
    print(r,stat,'time',time.time()-t0,flush=True)
    return passed
def combine(pairs):
    attempts=0
    for G,E in pairs:
        for H,F in pairs:
            if len(F)<2:continue
            n=len(G)
            for i in E:
                for j in F:
                    J=[dict(x) for x in G]+[{u+n:x[u] for u in x} for x in H]
                    J[i][n+j]=2;J[n+j][i]=2
                    Z=[x for x in E if x!=i]+[x+n for x in F if x!=j]
                    assert not testgraph(J,Z)
                    attempts+=1
    print('joins',attempts,'ok',flush=True)
def verify():
    keep=alternate(2,6)
    assert keep and all(len(G)+len(ext)==6 for G,ext in keep)
    combine(keep)
    assert not alternate(4,10)
    assert not alternate(6,14)

