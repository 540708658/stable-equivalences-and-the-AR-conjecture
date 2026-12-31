"""Finite noncommutative voltage checks for 39-branched-spheres.md.
Standard library, Python 3.9+. No algebra classification is used by the tests.
Matrices modulo 7 up to sign implement a finite permutation of 168 sheets.
"""
from itertools import product
from collections import Counter, defaultdict, deque
from fractions import Fraction


def normal(v):
    return min(tuple(x % 7 for x in v), tuple(-x % 7 for x in v))


unit = normal((1, 0, 0, 1))


def mul(v, w):
    a, b, c, d = v
    x, y, z, t = w
    return normal((a*x+b*z, a*y+b*t, c*x+d*z, c*y+d*t))


def inv(v):
    a, b, c, d = v
    return normal((d, -b, -c, a))


def multiply(seq):
    out = unit
    for x in seq:
        out = mul(out, x)
    return out


def group(gens):
    found, work = {unit}, [unit]
    while work:
        x = work.pop()
        for y in gens:
            z = mul(x, y)
            if z not in found:
                found.add(z)
                work.append(z)
    return sorted(found)


def order(x):
    y = unit
    for r in range(1, 169):
        y = mul(y, x)
        if y == unit:
            return r
    raise ValueError(x)


def cycles(p):
    assert set(p) == set(p.values())
    visited, result = set(), []
    for i in p:
        if i in visited:
            continue
        j, row = i, []
        while j not in visited:
            visited.add(j)
            row.append(j)
            j = p[j]
        assert i == j
        result.append(row)
    return result


def sphere():
    faces = []
    for x, y, z in product((1, -1), repeat=3):
        u = [('x', x), ('y', y), ('z', z)]
        if x*y*z < 0:
            u.reverse()
        faces.append([tuple(sorted((u[i], u[(i+1) % 3]))) for i in range(3)])
    labels = sorted({edge for row in faces for edge in row})
    rows = [[labels.index(edge) for edge in face] for face in faces]
    alpha = {3*i+j: t for i, row in enumerate(rows) for j, t in enumerate(row)}
    f = {a: 3*(a//3)+(a+1) % 3 for a in alpha}
    g = {a: next(b for b in alpha if b != f[a] and alpha[b] == alpha[f[a]])
         for a in alpha}
    assert len(labels) == 12 and [len(row) for row in cycles(g)] == [4]*6
    return alpha, f, g


def voltage(f, g, charges):
    # At white vertices take inverse monodromy, so incident edges are reversed.
    black, white = cycles(f), cycles(g)
    parts = black + [list(reversed(row)) for row in white]
    sign = [1]*len(black)+[-1]*len(white)
    adj = defaultdict(list)
    for v, row in enumerate(parts):
        for a in row:
            adj[a].append(v)
    tree, seen, queue = defaultdict(list), {0}, deque([0])
    while queue:
        v = queue.popleft()
        for a in parts[v]:
            w = sum(adj[a])-v
            if w not in seen:
                seen.add(w)
                tree[v].append((a, w))
                queue.append(w)
    assert len(seen) == len(parts)
    val = {a: unit for a in f}
    # Solve subtree products. At a child put the parent half-edge first.
    # Child's remaining product is the product of its assigned leaves.
    # Hence at parent, the outgoing factor is a product in reversed tree order.
    it = iter(charges+[unit]*(len(white)-len(charges)))

    def build(v, parent_edge=None):
        row = parts[v][:]
        if parent_edge is not None:
            pos = row.index(parent_edge)
            row = row[pos+1:]+row[:pos]
        sub = dict(tree[v])
        for a in row:
            if a in sub:
                build(sub[a], a)
        own = next(it) if sign[v] == -1 else unit
        tail = multiply((val[a] if sign[v] == 1 else inv(val[a])) for a in row)
        # x(parent at child) * tail = inv(own), so x(parent at parent)=tail*own
        if parent_edge is None:
            assert mul(tail, own) == unit
        else:
            prod = mul(tail, own)
            val[parent_edge] = inv(prod) if sign[v] == 1 else prod
    build(0)
    assert all(multiply(val[a] for a in row) == unit for row in black)
    got = [multiply(val[a] for a in row) for row in white]
    assert Counter(got) == Counter(charges+[unit]*(len(white)-len(charges)))
    return val, [order(z) for z in got]


def verify(name, charges, expected):
    assert multiply(charges) == unit
    sheets = group(charges)
    alpha, f, g = sphere()
    v, weights = voltage(f, g, charges)
    # Recheck every actual binomial relation in the base quiver.
    other = {a: next(b for b in f if b != a and alpha[b] == alpha[a]) for a in f}
    for i, row in enumerate(cycles(g)):
        for a in row:
            b, path = a, []
            for _ in range(4*weights[i]-1):
                path.append(v[b])
                b = g[b]
            assert mul(v[other[a]], v[f[other[a]]]) == multiply(path)
            assert mul(multiply(path), v[b]) == unit
    darts = list(product(f, sheets))
    F = {(a, s): (f[a], mul(s, v[a])) for a, s in darts}
    G = {(a, s): (g[a], mul(s, v[a])) for a, s in darts}
    covered, stack = {darts[0]}, [darts[0]]
    while stack:
        x = stack.pop()
        for y in (F[x], G[x]):
            if y not in covered:
                covered.add(y)
                stack.append(y)
    assert len(covered) == len(darts)
    faces, orbits = cycles(F), cycles(G)
    assert all(len(r) == 3 for r in faces)
    expected_orbits = Counter()
    for w in weights:
        expected_orbits[w*4] += len(sheets)//w
    assert Counter(map(len, orbits)) == expected_orbits
    genus2 = 2+len(darts)//2-len(faces)-len(orbits)
    delta = sum(1-Fraction(1, w) for w in weights)
    assert genus2 == 2+len(sheets)*(delta-2)
    assert (len(sheets), genus2) == expected
    print(name, 'sheets', len(sheets), 'vertices', len(darts)//2,
          'f-cycles', len(faces), 'g-cycles', len(orbits), 'genus', genus2//2,
          'delta', delta)


if __name__ == '__main__':
    S, T = normal((0, -1, 1, 0)), normal((1, 1, 0, 1))
    charges = [S, mul(S, T), inv(T)]
    assert [order(x) for x in charges] == [2, 3, 7]
    assert mul(charges[0], charges[1]) != mul(charges[1], charges[0])
    verify('2,3,7', charges, (168, 6))
    verify('2,2,2,2', [S]*4, (2, 2))
    verify('2,2,2,2,2,2', [S]*6, (2, 4))
    verify('2,2 (zero genus control)', [S]*2, (2, 0))
