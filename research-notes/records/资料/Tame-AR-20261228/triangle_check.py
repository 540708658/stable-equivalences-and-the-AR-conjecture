"""Finite check for note 26. Python 3.8+, no extra packages.
Q and C have source (projective top) as row. Index the old vertices by 0,1,2.
All calculations use integers. A witness for each unique matching is returned.
"""
from itertools import product, permutations, combinations
from collections import Counter


def zero(n, m):
    return [[0]*m for _ in range(n)]


def smith(A):
    # Unimodular row/column operations. The trailing block is always square.
    M = [r[:] for r in A]
    diag = []
    while M:
        pos = min(((abs(v), i, j) for i, r in enumerate(M)
                   for j, v in enumerate(r) if v), default=None)
        if pos is None:
            return diag + [0]*len(M)
        _, i, j = pos
        M[0], M[i] = M[i], M[0]
        for row in M:
            row[0], row[j] = row[j], row[0]
        a = M[0][0]
        for k in range(1, len(M)):
            q = M[k][0]//a
            M[k] = [v-q*z for v, z in zip(M[k], M[0])]
            if M[k][0]:
                break
            q = M[0][k]//a
            for row in M:
                row[k] -= q*row[0]
            if M[0][k]:
                break
        else:
            r = next((row for row in M[1:] if any(v % a for v in row)), None)
            if r is None:
                diag.append(abs(a))
                M = [row[1:] for row in M[1:]]
            else:
                M[0] = [x+y for x, y in zip(M[0], r)]
    return diag


def rank2(A):
    pivots = {}
    for row in A:
        a = sum((x % 2) << i for i, x in enumerate(row))
        while a:
            j = a.bit_length()
            if j not in pivots:
                pivots[j] = a
                break
            a ^= pivots[j]
    return len(pivots)


def unique_matching(A, size):
    indices = range(len(A))
    for I in combinations(indices, size):
        for J in combinations(indices, size):
            if sum(all(A[i][j] % 2 for i, j in zip(I, K))
                   for K in permutations(J)) == 1:
                return I, J
    raise ValueError('No unique matching')


def test(r, m, n, d, e):
    # m,n count leaves of type A_0. Swap flags are d,e.
    assert (not d or m != 1) and (not e or n != 1)
    Q, C = zero(9, 9), zero(9, 9)
    pi = list(range(9))
    old, ext, allv = range(3), range(3, 9), range(9)
    H, top, soc = zero(9, 9), zero(9, 3), zero(9, 3)
    for i, j in product(old, repeat=2):
        Q[i][j] = int(i != j)
        C[i][j] = 1+int(i == j)
    for a, step, u, swap, z in [(0, 1, m, d, 3), (r, -1, n, e, 6)]:
        b, c = (a+step) % 3, (a-step) % 3
        Q[a][b] = Q[c][a] = Q[c][b] = 0
        if swap:
            pi[z+1], pi[z+2] = z+2, z+1
        Q[c][z] = Q[z][b] = 1
        top[z][a] = top[z][b] = soc[z][c] = soc[z][a] = 1
        for h in range(2):
            i = z+1+h
            if h < u:
                Q[a][i] = Q[i][z] = H[i][z] = 1
                top[i][b] = soc[i][a] = 1
            else:
                Q[z][i] = Q[i][a] = H[z][i] = 1
                top[i][a] = soc[i][c] = 1
        if u == 2:
            Q[z][a] = 1
        if u == 0:
            Q[a][z] = 1
        if u == 1:
            H[z+1][z+2] = 1
    for i in ext:
        H[i][i] = 1
        for j in old:
            C[i][j] = C[j][i] = top[i][j]+soc[i][j]
    for i, j in product(ext, repeat=2):
        # The type of i is B_0 or C_0 and that of j is A_0 or B_0.
        u = int(i//3 == j//3 and H[3*(i//3)][i] and H[j][3*(j//3)])
        p = sum(x*y for x, y in zip(top[i], soc[j]))-u
        assert p >= 0
        C[i][pi[j]] = H[i][pi[j]]+H[j][i]+p
    for i, j in product(allv, repeat=2):
        assert Q[i][j]+Q[j][i] <= 1
        assert Q[i][j] == Q[pi[i]][j] == Q[i][pi[j]]
        assert C[i][j] == C[j][pi[i]]
        assert C[i][j]-C[pi[i]][j] == sum(
            (Q[i][k]-Q[k][pi[i]])*C[k][j] for k in allv)
    reps = [i for i in allv if i <= pi[i]]
    fixed = [i for i in reps if i == pi[i]]
    G = [[sum(C[i][k] for k in {j, pi[j]}) for j in reps] for i in reps]
    L = [[sum(Q[k][i]-Q[i][k] for k in {j, pi[j]}) for j in reps] for i in reps]
    C0 = [[C[i][j] for j in fixed] for i in fixed]
    c = d+e
    rho, diag, dim = rank2(L), smith(G), len(fixed)-rank2(C0)
    assert rho == 5-c
    assert diag == [1]*(4-c)+[2]+[0]*4
    assert dim == 5-c+int(c == 1)
    return (c, rho, tuple(diag), dim), unique_matching(L, rho)


if __name__ == '__main__':
    count = Counter()
    for r, m, n in product(range(3), repeat=3):
        for d, e in [(1, 1), (1, 0), (0, 1)]:
            if (d and m == 1) or (e and n == 1):
                continue
            check, witness = test(r, m, n, d, e)
            count[check] += 1
    assert sum(count.values()) == 48
    for result in sorted(count):
        print(result, 'cases', count[result])
