"""Finite necessary conditions in notes 135-137. Optional python-sat for search."""
from itertools import combinations
D = range(80)
leaves = (1, 2, 3)
def ht(x):
    return x // 4 * 2 + bool(x % 4)
def pos(h, i=0):
    assert (h % 2 == bool(i))
    return h % 40 // 2 * 4 + i
def mv(x, steps):
    return (x + 2 * steps) % 80  # steps even
def rev(x):
    return pos(-ht(x), x % 4)
def hom(x, y):
    d = (ht(y) - ht(x)) % 40
    i, j = x % 4, y % 4
    if d > 4: return 0
    if d % 2: return 1
    if d == 2:
        return 2 if not i else int(i != j)
    return int(i == j)
def fibers(x, y):
    """Fibers of the nonzero maps x -> y as lists of indecomposables."""
    h = ht(x)
    d = (ht(y) - h) % 40
    i, j = x % 4, y % 4
    assert hom(x, y)
    if not d: return [[]]
    def arm(ex): return [pos(h - (1 if not i else 2), k) for k in leaves if k not in ex]
    if i == 0:
        if d == 1: return [[pos(h-1, j)]]
        if d == 2: return [[pos(h-2)]] + [[pos(h-3,k), pos(h-1,k)] for k in leaves]
        if d == 3: return [arm([j])]
        if d == 4: return [arm([])]
    else:
        if d == 1: return [[pos(h-4, i)]]
        if d == 2: return [arm([i,j])]
        if d == 3: return [arm([i])]
        if d == 4: return [[pos(h-1)]]
    raise ValueError((x, y))
out = [[y for y in D if hom(x,y)] for x in D]
inc = [[y for y in D if hom(y,x)] for x in D]
H = [1+x for x in D]
R = [81+x for x in D]
L = [161+x for x in D]
def reflect(A):
    return [A[rev(x)] for x in D]
def clauses(level=6):
    yield H
    # Positive weights on the three selected classes
    for x in D:
        for A in (R,L,H):
            for B in (R,L,H):
                yield [-A[x], -B[mv(x, 6)]]
        for y in out[x]:
            yield [-R[x], -L[mv(y,6)]]
    for U,B in ((R,H),(reflect(L),reflect(H))):
        for x in D:
            # (2) and detection
            yield [U[mv(x,-6)]] + [B[y] for y in out[x]]
            yield [-U[x]] + [B[y] for y in out[x]]
            yield [-B[x]] + [U[y] for y in inc[x]]
            if level < 1: continue
            for y in out[x]:
                for a in fibers(x,y):
                    # (1)
                    for z in a:
                        yield [-U[x], -B[y], U[z]]
                    if level >= 2:
                        # extension closure
                        for z in a:
                            yield [-U[x], -U[mv(y,-6)], U[z]]
                if level >= 3 and x != y:
                    # (4) precomposition can be nonzero iff overall dim > 0
                    for z in out[y]:
                        if y != z and hom(x,z):
                            yield [-U[x], -B[y], -B[z]]
                    for z in out[x]:
                        if z!=x and hom(y,z):
                            yield [-U[x], -B[x], -B[z]]
    if level < 4: return
    for x in D:
        for z in D:
            mids = [y for y in out[x] if hom(y,z)]
            if not mids: continue
            d = hom(x,z)
            for y in mids:
                if hom(x,y)*hom(y,z)>d:
                    yield [-R[x],-L[z],-H[y]]
            if level<5: continue
            for q in range(2,d+2):
                for Y in combinations(mids, q):
                    if sum(hom(x,y)*hom(y,z) for y in Y)>d:
                        yield [-R[x],-L[z]]+[-H[y] for y in Y]
            if level >= 6 and d==2:
                # Width-two space, two scalar intermediate leaf paths are independent
                pass

def show(set1):
    return ' '.join(str(ht(x)) + (('ABC'[x%4-1]) if x%4 else '') for x in set1)
def decode(m):
    m = set(m)
    return tuple([x for x in D if A[x] in m] for A in (H,R,L))

def solve(n=8, mode='atmost', level=6, extra=(),verbose=True,cap=1,name='cadical195'):
    from pysat.solvers import Solver
    from pysat.card import CardEnc
    cc = list(clauses(level))
    cc += list(extra)
    cc += getattr(CardEnc,mode)(lits=H,bound=n,top_id=max(abs(i) for c in cc for i in c)).clauses
    if verbose: print('clauses',len(cc),flush=True)
    ans = []
    with Solver(name=name, bootstrap_with=cc) as s:
        while s.solve():
            t = decode(s.get_model())
            ans.append(t)
            if verbose: print(*(str(len(a))+' '+show(a) for a in t),sep='\n',flush=True)
            if len(ans) >= cap: break
            s.add_clause([-H[x] if x in t[0] else H[x] for x in D])
        if verbose:print('found',len(ans),s.accum_stats(),flush=True)
    return ans
if __name__ == '__main__':
    for x in D:
        for y in out[x]:
            f1 = sorted(sorted(mv(rev(z),-6) for z in a) for a in fibers(x,y))
            f2 = sorted(sorted(a) for a in fibers(rev(y),rev(x)))
            assert f1 == f2, (x,y,f1,f2)
    for n,mode in [(8,'atmost'),(12,'equals'),(16,'atleast')]: solve(n,mode)
