"""Top-growth verification for 82-string-growth.md.
Run python -B outputs/check_string_growth.py
Each step builds the projective cover over a prime field, takes its kernel
and restricts both arrow actions.  The string rule is used only for comparison.
"""
from itertools import product, permutations
from collections import Counter
from check_double_cycle import addmul, act, insert, top


def cycle(order):
    p = [0]*len(order)
    for x, y in zip(order, order[1:]+order[:1]):
        p[x] = y
    return tuple(p)


def syzygy(M, perm, L, scalars, prime):
    d = M[0]
    D, X, Y, images = [], [], [], []
    for gen in top(M, prime):
        u = len(D)
        end = u+sum(L)-1
        D.append(d[gen])
        images.append({gen: 1})
        for j, B in enumerate((X, Y)):
            X.extend({} for _ in range(L[j]))
            Y.extend({} for _ in range(L[j]))
            loc = u
            v = {gen: 1}
            for i in range(1, L[j]):
                target = len(D)
                D.append(perm[j][D[loc]])
                v = act(v, M[j+1], prime)
                B[loc] = {target: 1}
                loc = target
                images.append(v)
            assert not act(v, M[j+1], prime)
            B[loc] = {end: scalars[d[gen]] if j == 0 else 1}
        D.append(d[gen])
        images.append({})
    piv, K, dep = {}, [], {}
    for j, v in enumerate(images):
        assert all(d[i] == D[j] for i in v)
        rel = {j: 1}
        if not insert(piv, v, rel, prime):
            assert rel[j] == 1
            dep[j] = len(K)
            K.append(rel)
    assert len(piv) == len(d)

    def restrict(B):
        A = []
        for w in K:
            y = act(w, B, prime)
            x = {dep[i]: c for i, c in y.items() if i in dep}
            assert act(x, K, prime) == y
            A.append(x)
        return A

    return [D[j] for j in dep], restrict(X), restrict(Y)


def module(perm, v0, b0, direction, lengths):
    d = [v0]
    A = ([{}], [{}])
    sign = direction
    b = b0
    for a in lengths:
        for _ in range(a):
            s = len(d)-1
            A[0].append({})
            A[1].append({})
            if sign:
                A[b][s] = {s+1: 1}
                d.append(perm[b][d[s]])
            else:
                A[b][s+1] = {s: 1}
                d.append(perm[b].index(d[s]))
        b ^= 1
        sign ^= 1
    return (d, *A)


def check(n, perm, m, b0, direction, lengths, prime, v0):
    L = (n*m[0], n*m[1])
    A = module(perm, v0, b0, direction, lengths)
    scalars = [1+(2*i+1) % (prime-1) for i in range(n)]
    a = list(lengths)
    # Insert missing outer arms at peaks.
    if not lengths:
        a, b0 = [0, 0], 0
    else:
        if direction:
            a.insert(0, 0)
            b0 ^= 1
        if len(a) % 2:
            a.append(0)
    steps = 0
    predicted = None
    for _ in range(2*len(lengths)+8):
        t = len(top(A, prime))
        assert 2*t == len(a), (m, lengths, a, t)
        full = [a[0] == L[b0]-1, a[-1] == L[1-b0]-1]
        if predicted is None and sum(full) == 0:
            predicted = t
        if predicted is not None:
            assert t == predicted
            predicted += 1
        if len(a) == 2 and all(full):
            a = [0, 0]
        else:
            b = [L[(b0+j) % 2]-v for j, v in enumerate(a)]
            b[0] -= 1
            b[-1] -= 1
            b = b[1:] if full[0] else [0]+b
            b = b[:-1] if full[1] else b+[0]
            b0 ^= 1
            a = b
        A = syzygy(A, perm, L, scalars, prime)
        steps += 1
        if predicted is not None and steps > len(lengths)+3:
            break
    if predicted is None:
        d = Counter(A[0])
        assert len({d[j] for j in range(n)}) == 1, (lengths, d)
    return predicted is not None, steps


if __name__ == '__main__':
    counts = Counter()
    steps = 0
    for n in (3, 4, 5):
        for tail in permutations(range(1, n)):
            perm = cycle(tuple(range(n))), cycle((0,)+tail)
            for m in ((1, 1), (1, 2)):
                for b in (0, 1):
                    for t in range(5):
                        options = [sorted({1, n*m[(b+j) % 2]-1}) for j in range(t)]
                        for lengths in product(*options):
                            # All n=3,4 small words and a deterministic sample for n=5.
                            if n == 5 and (sum(k*i for k, i in enumerate(tail))
                                           + t+sum(lengths)) % 4:
                                continue
                            for direction in (0, 1):
                                prime = (2, 3, 5)[(t+sum(lengths)+direction) % 3]
                                grow, tests = check(n, perm, m, b, direction,
                                                    lengths, prime, tail[0])
                                counts[grow] += 1
                                steps += tests
    print("OK", dict(counts), "kernel computations", steps)
