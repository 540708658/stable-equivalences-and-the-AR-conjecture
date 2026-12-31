"""第 98–100 稿的小规模独立检验。Python 3.10+，无第三方依赖。

枚举至多 12 支箭的全部连通 f、横线置换组合，要求 f^3 与横线交换且在
每个 g 圈上为平移。每圈检验所有可取的短/长标记，长取最小可取值 >=4。
全体非零关系系数取一。直接建每个单模张量后的第二微分，用有限域消元。
全短用作对照，未作为混合定理的输入。
"""
from collections import Counter
from itertools import product
from math import gcd


def cycles(p):
    left = set(range(len(p)))
    while left:
        i = min(left)
        c = []
        while i in left:
            c.append(i)
            left.remove(i)
            i = p[i]
        yield tuple(c)


def pairings(pos, J):
    if not pos:
        yield tuple(J)
        return
    a = pos[0]
    for j in range(1, len(pos)):
        b = pos[j]
        J[a], J[b] = b, a
        yield from pairings(pos[1:j] + pos[j+1:], J)


def canonical(f, J):
    """从每个根沿 f,J 顺序搜索，连通时所得字最小者是完全不变量。"""
    n = len(f)
    best = None
    for a in range(n):
        order = [a]
        ind = {a: 0}
        out = []
        for i in order:
            for b in (f[i], J[i]):
                if b not in ind:
                    ind[b] = len(order)
                    order.append(b)
                out.append(ind[b])
        if len(order) != n:
            return None
        t = tuple(out)
        if best is None or t < best:
            best = t
    return best


def all_data(n):
    """若 f^3 的轨长恒 q，则 f 圈长 m 满足 m/gcd(3,m)=q。"""
    seen = set()
    for q in range(1, n+1):
        if n % q:
            continue
        for b in range(n // (3*q)+1):
            a = n//q - 3*b
            if (a and q % 3 == 0) or (a+b > n//2+1):
                continue
            f = []
            for size in [q]*a + [3*q]*b:
                j = len(f)
                f.extend(list(range(j+1, j+size)) + [j])
            P = [f[f[f[i]]] for i in range(n)]
            for J in pairings(list(range(n)), [None]*n):
                if any(P[J[i]] != J[P[i]] for i in range(n)):
                    continue
                key = canonical(f, J)
                if key is None or key in seen:
                    continue
                seen.add(key)
                g = [J[j] for j in f]
                groups = list(cycles(g))
                choices = []
                for c in groups:
                    if P[c[0]] not in c:
                        break
                    r = c.index(P[c[0]])
                    big = 4 + (r-4) % len(c)
                    choices.append([3, big] if (3-r) % len(c) == 0 else [big])
                if len(choices) != len(groups):
                    continue
                for vals in product(*choices):
                    L = [0]*n
                    for c, v in zip(groups, vals):
                        for i in c:
                            L[i] = v
                    yield f, J, g, P, L


def rank(cols, p):
    basis = {}
    for x in cols:
        x = {i: c % p for i, c in x.items() if c % p}
        while x:
            i = min(x)
            if i not in basis:
                inv = pow(x[i], -1, p)
                basis[i] = {j: (a*inv) % p for j, a in x.items()}
                break
            coeff = x[i]
            for j, a in basis[i].items():
                y = (x.get(j, 0) - coeff*a) % p
                if y:
                    x[j] = y
                else:
                    x.pop(j, None)
    return len(basis)


def check(f, J, g, P, L, stats):
    n = len(f)
    vert = [min(i, J[i]) for i in range(n)]
    heads = [i for i in range(n) if i == vert[i]]
    full_short = max(L) == 3
    mixed = min(L) == 3 and not full_short
    stats['data'] += 1
    stats['mixed'] += mixed
    stats['all_short'] += full_short
    stats['twisted'] += any(x != y for x, y in enumerate(P))
    # 中间点及投射基。键 (箭,长度) 或 (顶点,0) 或 (顶点,-1)。
    def path(a, m):
        return (a, m) if m < L[a] else (vert[a], -1)

    def basis(i):
        yield (i, 0)
        for a in (i, J[i]):
            for m in range(1, L[a]):
                yield (a, m)
        yield (i, -1)

    def word(a, m):
        v = []
        for _ in range(m):
            v.append(a)
            a = g[a]
        return v

    def value(w, z):
        """把整个字按相邻转向分类，不用秩证明中的逐列等式。"""
        a = w[0]
        pairs = list(zip(w, w[1:]))
        if all(g[i] == j for i, j in pairs):
            if len(w) > L[a]:
                return []
            return [(path(a, len(w)), 1)]
        assert all(j in (g[i], f[i]) for i, j in pairs)
        if all(f[i] == j for i, j in pairs):
            if len(w) == 3:
                return [((vert[a], -1), 1)]
            if len(w) == 2:
                ans = [((J[a], L[J[a]]-1), 1)]
                if z[a]:
                    ans.append(((vert[a], -1), z[a]))
                return ans
        return []

    # 原来每个端点许可的转弯都放单底修正。检验改箭后是否只剩固定环。
    z = [int(vert[g[f[a]]] == vert[P[a]]) for a in range(n)]
    change = {}
    for a in range(n):
        if z[a] and f[a] != a:
            change[f[a]] = word(g[a], L[a]-1)
    stats['nonfixed_changes'] += len(change)
    for a in range(n):
        if a == f[a]:
            continue
        diff = Counter()
        for w, sgn in [([a, f[a]], 1), (word(J[a], L[J[a]]-1), -1)]:
            for k, v in value(w, z):
                diff[k] += sgn*v
            if len(w) == 2:
                for j, x in enumerate(w):
                    if x in change:
                        w2 = w[:j] + change[x] + w[j+1:]
                        for k, v in value(w2, z):
                            diff[k] -= sgn*v
        assert not any(diff.values()), (f, J, L, a, diff)
    # 对固定环使用不同的修正，覆盖零与非零情况。
    for correction in (0, 1):
        z = [correction if a == f[a] else 0 for a in range(n)]
        for a in heads:
            b = J[a]
            u, v = f[a], f[b]
            bad = all(L[x] == 3 for x in (a, b, u, v))
            if not full_short:
                assert not bad, (f, J, L, a)
            columns = []
            for x in (a, b):
                y = f[x]
                # 关系的每个单项删去首箭给列的相应分量。
                terms = [(1, [x, y]), (-1, word(J[x], L[J[x]]-1))]
                if z[x]:
                    terms.append((-z[x], [x, x, x]))
                for start, m in basis(vert[g[y]]):
                    col = Counter()
                    if m >= 0:
                        for c, w in terms:
                            for t, coeff in value(w[1:] + word(start, m), z):
                                col[(w[0],) + t] += c*coeff
                    columns.append(col)
            expected = 1 + L[u] + L[v]
            for p in (2, 5):
                got = rank(columns, p)
                stats['rank_tests'] += 1
                if full_short:
                    stats['control_defects'] += (got < expected)
                    assert got <= expected
                else:
                    assert got == expected, (f, J, L, a, p, z, expected, got)


if __name__ == '__main__':
    totals = Counter()
    for n in range(2, 13, 2):
        counts = Counter()
        for data in all_data(n):
            check(*data, counts)
        print(n, dict(counts))
        totals.update(counts)
    print('total', dict(totals))

