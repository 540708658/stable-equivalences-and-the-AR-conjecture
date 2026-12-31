"""Exploration over a finite field of mutations with diagonal Cartan entries two.
No enumeration result in this program is used to exclude another presentation.
An oriented basis element 2*r+1 is dual to 2*r. Diagonal entries are id,soc.
"""
from itertools import product
from collections import Counter,defaultdict,deque
P=1009

def lin_acc(z,a,c):
    for b,t in a.items():
        r=(z.get(b,0)+c*t)%P
        if r:z[b]=r
        else:z.pop(b,None)
    return z

class Quotient:
    def __init__(self):
        self.piv={}
    def reduce(self,v):
        z={}
        while v:
            a,t=v.popitem()
            if a in self.piv:lin_acc(v,self.piv[a],t)
            else:z[a]=(z.get(a,0)+t)%P
        return {a:t for a,t in z.items() if t}
    def rel(self,v):
        r=self.reduce(v)
        if r:
            a=min(r)
            q=-pow(r.pop(a),-1,P)
            self.piv[a]={b:t*q%P for b,t in r.items()}

class Sym:
    def __init__(self,n):
        self.v=range(n)
        self.edges=defaultdict(list)
        self.s=[];self.t=[]
        self.mult=defaultdict(dict)
    def pair(self,u,v):
        assert u!=v
        a=len(self.s)
        self.s.extend([u,v]);self.t.extend([v,u])
        self.edges[u,v].append(a);self.edges[v,u].append(a+1)
        return a
    def spaces(self,u,v):
        return (-1,-2) if u==v else self.edges.get((u,v),())
    def dim(self,u,v):
        return len(self.spaces(u,v))
    def triangle(self,a,b,c,k=1):
        assert self.t[a]==self.s[b] and self.t[b]==self.s[c] and self.t[c]==self.s[a]
        for _ in range(3):
            self.mult[a,b][c^1]=k%P
            a,b,c=b,c,a
    def prod(self,a,b):
        if a==-1:return {b:1}
        if b==-1:return {a:1}
        if a<0 or b<0:return {}
        if a^1==b:return {-2:1}
        return self.mult.get((a,b),{})
    def opp(self):
        z=Sym(len(self.v));z.s=self.t;z.t=self.s
        for (i,j),v in self.edges.items():z.edges[j,i]=v
        for (a,b),c in self.mult.items():z.mult[b,a]=c
        return z
    def arrows(self):
        if not hasattr(self,'A'):
            q=Quotient()
            for v in self.mult.values():q.rel(v.copy())
            self.A=[a for a in range(len(self.s)) if a not in q.piv]
        return self.A
    def change(self,x):
        arr=[a for a in self.arrows() if self.t[a]==x]
        r=[self.s[a] for a in arr]
        d2=2+sum(sum(self.dim(i,j) for j in r)-2*self.dim(i,x) for i in r)
        ds=[sum(self.dim(i,v) for i in r)-self.dim(x,v) if x!=v else d2 for v in self.v]
        return arr,r,ds
    def mut(self,x,neg=False):
        if neg:return self.opp().mut(x).opp()
        arr,r,ds=self.change(x)
        assert ds[x]==2 and r
        z=Sym(len(self.v));old={}
        for (i,j),aa in self.edges.items():
            if i<j and x not in (i,j):
                for a in aa:
                    b=z.pair(i,j);old[a]=b;old[a^1]=b^1
        for (a,b),dc in self.mult.items():
            if a in old and b in old:
                z.mult[old[a],old[b]]={old[c]:k for c,k in dc.items()}
        quotient=Quotient();new={}
        for v in self.v:
            if v==x:continue
            for b in self.spaces(x,v):
                quotient.rel({(i,t):k for i,a in enumerate(arr) for t,k in self.prod(a,b).items()})
            count=0
            for i,j in enumerate(r):
                for t in self.spaces(j,v):
                    if (i,t) not in quotient.piv:new[i,t]=z.pair(x,v);count+=1
            assert count==ds[v],(count,ds,v)
        for (i,t),a in new.items():
            v=z.t[a]
            for w in self.v:
                if w in (x,v):continue
                for b in self.spaces(v,w):
                    s=quotient.reduce({(i,h):k for h,k in self.prod(t,b).items()})
                    for d,k in s.items():z.triangle(a,old[b],new[d]^1,k)
        return z
    def fingerprint(self,rounds=3):
        col=[0]*len(self.v)
        counts=Counter((self.s[a],self.t[a]) for a in self.arrows())
        for _ in range(rounds):
            it=[(col[i],tuple(sorted((col[j],self.dim(i,j),counts[i,j],counts[j,i]) for j in self.v if self.dim(i,j)))) for i in self.v]
            rank={v:k for k,v in enumerate(sorted(set(it)))}
            col=[rank[s] for s in it]
        return tuple(sorted(it))
    def obs(self):
        A=self.arrows()
        pairs=[(a,b) for a in A for b in A if (a,b) in self.mult]
        over=sum(len(pairs)-len(set(ss)) for ss in zip(*pairs))
        return over
    def info(self):
        return tuple(sum(self.dim(i,j) for i in self.v for j in self.v) for _ in [0])+(len(self.arrows()),len(self.mult),self.obs())
    def show(self):
        print('dim, #arrows, #products, overlap',self.info())
        print('Cartan',[[self.dim(i,j) for j in self.v] for i in self.v])
        print('arrows',Counter((self.s[a],self.t[a]) for a in self.arrows()))
        print('triples',[(self.s[a],self.t[a],self.t[b],a,b,c^1,t) for (a,b),d in self.mult.items() for c,t in d.items() if min(a,b,c^1)==a])

def lift(n=3,mode='L'):
    # 0 center, 1 hub, 2 special leaf, 3,... other leaves
    z=Sym(n+3)
    a=[z.pair(j+2,0) for j in range(n+1)]
    d=[z.pair(0,1) for i in range(n)]
    for i in range(n):
        for j in range(n+1):
            if (j==0 or j==i+1)==(mode=='L'):
                z.triangle(a[j],d[i],z.pair(1,j+2))
    return z

def browse(init,depth=5,mx=6,maxdim=136,limit=20000,first=True):
    seen=set();q=deque([(init,())]);hist=Counter();best=1000
    while q:
        z,path=q.popleft()
        if max(map(len,z.edges.values()))>mx or len(z.s)+2*len(z.v)>maxdim:continue
        fp=z.fingerprint()
        if fp in seen:continue
        seen.add(fp);hist[len(path)]+=1
        s=z.obs()
        if s<best:
            print('better',s,path,z.info(),flush=True);best=s
        if s==0:
            z.show()
            if first:return path,z
        if len(path)>=depth or len(seen)>=limit:continue
        for sign in [1,-1]:
            w=z if sign==1 else z.opp()
            for x in w.v:
                p=sign*(x+1)
                if path and p==-path[-1]:continue
                ar,r,ds=w.change(x)
                if ds[x]!=2 or not ar or max(ds)>mx:continue
                v=w.mut(x)
                q.append((v if sign==1 else v.opp(),path+(p,)))
    print('seen',hist)
def at(z,path):
    for step in path:z=z.mut(abs(step)-1,step<0)
    return z

if __name__=='__main__':
    z=lift()
    z.show()
    browse(z)
