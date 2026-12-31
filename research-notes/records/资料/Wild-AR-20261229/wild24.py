"""Finite positivity tests in note 24. Matrices use rows as targets.
Run with Python 3. No external packages. The input matrices here are regular.
"""
from itertools import combinations


def identity(m):
    return [[int(i == j) for j in range(m)] for i in range(m)]


def transpose(A):
    return [list(x) for x in zip(*A)]


def product(A, B):
    BT = transpose(B)
    return [[sum(x*y for x,y in zip(u,v)) for v in BT] for u in A]


def difference(A, B):
    return [[x-y for x,y in zip(u,v)] for u,v in zip(A,B)]


def full_test(M, pi=None, steps=50, all_corners=True):
    m = len(M)
    pi = pi or list(range(m))
    assert sorted(pi) == list(range(m))
    assert len(set(map(sum, M))) == 1 and sum(M[0]) > 2
    assert all(M[v][u] == M[pi[u]][v] for u in range(m) for v in range(m))
    assert all(x >= 0 for row in M for x in row)
    inv = [pi.index(i) for i in range(m)]
    Dprev = [[0]*m for _ in M]
    D = identity(m)
    history = []
    for h in range(steps):
        Dnext = difference(product(M, D), [Dprev[inv[i]] for i in range(m)])
        # x=e_u, r=e_w or 0, y=e_v and z=e_j or 0.
        # First minimize over v, then over j, for fixed u,w.
        best = None
        for u in range(m):
            for w in range(-1, m):
                m1 = min(Dnext[pi[v]][u] - (D[pi[v]][w] if w >= 0 else 0)
                         for v in range(m))
                m2 = max([0] + [D[j][u] - (Dprev[j][w] if w >= 0 else 0)
                                for j in range(m)])
                val = m1 - m2
                if all_corners:
                    check = min(
                        Dnext[pi[v]][u]
                        - (D[pi[v]][w] if w >= 0 else 0)
                        - (D[j][u] if j >= 0 else 0)
                        + (Dprev[j][w] if w >= 0 and j >= 0 else 0)
                        for v in range(m) for j in range(-1,m))
                    assert val == check
                if best is None or val < best:
                    best = val
        history.append(best)
        if best > 0:
            return history
        Dprev, D = D, Dnext
    return history


def cycle_with_loops(m):
    return [[int((v-u)%m in (0, 1, m-1)) for u in range(m)] for v in range(m)]


def complete(m):
    return [[int(v != u) for u in range(m)] for v in range(m)]


def petersen():
    A = [set(p) for p in combinations(range(5), 2)]
    return [[int(not (s & t)) for s in A] for t in A]


if __name__ == "__main__":
    for m in (4,5,6,7,8,9,10,12,15):
        out = full_test(cycle_with_loops(m))
        print("cycle with loops", m, "h", len(out)-1, "minima", out)
    for m in (4,5):
        print("complete", m, full_test(complete(m)))
    print("Petersen", full_test(petersen()))
    # M=I+P+P^2, where P is a directed permutation cycle and Pi=P^2.
    for m in (5,6,9):
        M = [[int((v-u)%m in (0,1,2)) for u in range(m)] for v in range(m)]
        print("twisted cycle", m, full_test(M, [(u+2)%m for u in range(m)]))
    # The bipartite complete graph does not pass, as expected.
    M = [[int((v<3)!=(u<3)) for u in range(6)] for v in range(6)]
    print("K3,3", full_test(M, steps=8))
