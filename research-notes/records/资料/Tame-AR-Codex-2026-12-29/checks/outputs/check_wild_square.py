"""Finite field checks of the matrix identities in 91-wild-square.md.
No external dependencies. Run python -B outputs/check_wild_square.py.
"""
from random import Random

rng = Random(410932)


def mat(n, m=None, gen=None):
    return [[0 if gen is None else gen(i, j) % char
             for j in range(n if m is None else m)] for i in range(n)]


def rand(n):
    return mat(n, gen=lambda i, j: rng.randrange(char))


def identity(n):
    return mat(n, gen=lambda i, j: int(i == j))


def add(a, b, c=1):
    return [[(x+c*y) % char for x, y in zip(ra, rb)]
            for ra, rb in zip(a, b)]


def times(c, a):
    return [[c*x % char for x in row] for row in a]


def mul(a, b):
    z = mat(len(a), len(b[0]))
    for i, row in enumerate(a):
        for j, x in enumerate(row):
            if x:
                for k, y in enumerate(b[j]):
                    z[i][k] += x*y
    return times(1, z)


def block(parts):
    return [sum(rows, []) for line in parts for rows in zip(*line)]


def eyeinv(a):
    n = len(a)
    buf = [r + s for r, s in zip(a, identity(n))]
    for j in range(n):
        i = next((i for i in range(j, n) if buf[i][j]), None)
        if i is None:
            return None
        buf[j], buf[i] = buf[i], buf[j]
        inv = pow(buf[j][j], -1, char)
        buf[j] = [(x*inv) % char for x in buf[j]]
        for k in range(n):
            if k != j and buf[k][j]:
                buf[k] = [(x-buf[k][j]*y) % char
                          for x, y in zip(buf[k], buf[j])]
    return [r[n:] for r in buf]


def invperm(f):
    return [f.index(i) for i in range(len(f))]


def differential_rank(t, r, mu, d):
    # Build both dense matrices independently on elementary entries.
    vs = range(len(t))
    w = len(d[0])
    ti, ri = invperm(t), invperm(r)
    count = w*w*len(t)
    f, dual = mat(count), mat(count)

    def index(i, a, b):
        return (i*w+a)*w+b

    for j in vs:
        for a in range(w):
            for b in range(w):
                # The variables H use transposed positions in the trace.
                z = index(j, a, b)
                for k in range(w):
                    f[z][index(t[j], a, k)] += d[j][k][b]
                    f[z][index(j, k, b)] -= mu[r[j]] * d[ri[j]][a][k]
                    dual[z][index(ti[j], a, k)] += d[ti[j]][b][k]
                    dual[z][index(j, k, b)] -= mu[r[j]] * d[ri[j]][k][a]
    assert all((f[i][j]-dual[j][i]) % char == 0
               for i in range(count) for j in range(count))
    pivots = {}
    for v in f:
        v = [x % char for x in v]
        while any(v):
            j = next(k for k, x in enumerate(v) if x)
            if j not in pivots:
                c = pow(v[j], -1, char)
                pivots[j] = [c*x % char for x in v]
                break
            v = [(x-v[j]*y) % char for x, y in zip(v, pivots[j])]
    return count-len(pivots)


def run(p, r, copies=1):
    vs = range(len(p))
    pi, ri = invperm(p), invperm(r)
    assert all(p[r[i]] == r[p[i]] for i in vs)
    s = [pi[r[i]] for i in vs]
    t = [s[r[i]] for i in vs]
    lam = [rng.randrange(1, char) for i in vs]
    mu = [lam[pi[i]] for i in vs]
    slots = [(h, j, a) for h in (2, 4) for j in range(h) for a in range(copies)]
    w = len(slots)
    d = mat(w)
    for i, (h, j, a) in enumerate(slots):
        if j+1 < h:
            d[slots.index((h, j+1, a))][i] = 1
    dd = [d for _ in vs]
    dim_e = len(p) * copies**2 * sum(min(h, l) for h in (2, 4) for l in (2, 4))
    assert differential_rank(t, r, mu, dd) == dim_e

    # A is an invertible sum of chain maps. Include nontrivial off-diagonal
    # maps and independent choices at different starting vertices.
    A = [identity(w) for i in vs]
    for start in vs:
        for h in (2, 4):
            for l in (2, 4):
                for first in range(max(0, l-h), l):
                    if h == l and first == 0:
                        continue
                    for a in range(copies):
                        for b in range(copies):
                            c = rng.randrange(char)
                            i = start
                            for pos in range(min(h, l-first)):
                                src = slots.index((h, pos, a))
                                tgt = slots.index((l, pos+first, b))
                                A[i][tgt][src] = c
                                i = t[i]
    Ai = [eyeinv(x) for x in A]
    assert all(q is not None for q in Ai)
    assert all(mul(A[t[j]], d) == mul(d, A[j]) for j in vs)
    B = [rand(w) for _ in vs]
    K = [rand(w) for _ in vs]
    Z, Zp, g = [], [], []
    z = mat(w)
    Kp = []
    for j in vs:
        right = add(add(mul(A[s[j]], K[j]), mul(B[t[j]], d)),
                    mul(d, B[j]), -mu[r[j]])
        Kp.append(mul(right, Ai[j]))
    for i in vs:
        Z.append(block([[z, d], [z, K[ri[i]]]]))
        Zp.append(block([[z, d], [z, Kp[ri[i]]]]))
        g.append(block([[A[i], z], [B[i], A[ri[i]]]]))
    N = block([[z, z], [identity(w), z]])
    # Solve for f via the first row and first column. Check all remaining
    # entries using the original 3 by 3 arrow matrices.
    f = [mat(2*w) for _ in vs]
    for i in vs:
        residual = add(mul(Zp[i], g[i]), mul(g[s[i]], Z[i]), -1)
        for a in range(2*w):
            for b in range(w):
                f[r[i]][a][w+b] = residual[a][b]
    zero = mat(2*w)
    u = identity(2*w)
    X = block([[zero, zero, zero], [u, zero, zero], [zero, u, zero]])
    def yy(i, zz):
        return block([[zero, zero, zero], [N, zero, zero],
                      [zz[i], times(mu[i], N), zero]])
    F = [block([[g[i], zero, zero], [f[i], g[pi[i]], zero],
                [rand(2*w), f[pi[i]], g[pi[pi[i]]]]]) for i in vs]
    for i in vs:
        assert eyeinv(F[i]) is not None
        assert mul(F[p[i]], X) == mul(X, F[i])
        for zz in [Z, Zp]:
            assert mul(yy(p[i], zz), X) == times(lam[i], mul(X, yy(i, zz)))
            assert mul(yy(p[r[i]], zz), yy(i, zz)) == mat(6*w)
        assert mul(F[p[r[i]]], yy(i, Z)) == mul(yy(i, Zp), F[i])
    return len(p)


if __name__ == "__main__":
    for char in (2, 3, 5, 7):
        cases = vertices = 0
        for n in (1, 2, 3, 4, 5, 6, 8):
            for sp, sr in ((1, 0), (0, 1), (1, 1), (1, 2), (2, -1)):
                vertices += run([(i+sp) % n for i in range(n)],
                                [(i+sr) % n for i in range(n)])
                cases += 1
        for h, m in ((2, 2), (2, 3), (3, 2)):
            vertices += run([(i+m) % (h*m) for i in range(h*m)],
                            [(i//m)*m+(i+1) % m for i in range(h*m)])
            cases += 1
        vertices += run([1, 0], [1, 0], copies=2)
        print(f"F_{char}: {cases+1} cases, {vertices} vertex checks passed")

