"""Independent F_5 matrix checks for the example in 02. No external packages."""
from itertools import product


def add(*terms):
    out = {}
    for scalar, vector in terms:
        for key, value in vector.items():
            out[key] = (out.get(key, 0) + scalar * value) % 5
            if not out[key]:
                del out[key]
    return out


def rank(vectors):
    pivots = {}
    for vector in vectors:
        while vector:
            key = min(vector)
            if key in pivots:
                vector = add((1, vector), (-vector[key], pivots[key]))
            else:
                pivots[key] = add((pow(vector[key], -1, 5), vector))
                break
    return len(pivots)


def nf(path):
    d, i, j = len(path) - 1, path[0], path[-1]
    if d > 8 or (d == 8 and i != j):
        return {}
    result = {(d, j): 1}
    if d in [2, 3] and all(path):
        result[(d + 5, j)] = 2
    return result


def check_paths():
    checks = 0
    for d in range(2, 9):
        for p in product((0, 1), repeat=d + 1):
            for r in range(1, d):
                if p[r]:
                    continue
                new = p[:r] + (1,) + p[r + 1:]
                high = p[:r] + (0,) * 6 + p[r + 1:]
                assert nf(new) == add((1, nf(p)), (2 * p[r - 1] * p[r + 1], nf(high)))
                checks += 1
    return checks


# Y basis. At each second label i, positions 0,...,5 and 6,7 are
# w,...,D^5w and u,Du. Positions 8,9 are the two top generators.
bits = (0, 1)
Y = list(product(bits, range(10)))


def vertex(y):
    i, l = y
    return ((l if l < 6 else l - 6 if l < 8 else -1) % 5, i)


def arrow(y, j):
    i, l = y
    if l in (5, 7):
        return {}
    if l < 8:
        return {(j, l + 1): 1}
    return add((1, {(j, 0 if l == 8 else 6): 1}), (2 * i * j, {(j, 5): 1}))


def apply_map(vector, function):
    return add(*[(c, function(y)) for y, c in vector.items()])


def path_action(y, walk):
    v = {y: 1}
    for j in walk:
        v = apply_map(v, lambda z: arrow(z, j))
    return v


def check_module():
    for y in Y:
        i = y[0]
        for k in bits:
            assert path_action(y, [1, k]) == add(
                (1, path_action(y, [0, k])), (2 * i * k, path_action(y, [0] * 6 + [k])))
        for walk in product(bits, repeat=7):
            assert not path_action(y, walk)


H = list(product(bits, range(1, 8), bits))


def heart_arrow(h, k):
    i, d, j = h
    if d == 7:
        return {}
    if d == 1:
        return add((1, {(i, 2, k): 1}), (2 * i * j * k, {(i, 7, k): 1}))
    return {(i, d + 1, k): 1}


def image(h):
    i, d, j = h
    w = 8 if d == 1 else d - 2
    u = 9 if d == 1 else d + 4
    return add((1, {(j, w): 1}), (-int(i == 0 and d <= 3), {(j, u): 1}))


def check_quotient():
    for h in H:
        i, d, j = h
        assert all(vertex(y) == ((d - 2) % 5, j) for y in image(h))
        for k in bits:
            assert apply_map(image(h), lambda z: arrow(z, k)) == apply_map(heart_arrow(h, k), image)
    assert rank(map(image, H)) == len(Y)


def check_endomorphisms():
    neighbors = {y: [z for z in Y if vertex(z) == vertex(y)] for y in Y}
    equations = []
    for y, j, target in product(Y, bits, Y):
        if vertex(target) != ((vertex(y)[0] + 1) % 5, j):
            continue
        left = {(target, z): c for z, c in arrow(y, j).items()}
        right = {(z, y): arrow(z, j).get(target, 0) for z in neighbors[y]}
        equations.append(add((1, left), (-1, right)))
    r = rank(equations)
    dim = sum(map(len, neighbors.values())) - r
    top = [y for y in Y if y[1] >= 8]
    assert rank(arrow(y, j) for y, j in product(Y, bits)) == len(Y) - len(top)
    ref = top[0]
    for y, z in product(top, top):
        if vertex(y) == vertex(z):
            equations.append(add((1, {(y, z): 1}), (-int(y == z), {(ref, ref): 1})))
    assert rank(equations) == r
    return dim


def check_projection():
    s = 2
    for chi_on_k1, valid in [(-pow(s, -1, 5), False), (-s, True)]:
        tail = -chi_on_k1 * pow(s, -1, 5) % 5
        # Coordinates (z, v) on the span of z and D^5w.
        P = [(1, 0), (0, tail)]
        k = (1, -s % 5)
        pk = (1, -s * tail % 5)
        assert ((tail ** 2 == tail) and (pk == k)) == valid
        print("projection on (z, v)", P, "K1 generator", k, "image", pk)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to keep the assertions.")
    print("normal-form relation checks per starting group", check_paths())
    check_module()
    check_quotient()
    print("surjective homomorphism", len(H), "->", len(Y))
    print("dimension of End(Y)", check_endomorphisms(), "action on top scalar")
    check_projection()
