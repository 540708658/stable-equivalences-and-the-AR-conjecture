"""在素域 F_31 中复核二元四次型所用的矩及雅可比子式。"""
from itertools import product

p = 31
weights = [5, 6, 30, 6, 5, 4, 1]
xy = [
    [11, 0, 0, 20, 4, 24, 13, 3, 23, 1],
    [30, 1, 23, 1, 12, 4, 10, 30, 27, 17],
]
one = [1, 0, 0, 1] + [1]*6
cols = [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 17]


def mul(a, b):
    return [
        sum(a[2*i+h]*b[2*h+j] for h in range(2)) % p
        for i in range(2) for j in range(2)
    ] + [a[i]*b[i] % p for i in range(4, 10)]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b)) % p


def traces(a):
    return [(a[0]+a[3]) % p] + a[4:]


def evaluate(word):
    out = one
    for letter in word:
        out = mul(out, xy[letter])
    return out


def moment(word):
    return dot(weights, traces(evaluate(word)))


def derivatives(word):
    """对每个字母求导时将该位置循环移至开头。"""
    row = traces(evaluate(word))
    for letter in range(2):
        block = [0]*10
        for i, c in enumerate(word):
            if c != letter:
                continue
            v = evaluate(word[i+1:] + word[:i])
            transposed = [v[0], v[2], v[1], v[3]] + v[4:]
            coeffs = [weights[0]]*4 + weights[1:]
            block = [(u+a*b) % p for u, a, b in zip(block, coeffs, transposed)]
        row.extend(block)
    return row


def det(rows):
    """无除法的子式展开递推，用列集合记忆前几行的结果。"""
    n = len(rows)
    dp = {0: 1}
    for row in rows:
        assert len(row) == n
        new = {}
        for mask, val in dp.items():
            for j, x in enumerate(row):
                if mask & (1 << j):
                    continue
                sign = (-1)**((mask >> (j+1)).bit_count())
                index = mask | (1 << j)
                new[index] = (new.get(index, 0) + sign*x*val) % p
        dp = new
    return dp[(1 << n)-1]


def main():
    words = [w for i in range(5) for w in product(range(2), repeat=i)
             if all(w <= w[j:]+w[:j] for j in range(1, i))]
    moments = [moment(w) for w in words]
    assert all(weights) and moments == [0]*10 + [17, 8, 9, 25, 9, 27]
    pairs = list(product(range(2), repeat=2))
    middle = [[moment(a+b) for b in pairs] for a in pairs]
    assert det(middle) == 29
    rows = [derivatives(w) for w in words]
    jac = det([[row[j] for j in cols] for row in rows])
    assert jac == 22
    print(f"矩 {moments}")
    print(f"中间配对的行列式 {det(middle)}，雅可比子式 {jac}，模 {p}。")


if __name__ == "__main__":
    main()
