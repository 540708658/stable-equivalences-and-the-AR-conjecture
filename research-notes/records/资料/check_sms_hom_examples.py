"""Compute stable Hom using ordinary maps to all indecomposable projectives.

All examples below have a basis in which each individual arrow acts by a
partial injection.  No trace or separated-quiver formula is used to obtain
the ranks.  Right modules, arrows ordered in the direction of action.
"""
from collections import Counter
from itertools import product


class Module:
    def __init__(self, vertices=()):
        self.vertices = list(vertices)
        self.arrows = {}

    def add(self, v):
        self.vertices.append(v)
        return len(self.vertices) - 1

    def arrow(self, name, i, j):
        a = self.arrows.setdefault(name, {})
        assert i not in a and j not in a.values()
        a[i] = j

    def step(self, i, arrow):
        return self.arrows.get(arrow, {}).get(i)


def hom_basis(x, y):
    # Solve y(a) f = f x(a) for each arrow, including zero coordinates.
    keys = [(i, j) for i, v in enumerate(x.vertices)
            for j, w in enumerate(y.vertices) if v == w]
    parent = {t: t for t in keys + [None]}

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for name in x.arrows.keys() | y.arrows.keys():
        f = x.arrows.get(name, {})
        g = y.arrows.get(name, {})
        inv_g = {j: i for i, j in g.items()}
        inv_f = {j: i for i, j in f.items()}
        # Only equations with at least one possibly nonzero term matter.
        for i, j in keys:
            if j in g:
                other = (f.get(i), g[j])
                parent[find((i, j))] = find(other if other in parent else None)
            if i in inv_f:
                other = (inv_f[i], inv_g.get(j))
                parent[find((i, j))] = find(other if other in parent else None)
    out = {}
    zero = find(None)
    for i, j in keys:
        token = find((i, j))
        if token != zero:
            out.setdefault(token, {}).setdefault(i, []).append(j)
    return list(out.values())


def composite(f, g):
    return Counter((i, k) for i, destinations in f.items()
                   for j in destinations for k in g.get(j, []))


def rank(columns, p):
    basis = {}
    for col in columns:
        a = {t: c % p for t, c in col.items() if c % p}
        while a:
            j = max(a)
            if j not in basis:
                scale = pow(a[j], -1, p)
                basis[j] = {t: c * scale % p for t, c in a.items()}
                break
            mult = a[j]
            for t, c in basis[j].items():
                z = (a.get(t, 0) - mult*c) % p
                if z:
                    a[t] = z
                else:
                    a.pop(t, None)
    return len(basis)


def stable(x, y, projectives, p):
    h = len(hom_basis(x, y))
    cols = (composite(f, g) for q in projectives
            for f, g in product(hom_basis(x, q), hom_basis(q, y)))
    r = rank(cols, p)
    assert 0 <= r <= h
    return h, r, h-r


def tensor_projective(m, b, i):
    # (u, v) labels the right path x^u y^v.
    mod = Module()
    index = {(u, v): mod.add((i+u) % m)
             for u in range(m+1) for v in range(b)}
    for (u, v), t in index.items():
        if u < m:
            mod.arrow('x', t, index[u+1, v])
        if v+1 < b:
            mod.arrow('y', t, index[u, v+1])
    return mod


def expanded(m, b, n):
    mod = Module()
    prev = None
    for deg in range(-n, 1):
        copies = b-1 if deg % 2 else 1
        for repeat in range(copies):
            layer = [mod.add(u % m) for u in range(m+1 if deg else 1)]
            for i, j in zip(layer, layer[1:]):
                mod.arrow('x', i, j)
            if prev is not None:
                if repeat:
                    for i, j in zip(prev, layer):
                        mod.arrow('y', i, j)
                else:
                    mod.arrow('y', prev[0], layer[-1])
            prev = layer
    for i in range(len(mod.vertices)):
        step = mod.step
        assert step(step(i, 'x'), 'y') == step(step(i, 'y'), 'x')
        for a, bound in [('x', m+1), ('y', b)]:
            t = i
            for _ in range(bound):
                t = step(t, a)
            assert t is None
    return mod


def check_tensor():
    count = 0
    largest = 0
    for m, b in product((2, 3, 4), (2, 3, 4, 5)):
        projs = [tensor_projective(m, b, i) for i in range(m)]
        for i, j in product(range(m), repeat=2):
            assert len(hom_basis(projs[i], projs[j])) == (1+(i == j))*b
        for n in range(1, 7):
            w = expanded(m, b, n)
            largest = max(largest, len(w.vertices))
            s = [w] + [Module([i]) for i in range(1, m)]
            for p in (2, 3, 101):
                for i, j in product(range(m), repeat=2):
                    h, r, value = stable(s[i], s[j], projs, p)
                    assert value == (i == j), (m, b, n, p, i, j, h, r)
                    count += 1
    print('tensor Hom entries', count, 'largest E(W_n) dimension', largest)


def multiserial_projectives(cycle):
    # Four vertices, short 2-cycles between 0,1 and between 2,3.
    # A further cycle has one distinct arrow per position, even at repeated
    # vertices. All paths of full cycle length are the corresponding socle.
    out = []
    for i in range(4):
        mod = Module([i, i ^ 1, i])
        mod.arrow(('b', i), 0, 1)
        mod.arrow(('b', i ^ 1), 1, 2)
        for start, src in enumerate(cycle):
            if src != i:
                continue
            t = 0
            for j in range(len(cycle)):
                index = (start+j) % len(cycle)
                v = cycle[(index+1) % len(cycle)]
                target = 2 if j+1 == len(cycle) else mod.add(v)
                mod.arrow(('c', index), t, target)
                t = target
        out.append(mod)
    return out


def pair(i):
    mod = Module([i, i ^ 1])
    mod.arrow(('b', i), 0, 1)
    return mod


def check_long_paths():
    cycle = [0, 2, 1, 2]
    projs = multiserial_projectives(cycle)
    assert sum(len(x.vertices) for x in projs) == 24
    for i, j in product(range(4), repeat=2):
        assert len(hom_basis(projs[i], projs[j])) == projs[j].vertices.count(i)
    members = [pair(i) for i in range(4)]
    x = pair(0)
    x.add(2)
    x.arrow(('c', 0), 0, 2)
    x.arrow(('c', 1), 2, 1)
    for p in (2, 3, 101):
        for i, j in product(range(4), repeat=2):
            assert stable(members[i], members[j], projs, p)[2] == (i == j)
        vals = [stable(x, y, projs, p) for y in members]
        assert not any(z for _, _, z in vals)
        print('long path', p, '(ordinary, through projectives, stable)', vals)


def check_hereditary():
    # Wild acyclic 1 => 2 => 3. Test the two regular dimension vectors.
    phi = ((3, 6, -4), (2, 3, -2), (0, 2, -1))

    def translate(v):
        return tuple(sum(x*y for x, y in zip(row, v)) for row in phi)

    def euler(v):
        x, y, z = v
        return x*x+y*y+z*z-2*x*y-2*y*z

    for seed, val in [((0, 1, 0), 1), ((1, 1, 0), 0)]:
        seen = {seed}
        for rev in (False, True):
            v = seed
            for _ in range(100):
                v = translate(v[::-1])[::-1] if rev else translate(v)
                assert min(v) >= 0 and euler(v) == val and v not in seen
                seen.add(v)
        print('regular vector', seed, len(seen), 'distinct translates, Euler', val)


if __name__ == '__main__':
    check_hereditary()
    check_long_paths()
    check_tensor()
