"""用 1009 个元素的素域复核四维循环型的一个满秩 Jacobian 子式。"""
from itertools import product

p = 1009
weights = [639, 58, 56, 866, 289, 997, 492]
points = [
    [929, 376, 177, 285, 283, 763, 877, 529, 480, 158],
    [620, 140, 46, 425, 706, 756, 305, 418, 884, 672],
    [573, 228, 290, 263, 661, 134, 15, 979, 855, 806],
    [992, 815, 729, 370, 314, 447, 222, 130, 89, 656],
]
identity = [1, 0, 0, 1] + [1] * 6


def multiply(a, b):
    """M_2 与六个域的直积，矩阵按行排列。"""
    x, y, z, w = a[:4]
    s, t, u, v = b[:4]
    return [x*s + y*u, x*t + y*v, z*s + w*u, z*t + w*v] + [
        i*j for i, j in zip(a[4:], b[4:])
    ]


def weighted_trace(w, a):
    return (w[0]*(a[0]+a[3]) + sum(x*y for x, y in zip(w[1:], a[4:]))) % p


def determinant(a):
    a = [row.copy() for row in a]
    n = len(a)
    assert all(len(row) == n for row in a)
    value = 1
    for j in range(n):
        pivot = next((r for r in range(j, n) if a[r][j] % p), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            value = -value
        value = value*a[j][j] % p
        unit = pow(a[j][j], -1, p)
        for r in range(j + 1, n):
            coeff = a[r][j]*unit % p
            for c in range(j, n):
                a[r][c] = (a[r][c] - coeff*a[j][c]) % p
    return value


def main():
    words = [
        word for n in range(4) for word in product(range(4), repeat=n)
        if all(word <= word[j:] + word[:j] for j in range(1, n))
    ]
    assert len(words) == 39 and all(weights)
    assert determinant([v[:5] for v in [identity] + points])
    jacobian = []
    for word in words:
        terms = [points[j] for j in word]
        value = identity
        for x in terms:
            value = multiply(value, x)
        if len(word) <= 2:
            assert weighted_trace(weights, value) == 0
        # 对七个权重求导，再依次对四个向量的十个坐标求导。
        row = [(value[0] + value[3]) % p] + [a % p for a in value[4:]]
        for i in range(4):
            for j in range(10):
                deriv = 0
                for pos, letter in enumerate(word):
                    if letter != i:
                        continue
                    term = identity
                    for a, x in enumerate(terms):
                        term = multiply(term, [int(b == j) for b in range(10)] if a == pos else x)
                    deriv += weighted_trace(weights, term)
                row.append(deriv % p)
        jacobian.append(row)
    removed = {16, 26, 30, 36, 39, 40, 45, 46}
    minor = [[x for j, x in enumerate(row) if j not in removed] for row in jacobian]
    answer = determinant(minor)
    assert answer == 340
    print("15 个低次矩均为零，五个向量独立。")
    print(f"39 阶子式为 {answer} (mod {p})。")


if __name__ == "__main__":
    main()

