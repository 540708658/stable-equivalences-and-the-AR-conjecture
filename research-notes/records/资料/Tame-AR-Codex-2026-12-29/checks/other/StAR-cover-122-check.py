"""T122 §4 / T368 §3. Exact verification in F4, without dependencies.
Field elements 0, 1, s, 1+s are coded by 0,1,2,3.  s*s=1+s.
Matrices use columns. Multiplication of paths is in walking order.
"""
from itertools import product

S = 2
V = range(2)
mul = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
inv = (None, 1, 3, 2)


def lin(coef, columns, dim):
    v = [0]*dim
    for x, col in zip(coef, columns, strict=True):
        if x:
            for j, y in enumerate(col):
                v[j] ^= mul[x][y]
    return tuple(v)


def rank(cols):
    pivots = {}
    for v in cols:
        a = list(v)
        for i in range(len(a)):
            if not a[i]:
                continue
            if i not in pivots:
                pivots[i] = tuple(mul[inv[a[i]]][e] for e in a)
                break
            a = [x ^ mul[a[i]][y] for x, y in zip(a, pivots[i], strict=True)]
    return len(pivots)


def unit(dim, i, c=1):
    return tuple(c if i == j else 0 for j in range(dim))


def path(i, j, length):
    if not length:
        assert i == j
        return (i,)
    return (i,) + (0,)*(length-1) + (j,)


basis = [path(i, j, l) for l in range(6) for i, j in product(V, repeat=2)
         if l in (1, 2, 3, 4) or i == j]
n = len(basis)
assert n == 20


def normal(p):
    d = len(p)-1
    i, j = p[0], p[-1]
    if d > 5 or d == 5 and i != j:
        return (0,)*n
    result = list(unit(n, basis.index(path(i, j, d))))
    if d in (2, 3) and all(p):
        result[basis.index(path(i, j, d+2))] ^= S
    return tuple(result)


M = [[normal(a+b[1:]) if a[-1] == b[0] else (0,)*n for b in basis] for a in basis]
MT = list(zip(*M))
for i, j, l in product(range(n), repeat=3):
    assert lin(M[i][j], MT[l], n) == lin(M[j][l], M[i], n)
form = [[x[-1] ^ x[-2] for x in row] for row in M]
assert rank(form) == n
assert form == [list(r) for r in zip(*form)]
print("A dimension 20, 8000 associativities, symmetric Frobenius rank 20")

# W basis w,w1,w2,u,u1,z. D chains w -> w1 -> w2 and u -> u1.
def D(v):
    return (0, v[0], v[1], 0, v[3], 0)


w, w1, w2, u, u1, z = [unit(6, i) for i in range(6)]


def plus(a, b):
    return tuple(x ^ y for x, y in zip(a, b, strict=True))


def p(i, v):
    return (v[0], v[1], v[2] ^ (mul[S][v[5]] if i else 0), v[3], v[4])


def place(i, v7):
    return (0,)*(7*i) + v7 + (0,)*(7*(1-i))


heads = ((w, u), (plus(w, z), plus(w, u)))


def F(i, v7):
    return plus(lin(v7[:2], heads[i], 6), D(v7[2:] + (0,)))


def act(vec, path_word):
    i = path_word[0]
    v = vec[7*i:7*i+7]
    for j in path_word[1:]:
        v = (0, 0) + p(j, F(i, v))
        i = j
    return place(i, v)


Y = [unit(14, i) for i in range(14)]
for v in Y:
    imgs = [act(v, a) for a in basis]
    for i, j in product(range(n), repeat=2):
        assert act(imgs[i], basis[j]) == lin(M[i][j], imgs, 14)
print("Y dimension 14, 5600 right module equations")

# Maps H_i -> Y on standard positive true prefixes. Socle is killed.
def heart_img(a):
    l, i, j = len(a)-1, a[0], a[-1]
    if l in (0, 5):
        return (0,)*14
    if l == 1:
        return place(j, ((1, 0) if i else ((1, 1) if j == 0 else (0, 1))) + (0,)*5)
    v = w if i else plus(w, u)
    for _ in range(l-2):
        v = D(v)
    return place(j, (0, 0) + p(j, v))


imgs = [heart_img(a) for a in basis]
for i, a in enumerate(basis):
    if len(a) in (1, 6):
        continue
    for j, b in enumerate(basis):
        assert act(imgs[i], b) == lin(M[i][j], imgs, 14)
assert rank(imgs) == 14
print("H_0 + H_1 -> Y rank 14, 320 module map equations")

# The disputed retraction. chi(z)=0 and chi(z-s w2)=-scale.
K1 = plus(z, unit(6, 2, S))
assert p(1, K1) == (0,)*5


def retract(scale, v):
    def chi(a):
        return mul[mul[inv[S]][scale]][a[2]]
    return (chi(D(D(v))), chi(D(v)), chi(v), 0, 0, v[5])


old = inv[S]
new = S
assert retract(old, w) == unit(6, 0, S)  # s^(-2) = s
assert retract(old, K1) != K1
assert p(1, retract(old, K1)) != (0,)*5
for i in range(6):
    v = unit(6, i)
    a = retract(new, v)
    assert a == (v if i in (0, 1, 2, 5) else (0,)*6)
    assert retract(new, a) == a
    assert D(a) == retract(new, D(v))
assert retract(new, K1) == K1 and retract(new, z) == z
print("old: w -> s*w and K1 not preserved; corrected: projection, both kernels preserved")

