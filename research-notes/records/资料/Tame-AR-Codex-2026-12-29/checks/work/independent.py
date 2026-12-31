"""Independent exact checks for the two families. Python 3.9+, no dependencies.

H = handle insertion in the original note, A = three-face insertion,
B = insertion with one f-fixed loop.  All arithmetic uses ordinary integers.
Run with assertions enabled. The Smith routine uses sparse rows and Bezout pairs.
"""
from collections import Counter
from itertools import product
from math import gcd


def sew(word):
    """Substitute whole segments in previous g cycles, independently of bar*f."""
    faces = [tuple(x) for x in ('xyz', 'xyw', 'pqw', 'pqz')]
    cycles = [[(0,0),(1,1),(2,2),(3,0),(2,1),(1,2)],
              [(0,1),(3,2),(2,0),(3,1),(0,2),(1,0)]]
    for step, letter in enumerate(word):
        p, q, z = faces.pop()
        j = len(faces)
        a, b, c, u, v, t = range(6*step, 6*step+6)
        if letter == 'H':
            # Local c is the letter ell in the original substitution.
            faces += [(p,q,u),(u,z,v),(v,a,c),(c,b,t),(t,a,b)]
            routes = ('00', '01 10', '11 20 41 31 40 21 30 42 32 22 12 02')
        elif letter == 'A':
            faces += [(p,a,b),(q,c,a),(z,b,c)]
            routes = ('00 12', '10 22', '20 02', '01 21 11')
        else:
            assert letter == 'B'
            faces += [(a,),(p,a,b),(q,z,b)]
            routes = ('10 00 11 22', '20', '21 12')
        segments = [[(j+int(x),int(y)) for x,y in route.split()]
                    for route in routes]
        cycles = [[dart for f,i in cycle
                   for dart in (segments[i] if f == j else [(f,i)])]
                  for cycle in cycles] + segments[3:]
    return faces, cycles


def bezout(a,b):
    if b%a == 0:
        return (1 if a>0 else -1),0,abs(a)
    x,y,u,v = 1,0,0,1
    while b:
        q = a//b
        a,b = b,a-q*b
        x,y,u,v = u,v,x-q*u,y-q*v
    return (x,y,a) if a>0 else (-x,-y,-a)


def combine(r,s,x,y):
    values = {j:x*r.get(j,0)+y*s.get(j,0) for j in r.keys()|s.keys()}
    return {j:v for j,v in values.items() if v}


def introduce_pivot(a):
    """Make one entry divide the entire matrix by unimodular operations."""
    _,i,j = min((abs(v),i,j) for i,row in enumerate(a) for j,v in row.items())
    while True:
        for k,row in enumerate(a):
            if k == i or j not in row:
                continue
            p,q = a[i][j],row[j]
            x,y,g = bezout(p,q)
            a[i],a[k] = combine(a[i],row,x,y),combine(a[i],row,-q//g,p//g)
        if len(a[i])>1:
            for k in list(a[i]):
                if k == j:
                    continue
                p,q = a[i][j],a[i][k]
                x,y,g = bezout(p,q)
                for row in a:
                    u,v = row.pop(j,0),row.pop(k,0)
                    if x*u+y*v:
                        row[j] = x*u+y*v
                    if p*v-q*u:
                        row[k] = (p*v-q*u)//g
            if any(j in row and k!=i for k,row in enumerate(a)):
                continue
        offender = next((row for row in a if any(v%a[i][j] for v in row.values())),None)
        if offender is None:
            return i,j
        a[i] = combine(a[i],offender,1,1)


def certified_smith(rows):
    """Sparse integer pivot certificate, only pivots dividing every entry.

    A pivot of absolute value gcd(all entries) can be split off by integral
    shear transformations. Only the residual rectangle needs to be stored.
    """
    a = [{j:x for j,x in enumerate(row) if x} for row in rows]
    diag = []
    while a:
        h = gcd(*(x for row in a for x in row.values()))
        if not h:
            diag += [0] * len(a)
            break
        candidates = [(len(row), i,j) for i,row in enumerate(a)
                      for j,x in row.items() if abs(x) == h]
        if candidates:
            _,i,j = min(candidates)
        else:
            i,j = introduce_pivot(a)
        assert abs(a[i][j]) == h
        pivot = a.pop(i)
        for row in a:
            if j not in row:
                continue
            mult = row[j] // pivot[j]
            for col,x in pivot.items():
                z = row.get(col,0) - mult*x
                if z:
                    row[col] = z
                else:
                    row.pop(col,None)
            assert j not in row
        diag.append(h)
    assert all(not b or (a and b%a == 0) for a,b in zip(diag,diag[1:]))
    return diag


def verify(word):
    assert word
    F, G = sew(word)
    src = {(i,k):v for i,T in enumerate(F) for k,v in enumerate(T)}
    f = {(i,k):(i,(k+1)%len(F[i])) for i,k in src}
    g = {x:y for O in G for x,y in zip(O,O[1:]+O[:1])}
    assert Counter(x for O in G for x in O) == Counter(src.keys())
    assert all(src[f[x]] == src[g[x]] and f[x] != g[x] for x in src)
    assert set(Counter(src.values()).values()) == {2}
    assert all(len(set(T)) == len(T) and len(T) in (1,3) for T in F)
    assert all(len(O) >= 3 for O in G)
    V = list(dict.fromkeys(src.values()))
    n,d = len(V),len(G)
    h,a,b = [word.count(letter) for letter in 'HAB']
    assert (n,d) == (6+6*h+3*a+2*b, 2+a)
    Q = Counter((src[x],src[f[x]]) for x in src)
    assert (Q['x','x'],Q['x','y'],Q['y','x'],Q['y','y']) == (0,2,0,0)
    connected = {'x'}
    for _ in range(n):
        connected |= {v for u,v in Q if u in connected}
    assert connected == set(V)
    N = [Counter(src[x] for x in O) for O in G]
    assert N[0]['w'] == 2
    C = [[sum(O[u]*O[v] for O in N) for v in V] for u in V]
    L = [[Q[u,v]-Q[v,u] for v in V] for u in V]
    assert all(sum(row[i]*N[j][u] for i,u in enumerate(V)) == 0
               for j in range(d) for row in L)
    cartan, euler = certified_smith(C), certified_smith(L)
    torsion = [2,2] if d%2 == 0 else [1,4]
    assert cartan == [1]*(d-2)+torsion+[0]*(n-d)
    rho = 2+4*h+2*(a+b)
    assert euler == [1]*rho + [2]*(n-d-rho) + [0]*d
    return n, [len(O) for O in G], dict(Counter(cartan)), dict(Counter(euler))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run this program without -O')
    for r in range(1,6):
        for j in range(r+1):
            print('original',r,j,verify('H'*(2*(r-j))+'A'*(6*j)))
    total = 0
    for m in range(1,9):
        for letters in product('AB', repeat=m):
            word = ''.join(letters)
            stats = verify(word)
            if word in ('AA','BB','A'*8,'B'*8):
                print('border',word,stats)
            total += 1
    print('Verified all 20 original test cases and',total,'border words.')
