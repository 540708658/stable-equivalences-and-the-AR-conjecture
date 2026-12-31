"""Independent module computation for 79-double-cycle-growth.md.
No resolution formula enters the construction of top or syzygy.
Run python -B outputs/check_double_cycle.py
"""
from math import gcd


def addmul(x, y, a, p):
    for j, b in y.items():
        h = (x.get(j, 0) + a * b) % p
        if h:
            x[j] = h
        else:
            x.pop(j, None)


def act(x, matrix, p):
    y = {}
    for j, b in x.items():
        addmul(y, matrix[j], b, p)
    return y


def insert(pivots, v, rel, p):
    """Keep the identity v = image(rel) during reduction."""
    v = v.copy()
    while v:
        j = max(v)
        if j not in pivots:
            k = pow(v[j], -1, p)
            pivots[j] = ({i: a*k % p for i, a in v.items()},
                         {i: a*k % p for i, a in rel.items()})
            return True
        b, lift = pivots[j]
        a = -v[j]
        addmul(v, b, a, p)
        addmul(rel, lift, a, p)
    return False


def top(M, p):
    d, X, Y = M
    piv = {}
    for v in X+Y:
        insert(piv, v, {}, p)
    return [j for j in range(len(d)) if insert(piv, {j: 1}, {}, p)]


def syzygy(n, c, M, I, p):
    d, X, Y = M
    D, A, B, phi = [], [], [], []
    for t in I:
        base = len(D)
        D += [d[t]] + [(d[t]+j) % n for j in range(1, n)]
        D += [(d[t]+j*c) % n for j in range(1, n)] + [d[t]]
        A += [{} for _ in range(2*n)]
        B += [{} for _ in range(2*n)]
        phi.append({t: 1})
        for step, mult, offset in [(X, A, 0), (Y, B, n-1)]:
            u = base
            v = {t: 1}
            for j in range(1, n):
                w = base + offset+j
                mult[u] = {w: 1}
                v = act(v, step, p)
                phi.append(v)
                u = w
            mult[u] = {base+2*n-1: 1}
            assert not act(v, step, p)  # the given module is reduced
        phi.append({})
    piv, basis, dep = {}, [], {}
    for j, y in enumerate(phi):
        assert all(d[t] == D[j] for t in y)
        rel = {j: 1}
        if not insert(piv, y, rel, p):
            assert max(rel) == j and rel[j] == 1
            assert all(D[t] == D[j] for t in rel)
            dep[j] = len(basis)
            basis.append(rel)
    assert len(piv) == len(d)
    assert len(basis) + len(d) == 2*n*len(I)

    def restrict(mult):
        out = []
        for vec in basis:
            v = act(vec, mult, p)
            z = {dep[t]: a for t, a in v.items() if t in dep}
            assert act(z, basis, p) == v
            out.append(z)
        return out

    return [D[j] for j in dep], restrict(A), restrict(B)


def check(n, c, p, steps):
    M = [0], [{}], [{}]
    terms = []
    for j in range(steps + 1):
        I = top(M, p)
        h = [0]*n
        for a in I:
            h[M[0][a]] += 1
        terms.append(h)
        if j < steps:
            M = syzygy(n, c, M, I, p)
    for j, h in enumerate(terms):
        expected = [0]*n
        for t in range(j//2+1):
            if j % 2:
                ds = [1, c]
            else:
                ds = [0, 0] if t else [0]
            for k in ds:
                expected[(t*(1+c)+k) % n] += 1
        assert expected == h, (n, c, p, j, expected, h)
    d = gcd(n, 1+c)
    u = n//d
    assert steps >= 2*u+1
    for j in range(0, steps-2*u, 2):
        row = [terms[j+2*u][t]-terms[j+2*u+1][t]-terms[j][t]+terms[j+1][t]
               for t in range(n)]
        assert row == [2*(t % d == 0) - ((t-1) % d == 0) - ((t+1) % d == 0)
                       for t in range(n)]
    return steps+1


if __name__ == "__main__":
    count = 0
    total = 0
    for n in range(3, 10):
        for c in range(1, n):
            if gcd(n, c) != 1:
                continue
            for p in [2, 3, 5]:
                total += check(n, c, p, 4*n+3)
                count += 1
    print(f"OK: {count} parameter triples, {total} terms, two-step slopes checked")

