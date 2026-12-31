"""核对《局部自入射代数的三维乘法与任意多个额外生成元》中的五个子式。

(a, b) 表示 a + b ω，ω² + ω + 1 = 0。只使用 Python 标准库。
"""
from itertools import product

ZERO = (0, 0)
ONE = (1, 0)
OMEGA = (0, 1)
TRIPLES = list(product(range(3), repeat=3))


def subtract(x, y):
    return x[0] - y[0], x[1] - y[1]


def multiply(x, y):
    a, b = x
    c, d = y
    return a*c - b*d, a*d + b*c - b*d


def exact_quotient(x, y):
    a, b = y
    u, v = multiply(x, (a-b, -b))
    norm = a*a - a*b + b*b
    assert norm and u % norm == v % norm == 0
    return u // norm, v // norm


def determinant(matrix):
    """带换行的 Bareiss 消元。"""
    n = len(matrix)
    sign = 1
    previous = ONE
    for i in range(n-1):
        pivot = next((j for j in range(i, n) if matrix[j][i] != ZERO), None)
        if pivot is None:
            return ZERO
        if i != pivot:
            matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
            sign = -sign
        diagonal = matrix[i][i]
        for j in range(i+1, n):
            for k in range(i+1, n):
                value = subtract(multiply(diagonal, matrix[j][k]),
                                 multiply(matrix[j][i], matrix[i][k]))
                matrix[j][k] = exact_quotient(value, previous)
        previous = diagonal
    return multiply((sign, 0), matrix[-1][-1])


def minor(block_size, a, omitted_rows, omitted_columns):
    matrix = []
    for row, (i, j, k) in enumerate(TRIPLES):
        if row in omitted_rows:
            continue
        # τ(i,j,k) - a τ(j,k,i) - a τ(j,k,i-1)，末项只在 Jordan 块内出现。
        line = [ZERO] * 27
        line[row] = ONE
        for l in ([i, i-1] if 0 < i < block_size else [i]):
            position = 9*j + 3*k + l
            line[position] = subtract(line[position], a)
        matrix.append([v for col, v in enumerate(line) if col not in omitted_columns])
    return determinant(matrix)


if __name__ == "__main__":
    cases = [
        (3, ONE,   [0,12,21],          [23,24,26],          ONE),
        (3, OMEGA, [9,18],             [24,26],             (9,0)),
        (2, OMEGA, [9,18,21,24],       [13,21,22,25],       (0,3)),
        (2, ONE,   [0,18,21,24,26],    [13,21,22,25,26],    (-2,0)),
        (2, ONE,   [0,12,18,21,24,26], [10,13,21,22,25,26], (-1,0)),
    ]
    for size, coefficient, rows, columns, expected in cases:
        actual = minor(size, coefficient, rows, columns)
        print(f"J{size}, a={coefficient}, order={27-len(rows)}, determinant={actual}")
        assert actual == expected

