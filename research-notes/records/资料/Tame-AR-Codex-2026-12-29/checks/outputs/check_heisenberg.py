"""Exact certificates for the group degrees used in 20-heisenberg.md.
Python 3.9+, no external packages.  Arrows indexed by face and slot, starting at 0.
"""
from collections import Counter
from itertools import product
from independent import sew


def group_mul(x, y, kappa):
    a, b, c = x
    u, v, w = y
    return a + u, b + v, c + w + kappa * a * v


def degree(loop, wt, kappa):
    p = (0, 0, 0)
    for e in loop:
        p = group_mul(p, wt[e], kappa)
    return p


def flow(faces, cycles, charge):
    # Solve f-row sums and g-row sums by deleting the leaves of a spanning tree.
    t = len(faces)
    parent = list(range(t + len(cycles)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    tree, answer = {}, {}
    for j, orbit in enumerate(cycles):
        for e in orbit:
            i, k = e[0], t + j
            x, y = root(i), root(k)
            if x != y:
                parent[x] = y
                tree[e] = i, k
            else:
                answer[e] = 0
    assert len(tree) == len(parent) - 1
    while tree:
        counts = Counter(i for pair in tree.values() for i in pair)
        e = next(e for e,(i,j) in tree.items() if 1 in (counts[i],counts[j]))
        i, j = tree.pop(e)
        if counts[j] == 1:
            i, j = j, i
        answer[e] = charge[i]
        charge[j] -= answer[e]
        charge[i] = 0
    assert not any(charge)
    return answer


def certificate(word, verbose=False):
    faces, G = sew(word)
    F = [[(i,j) for j in range(len(face))] for i, face in enumerate(faces)]
    b = sum(len(c)==1 for c in F)
    d = 3 if b else 1
    kappa = d * (len(F)-b-len(G)) + (b*d)//3
    u = {(2,1):1, (2,2):-1}
    v = {(1,0):1, (1,2):-1, (2,0):-1, (2,2):1}
    uv = {e:(u.get(e,0), v.get(e,0), 0) for f in F for e in f}
    base = [degree(c,uv,1) for c in F+G]
    assert all(g==(0,0,int(i==2)) for i,g in enumerate(base))
    charge = [d if len(c)==3 else d//3 for c in F]+[d]*len(G)
    charge[2] -= kappa
    w = flow(faces,G,charge)
    wt = {e:(x,y,w[e]) for e,(x,y,_) in uv.items()}
    target = (0,0,d)
    f = {x:y for c in F for x,y in zip(c,c[1:]+c[:1])}
    g = {x:y for c in G for x,y in zip(c,c[1:]+c[:1])}
    src = {(i,j):a for i,c in enumerate(faces) for j,a in enumerate(c)}
    bar = {f[e]:g[e] for e in f}
    assert Counter(src.values()) == {x:2 for x in set(src.values())}
    for e in f:
        assert e!=bar[e] and src[e]==src[bar[e]]
        triangle = [e,f[e],f[f[e]]]
        assert degree(triangle,wt,kappa)==target
        path = [bar[e]]
        while g[path[-1]] != path[0]:
            path.append(g[path[-1]])
        assert path[-1] == triangle[-1]
        assert degree(path,wt,kappa)==target
        assert degree(path[:-1],wt,kappa)==degree(triangle[:2],wt,kappa)
    if verbose:
        print(word or 'base', 'd =',d,'kappa =',kappa,'w =',
              [tuple(w[e] for e in fcycle) for fcycle in F])
    return d, kappa


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    for word in ['AA','BB','HH','AAAAAA']:
        certificate(word,True)
    cnt = 0
    for length in range(8):
        for word in product('HAB',repeat=length):
            certificate(''.join(word))
            cnt += 1
    for r in range(1,6):
        for j in range(r+1):
            certificate('H'*(2*(r-j))+'A'*(6*j))
    print("Verified",cnt,"words and 20 original examples.")
