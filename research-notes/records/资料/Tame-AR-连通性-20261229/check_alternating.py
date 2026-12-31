"""Direct finite field tests of the bimodule in note 11, independent of any Hom formula."""
from random import Random
from functools import lru_cache
from math import gcd

def check(d, b, m, p, style, seed=1):
    assert (3*b-2) % d == (m*(1+b)-2) % d == 0
    rng=Random(seed)
    a=[rng.randrange(p) for _ in range(d)]
    c=[rng.randrange(1,p) for _ in range(d)]
    delta=[0]*d
    rho=[1]*d
    for i in range(d):
        if style == 0 or (style == 2 and i%gcd(b,d) == 0):
            c[i]=0
            rho[i]=rng.randrange(1,p)
            if b==0: rho[i]=p-1
        else:
            rho[i]=c[i]*pow(c[(i+b)%d],-1,p)%p
        if b==0 and rho[i]==p-1: delta[i]=rng.randrange(p)
    assert all(c[i]==rho[i]*c[(i+b)%d]%p for i in range(d))
    A="xy"*(m-1)+"x"
    D="yx"*(m-1)+"y"
    B="xy"*m
    C="yx"*m
    @lru_cache(None)
    def target(i,w):
        return (i+w.count("x")+b*w.count("y"))%d
    @lru_cache(None)
    def reduce(i,w):
        k=(i+2)%d
        if len(w)>2*m: return ()
        if w=="xx": return ((a[k],B),)
        if w=="yy": return ((c[k],A),(delta[k],B))
        if w=="yyy": return ((c[k],B),)
        if "xx" in w or "yy" in w: return ()
        if w==C: return ((rho[k],B),)
        return ((1,w),)
    def plus(*terms):
        r={}
        for f,v in terms:
            for k,t in v.items(): r[k]=(r.get(k,0)+t*f)%p
        return {k:t for k,t in r.items() if t}
    def left(i,w,v):
        parts=[]
        for (u,s,j),t in v.items():
            if target(i,w)!=u: continue
            for coeff,h in reduce(i,w+s):
                parts.append((t*coeff,{(i,h,j):1}))
        return plus(*parts)
    n=2*m-1
    def gen(i,j):
        return {(i%d,"",j):1}
    def right_degree(i,w,j):
        return (target(i,w)+b+(j//2)*(1+b)+(j%2))%d
    def U(i,j):
        r=[(1,"xy"*(m-1-j)+"x")]
        if j==m-1: r.append((-a[(i+1)%d],D))
        return r
    def UV(i,j,s):
        return plus(*[(f,left(i,w,gen(target(i,w),s))) for f,w in U(i,j)])
    def LV(i,j,s):
        return plus((-1,left(i,"y",UV((i+b)%d,j+1,s))))
    X=[];Y=[]
    for i in range(d):
        k=(i+b)%d
        X.append(plus(*[(1,UV(i,j,2*j)) for j in range(m)],
                      *[(1,LV(i,j,2*j+1)) for j in range(m-1)]))
        Y.append(plus((-rho[k],left(i,"y",gen(k,0))),
                      *[(c[k],UV(i,j+1,2*j+1)) for j in range(m-1)],
                      *[(delta[k],LV(i,j,2*j+1)) for j in range(m-1)]))
    Z=[plus((-1,left(i,"y",X[(i+b)%d]))) for i in range(d)]
    @lru_cache(None)
    def action(i,j,l):
        if j%2==0:
            if l=="x": return gen(i,j+1) if j<n-1 else X[i]
            return Y[i] if j==0 else {}
        if l=="x": return plus((a[(i+b)%d],Z[i])) if j==1 else {}
        return gen(i,j+1)
    def right(v,w):
        for l in w:
            v=plus(*[(t,left(i,s,action(target(i,s),j,l))) for (i,s,j),t in v.items()])
        return v
    for i in range(d):
        for j in range(n):
            k=right_degree(i,"",j)
            for l in "xy":
                for term in action(i,j,l):
                    assert right_degree(*term)==target(k,l), (term,i,j,l)
            v=gen(i,j)
            u=right(v,B)
            assert right(v,"xx")==plus((a[k],u))
            assert right(v,"yy")==plus((c[k],right(v,A)),(delta[k],u))
            assert right(v,C)==plus((rho[k],u))
            for w in ("xxy","xyy","yyx","yxx",B+"x",B+"y"):
                assert not right(v,w), (i,j,w)
    piv={}
    for i in range(d):
        for word in ["",B]+[w[:l] for l in range(1,2*m) for w in [B,C]]:
            v=left(i,word,Z[target(i,word)])
            while v:
                key=min(v)
                if key in piv: v=plus((1,v),(-v[key],piv[key]))
                else:
                    piv[key]=plus((pow(v[key],-1,p),v))
                    break
    assert len(piv)==d*n, (len(piv),d*n)
    return d*n*4*m

if __name__=="__main__":
    tests=[]
    for d in range(1,13):
        for b in range(d):
            if (3*b-2)%d: continue
            for m in range(2,14):
                if (m*(1+b)-2)%d: continue
                for p in (2,3,13):
                    for style in range(3):
                        tests.append(check(d,b,m,p,style,seed=19*m+d+p))
    print(len(tests), "examples passed; maximum dimension",max(tests))
