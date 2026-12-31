"""Exact checks for notes 105--111. Run with python -B check_rank_two_tilts.py.
The graph operations are conditional on the categorical inputs proved in the notes.
Each vertex has one letter. Positive ordered pairs denote source, target.
"""
from collections import Counter
from itertools import product

def G(s):
    e = Counter(s.split())
    assert all(len(k)==2 for k in e)
    return e

def vs(g):
    return sorted(set("".join(g)))

def deg(g,a):
    return (sum(g[u+a] for u in vs(g)),sum(g[a+u] for u in vs(g)))

def rev(g):
    return Counter({s[::-1]:v for s,v in g.items()})

def mv(g,x):
    return Counter({i:sum(g[i+j]*x[j] for j in vs(g)) for i in vs(g)})

def add(g,h,c=1):
    a=g.copy()
    for k,v in h.items(): a[k]+=v*c
    return a

def product_mat(g,h):
    V=vs(g+h)
    return Counter({i+j:sum(g[i+k]*h[k+j] for k in V) for i in V for j in V})

def rank(g):
    V=vs(g)
    rows=[sum(((g[i+j]-g[j+i])%2)<<k for k,j in enumerate(V)) for i in V]
    r=0
    while any(rows):
        v=max(rows)
        rows=[min(x,x^v) for x in rows]
        r+=1
    return r

def eq_bad(g,x,y):
    X,Y=Counter(x),Counter(y)
    assert mv(g,Y)==add(X,X) and mv(rev(g),X)==add(Y,Y)
    return mv(g,X)!=mv(rev(g),Y)

def forbidden(g):
    return any(deg(g,a)[1]==1 and deg(g,b)[0]==1 for a,b in g)

def congr(g,centers,cols=None):
    V=vs(g)
    C={i:({i:-1} if i in centers else
          {i:1,**{j:g[j+i] for j in centers}}) for i in V}
    if cols:
        for i,x in cols.items(): C[i]=x
    L=lambda u,v: g[u+v]-g[v+u]
    return Counter({a+b:sum(w*z*L(i,j) for i,w in C[a].items() for j,z in C[b].items())
                    for a in V for b in V})

def mut(g,C,active="",loss=""):
    V=vs(g)
    assert not any(g[i+j] for i in C for j in C)
    cand=Counter({i+j:sum(g[i+k]*g[k+j] for k in C)
                  for i in V for j in V})
    p,r=G(active),G(loss)
    assert p<=cand and p<=rev(g) and r==rev(r) and p+r<=cand
    h=Counter()
    for s,n in g.items(): h[s[::-1] if set(C).intersection(s) else s]+=n
    h=add(h,cand)
    for z in [p,rev(p),r]: h=add(h,z,-1)
    assert all(v>=0 for v in h.values())
    h=+h
    assert add(h,rev(h),-1)==congr(g,C) and rank(g)==rank(h)
    return h

def regular(g):
    return all(deg(g,a)==(2,2) for a in vs(g))

def n105():
    g=G("oA oB oC ao bo co au bv cw uA vB wC Aa Bb Cc Ab Bc Ca")
    assert not eq_bad(g,"ooouvw","AABBCC")
    g=mut(g,"uvw","aA bB cC")
    h=mut(g,"A")
    assert deg(h,"o")[1]==4 and deg(h,"b")[0]==2
    g=mut(g,"A","ob")
    assert all(deg(g,s)[0]==1 for s in "uBC")
    assert all(deg(g,s)[0]==2 for s in "aA")
    g=mut(g,"u","oa oA")
    assert forbidden(g) and deg(g,"b")[1]==deg(g,"A")[0]==1

def n106():
    g=G("ai ak iu iv kw kx uj vl wj xl ja la")
    assert rank(g)==6
    g=mut(g,"a")
    assert not eq_bad(g,"iikk","aauvwx")
    g=mut(g,"ux","ij kl")
    g=mut(g,"i","la lv")
    assert forbidden(g) and deg(g,"l")[1]==deg(g,"x")[0]==1

def n108():
    for p in ("ij","it tj"):
        g=G("ai iv va vj jx xv ax xa "+p)
        assert forbidden(mut(g,"v","ia xj xa"))
        g=G("ai ib ba dj jx xd av vb vx dv bd xa "+p)
        h=mut(g,"v","db ab dx")
        assert h==G("ai ib bv vd dj jx xa ax xv va "+p)
        assert not any(all(h[a+b] for a,b in zip(z,z[1:]+z[:1]))
                       for z in product(vs(h),repeat=3) if set(z).intersection("ijbdt"))

def n109():
    g=G("ai it iu tj uj ja ak kv kw vl wl la")
    assert rank(g)==4
    g=mut(g,"tv")
    for p in ("","lk"):
        h=mut(g,"a",p)
        assert deg(h,"j")[1]==deg(h,"i")[0]==3 and deg(h,"k")[0]>=2
    h=mut(g,"a","ji lk")
    assert h==G("ia ka aj al jk li jt ti iu uj lv vk kw wl")
    for p in ("ij","it tj"):
        g=G("ai ij ja aI Iu Iv uJ vJ Ja "+p)
        g=mut(g,"u")
        h=mut(g,"a","ji")
        assert eq_bad(h,"JJuj","IIui")
        h=mut(g,"a","ji JI")
        assert h==G("Ia aj jI Ji ia aJ Ju uI Iv vJ "+p)

def n110():
    for p in ("ij","it tj"):
        g=G("aa ai ij ja "+p)
        R=add(product_mat(g,g),G("aj ia ji"),-1)
        if p=="ij":
            x,y,k,lo="aaij","aaij","a",4
        else:
            x,y,k,lo="aajt","aait","i",3
        assert mv(rev(R),Counter(x))==Counter(y+y)
        assert len(x)==len(y) and sum(v*v for v in Counter(x).values())==sum(v*v for v in Counter(y).values())
        assert mv(rev(g),Counter(y))[k]==lo-1
        h=mut(G("ai ij ja av va "+p),"a","ji","vv")
        assert h==G("vi ia av va aj jv "+p)
        Y={i:2 if i in "av" else 1 for i in vs(h)}
        cost=2*len(Y)+sum(Y[i]*(Y[i]-sum(deg(h,i))) for i in Y)
        assert cost==(-4 if p=="ij" else -3)

def n111():
    g=G("av vd dw wa aa dd")
    h=G("va aw vd dw wv wv aa dd")
    assert add(h,rev(h),-1)==congr(g,"a",{"v":{"v":1,"a":2}}) and regular(h)
    for p in ("dd","dc cd cc"):
        g=G("ba ab bb av vd dw wa "+p)
        assert regular(mut(g,"a","bb"))
    assert regular(mut(G("av az vd zd dw dx wa xa"),"a"))
    for p in ("aa","av va","av va vv"):
        q=G("ai it iu tj uj ja "+p)
        g=mut(q,"t")
        # Regression test. The arrow uj is reversed in the rejected argument.
        old=mut(g,"j","ia it")
        assert deg(old,"u")[0]==2 and old["ju"]==1 and not forbidden(old)
        if p=="aa":
            assert rank(q)==2
            continue
        pv,rv=("vv","") if "vv" in p else ("","vv")
        k=mut(g,"a",pv,rv)
        assert deg(k,"j")[1]==deg(k,"i")[0]==3 and deg(k,"v")[0]==2
        h=mut(g,"a",pv+" ji",rv)
        assert h==G("ia av vi jv va aj jt ti iu uj")
        assert regular(mut(h,"i","va"))

if __name__=="__main__":
    for f in (n105,n106,n108,n109,n110,n111):
        f()
        print(f.__name__, "ok")

