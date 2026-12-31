"""Path-basis test for notes 39--41. Uses no external packages."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product

class Algebra:
    def __init__(self, kind, l, L, p, zeta=0, delta=1, xi=1):
        self.p=p
        self.l=l
        self.m=m=(2 if kind=='B' else 1)*l
        self.L=L
        self.kind=kind
        self.delta=delta
        self.xi=xi
        self.zeta=zeta%p
        self.a = a=pow(3,-1,l) if kind=='S' else None
        if kind=='S':
            assert L%2==0 and (L//2*(1+a)-1)%m==0
        else:
            assert (L*(l+1)-1)%m==0
        assert not zeta or kind=='S' and m==1
        self.V=[('V',i) for i in range(l)]
        self.X=[('X',i,s) for i in range(m) for s in (0,1)]
        self.N=[('N',i,s) for i in range(m) for s in (0,1)]
        self.vertices=self.V+self.X+self.N
        self.arrows=[]
        self.syms=[]
        self.st={}
        def reg(w,u,v,real=True):
            self.st[w]=(u,v)
            self.syms.append(w)
            if real: self.arrows.append(w)
        for h in range(m):
            i=(h-1)%l
            reg(('y',h), ('V',i), ('V',h%l),False)
            if kind=='S': reg(('x',h),('V',h),('V',(h+a)%l))
            for s in (0,1):
                reg(('c',h,s),('V',i),('N',h,s))
                reg(('u',h,s),('N',h,s),('V',h%l),False)
                reg(('v',h,s),('V',i),('X',h,s),False)
                reg(('b',h,s),('X',h,s),('V',h%l))
                for t in (0,1): reg(('a',h,s,t),('N',h,s),('X',h,t))
        def suc(w):
            f,h=w
            if kind=='B': return ('y',(h+1+l)%m)
            if f=='x': return ('y',(h+a+1)%m)
            return ('x',h)
        self.suc=suc
        def walk(w):
            seq=[w]
            for q in range(L-1): seq.append(suc(seq[-1]))
            return tuple(seq)
        self.W={w:walk(w) for w in self.syms if w[0] in ('x','y')}
        self.H={h:self.W['y',h][1:] for h in range(m)}
        self.Z={i:self.W['y',(i+1)%l] for i in range(l)}
        B=[]
        def add(i,w): B.append((i,tuple(w)))
        for i in self.vertices: add(i,())
        for w in self.arrows:
            if w[0]=='a': add(self.st[w][0],(w,))
        for w,path in self.W.items():
            for n in range(1,L): add(self.st[w][0],path[:n])
        for i,w in self.Z.items(): add(('V',i),w)
        for h in range(m):
            for n in range(L):
                front=self.H[h][:n]
                back=self.H[(h-1)%m][L-1-n:]
                nxt=self.suc(('y',h) if not front else front[-1])
                for s in (0,1):
                    for j in 'cv':
                        end=(j,h,s)
                        add(self.st[back[0] if back else end][0], back+(end,))
                    for j in 'ub':
                        start=(j,h,s)
                        add(self.st[start][0],(start,)+front)
                        if nxt[0]!='y': continue
                        for t in (0,1):
                            for z in 'cv':
                                if n==L-1:
                                    if j=='u' and z=='v': continue
                                    if (j,z)!=('b','c') and s^(h==m-1)!=t: continue
                                add(self.st[start][0], (start,)+front+((z,nxt[1],t),))
        self.B=set(B)
        assert len(B)==len(self.B)
        self.Bs=defaultdict(list)
        for i,w in B:
            j=self.target(i,w)
            self.Bs[i].append(w)
        for i,ws in self.Bs.items():
            counts=Counter(self.target(i,w)[0] for w in ws)
            k=L*(2 if i[0]=='V' else 1)
            assert counts['V']==k and counts['N']==counts['X']==k*m//l,(i,counts,k)
        self.prod=lru_cache(None)(self.compute)
    def pi(self,i):
        if i[0]=='V': return ('V',(i[1]+1)%self.l)
        return (i[0],(i[1]+1)%self.m,i[2]^(i[1]==self.m-1))
    def target(self,i,w):
        for s in w:
            assert self.st[s][0]==i,(i,s,w)
            i=self.st[s][1]
        return i
    def lam(self,h,s,t):
        return s*t*self.delta
    def gamma(self,h,t,s):
        if h!=self.m-1: return t*s*self.delta
        # gamma(t,s)-lambda(1-s,t) depends only on s.
        # gamma(t,s)-lambda'(s,1-t) depends only on t.
        return self.delta*(s+t-s*t)
    def merge(self,terms):
        d=Counter()
        for c,row in terms:
            for a,w in row: d[w]+=c*a
        return tuple((c%self.p,w) for w,c in sorted(d.items()) if c%self.p)
    def compute(self,i,w):
        if (i,w) in self.B: return ((1,w),)
        L,m=self.L,self.m
        for r in range(len(w)-1):
            f,h,*st=w[r]
            g,k,*uv=w[r+1]
            mid=None
            if (f,g)==('c','a'):
                v=(('v',h,uv[1]),)
                mid=[(1,v),(self.lam(h,*uv),self.H[(h-1)%m]+v)]
            if (f,g)==('a','b'):
                u=(('u',h,st[0]),)
                mid=[(1,u),(self.lam(h,*st),u+self.H[h])]
            if (f,g) in (('v','b'),('c','u')): mid=[(1,(('y',h),))]
            if mid is not None:
                return self.merge((c,self.prod(i,w[:r]+v+w[r+2:])) for c,v in mid if c)
        left=w[0] if w[0][0] in 'ub' else None
        right=w[-1] if w[-1][0] in 'cv' else None
        W=w[bool(left):len(w)-bool(right)]
        assert all(x[0] in 'xy' for x in W),(i,w)
        if any(W[j][0]=='x'==W[j+1][0] for j in range(len(W)-1)):
            if len(W)>3: return ()
            if len(W)==3 and W[-1][0]==W[0][0]=='x':
                return () if left or right else ((self.xi,self.Z[i[1]]),)
            if len(W)>2: return ()
            h=W[0][1]
            K=self.W['y',(h+1)%m][:-1]
            return self.merge([(self.xi,self.prod(i,w[:bool(left)]+K+w[len(w)-bool(right):])),
               (self.zeta,() if left or right else ((1,self.Z[h]),))])
        if len(W)>L or any(self.suc(x)!=y for x,y in zip(W,W[1:])): return ()
        if len(W)==L: return () if left or right else ((1,self.Z[i[1]]),)
        if not W and left and right:
            f,h,s=left
            g,j,t=right
            if j==(h+1)%m:
                if f=='b' and g=='c': a=self.gamma(h,s,t)
                elif f=='u' and g=='c': a=self.gamma(h,0,t)-self.lam(h,s,0)
                elif f=='b' and g=='v': a=self.gamma(h,s,0)-self.lam(j,0,t)
                else: a=0
                if a: return self.merge([(a,self.prod(i,(left,)+self.H[h]+(right,)))])
        return ()
    def check(self):
        left=defaultdict(list); right=defaultdict(list)
        for a,(i,j) in self.st.items():
            left[j].append(a); right[i].append(a)
        for i,w in self.B:
            j=self.target(i,w)
            for a,b in product(left[i],right[j]):
                k=self.st[a][0]
                r=self.merge((c,self.prod(k,y+(b,))) for c,y in self.prod(k,(a,)+w))
                l=self.merge((c,self.prod(k,(a,)+y)) for c,y in self.prod(i,w+(b,)))
                assert r==l,(i,w,a,b,r,l)
                assert all(self.target(k,z)==self.st[b][1] for _,z in l)
        n=0
        for i,ws in self.Bs.items():
            pivots={}
            for w in ws:
                j=self.target(i,w)
                row=Counter({(a,u):c for a in right[j] if a in self.arrows
                               for c,u in self.prod(i,w+(a,))})
                while row:
                    t=min(row); c=row[t]%self.p
                    if not c:
                        del row[t];continue
                    if t not in pivots:
                        pivots[t]={k:(d*pow(c,-1,self.p))%self.p for k,d in row.items()}
                        break
                    for z,d in pivots[t].items(): row[z]-=d*c
                if not row:
                    n+=1
                    assert j==self.pi(i)
            assert len(pivots)+1==len(ws), i
        assert n==len(self.vertices)
        return len(self.B)

if __name__=="__main__":
    total=0;dim=0
    for p in (2,3,7):
        for l in (1,5,7,11):
            for L in range(2,28,2):
                if (L//2*(1+pow(3,-1,l))-1)%l: continue
                for zeta in ([0,1] if l==1 else [0]):
                    a=Algebra('S',l,L,p,zeta)
                    dim+=a.check();total+=1
        for k in (2,4,6,8):
            for L in (k+1,3*k+1):
                a=Algebra('B',k,L,p)
                dim+=a.check();total+=1
    print('passed',total,'algebras with',dim,'basis elements')
