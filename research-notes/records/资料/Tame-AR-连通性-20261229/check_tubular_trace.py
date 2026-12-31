"""A second tubular calculation. No input files or nonstandard packages.
Use the trace of tau^{-1} G^N and conjugation by isometries fixing w.
Use only first-sector mouths and read a top directly from the Euler form.
"""
from functools import cache
from itertools import combinations, permutations, product
from collections import Counter
from math import gcd, lcm


def lin(*terms):
    return tuple(sum(c*v for (c, _), v in zip(terms, row))
                 for row in zip(*(v for c, v in terms)))


def mat(m, x):
    return lin(*zip(x, m))


def compose(a, b):
    return tuple(mat(a, v) for v in b)


def run(weights, N):
    n = 2 + sum(r-1 for r in weights)
    L = lcm(*weights)
    I = tuple(tuple(int(i == j) for i in range(n)) for j in range(n))
    O, d = I[:2]
    tails = []
    j = 2
    for r in weights:
        tails.append(list(range(j, j+r-1)))
        j += r-1
    arms = [tuple([lin((1, d), *((-1, I[j]) for j in J))] + [I[j] for j in J]) for J in tails]

    @cache
    def chi(x, y):
        return (x[0]*(y[0]+y[1])-x[1]*y[0] +
                sum(x[j]*(y[j]-y[k]) for J in tails for j, k in zip(J, J[1:]+[0])))

    @cache
    def w(x):
        return x[0], L*x[1] + sum(L//r * sum(x[j] for j in J) for r,J in zip(weights,tails))

    def isometry(f):
        return all(chi(x,y) == chi(a,b) for x,a in zip(I,f) for y,b in zip(I,f))

    def power(f, m):
        z = I
        for _ in range(m):
            z = compose(f, z)
        return z

    def kernel(perm, shifts):
        count = sum(a*(L//r) for a,r in zip(shifts, weights))
        if count % L:
            return
        o = lin((1,O),(count//L, d))
        rest = [d]
        for i, a in zip(perm, shifts):
            S = arms[i]
            o = lin((1,o), *((-1,u) for u in S[:a]))
            rest.extend((S+S)[a+1:a+len(S)])
        return (o, *rest)

    ids = tuple(range(len(weights)))
    K = {}
    for p in permutations(ids):
        if tuple(weights[j] for j in p) != weights:
            continue
        for t in product(*(range(r) for r in weights)):
            u = kernel(p,t)
            if u:
                assert isometry(u) and all(w(x) == w(y) for x,y in zip(I,u))
                K[u] = ''.join(map(str,p)) + '/' + ''.join(map(str,t))
    T = kernel(ids, (1,)*len(ids))
    assert all(chi(x,y) == -chi(y,mat(T,x)) for x in I for y in I)
    tauinv = power(T,L-1)
    assert compose(T,tauinv) == I

    def twist(x):
        orbit = [mat(power(T,j), x) for j in range(L)]
        f = tuple(lin((1,y), *((-chi(v,y),v) for v in orbit)) for y in I)
        assert isometry(f)
        return f

    A = twist(O)
    B = twist(arms[weights.index(L)][0])
    C = compose(B, compose(A,B))
    base = {3:compose(B,C), 4:C, 6:compose(A,B)}[N]
    c = {3:-1,4:0,6:1}[N]
    assert all(w(y) == (-w(x)[1], w(x)[0]+c*w(x)[1]) for x,y in zip(I,base))

    # C^3 has numerical matrix C^{-1}.  A^{-1} is obtained from the inverse
    # transvection, whose orbit formula uses chi with its arguments reversed.
    Os = [mat(power(T,j), O) for j in range(L)]
    Ai = tuple(lin((1,y), *((-chi(y,v),v) for v in Os)) for y in I)
    assert compose(Ai,A) == I

    @cache
    def sector(a,b):
        if b == 0:
            assert a == 1
            return power(C,3)
        if b >= a:
            return compose(B,sector(a,b-a))
        return compose(Ai,sector(a-b,b))

    seeds = []
    for a,b in product(range(1,5), range(5)):
        if gcd(a,b) != 1:
            continue
        for i,r in enumerate(weights):
            for h in range(1,r):
                if (h*L//r)**2*(a*a+c*a*b+b*b) > (2*L//r)*sum(min(j,r-j) for j in range(r)):
                    continue
                basis = tuple(mat(sector(a,b),s) for s in arms[i])
                x = lin(*((1,s) for s in basis[:h]))
                assert w(x) == (a*h*L//r,b*h*L//r)
                seeds.append(((a,b,i,h),basis,x))

    def half(v):
        return int(v[1] < 0 or (v[1] == 0 and v[0] < 0))

    def chainhom(j,h,l,m,r):
        return any((l+m-j-s)%r == 0 for s in range(1,min(h,m)+1))

    # Given x at the top 0 of an arm of length r, use the two nonzero
    # differences chi(y,S_j) to recover y in that tube, if present.
    def compare(seed,y):
        (_,_,_,h), basis, x = seed
        a,b = w(x)
        u,v = w(y)
        det = a*v-b*u
        if det > 0:
            assert chi(x,y) >= 0
            return chi(x,y)==0, False
        if det < 0:
            z = mat(T,x) if v < 0 else x
            assert chi(y,z) >= 0
            return chi(y,z)==0, False
        opposite = u < 0
        if opposite:
            y = lin((-1,y))
        dvec = [chi(y,s) for s in basis]
        if not any(dvec):
            return True, False
        r = len(basis)
        assert sorted(dvec) == [-1]+[0]*(r-2)+[1]
        l = dvec.index(1)
        m = (dvec.index(-1)-l)%r
        fail = chainhom(0,h,l,m,r) or chainhom(l,m,int(opposite),h,r)
        return not fail, h == m == 1

    conjugates = {compose(u,base):name for u,name in K.items()}
    done = set()
    stats = []
    answers = []
    print(weights,'N',N,'lifts',len(K),'seed types',len(seeds))
    for G,name in conjugates.items():
        if G in done:
            continue
        # H U = U G.  Compute U^{-1} by powers of the element of K.
        block = set()
        for u in K:
            inv = I
            while compose(u,inv) != I:
                inv = compose(u,inv)
                assert inv in K
            block.add(compose(compose(u,G),inv))
        assert block <= conjugates.keys() and not (block & done)
        done.update(block)
        Z = compose(tauinv,power(G,N))
        tr = sum(z[i] for i,z in enumerate(Z))
        stats.append((tr,len(block)))
        if tr < 0 or tr%N:
            continue

        def step(x):
            z = mat(G,x)
            if half(w(z)) < half(w(x)):
                return mat(tauinv,z)
            return z

        orbits = []
        seen = set()
        for seed in seeds:
            x = seed[-1]
            if x in seen:
                continue
            orbit = [x]
            z = step(x)
            while z != x and len(orbit) < n:
                orbit.append(z)
                z = step(z)
            if z!=x or any(not compare(seed,y)[0] for y in orbit[1:]):
                continue
            for j in range(L):
                translated = tuple(mat(power(T,j),y) for y in orbit)
                if translated[0] not in seen:
                    orbits.append((seed,j,translated))
                    seen.update(translated)

        def compatible(i,j):
            s,k,_ = orbits[i]
            _,l,y = orbits[j]
            P = power(T,(-k)%L)
            return all(compare(s,mat(P,z))[0] for z in y)

        def tag(i):
            seed,_,o = orbits[i]
            if seed[0][-1] != 1:
                return '-'
            return str(next(j for j,(_,_,p) in enumerate(orbits)
                            if any(compare(seed,y)[1] for y in p)))

        tags = list(map(tag,range(len(orbits))))
        possible = []
        for m in range(1,n//N+1):
            for a in combinations(range(len(orbits)),m):
                if sum(len(orbits[i][2]) for i in a) != n:
                    continue
                if all(compatible(i,j) for i,j in combinations(a,2)):
                    possible.append(frozenset(tags[i] for i in a if tags[i] != '-'))
        assert all(possible)
        assert all(u&v for u,v in combinations(set(possible),2))
        print(' ',name, 'tr',tr, 'types',
              [(s[0],len(o),tags[i]) for i,(s,j,o) in enumerate(orbits) if j==0])
        print('  ',len(possible),Counter(tuple(sorted(z)) for z in possible))
        answers.append((name,len(block),len(possible)))
    assert done == conjugates.keys()
    print('trace and class size',Counter(stats))
    print('representatives passed',answers)
    return sum(k*z for _,k,z in answers)


if __name__=='__main__':
    results = [run(w,n) for w,n in [((3,3,3),4),((2,4,4),3),((2,2,2,2),6),((2,2,2,2),3)]]
    print('All mouth intersections checked. Totals',results)
    assert results == [108,160,0,384]
