"""Integer certificate for the rank-six bound. Run with Python 3.10 or later.
No files, data, or packages are required. The program keeps supersets of the
possible graphs. Tests that are not exhaustive for copositivity are one-sided.
The assertions check that even those supersets suffice.
"""
from itertools import product
from collections import Counter
from math import gcd

def indices(mask):
    while mask:
        v = mask & -mask
        yield v.bit_length() - 1
        mask -= v

def rowspace(rows):
    a = {0}
    for x in rows:
        if x not in a:
            a |= {v ^ x for v in a}
    return a

def add(g, x):
    k = len(g)
    return tuple(r | (((x >> i) & 1) << k) for i,r in enumerate(g)) + (x,)

def relabel(g):
    """Refine an ordered partition by neighbor counts and individualize.
    Each returned tuple is an actual permutation of g. Caching by this key
    can only discard an isomorphic graph. Full uniqueness is not needed.
    """
    n = len(g)
    def search(parts):
        while True:
            new = []
            for p in parts:
                if p & (p-1) == 0:
                    new.append(p)
                    continue
                groups = {}
                for i in indices(p):
                    code = tuple((g[i]&t).bit_count() for t in parts)
                    groups[code] = groups.get(code,0) | (1<<i)
                new.extend(groups[k] for k in sorted(groups))
            if len(new) == len(parts):
                break
            parts = new
        if len(parts) == n:
            vertices = [p.bit_length()-1 for p in parts]
            trans = [0]*n
            for i,v in enumerate(vertices):
                trans[v] = 1<<i
            return tuple(sum(trans[w] for w in indices(g[v])) for v in vertices)
        _,h,p = min((t.bit_count(),j,t) for j,t in enumerate(parts) if t & (t-1))
        return min(search(parts[:h]+[1<<v,p^(1<<v)]+parts[h+1:]) for v in indices(p))
    return search([(1<<n)-1])

def psd(A):
    """Exact Schur complements, with an arbitrary common positive rescaling."""
    while A:
        a,*r = A[0]
        if a < 0 or (a == 0 and any(r)):
            return False
        if a == 0:
            A = [s[1:] for s in A[1:]]
            continue
        rows = [[a*b - r[i]*r[j] for j,b in enumerate(s[1:])]
                for i,s in enumerate(A[1:])]
        d = gcd(*(t for s in rows for t in s))
        A = rows if d < 2 else [[x//d for x in s] for s in rows]
    return True

def possible_core(g):
    deg = [x.bit_count() for x in g]
    n = len(g)
    if max(deg)>7 or sum(t*t for t in deg)>16*n:
        return False
    return psd([[4*(i==j) - ((x>>j)&1) for j in range(n)] for i,x in enumerate(g)])

def cores(r):
    # A connected induced nonsingular r-vertex set exists. Start with all
    # connected graphs on r vertices, then keep the binary rank unchanged.
    gs = {(0,)}
    for u in range(1,r):
        gs = {relabel(add(g,x)) for g in gs for x in range(1,1<<u)}
    gs = {g for g in gs if len(rowspace(g)) == 2**r and possible_core(g)}
    while gs:
        yield from gs
        out = set()
        for g in gs:
            for x in rowspace(g) - set(g) - {0}:
                v = add(g,x)
                if possible_core(v):
                    out.add(relabel(v))
        gs = out

def survives(R):
    """For R=8I+2G-G^2 or a compression, only test explicit nonnegative
    vectors. A return value of False always certifies failure."""
    n = len(R)
    d = [row[i] for i,row in enumerate(R)]
    if min(d) <= 0:   # strict for one vertex or a twin group, by the proof
        return False
    for i,row in enumerate(R):
        neg = [(j,-t) for j,t in enumerate(row) if t < 0]
        if any(t*t > d[i]*d[j] for j,t in neg):
            return False
        u = sum(t*t for j,t in neg)
        if u*u > d[i]*sum(t*s*R[j][k] for j,t in neg for k,s in neg):
            return False
    for start in [range(n)]+[[i] for i in range(n)]:
        x = [0]*n
        y = [0]*n
        for i in start:
            x[i] = 12
            for j in range(n):
                y[j] += 12*R[i][j]
        for step in range(2*n):
            v = min(y)
            if v >= 0:
                break
            i = y.index(v)
            t = max(1,(-v+d[i]//2)//d[i])
            x[i] += t
            for j in range(n):
                y[j] += t*R[i][j]
            if sum(a*b for a,b in zip(x,y)) < 0:
                return False
    return True

def inflated(g):
    # Multiplicities are bounded simultaneously by t_i d_i <= 7.
    k = len(g)
    neighbors = [list(indices(x)) for x in g]
    d = [len(a) for a in neighbors]
    order = sorted(range(k),key=lambda i:-d[i])
    t = [1]*k
    def visit(pos):
        if pos == k:
            if any(b==1 and a%2 for a,b in zip(t,d)):
                return
            if sum(a*b for a,b in zip(t,d)) > 4*sum(t):
                return
            R = [[0]*k for _ in g]
            for i in range(k):
                R[i][i] = t[i]*(8-t[i]*d[i])
                for j in range(i):
                    v = 2*((g[i]>>j)&1)-sum(t[u] for u in indices(g[i]&g[j]))
                    if v < 0 and v*v*t[i]*t[j] > (8-t[i]*d[i])*(8-t[j]*d[j]):
                        return
                    R[i][j] = R[j][i] = v*t[i]*t[j]
            if survives(R):
                yield tuple(t),tuple(d)
            return
        i = order[pos]
        cap = min([7//d[i]] + [1+7//t[j]-d[j] for j in neighbors[i]])
        for a in range(1,cap+1):
            t[i] = a
            for j in neighbors[i]:
                d[j] += a-1
            yield from visit(pos+1)
            for j in neighbors[i]:
                d[j] -= a-1
        t[i] = 1
    yield from visit(0)

def check(odd, pairs, leaves):
    n = len(odd)
    m = n+len(leaves)
    if sum(x.bit_count() for x in odd)+4*(len(pairs)+len(leaves)) > 4*m:
        return False
    G = [[0]*m for _ in range(m)]
    for i,x in enumerate(odd):
        for j in indices(x):
            G[i][j] = 1
    for i,j in pairs + tuple((v,n+j) for j,v in enumerate(leaves)):
        assert i!=j and not G[i][j]
        G[i][j] = G[j][i] = 2
    R = [[0]*m for _ in range(m)]
    D = [8-sum(t*t for t in row) for row in G]
    for i,row in enumerate(G):
        J = [u for u,t in enumerate(row) if t]
        R[i][i] = D[i]
        for j in range(i):
            v = 2*row[j]-sum(row[u]*G[j][u] for u in J)
            if v<0 and v*v>D[i]*D[j]:
                return False
            R[i][j]=R[j][i]=v
    return survives(R) and psd([[4*(i==j)-t for j,t in enumerate(row)]
                                for i,row in enumerate(G)])

def component_cases(r, floor, excess=2):
    core_count = Counter()
    cases = Counter()
    kept = []
    for g in cores(r):
        k = len(g)
        core_count[k] += 1
        for t,d in inflated(g):
            n = sum(t)
            caps = [a if b in (2,3) else 0 for a,b in zip(t,d)]
            if n+sum(caps) < floor:
                continue
            first = [sum(t[:i]) for i in range(k)]
            block = [((1<<a)-1)<<u for a,u in zip(t,first)]
            odd = tuple(row for i,x in enumerate(g)
                        for row in [sum(block[j] for j in indices(x))]*t[i])
            pairs = tuple((j,j+1) for i,a in enumerate(t) if d[i]==1
                          for j in range(first[i],first[i]+a,2))
            deleted = sum((1<<i)+(1<<j) for i,j in pairs)
            reduced = [x & ~deleted for i,x in enumerate(odd) if not (deleted>>i & 1)]
            if 2*len(pairs) + len(rowspace(reduced)).bit_length()-1 > r+excess:
                continue
            # Within every group of equal odd rows with d>=2 it suffices to
            # choose the number of external links. Other even edges are omitted.
            for z in product(*(range(c+1) for c in caps)):
                if n+sum(z) < floor:
                    continue
                leaves = tuple(j for i,a in enumerate(z) for j in range(first[i],first[i]+a))
                cases['tested'] += 1
                if check(odd,pairs,leaves):
                    cases['retained'] += 1
                    kept.append((odd,pairs,leaves))
    print('rank',r,'core counts',sorted(core_count.items()),'cases',dict(cases),flush=True)
    print('budgets',sorted(Counter(len(a)+len(z) for a,b,z in kept).items()),flush=True)
    return kept

def join6(kept):
    # If three rank-two components reach order 14, all budgets are six.
    # Join a terminal component to the central one by one weight-two edge.
    nchecked = 0
    for a,b,z in kept:
        if len(a)+len(z)!=6:
            continue
        for c,d,w in kept:
            if len(c)+len(w)!=6 or len(w)<2:
                continue
            n = len(a)
            odd = a+tuple(t<<n for t in c)
            for i in z:
                for j in w:
                    links = b+tuple((u+n,v+n) for u,v in d)+((i,n+j),)
                    ends = tuple(v for v in z if v!=i)+tuple(n+v for v in w if v!=j)
                    nchecked += 1
                    if check(odd,links,ends):
                        raise AssertionError((odd,links,ends))
    print('terminal/central joins',nchecked,'retained',0,flush=True)
    assert nchecked>0

def main():
    k2 = component_cases(2,6)
    assert k2 and all(len(a)+len(z)==6 for a,b,z in k2)
    join6(k2)
    assert not component_cases(4,10)
    assert not component_cases(6,14)
    print('Verified order <= 13.')
    # Larger excess for the eight-face family. Each budget-seven
    # rank-two component has no exterior edges, hence cannot be joined.
    k2 = component_cases(2,6,4)
    assert all(len(a)+len(z)<=7 and (not z or len(a)+len(z)<=6)
               for a,x,z in k2)
    k4 = component_cases(4,10,4)
    assert all(len(a)+len(z)<=10 for a,x,z in k4)
    k6 = component_cases(6,14,4)
    assert all(len(a)+len(z)<=15 for a,x,z in k6)
    print('Verified order <= 15 for binary rank 6, rational rank <= 10.')

if __name__=='__main__':
    main()

