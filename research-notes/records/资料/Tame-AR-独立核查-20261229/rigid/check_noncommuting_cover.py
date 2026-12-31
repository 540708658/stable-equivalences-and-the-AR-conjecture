"""有限组合检验，只检验 T74 的升降及 T25 的正则表示约定。"""
from itertools import product
from collections import Counter


def multiply(x, y):
    a, b, c, d = x
    e, f, g, h = y
    z = (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)
    return min(tuple(i % 7 for i in z), tuple(-i % 7 for i in z))


identity = (1, 0, 0, 1)
S = (0, 1, 6, 0)
T = (1, 1, 0, 1)
R = multiply(S, T)
D = multiply(R, R)
G = {identity}
todo = [identity]
while todo:
    x = todo.pop()
    for gen in [S, R]:
        y = multiply(x, gen)
        if y not in G:
            G.add(y)
            todo.append(y)
assert len(G) == 168


def order(x):
    v = identity
    for n in range(1, len(G)+1):
        v = multiply(v, x)
        if v == identity:
            return n
    raise RuntimeError


assert (order(R), order(S), order(multiply(S, D))) == (3, 2, 7)
assert multiply(S, D) != multiply(D, S)
# 长点 A 的出箭 a,b，短点 B 的出箭 c
heads = 'AAB'
step = [1, 0, 0]
weights = [R, identity, D]
vertices = set()
arrows = list(product(range(3), range(2), G))


def source(e):
    a, r, s = e
    if heads[a] == 'A':
        return ('A', r, s)
    return ('B', 0, multiply(s, S) if r else s)


def forward(e):
    a, r, s = e
    return ((a+1) % 3, (r+step[a]) % 2, multiply(s, weights[a]))


def switch(e):
    a, r, s = e
    if a == 2:
        return (2, 1-r, multiply(s, S))
    return (1-a, r, s)


def straight(e):
    return switch(forward(e))


def advance(e, successor, count):
    for _ in range(count):
        e = successor(e)
    return e


for e in arrows:
    a, r, s = e
    assert source(switch(e)) == source(e)
    assert switch(switch(e)) == e
    assert advance(e, forward, 3) == (a, 1-r, s)
    assert advance(e, straight, [3, 14, 14][a]) == (a, 1-r, s)
    assert advance(switch(e), straight, [3, 14, 14][switch(e)[0]]-1) == forward(forward(e))
    vertices.add(source(e))
assert len(vertices) == 504
for endpoint in (source, lambda e: source(forward(e))):
    multiplicities = Counter(endpoint(e) for e in arrows)
    assert set(multiplicities.values()) == {2}
    assert len({(e[:2], endpoint(e)) for e in arrows}) == len(arrows)


def cycle_lengths(successor):
    remaining = {(a, s) for a, r, s in arrows}
    result = Counter()
    while remaining:
        e = next(iter(remaining))
        n = 0
        while e in remaining:
            remaining.remove(e)
            n += 1
            a, r, s = successor((e[0], 0, e[1]))
            e = (a, s)
        result[n] += 1
    return result


faces = cycle_lengths(forward)
punctures = cycle_lengths(straight)
assert faces == {3: 168}
assert punctures == {3: 56, 14: 24}
orbit = {arrows[0]}
to_visit = list(orbit)
while to_visit:
    e = to_visit.pop()
    for next_arrow in [forward(e), switch(e)]:
        if next_arrow not in orbit:
            orbit.add(next_arrow)
            to_visit.append(next_arrow)
assert len(orbit) == len(arrows)
print("short vertex", len(G), len(vertices), faces, punctures,
      2+len(vertices)//2-sum(faces.values())-sum(punctures.values()))


# 模 2 Heisenberg 群，中心特征为 -1
def compose(a, b):
    return ((a[0]+b[0]) % 2, (a[1]+b[1]) % 2,
            (a[2]+b[2]+a[0]*b[1]) % 2)


def act(g, v):
    a, b, c = g
    return ((v[0] + b) % 2, (-1)**(c+a*v[0])*v[1])


H = list(product(range(2), repeat=3))
disagree = 0
for s, g in product(H, repeat=2):
    inv = (g[0], g[1], (g[2]+g[0]*g[1]) % 2)
    row = compose(s, inv)
    assert compose(row, g) == s
    for e in [(0, 1), (1, 1)]:
        assert act(s, e) == act(row, act(g, e))
        if act(compose(g, row), e) != act(s, e):
            disagree += 1
assert disagree > 0
print("regular action", 2*len(H)**2, "opposite ordering disagrees", disagree)
