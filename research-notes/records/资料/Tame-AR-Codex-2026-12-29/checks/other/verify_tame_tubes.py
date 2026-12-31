"""Check the triangulations and Cartan matrices in StAR-tame-2026-12-27.md.

Run with Python 3. No third-party dependencies. The tube argument is a proof
in the note, not a finite computation.
"""
from collections import Counter


def faces(r, j):
    triangles = [tuple(s) for s in ("xyz", "xyw", "pqw", "pqz")]
    fresh = iter(range(12 * r + 6 * j))
    for _ in range(2 * (r - j)):
        p, q, z = triangles.pop()
        u, v, a, l, b, t = [next(fresh) for _ in range(6)]
        triangles.extend([(p, q, u), (u, z, v), (v, a, l), (l, b, t), (t, a, b)])
    for _ in range(6 * j):
        p, q, z = triangles.pop()
        a, b, c = [next(fresh) for _ in range(3)]
        triangles.extend([(p, a, b), (q, c, a), (z, b, c)])
    return triangles


def smith(matrix):
    """Integral elementary row/column operations, including zero factors."""
    a = [row.copy() for row in matrix]
    n = len(a)
    for h in range(n):
        indices = range(h, n)
        entries = [(abs(a[i][j]), i, j) for i in indices for j in indices if a[i][j]]
        if not entries:
            break
        _, i, j = min(entries)
        a[h], a[i] = a[i], a[h]
        for row in a:
            row[h], row[j] = row[j], row[h]
        while True:
            if a[h][h] < 0:
                a[h] = [-x for x in a[h]]
            pivot = a[h][h]
            i = next((i for i in range(h + 1, n) if a[i][h]), None)
            if i is not None:
                q = a[i][h] // pivot
                a[i] = [x - q*y for x, y in zip(a[i], a[h])]
                if a[i][h]:
                    a[h], a[i] = a[i], a[h]
                continue
            j = next((j for j in range(h + 1, n) if a[h][j]), None)
            if j is not None:
                q = a[h][j] // pivot
                for row in a:
                    row[j] -= q * row[h]
                if a[h][j]:
                    for row in a:
                        row[j], row[h] = row[h], row[j]
                continue
            bad = next((i for i in indices for j in indices if a[i][j] % pivot), None)
            if bad is None:
                break
            a[h] = [x + y for x, y in zip(a[h], a[bad])]
    assert all(i == j or not a[i][j] for i in range(n) for j in range(n))
    return [a[i][i] for i in range(n)]


def mod_two_rank(rows):
    basis = {}
    for row in rows:
        v = sum((a % 2) << i for i, a in enumerate(row))
        while v:
            p = v.bit_length() - 1
            if p not in basis:
                basis[p] = v
                break
            v ^= basis[p]
    return len(basis)


def check(r, j):
    tri = faces(r, j)
    src = [x for t in tri for x in t]
    vertices = list(dict.fromkeys(src))
    assert set(Counter(src).values()) == {2}
    assert all(len(set(t)) == 3 for t in tri)
    f = [i + 1 if i % 3 != 2 else i - 2 for i in range(len(src))]
    bar = [next(k for k in range(len(src)) if src[k] == x and k != i)
           for i, x in enumerate(src)]
    g = [bar[t] for t in f]
    xy = [(src[i], src[t]) for i, t in enumerate(f) if {src[i], src[t]} <= {"x", "y"}]
    assert xy == [("x", "y")] * 2
    orbits = []
    seen = set()
    for i in range(len(src)):
        if i in seen:
            continue
        o, k = [], i
        while k not in seen:
            seen.add(k)
            o.append(src[k])
            k = g[k]
        assert i == k and len(o) >= 3
        orbits.append(o)
    n, p = len(vertices), len(orbits)
    assert (n, p) == (6 + 12*r + 6*j, 2 + 6*j)
    arrows = Counter((src[i], src[t]) for i, t in enumerate(f))
    euler = [[arrows[y, x] - arrows[x, y] for y in vertices] for x in vertices]
    rho = mod_two_rank(euler)
    assert rho == 2 + 8*r + 4*j and 3*(rho + 2) == 2*n
    # Count path endpoints directly: empty path, two proper g-prefix
    # families and one common socle path in each projective.
    rows = []
    for x in vertices:
        count = Counter([x, x])
        for i in range(len(src)):
            if src[i] == x:
                k = g[i]
                while k != i:
                    count[src[k]] += 1
                    k = g[k]
        rows.append([count[y] for y in vertices])
    gram = [[sum(o.count(x) * o.count(y) for o in orbits) for y in vertices]
            for x in vertices]
    assert rows == gram
    diagonal = smith(rows)
    assert diagonal == [1]*(p-2) + [2, 2] + [0]*(4+12*r)
    return [len(o) for o in orbits], n, dict(Counter(diagonal)), rho


if __name__ == "__main__":
    for r in range(1, 6):
        for j in range(r + 1):
            lengths, n, factors, rho = check(r, j)
            print(f"r={r}, j={j}, n={n}, rho={rho}, orbit lengths={lengths}, Smith counts={factors}")
