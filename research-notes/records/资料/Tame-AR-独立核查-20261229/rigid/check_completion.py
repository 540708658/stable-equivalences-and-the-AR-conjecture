"""有限算术反查。只测试局部公式，不用输出推断所有代数。"""

from itertools import permutations, product
from math import comb


def field_rank(rows, prime):
    pivots = {}
    for row in rows:
        v = [x % prime for x in row]
        for col in range(len(v)):
            value = v[col]
            if not value:
                continue
            if col not in pivots:
                inv = pow(value, -1, prime)
                pivots[col] = [x * inv % prime for x in v]
                break
            v = [(a - value * b) % prime for a, b in zip(v, pivots[col])]
    return len(pivots)


def sign(pi):
    return (-1) ** sum(v > w for i, v in enumerate(pi) for w in pi[i + 1:])


def test_marked_cycle(p):
    """T234 (4)，矩阵阶等于特征。x 为互异对角，y 为整圈，v 只标记一条边。"""
    perms = [(pi, sign(pi)) for pi in permutations(range(p))]
    coeffs = []
    for a in range(p):
        c = 0
        for (pi, s), (rho, t) in product(perms, repeat=2):
            term = s * t
            for j in range(p):
                term *= pow((a+j) % p, pi[j], p) * pow((a+j+1) % p, rho[j], p)
            # 一圈只经过所标边一次，故这是一次系数。
            c += term
        coeffs.append(c % p)
    assert len(set(coeffs)) == 1 and coeffs[0]
    return coeffs


def test_truncations():
    """T267 (3)。中心矩阵为 u-v，另试 u^p-v^p。"""
    checks = 0
    for p, l, m in product((2, 3, 5), range(1, 8), range(1, 8)):
        for step in (1, p):
            columns = []
            for i, j in product(range(l), range(m)):
                v = [0] * (l*m)
                if i + step < l:
                    v[(i + step)*m + j] = 1
                if j + step < m:
                    v[i*m + j + step] = -1
                columns.append(v)
            ker = l*m - field_rank(columns, p)
            if step == 1:
                assert ker == min(l, m)
            if step == p and l == 1 and m >= 2:
                assert ker > min(l, m)
            checks += 1
    return checks


def poly_mul(a, b):
    c = 0
    while b:
        if b & 1:
            c ^= a
        a <<= 1
        b >>= 1
    return c


def poly_mod(a, b):
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def expand_at_one(a):
    result = 0
    for j in range(a.bit_length()):
        if a >> j & 1:
            result ^= sum((comb(j, i) % 2) << i for i in range(j + 1))
    return result


def coeff_divide_by_unit(poly, unit, n):
    """F2 中计算 [t^n] poly / unit。常数项为一。"""
    assert unit & 1
    for j in range(n):
        if poly >> j & 1:
            poly ^= unit << j
    return poly >> n & 1


def test_node(n):
    """奇点在 x=0,1 同值，中心 w=x^2(1+x)，特征二。"""
    w_n = 1
    for _ in range(n):
        w_n = poly_mul(w_n, 0b1100)
    d = 3*n
    basis = [1] + [(1 << i) ^ 2 for i in range(2, d)] + [w_n << 1]
    assert len(basis) == d
    assert all((f & 1) == (f.bit_count() % 2) for f in basis)
    assert all(poly_mod(f, w_n) == 0 for f in basis[-1:])
    # 逐支模 w^n 截断等于先在完整多项式环模 w^n，然后保留相同常数。
    jet_rows = [[(poly_mod(f, w_n) >> i) & 1 for i in range(d)] for f in basis]
    assert field_rank(jet_rows, 2) == d - 1
    u0 = w_n >> (2*n)
    u1 = expand_at_one(w_n) >> n

    def trace(a):
        return (coeff_divide_by_unit(a, u0, 2*n)
                ^ coeff_divide_by_unit(expand_at_one(a), u1, n))

    assert all(trace(poly_mul(w_n, f)) == 0 for f in basis)
    gram = [[trace(poly_mul(f, g)) for f in basis] for g in basis]
    assert field_rank(gram, 2) == d
    return d - 1, d


def test_cyclic_quotients():
    """T292、T321 的最短箭和两向余核，另测端点合并。"""
    count = 0
    for n in range(1, 7):
        # + 和 - 表一对有向项，同一位置的相反两项之间双向各需一阶。
        items = list(product(range(n), (0, 1)))

        def opposite(x):
            return (x[0], 1-x[1])

        def exponent(x, y):
            return int(x[0] > y[0] or y == opposite(x))

        for x, y, z in product(items, repeat=3):
            if x == y:
                continue
            qplus = exponent(x, y) + exponent(y, z) - exponent(x, z)
            qminus = exponent(x, y) + exponent(z, x) - exponent(z, y)
            length = (y[0] - x[0]) % n or n
            inside = 0 < (z[0] - x[0]) % n < length
            assert qplus == inside + (z == x) + (z == opposite(y))
            assert qminus == inside + (z == opposite(x)) + (z == y)
            count += 1
    return count


if __name__ == "__main__":
    print("marked cycle", {p: test_marked_cycle(p) for p in (2, 3, 5)})
    print("truncated equations", test_truncations())
    print("node ranks (naive jets, trace form)", [test_node(n) for n in range(1, 10)])
    print("cyclic quotients", test_cyclic_quotients())
