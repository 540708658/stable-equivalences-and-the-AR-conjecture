"""Stable AR boundary of the finite radical list. Python 3.9+, pure arithmetic."""
from check_radicals import Surface
from collections import Counter, defaultdict
import sys

mod=101

def axpy(v,c,w):
    if c:
        for i,y in w.items():
            z=(v.get(i,0)+c*y)%mod
            if z: v[i]=z
            else: v.pop(i,None)
    return v

def null(columns):
    """A sparse basis of kernel vectors, triangular with leading free position."""
    piv={}
    free=[]
    for i,col in enumerate(columns):
        v=col.copy(); a={i:1}
        while v:
            j=max(v)
            if j not in piv:
                piv[j]=v,a,pow(v[j],-1,mod);break
            w,b,inv=piv[j]
            z=-v[j]*inv
            axpy(v,z,w);axpy(a,z,b)
        if not v:free.append((i,a))
    return free, piv

def image(actions,x,a):
    y={}
    for i,c in x.items(): axpy(y,c,actions.get((i,a),{}))
    return y

class Mods:
    def __init__(self,A):
        self.A=A
        self.P=[self.proj(i) for i in A.q0]
        self.W=[self.trim(i,False) for i in A.q0]
        self.Heart=[self.trim(i,True) for i in A.q0]
        self.pdim=[Counter(u[0]) for u in self.P]

    def proj(self,i):
        A=self.A
        v=[i,i]; links={}; paths=[(),None]
        arm={}
        for a in A.out[i]:
            path=()
            b=a
            for j in range(1,A.L[a]+2):
                path+=(b,)
                arm[a,j]=len(v)
                v.append(A.t[b])
                paths.append(path)
                b=A.g[b]
            if paths[1] is None:paths[1]=path+(b,)
        for a in A.out[i]:
            links[0,a]={arm[a,1]:1}
            b=a
            for j in range(1,A.L[a]+2):
                k=arm.get((a,j+1),1)
                assert v[k]==A.t[A.g[b]]
                links[arm[a,j],A.g[b]]={k:1}
                if j==1:
                    c=A.bar[a]
                    assert A.t[A.f[a]]==v[arm[c,A.L[c]+1]]
                    links[arm[a,j],A.f[a]]={arm[c,A.L[c]+1]:1}
                b=A.g[b]
        return v,links,paths

    def trim(self,i,heart):
        v,d,_=self.P[i]
        k=2 if heart else 1
        u={(x-k,a):{next(iter(b))-k:1} for (x,a),b in d.items()
           if x>=k and next(iter(b))>=k}
        return v[k:],u

    def string(self,w):
        v,act,*_=self.A.data(w)
        return v,{x:{y:1} for x,y in act.items()}

    def top(self,Z):
        v,d=Z
        _,piv=null(d.values())
        return [x for x in range(len(v)) if x not in piv]

    def omega(self,Z):
        A=self.A
        v,d=Z
        t=self.top(Z)
        U=[];act={};cols=[]
        for x in t:
            w,u,paths=self.P[v[x]]
            k=len(U); U.extend(w)
            act.update({(k+i,a):{k+next(iter(y)):1} for (i,a),y in u.items()})
            for path in paths:
                y={x:1}
                for a in path:
                    y=image(d,y,a)
                cols.append(y)
        free,piv=null(cols)
        assert len(piv)==len(v)
        indep={i:j for j,(i,_) in enumerate(free)}
        z=[U[i] for i,_ in free]
        f={}
        for j,(i,b) in enumerate(free):
            assert all(U[h]==z[j] for h in b)
            for a in A.out[z[j]]:
                y=image(act,b,a)
                if not y: continue
                row={indep[h]:c for h,c in y.items() if h in indep}
                assert row
                for h,c in row.items():axpy(y,-c,free[h][1])
                assert not y
                f[j,a]=row
        return z,f

    def trace(self,Z):
        """Return top dimension of quotient by the trace of all radicals."""
        A=self.A
        v,d=Z
        top=self.top(Z)
        pos=defaultdict(list)
        for i,j in enumerate(v):pos[j].append(i)
        base=list(d.values())
        src={A.s[a] for x in top for a in A.inc[v[x]]}
        for i in src:
            w,u=self.W[i]
            inv=defaultdict(list)
            for (k,a),vec in u.items(): inv[next(iter(vec))].append((k,a))
            variables=[(x,y) for x,r in enumerate(w) for y in pos[r]]
            cols=[]
            for x,y in variables:
                c={(x,a,j):p for a in A.out[v[y]] for j,p in d.get((y,a),{}).items()}
                for k,a in inv[x]:
                    c[k,a,y]=mod-1
                cols.append(c)
            free,_=null(cols)
            for h,b in free:
                im=defaultdict(dict)
                for k,c in b.items():
                    x,y=variables[k]
                    im[x][y]=c
                base.extend(im.values())
        _,piv=null(base)
        return len(v)-len(piv)

def run(word,verbose=False):
    A=Surface(word,1); g=Mods(A)
    ds={w:g.string(w) for w in A.candidates() if A.generated(w)}
    for i in A.q0:
        ds['S',i]=([i],{})
        ds['W',i]=g.W[i]
        ds['H',i]=g.Heart[i]
    prof=Counter();split=Counter(); excess=Counter()
    for key,Z in ds.items():
        kind=key[0] if type(key[0])==str else 'string'
        U=g.omega(Z)
        T=g.omega(U)
        b=g.trace(T)
        prof[kind,b]+=1
        excess[len(g.top(T))-b]+=1
        if kind=='string':
            split[len(g.top(Z)),b]+=1
        if verbose or kind!='string':
            assert g.trace(Z)==0
            V=g.omega(T)
            V=g.omega(V)
            assert Counter(V[0])==Counter(Z[0]) and g.trace(V)==0
            assert Counter(V[0][i] for i in g.top(V))==Counter(Z[0][i] for i in g.top(Z))
    if word in ('AA','BB'):
        assert all(b>0 for k,b in prof)
        assert len(ds)=={'AA':1464,'BB':2860}[word]
    print(word,mod,len(ds),sum(c for (k,b),c in prof.items() if b),prof,split,excess,flush=True)
    return prof

if __name__=='__main__':
    if len(sys.argv)>1:mod=int(sys.argv[1])
    for w in sys.argv[2:] or ['AA','BB']:
        run(w,True)

