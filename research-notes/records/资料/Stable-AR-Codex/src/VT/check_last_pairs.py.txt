"""第 47 至 51 稿的独立小图检验。只用 Python 标准库。"""
from itertools import combinations, product, permutations
from collections import Counter
from fractions import Fraction

def rank(A, p=0):
    rows = [[v % p if p else Fraction(v) for v in row] for row in A]
    i = 0
    for j in range(len(rows[0])):
        l = next((k for k in range(i, len(rows)) if rows[k][j]), None)
        if l is None:
            continue
        rows[i], rows[l] = rows[l], rows[i]
        r = rows[i]
        a = pow(r[j], -1, p) if p else 1/r[j]
        rows[i] = [v*a % p if p else v*a for v in r]
        for k in range(i+1, len(rows)):
            b = rows[k][j]
            rows[k] = [(v-b*w) % p if p else v-b*w
                       for v,w in zip(rows[k], rows[i])]
        i += 1
    return i

def gram_ranks(arrows):
    V = sorted(set(x for e in arrows for x in e))
    A = Counter(arrows)
    L = [[A[x,y]-A[y,x] for y in V] for x in V]
    return len(V), rank(L,2), rank(L)

def exotic(r):
    A,B,C = [[z+str(i) for i in range(r)]*2 for z in 'ABC']
    edges = [(x,y) for i in range(r) for x,y in
             [(A[i],B[i]),(A[i],B[i+1]),(B[i],C[i]),(B[i+1],C[i]),
              (C[i],A[i]),(C[i],A[i+1])]]
    V = sorted(set(x for e in edges for x in e))
    h,rho,_ = gram_ranks(edges)
    assert (h,rho)==(3*r,2*r)
    options = {}
    for u in V:
        # a -> i -> b -> a  及 d -> j -> x -> d
        # d -> u -> b 无法用于乘积，若 b -> d 存在需另一个返回。
        inn = [x for x,y in edges if y==u]
        out = [y for x,y in edges if x==u]
        opt = []
        for (a,d),(b,x) in product(permutations(inn),permutations(out)):
            if (b,a) not in edges or (x,d) not in edges:
                continue
            if (b,d) in edges and not any((z,b) in edges for y,z in edges
                                            if y==d and z!=u):
                continue
            opt.append((a,b,d,x))
        assert len(opt)==1, (u,opt)
        # 必须是实际可行的两支活跃角，且反方向 d -> u -> b
        # 不能成为 b -> d 的唯一返回。进一步过滤见下方的展开核查。
        options[u]=opt
    classes = Counter()
    for w in range(1,r+1):
        for U in combinations(V,w):
            if any(x in U and y in U for x,y in edges):
                continue
            for labels in product(*(options[u] for u in U)):
                # 任何直接不等式 c_a>c_b, c_x>c_d 组成的圈都不可能。
                strict = {(x,y) for a,b,d,z in labels for x,y in ((a,b),(z,d))}
                for k in V:
                    strict |= {(i,j) for i,t in strict for s,j in strict if t==k==s}
                if any(x==y for x,y in strict):
                    continue
                for lens in product((1,2),repeat=w):
                    new = [(x,y) for x,y in edges if x not in U and y not in U]
                    for u,(a,b,d,x),l in zip(U,labels,lens):
                        i,j,t = 'i'+u,'j'+u,'t'+u
                        new += [(a,i),(i,b),(d,j),(j,x)]
                        new += [(i,j)] if l==1 else [(i,t),(t,j)]
                    m,rank2,rankQ = gram_ranks(new)
                    f=rank2+2
                    classes[w,m,rank2,rankQ]+=1
                    assert m<=3*f//2
                    assert not (rank2==rankQ and f<=m<=3*f//2-8), (
                        U,labels,lens,m,rank2,rankQ)
    print('r',r,'retained graphs',sum(classes.values()))
    for k in sorted(classes):
        print('  (pairs, m, rho2, rhoQ)',k,classes[k])

def wheel(k):
    A,W,T = [[c+str(i) for i in range(k)]*2 for c in 'AWT']
    edges = [(x,y) for i in range(k) for x,y in [
        (A[i],W[i-1]),(W[i-1],W[i]),(W[i],A[i]),
        (A[i],T[i]),(T[i],A[i+1])]]
    m,rho,rhoQ=gram_ranks(edges)
    assert rho==2*(k-1)+k-(2 if k%2==0 else 1)
    # 令 U 的各行相邻两项分别为 +1,-1。
    U = [[int(j==i)-int((j+1)%k==i) for j in range(k)] for i in range(k)]
    Ut=list(zip(*U))
    def gram(V):
        return [[sum(x*y for x,y in zip(v,w)) for w in V] for v in V]
    G = [[2*a for a in row]+[2*a for a in vec] for row,vec in zip(gram(Ut),Ut)]
    G+= [[2*a for a in row]+vec for row,vec in zip(U,gram(U))]
    if k==4:
        assert rank(G)==4 and rank(G,3)==4
    print('wheel',k,'rho2',rho,'rhoQ',rhoQ,'signed rank incl T',rank(G)+k)

if __name__=="__main__":
    for k in (3,4,5,6):
        wheel(k)
    for r in (3,4):
        exotic(r)
