"""Independent path-position check for 43-deletion-defect.md. Python 3.10+."""
from fractions import Fraction


def rank(rows, p=0):
    m = [[v % p if p else Fraction(v) for v in row] for row in rows]
    r = 0
    for j in range(len(m[0]) if m else 0):
        k = next((i for i in range(r, len(m)) if m[i][j]), None)
        if k is None:
            continue
        m[r], m[k] = m[k], m[r]
        for row in m[r + 1:]:
            if not row[j]:
                continue
            w = row[j] * pow(m[r][j], -1, p) if p else row[j] / m[r][j]
            for u in range(j, len(row)):
                row[u] -= w * m[r][u]
                if p:
                    row[u] %= p
        r += 1
    return r


def inertia(matrix):
    """Positive, negative, null multiplicities, by exact Schur complements."""
    a = [[Fraction(v) for v in row] for row in matrix]
    pos = neg = 0
    while a:
        j = next((i for i, row in enumerate(a) if row[i]), None)
        if j is None:
            edge = next(((i, k) for i, row in enumerate(a)
                         for k, v in enumerate(row) if v), None)
            if edge is None:
                break
            j, k = edge
            a[j] = [u + v for u, v in zip(a[j], a[k])]
            for row in a:
                row[j] += row[k]
        pivot = a[j][j]
        assert pivot
        pos += pivot > 0
        neg += pivot < 0
        ids = [i for i in range(len(a)) if i != j]
        a = [[a[i][l] - a[i][j] * a[j][l] / pivot
              for l in ids] for i in ids]
    return pos, neg, len(a)


def verify(n):
    d, r = (n - 1) // 2, n - 1
    # Even positions are generators, odd ones are socle positions.
    top = [[(i-r+2*x) % n for x in range(r+1)] for i in range(n)]
    soc = [[(i-r+1+2*y) % n for y in range(r)] for i in range(n)]
    P, corner = [], []
    for i in range(n):
        row, restricted = [], []
        for j in range(n):
            # An incoming socle basis position k at an intermediate projective
            # and its outgoing top position l produce the two reciprocal edges.
            cols = [(k, l, u) for k, u in enumerate(soc[i])
                    for l, v in enumerate(top[j]) if u == v]
            rows = [(x, y, u) for x, u in enumerate(top[i])
                    for y, v in enumerate(soc[j]) if u == v]
            full = [[int((x, y) in ((k, l-1), (k+1, l)))
                     for k, l, _ in cols] for x, y, _ in rows]
            small = [[v for v, col in zip(line, cols) if col[2] != 0]
                     for line, target in zip(full, rows) if target[2] != 0]
            a, b = rank(full), rank(small)
            for p in (2, 3, 101):
                assert (rank(full, p), rank(small, p)) == (a, b)
            t, s = top[i].count(0), soc[i].count(0)
            u, v = top[j].count(0), soc[j].count(0)
            H = int(min(i, j) % 2 == 1 and max(i, j) % 2 == 0)
            assert a == n-1 and b == a - t*v - s*u + H
            row.append(a)
            restricted.append(b)
        P.append(row)
        corner.append(restricted)
    error = [[v-u for v, u in zip(row, sub)] for row, sub in zip(P, corner)]
    assert inertia(P) == (1, 0, n-1)
    assert inertia(corner) == inertia(error) == (d+1, d, 0)
    print(f"n={n}, original={inertia(P)}, restricted={inertia(corner)}, "
          f"difference={inertia(error)}")


if __name__ == "__main__":
    for n in range(5, 20, 2):
        verify(n)
