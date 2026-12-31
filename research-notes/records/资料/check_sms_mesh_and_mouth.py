"""Finite checks of the mesh formulas and of the mouth-set construction.

The tube matrices below are formal numerical test data, not realizations
of the stable categories of particular algebras.
"""
from itertools import product


def dvalue(x, y):
    i, j, e = x
    a, b, f = y
    if e and f:
        return int(i <= a and e * (-1)**i == f * (-1)**a)
    if e:
        return int(i <= a)
    if f:
        return int(j <= a)
    return int(i <= a and j <= b) + int(i <= b and j <= a)


def translate(x, s):
    i, j, e = x
    return (i+s, j+s, e)


def adjacent(x, s):
    i, j, e = x
    if e:
        return [(i-1, i, 0)] if s < 0 else [(i, i+1, 0)]
    result = []
    for a, b in ((i+s, j), (i, j+s)):
        if a == b:
            result.extend(((a, a, 1), (a, a, -1)))
        else:
            result.append((a, b, 0))
    return result


def check_dinf():
    vertices = [(i,i,e) for i in range(-4,5) for e in (1,-1)]
    vertices += [(i,j,0) for i in range(-4,5) for j in range(i+1,9)]
    for x, y in product(vertices,repeat=2):
        expected = int(x == y)
        assert dvalue(x,y) + dvalue(translate(x,1),y) - sum(
            dvalue(z,y) for z in adjacent(x,1)) == expected
        assert dvalue(x,y) + dvalue(x,translate(y,-1)) - sum(
            dvalue(x,z) for z in adjacent(y,-1)) == expected
    print('D-infinity mesh checks:', 2*len(vertices)**2)


def subsets(seq):
    if not seq:
        yield frozenset()
        return
    for s in subsets(seq[1:]):
        yield s
        yield s | {seq[0]}


def check_tubes(size):
    # F(i) = i-1, Omega = F, tau(i) = i-2.  For even size, two paired
    # tubes.  For odd size, one syzygy-invariant tube.
    rank = size//2 if size%2 == 0 else size
    points = set(range(size))
    members = list(product(range(size), range(1,rank)))
    tube_sets = [set(range(0,size,2)),set(range(1,size,2))] if size%2 == 0 else [points]
    slots = sorted({min(d,size-1-d) for d in points} - {0})
    tests = cases = meshes = 0

    def w(x):
        return tuple((x[0]+2*j)%size for j in range(x[1]))

    def m(x,y):
        return sum(p == y[0] and j+y[1] >= x[1] for j,p in enumerate(w(x)))

    def redblue(x, y):
        return m(x,y)+m(y,((x[0]-1)%size,x[1]))

    def shift(s,step):
        return {(p+step)%size for p in s}

    def arc_possible(d):
        for t in tube_sets:
            if t <= d:
                return False
        start=next(iter(points-set(d)))
        run=0
        for j in range(1,size+1):
            if (start+j)%size in d:
                run+=1
            else:
                if run%2:
                    return False
                run=0
        return True

    for pattern in subsets(slots):
        def residual(p,q):
            d=(q-p)%size
            idx=min(d,size-1-d)
            return 1+idx if idx in pattern else 0

        def h(x,y):
            return redblue(x,y)+sum(residual(p,q) for p in w(x) for q in w(y))

        # Check the mesh independently of the matching test.
        for length, ylen, p in product(range(1,2*rank+3),range(1,2*rank+3),range(size)):
            x=(0,length)
            y=(p,ylen)
            mesh=h(x,y)+h((2%size,length),y)-h((0,length+1),y)
            if length>1:
                mesh-=h((2%size,length-1),y)
            assert mesh == int(x==y)+int(x==((p-1)%size,ylen))
            meshes+=1

        def candidates(chosen, left):
            if chosen:
                yield chosen
            if len(chosen) >= (size-1)//2:
                return
            for i,x in enumerate(left):
                yield from candidates(chosen+[x], [y for y in left[i+1:]
                                      if not h(x,y) and not h(y,x)])

        actual=set()
        arms=set()
        for subset in candidates([], [x for x in members if h(x,x) == 1]):
            if any(sum((x[0] in t)+((x[0]-1)%size in t) for x in subset) >= rank
                   for t in tube_sets):
                continue
            if any(not any(h((i,1),y) for y in subset) for i in points):
                continue
            u=set().union(*(set(w(y)) for y in subset))
            d=frozenset(u | shift(u,1))
            assert len(d)==2*len(subset)
            assert d=={p for p in points if not any(residual(p,q) for q in u)}
            assert arc_possible(d)
            actual.add(d)
            arms.update((d,k) for k,t in enumerate(tube_sets)
                        if any(y[0] in t for y in subset))
            cases+=1
        predicted=set()
        possible=set()
        for d in subsets(tuple(points)):
            if not d or not arc_possible(d):
                continue
            u=d & shift(d,-1)
            if d!={p for p in points if not any(residual(p,q) for q in u)}:
                continue
            predicted.add(d)
            possible.update((d,k) for k,t in enumerate(tube_sets) if t & u)
        assert predicted==actual, (size,pattern,actual,predicted)
        assert possible==arms, (size,pattern,arms,possible)
        tests+=1
    print('F period',size,'rank',rank,'residual matrices',tests,
          'systems',cases,'mesh checks',meshes)


if __name__=='__main__':
    check_dinf()
    for n in (2,3,4,5,6,7,8,9,10):
        check_tubes(n)
