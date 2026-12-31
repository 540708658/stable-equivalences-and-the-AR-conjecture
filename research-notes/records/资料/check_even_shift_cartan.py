"""Exact checks for the even-shift reduction, sections 5 to 7.

Run with Python 3. Only the standard library is needed. All matrix
calculations use integers, including the lifts from SL_n(Z/q).
"""
from math import gcd, isqrt


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def multiply(a, b):
    cols = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) for col in cols] for row in a]


def det(a):
    """Bareiss elimination with row pivoting."""
    x = [list(row) for row in a]
    divisor = sign = 1
    n = len(x)
    for j in range(n - 1):
        b = next((i for i in range(j, n) if x[i][j]), None)
        if b is None:
            return 0
        if b != j:
            sign = -sign
            x[b], x[j] = x[j], x[b]
        for i in range(j + 1, n):
            for h in range(j + 1, n):
                num = x[i][h] * x[j][j] - x[i][j] * x[j][h]
                assert num % divisor == 0
                x[i][h] = num // divisor
            x[i][j] = 0
        divisor = x[j][j]
    return sign * x[-1][-1]


def cycle_cartan(n, length):
    return [[sum((i + r) % n == j for r in range(length))
             for j in range(n)] for i in range(n)]


def check_subdivision(n, length, q):
    c = cycle_cartan(n, length)
    size = n * q
    new_length = q * (length - 1) + 1
    labels = [(r, i) for r in range(q) for i in range(n)]
    perm = [(i + length - 1) % n for i in range(n)]
    full = [[c[i][j] - int((r < s and perm[i] == j) or (r > s and i == j))
             for s, j in labels] for r, i in labels]
    paths = cycle_cartan(size, new_length)
    order = [q * i + r for r, i in labels]
    assert full == [[paths[i][j] for j in order] for i in order]
    for i in range(n):
        for r in range(q - 1):
            assert (i * q + r + new_length) % size == perm[i] * q + r + 1
        for d in range(1, 2 * q - 1):
            assert (i * q + q - 1 + (d // 2) * new_length + d % 2) % q != q - 1
    last = identity(n)
    for i in range(n):
        for j in range(n):
            h = j
            for _ in range(q):
                last[i][h] += c[i][j] - int(i == j)
                h = perm[h]
    expected = new_length if gcd(size, new_length) == 1 else 0
    assert det(full) == det(last) == expected


def four_squares(n):
    sums = {}
    for x in range(isqrt(n) + 1):
        for y in range(isqrt(n - x * x) + 1):
            sums[x * x + y * y] = (x, y)
    return next(pair + sums[n - k] for k, pair in sums.items() if n - k in sums)


def scale_pair(q, t):
    """Lift the diagonal pair t, t^(-1) to determinant one."""
    u = pow(t, -1, q * q)
    return [[t, (t * u - 1) // q], [q, u]]


def lift_sl(a, q):
    """Reduce a small matrix modulo q using determinant-one row operations."""
    n = len(a)
    x = [[z % q for z in row] for row in a]
    inverse = identity(n)

    def change(i, j, block):
        (r, s), (t, u) = block
        assert r * u - s * t == 1
        x[i], x[j] = ([(r * a + s * b) % q for a, b in zip(x[i], x[j])],
                      [(t * a + u * b) % q for a, b in zip(x[i], x[j])])
        for row in inverse:
            a, b = row[i], row[j]
            row[i], row[j] = u * a - t * b, r * b - s * a

    for j in range(n - 1):
        for i in range(j + 1, n):
            while x[i][j]:
                z = (x[j][j] + x[i][j] - 1) // x[i][j]
                # Choose the signed remainder so that the next pivot decreases.
                change(j, i, [[0, 1], [-1, z]])
        if x[j][j] != 1:
            change(j, j + 1, scale_pair(q, pow(x[j][j], -1, q)))
        for i in range(n):
            if i != j and x[i][j]:
                change(j, i, [[1, 0], [-x[i][j], 1]])
    for i in range(n - 1):
        change(n - 1, i, [[1, 0], [-x[i][-1], 1]])
    assert x == identity(n)
    assert det(inverse) == 1
    assert all((a[i][j] - inverse[i][j]) % q == 0 for i in range(n) for j in range(n))
    return inverse


def orbit_block(q, t):
    """Produce the auxiliary integral form for one original orbit."""
    assert q % 8 == 0 and t >= 1
    d = 20 + t % 2
    a, b, c, h = four_squares(2 * q - 1)
    quaternion = [[a, -b, -c, -h], [b, a, -h, c],
                  [c, h, a, -b], [h, -c, b, a]]
    lift = identity(d)
    for i, row in enumerate(lift_sl(quaternion, q)):
        lift[i][:4] = row
    marked = [i for i in range(d) if (1 + t * lift[0][i]) % 2]
    assert len(marked) % 2 == 0
    scalings = identity(d)
    for i, j in zip(marked[::2], marked[1::2]):
        (scalings[i][i], scalings[i][j]), (scalings[j][i], scalings[j][j]) = (
            scale_pair(q, 1 + q // 2))
    lift = multiply(lift, scalings)
    # Make the last positive row nearly constant by integral column operations.
    assert lift[-1][:-2] == [0] * (d - 2) and lift[-1][-2] == q
    for row in lift:
        row[0] += q * row[-2]
        for j in range(1, d):
            row[j] += 12 * q * row[0]
        row[0] += 12 * q * q * (row[-2] - row[-3])
    assert min(lift[-1]) > 0
    factor = 10 * max(abs(x) for row in lift for x in row)
    lift[0] = [x + q * factor * y for x, y in zip(lift[0], lift[-1])]
    assert det(lift) == 1
    w = lift[0]
    signed = [[(-v if i < 4 else v) for v in row] for i, row in enumerate(lift)]
    g = multiply(list(zip(*lift)), signed)
    assert det(g) == 1
    assert all((g[i][j] - int(i == j)) % q == 0 for i in range(d) for j in range(d))
    assert all((g[i][i] - 1 - q * (1 + t * w[i])) % (2 * q) == 0 for i in range(d))
    m = [[int(i == j) + (g[i][j] - int(i == j)) // q + t * w[i] * w[j]
          for j in range(d)] for i in range(d)]
    assert all(m[i][i] >= 2 and m[i][i] % 2 == 0 for i in range(d))
    # Split the excess diagonal entries between the two families of words.
    capacity = [row[:] for row in m]
    edges = set()
    for i in range(d):
        r = (m[i][i] - 2) // 2
        for step1, step2, copies in ((1, 3, r // 2), (4, 9, (r + 1) // 2)):
            u, v = (i + step1) % d, (i + step2) % d
            capacity[i][i] -= 2 * copies
            for j, k, cost in ((i, u, 2), (i, v, 2), (u, v, 1)):
                pair = tuple(sorted((j, k)))
                assert pair not in edges
                edges.add(pair)
                capacity[j][k] -= copies * cost
                capacity[k][j] -= copies * cost
    assert all(capacity[i][i] == 2 for i in range(d))
    assert all(v >= 0 for row in capacity for v in row)
    return [1] + w, [[1] + [0] * d] + [[0] + row for row in g]


def check_completion(q, c, sizes):
    data = [orbit_block(q, row[i] - 1) for i, row in enumerate(c)]
    indices = [(i, j) for i, (w, _) in enumerate(data) for j in range(len(w))]
    k = [[(data[i][1][a][b] if i == j else 0)
          + q * data[i][0][a] * (c[i][j] - int(i == j)) * data[j][0][b]
          for j, b in indices] for i, a in indices]
    assert det(k) == 1
    assert all(sizes[i] * k[r][s] == sizes[j] * k[s][r]
               for r, (i, a) in enumerate(indices) for s, (j, b) in enumerate(indices))


if __name__ == "__main__":
    for n in range(1, 6):
        for length in range(2, 7):
            for q in range(2, 7):
                check_subdivision(n, length, q)
    print("125 subdivision tests passed")
    for q in [8, 16, 24, 32, 40, 48, 56, 72, 80, 120]:
        check_completion(q, [[3, 2], [1, 2]], [1, 2])
        check_completion(q, [[6, 2], [2, 5]], [1, 1])
    print("20 orbit matrix completions passed")
