"""Finite checks of (4) in note 110 over F_2[c_U,c_V]. No field specialization."""
from itertools import product
from functools import lru_cache

order = "uxvz"
source = dict(zip(order, "UUVV"))
dest = dict(zip(order, "UVVU"))
next_arrow = dict(zip(order, "xvzu"))
def straight(x, n):
    return (order * (n//4+2))[order.index(x):][:n]

def check(w):
    n = 4*w
    g = int(w==1)
    E, T = straight("u", n-3), straight("v", n-3)
    L, K, H, P = [straight(a, n-1) for a in "xzuv"]
    Z, Y = [straight(a, n) for a in "uv"]
    def one(x, a=0, b=0):
        return frozenset([(x,a,b)])
    def prod(*args):
        r = one("")
        for m in args:
            tmp = set()
            for (s,i,j),(t,a,b) in product(r,m):
                tmp.symmetric_difference_update([(s+t,i+a,j+b)])
            r = tmp
        return frozenset(r)
    @lru_cache(None)
    def word(s):
        if len(s)>n:
            return frozenset()
        if not s:
            return one("")
        assert all(dest[a]==source[b] for a,b in zip(s,s[1:])),s
        if len(s)==2:
            if s=="uu":
                return one(L)^one(Z,1)
            if s=="vv":
                return one(K)^one(Y,0,1)
            if s=="xz":
                return frozenset()
            if s=="zx":
                return one(Y)
        if len(s)==3 and s in {"uuu","vvv"}:
            return one(Z if s[0]=="u" else Y)
        if not all(next_arrow[a]==b for a,b in zip(s,s[1:])):
            return frozenset()
        if len(s)==n:
            return one(Z if source[s[0]]=="U" else Y)
        return one(s)
    def reduce(m):
        p = set()
        for s,i,j in m:
            p.symmetric_difference_update((t,i+a,j+b) for t,a,b in word(s))
        return frozenset(p)
    def deriv(m):
        p = set()
        for s,i,j in m:
            for k,a in enumerate(s):
                p.symmetric_difference_update(prod(one(s[:k],i,j),D[a],one(s[k+1:])))
        return frozenset(p)
    def times(c,m):
        return m if c else frozenset()
    D = {
        "u":one("",0,1)^times(g,one("u"))^one("u",1,1),
        "v":one("",1)^times(g,one("v"))^one("v",1,1),
        "x":times(g,one("x"))^one(E+"x",1),
        "z":frozenset()
    }
    def assert_zero(m):
        bad = reduce(m)
        assert not bad, (w,m,bad)
    count = 0
    for r in ["uu","vv","xz","zx"]:
        assert_zero(deriv(one(r)^word(r)))
        count += 1
    for s in product(order,repeat=3):
        if all(dest[a]==source[b] for a,b in zip(s,s[1:])) and not word("".join(s)):
            assert_zero(deriv(one("".join(s))))
            count += 1
    for a in order:
        s = straight(a,n)
        assert_zero(deriv(one(s)^word(s)))
        count += 1
        for b in order:
            if dest[s[-1]]==source[b]:
                assert_zero(deriv(one(s+b)))
                count += 1
    for i in [0,1]:
        l = one("x") ^ times(i,one(H))
        r = one("z") ^ times(i,one(P))
        other = one("x") ^ times(1-i,one(H))
        # D beta_i = b_i beta_i, D alpha_i = alpha_i d_i.
        bi = times(1-i,one(E,1))
        bj = times(i,one(E,1))
        di = times(g,one("")) ^ times(i,one(T,0,1))
        assert_zero(deriv(l)^prod(bi,l)^prod(l,di))
        # alpha_i r = 0 and r beta_(1-i)=0.  Test their derivatives
        # by the injective multiplication with beta_i and alpha_(1-i).
        assert_zero(prod(l,deriv(r)^prod(di,r)))
        assert_zero(prod(deriv(r)^prod(r,bj),other))
        count += 3
    return count

if __name__=="__main__":
    print({w:check(w) for w in range(1,10)})
