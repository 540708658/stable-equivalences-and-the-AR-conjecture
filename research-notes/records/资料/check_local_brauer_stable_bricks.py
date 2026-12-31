"""Small checks for strings over k[x,y]/(xy,x^a-y^b), using exact ranks."""
from itertools import product
from collections import Counter
import argparse


def strings(a, b, bound):
    """Runs are labelled by a colour, a length and a direction, up to inversion."""
    yield ()
    def extend(old, colour, forward, budget):
        for n in range(1, min(budget + 1, (a, b)[colour])):
            new = old + ((colour, n, forward),)
            inverse = tuple((c, r, not f) for c, r, f in reversed(new))
            if new <= inverse:
                yield new
            if n < budget:
                yield from extend(new, 1-colour, not forward, budget-n)
    for colour, forward in product(range(2), (False, True)):
        yield from extend((), colour, forward, bound-1)


def operators(word):
    arrows = [{}, {}]
    j = 0
    for c, r, forward in word:
        for t in range(j, j+r):
            u, v = (t, t+1) if forward else (t+1, t)
            arrows[c][u] = v
        j += r
    return j+1, arrows


def end_dimension(n, arrows):
    """The two commutator equations only equate coordinates or set them to zero."""
    zero = n*n
    parent = list(range(zero+1))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for op in arrows:
        inv = {v:u for u,v in op.items()}
        for i in range(n):
            for j in range(n):
                left = inv[i]*n+j if i in inv else zero
                right = i*n+op[j] if j in op else zero
                parent[find(left)] = find(right)
    return len({find(i) for i in range(zero+1)})-1


def transfer_rank(n, arrows, a, b, prime):
    """Image of f -> sum x^(a-j) f x^j + sum y^(b-j) f y^j.

    The module is killed by soc(A), so only the inner exponents occur.
    """
    columns = {}
    for op, exponent in zip(arrows, (a, b)):
        powers = [{i:i for i in range(n)}]
        for _ in range(exponent):
            powers.append({i:op[j] for i,j in powers[-1].items() if j in op})
        for t in range(1, exponent):
            for v, j in powers[t].items():
                for i, u in powers[exponent-t].items():
                    f = columns.setdefault(i*n+j, {})
                    row = u*n+v
                    f[row] = f.get(row, 0)+1
    basis = {}
    for col in columns.values():
        f = {r:v % prime for r,v in col.items() if v % prime}
        while f:
            r = max(f)
            if r not in basis:
                z = pow(f[r], -1, prime)
                basis[r] = {i:v*z % prime for i,v in f.items()}
                break
            z = f[r]
            for i,v in basis[r].items():
                value = (f.get(i, 0)-z*v) % prime
                if value:
                    f[i] = value
                else:
                    f.pop(i, None)
    return len(basis)


def expected(word, a, b):
    if not word:
        return 'syzygy'
    if len(word) % 2:
        return 'periodic' if len(word) == 1 and word[0][1] == (a,b)[word[0][0]]-1 else 'other'
    for i, (c,n,_) in enumerate(word):
        distance = min(i,len(word)-1-i)
        full = (a,b)[c]-1
        if n != (1 if distance % 2 else full):
            return 'other'
    return 'syzygy'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dim', type=int, default=11)
    parser.add_argument('--primes', type=int, nargs='+', default=[2, 3, 101])
    args = parser.parse_args()
    for a,b in ((2,2),(2,3),(2,5),(3,3),(3,4),(4,4),(4,5),(5,6)):
        count = Counter()
        for word in strings(a,b,args.dim):
            n, arrows = operators(word)
            end = end_dimension(n,arrows)
            kind = expected(word,a,b)
            for p in args.primes:
                h = end-transfer_rank(n,arrows,a,b,p)
                if (h == 1) != (kind != 'other'):
                    raise AssertionError((a,b,p,n,word,end,h,kind))
            count[kind] += 1
        print((a,b), sum(count.values()), dict(count))


if __name__ == '__main__':
    main()
