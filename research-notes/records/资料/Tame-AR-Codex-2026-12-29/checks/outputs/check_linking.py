"""Exact finite checks of linking and the four-periodic sequence quotient.

Usage: python check_linking.py (keep independent.py in this directory).
No external dependencies. Matrices are built directly from the f-faces,
without using independent.py's g-routes or the D_d formula for the answers.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm
from independent import sew, certified_smith


def matrices(word):
    faces, _ = sew(word)
    arrows = [(v, face[(i+1) % len(face)])
              for face in faces for i, v in enumerate(face)]
    nxt = []
    j = 0
    for face in faces:
        nxt.extend(j + (i+1) % len(face) for i in range(len(face)))
        j += len(face)
    outgoing = {}
    for i, (v, _) in enumerate(arrows):
        outgoing.setdefault(v, []).append(i)
    g = []
    for i, (_, w) in enumerate(arrows):
        a, b = outgoing[w]
        assert nxt[i] in (a, b)
        g.append(a if nxt[i] == b else b)
    C = []
    for v, pair in outgoing.items():
        row = Counter()
        for a in pair:
            b = a
            while True:
                row[arrows[b][1]] += 1
                b = g[b]
                if b == a:
                    break
        C.append([row[u] for u in outgoing])
    Q = Counter(arrows)
    L = [[Q[w,v]-Q[v,w] for w in outgoing] for v in outgoing]
    assert C == [list(row) for row in zip(*C)]
    return C, L


def split_kernel(C):
    """Unimodular column operations producing C*U=[basis of im C | 0]."""
    n = len(C)
    # Work on the columns as individual vectors, tracking the lifts.
    rows = [list(C[i])+[int(i == j) for j in range(n)] for i in range(n)]
    r = 0
    for i in range(n):
        while True:
            ix = [k for k in range(r,n) if rows[k][i]]
            if not ix:
                break
            j = min(ix, key=lambda k: abs(rows[k][i]))
            rows[r],rows[j] = rows[j],rows[r]
            if len(ix)==1:
                r += 1
                break
            for k in range(r+1,n):
                a = rows[k][i] // rows[r][i]
                rows[k] = [x-a*y for x,y in zip(rows[k], rows[r])]
    assert not any(any(row[:n]) for row in rows[r:])
    return [[sum(a*b for a,b in zip(x[n:], y[:n])) for y in rows[:r]]
            for x in rows[:r]]


def inverse(M):
    n = len(M)
    A = [[F(x) for x in row]+[F(i==j) for j in range(n)]
         for i,row in enumerate(M)]
    for i in range(n):
        j=next(j for j in range(i,n) if A[j][i])
        A[i],A[j]=A[j],A[i]
        A[i]=[x/A[i][i] for x in A[i]]
        for j in range(n):
            if i!=j:
                A[j]=[x-A[j][i]*y for x,y in zip(A[j], A[i])]
    return [row[n:] for row in A]


def self_pairings(C):
    """List all classes of L*/L by BFS in Q^r/Z^r. Return order and norm mod 1."""
    M = split_kernel(C)
    n = len(M)
    dual = inverse(M)
    zero = (F(0),)*n
    seen = {zero}
    queue = [zero]
    for x in queue:
        for y in dual:
            z = tuple((a+b)%1 for a,b in zip(x,y))
            if z not in seen:
                seen.add(z)
                queue.append(z)
    return sorted((lcm(*(t.denominator for t in x)),
                   sum(x[i]*x[j]*M[i][j] for i in range(n) for j in range(n)) % 1)
                  for x in seen)


def check():
    for p in range(1,19):
        R = [[int(i==j)+int(i==(j+1)%p) for j in range(p)] for i in range(p)]
        assert certified_smith(R) == [1]*(p-1)+[0 if p%2==0 else 2]
    print('Smith(1 + cyclic shift), periods 1..18: passed')
    for m in range(1,9):
        for parts in product('AB', repeat=m):
            w = ''.join(parts)
            C,L = matrices(w)
            pairs = self_pairings(C)
            d = 2+w.count('A')
            assert len(C)-len(split_kernel(C)) == 4+2*m
            assert certified_smith(L)==[1]*(2+2*m)+[2,2]+[0]*d
            assert pairs == sorted([(1,F(0)), (2,F(0))]+
                                   [(4 if d%2 else 2, F(d,4)%1)]*2)
            if w in ('AA','BB','AAAA','BBBB','AAAAAAAA','BBBBBBBB','A','B'):
                print(w, 'n =',len(C),'  (order, self-linking) =',
                      ', '.join(f'({a}, {b})' for a,b in pairs))
    print('Direct Cartan checks on 510 words: passed')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    check()
