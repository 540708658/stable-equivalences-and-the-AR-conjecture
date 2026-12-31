"""Finite lattice check for tubular slopes.  Pure integer arithmetic."""
from itertools import permutations, product, combinations
from functools import lru_cache
from collections import defaultdict, Counter
from math import gcd, lcm

def add(*zs):
    return tuple(map(sum,zip(*zs)))
def mul(a,x):
    return tuple(a*t for t in x)
def sub(x,y):
    return add(x,mul(-1,y))
def dot(x,y):
    return sum(i*j for i,j in zip(x,y))
def apply(f,x):
    return tuple(sum(i*j for i,j in zip(x,row)) for row in zip(*f))
def compose(f,h):
    return tuple(apply(f,x) for x in h)
def det(x,y):
    return x[0]*y[1]-x[1]*y[0]
def half(w):
    x,y=w
    return 0 if y>0 or (not y and x>0) else 1

class Tub:
    def __init__(self,p,N):
        self.p=p; self.N=N
        n=2+sum(s-1 for s in p)
        self.n=n; self.L=L=lcm(*p)
        self.I=I=tuple(tuple(int(a==b) for a in range(n)) for b in range(n))
        self.O,self.delta=O,d=I[:2]
        j=2; self.S=[]
        for r in p:
            arm=I[j:j+r-1]
            self.S.append((sub(d,add(*arm)),)+arm)
            j+=r-1
        E=[[0]*n for _ in range(n)]
        E[0][0]=E[0][1]=1; E[1][0]=-1
        j=2
        for r in p:
            for k in range(r-1):
                E[j+k][j+k]=1
                E[j+k][j+k+1 if k<r-2 else 0]=-1
            j+=r-1
        self.E=tuple(map(tuple,E))
        self.wt=(0,L)+tuple(L//s for s in p for _ in range(s-1))
        self.aut=[]
        for perm in permutations(range(len(p))):
            if any(p[i]!=p[j] for i,j in enumerate(perm)):continue
            for t in product(*(range(s) for s in p)):
                sm=sum(t[i]*(L//s) for i,s in enumerate(p))
                if sm%L:continue
                o=add(O,mul(sm//L,d))
                z=[d]
                for i,r in enumerate(p):
                    b=self.S[perm[i]]
                    for a in range(t[i]):o=sub(o,b[a])
                    z.extend(b[(k+t[i])%r] for k in range(1,r))
                f=(o,)+tuple(z)
                self.check(f)
                self.aut.append(((perm,t),f))
                if perm==tuple(range(len(p))) and all(y==1 for y in t):self.T=f
        assert all(self.chi(x,y)==-self.chi(y,self.tau(x)) for x in I for y in I)
        self.A=self.twist(O,L)
        self.B=self.twist(self.S[p.index(L)][0],L)
        self.R4=compose(self.B,compose(self.A,self.B))
        self.R={4:self.R4,3:compose(self.B,self.R4),6:compose(self.A,self.B)}[N]
        self.check(self.R)
        self.c={3:-1,4:0,6:1}[N]
        for x in I:
            a,b=self.w(x)
            assert self.w(apply(self.R,x))==(-b,a+self.c*b)
        self.seed()
    def check(self,F):
        assert all(self.chi(x,y)==self.chi(a,b) for x,a in zip(self.I,F) for y,b in zip(self.I,F))
    @lru_cache(None)
    def w(self,x):
        return x[0],dot(self.wt,x)
    @lru_cache(None)
    def chi(self,x,y):
        return dot(x,tuple(dot(row,y) for row in self.E))
    @lru_cache(None)
    def tau(self,x,t=1):
        for _ in range(t%self.L):x=apply(self.T,x)
        return x
    def twist(self,X,r):
        orbit=[self.tau(X,j) for j in range(r)]
        return tuple(sub(y,add(*(mul(self.chi(x,y),x) for x in orbit))) for y in self.I)
    def seed(self):
        todo=[((0,1),self.I)]
        seen=set(); self.labels={}; self.mouth={}; self.order={}
        self.seeds=[]
        while todo:
            v,F=todo.pop(0)
            a,b=v
            if v in seen or a*a+b*b>36:continue
            seen.add(v)
            baseN=a*a+self.c*a*b+b*b
            for i,r in enumerate(self.p):
                for j in range(r):
                    U=apply(F,self.S[i][j])
                    for h in range(1,r):
                        x=add(*(self.tau(U,u) for u in range(h)))
                        assert self.w(x)==mul(h*(self.L//r),v)
                        assert x not in self.labels
                        self.labels[x]=(a,b,i,j,h)
                        self.mouth[x]=U
                        self.order[x]=r
                        if a>0 and b>=0 and baseN*(h*self.L//r)**2<=2*sum(min(u,r-u) for u in range(r))*(self.L//r):
                            self.seeds.append(x)
            for K in [self.A,self.B,self.R4]:
                f=compose(K,F)
                todo.append((self.w(apply(f,self.S[self.p.index(self.L)][0])),f))
        for a in range(1,6):
            for b in range(6):
                if gcd(a,b)==1 and a*a+b*b+self.c*a*b<=8:assert (a,b) in seen
    def tubehom(self,x,y):
        a,b,i,j,h=self.labels[x]; c,d,k,l,m=self.labels[y]
        assert (a,b)==(c,d)
        if i!=k:return 0
        # j is the mouth at the top
        return int(any((l+m-size-j)%self.p[i]==0 for size in range(1,min(h,m)+1)))
    @lru_cache(None)
    def hom(self,x,y):
        a,b=self.w(x),self.w(y)
        r=det(a,b)
        if r<0:return 0
        if half(b)<half(a):y=self.tau(y)
        if r>0:
            h=self.chi(x,y)
            assert h>=0
            return h
        if dot(a,b)>0:return self.tubehom(x,y)
        return self.tubehom(mul(-1,y),self.tau(x))
    @lru_cache(None)
    def orth(self,x,y):
        return not self.hom(x,y) and not self.hom(y,x)
    def checkone(self,idx,f):
        F=compose(f,self.R)
        def g(x):
            y=apply(F,x)
            return self.tau(y,-1) if half(self.w(y))<half(self.w(x)) else y
        orbits={}
        for x in self.seeds:
            if x in orbits:continue
            l=[x]; y=g(x)
            while y!=x and len(l)<=self.n:
                l.append(y);y=g(y)
            if y!=x or len(l)>self.n:continue
            assert len(l)%self.N==0
            if any(not self.orth(x,y) for y in l[1:]):continue
            assert all(self.orth(x,y) for x,y in combinations(l,2))
            rig=not any(self.hom(x,self.tau(y)) for y in l)
            tubes=frozenset((self.labels[t][0],self.labels[t][1],self.labels[t][2])
                            for y in l for t in (y,mul(-1,y)))
            l=tuple(l)
            for y in l:orbits[y]=(l,rig,tubes)
        z=list(dict.fromkeys(orbits.values()))
        good=[]
        def addone(chosen,start,n):
            if n==0:
                good.append(list(chosen));return
            for i in range(start,len(z)):
                l=z[i][0]
                if len(l)>n:continue
                if any(not self.orth(l[0],y) for j in chosen for y in z[j][0]):continue
                addone(chosen+[i],i+1,n-len(l))
        addone([],0,self.n)
        if not good:return
        mouths=[set().union(*(z[j][2] for j in js if self.labels[z[j][0][0]][-1]==1)) for js in good]
        assert all(mouths) and all(t&u for t,u in combinations(mouths,2))
        # Check that no path used above reverses the positive half-turn.
        for j in set(j for js in good for j in js):
            l=z[j][0]
            assert all(self.labels[t][-1]==self.labels[l[0]][-1] for t in l)
            assert all(det(self.w(x),self.w(g(x)))>0 for x in l)
        used=set(j for js in good for j in js)
        rg=[j for j in used if z[j][1]]
        tgs=[set().union(*(z[j][2] for j in js)) for js in good]
        rigidt=[set().union(*(z[j][2] for j in js if z[j][1])) for js in good]
        bad=sum(int(not t&u) for t,u in combinations(tgs,2))
        br=sum(int(not t&u) for i,t in enumerate(rigidt) for u in rigidt[i+1:] if t and u)
        return {'idx':idx,'z':z,'good':good,'tgs':tgs,'rigidt':rigidt,'used':used,
        'summ':(len(z),len(used),len(rg),len(good),sum(bool(t) for t in rigidt),bad,br)}
    def all(self):
        out=[]
        for idx,f in self.aut:
            r=self.checkone(idx,f)
            if r:out.append(r)
        return out
    def show(self,r):
        print(r['idx'],r['summ'])
        for i in sorted(r['used']):
            l,b,t=r['z'][i]
            print(i,'R' if b else '-',len(l),self.labels[l[0]],sorted(t))
        print(r['good'][:32])
if __name__=='__main__':
    for p,N in [((3,3,3),4),((2,4,4),3),((2,2,2,2),6),((2,2,2,2),3)]:
        t=Tub(p,N)
        out=t.all()
        print(p,N,len(t.seeds),len(out),len(t.aut))
        print(Counter(r['summ'] for r in out))
        print('All pairs have a common orbit of mouths.')
