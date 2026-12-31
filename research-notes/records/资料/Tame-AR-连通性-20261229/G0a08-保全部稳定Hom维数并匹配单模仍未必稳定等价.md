# 保全部稳定 Hom 维数并匹配单模仍未必稳定等价

**结论。** [G0a07](G0a07-相同角模与给定等价的十维检验.md) 的两个代数 \(A_0,A_1\) 在特征二有完全相同的约化模和稳定 Hom 维数。按原模对齐还匹配全部单模。但两端根本不存在普通加性稳定等价。证明只用有限次矩阵运算和一个奇偶性障碍，不要求稳定等价 \(k\) 线性。下面附完整的纯 Python 核验，运算使用 \(\mathbb F_2\)，证明适用于任意代数闭的特征二域。

这说明第 08 篇的一般评价保 \(h\) 时可以按 G0a03 改变一套系统并取得新的实现，但不能把该对象类双射本身当作匹配等价。实际在同一个稳定范畴中有两套实现且有公共项时，复合两个真正的稳定等价才给出 \(\mathcal G_0\) 的边。本例不反驳连通性，因为两端不在同一普通稳定等价类中。

## 1. 模列表和矩阵约定

取 \(A_c\) 的关系 \(ba=t^2,\ at^2=t^2b=t^4=0,\ ab=c atb\)（路径按书写次序）。\(c=0,1\)。按 G0a07 §4，约化模由
\[
       J:V\to V,\qquad A:U\to V,\qquad B:V\to U,
       \qquad J^3=0,\quad AB=J^2,\quad BA=BJA=0
\]
给出（线性映射按复合记），对应 \(e,f\) 的空间为 \(V,U\)。记 \(H=\operatorname{im}A,\ K=\ker B\)。除去 \(f\) 点单模的直和项后，\(U=(V/K)\oplus(H/J^2V)\)，第一项由 \(B\) 满到，\(A\) 在其上为 \(J^2\)，在第二项取截面。以下 \(H,K\) 都在已含 \(J^2V\) 的约定下描述。

* \(F\) 是 \(f\) 点单模。
* \(E_a,L_a\) 的 \(V\) 分别为一个长一、长三的 Jordan 块。在 \(\ker J^2/J^2V\) 的一维空间上，\(a=0,1,2\) 分别表示该方向在 \(K\) 外、在 \(K\) 内且不在 \(H\) 中、在 \(H\) 中。
* \(Q_{ab}\) 的 \(V\) 是一个长二块，顶和底用上述三值分别标记。\(JH\subseteq K\) 排除 \(Q_{20}\)。
* \(M_a\) 的 \(V\) 是一个长一块与一个长三块之和。在 \(\ker J^2/J^2V\) 的两个坐标上记 \(\Delta\) 为对角线。\(a=0,1,2\) 对应的 \((H,K)\) 分别为 \((0,\Delta),(\Delta,\Delta),(\Delta,k^2)\)，均指商中的像。

G0a07 §4 的旗分解给出完整性。各项互不同构，长二块的顶底相对于 \(H,K\) 的位置可由与底的交和模底的像读出。各项也不可分解。单 Jordan 块时在 \(V\) 上任一自同态的对角为同一标量。混合的 \(M_a\) 中，两个块的对角相等，因为交换 \(J\) 的跨块箭在上述商上为零，而 \(\Delta\) 必保持。因此在 \(V\) 上取第一对角元得到端环到 \(k\) 的剩余映射。该标量为零时 \(V\) 上的作用幂零（混合时按块长排序在 \(V/JV\) 上严格三角）。若某次幂在 \(V\) 上为零，则同次幂在 \(U\) 上杀掉 \(\operatorname{im}B\)，像在 \(\ker A\subseteq\operatorname{im}B\)，再平方即为零。故上述端环局部。\(F\) 可直接看出。

投射 \(P_e\) 的 \(V\) 为一个长四块，基 \(1,t,t^2,t^3\)，\(U\) 基 \(b,tb\)，\(A\) 送到 \(t^2,t^3\)，\(B\) 是前两坐标投影。\(P_f\) 的 \(V\) 为一个长二块，基 \(a,at\)，\(U\) 基 \(f,\delta\)，\(A\) 送到 \(a,0\)，\(B\) 送到 \(c\delta,\delta\)。这是以下核验中唯一使用参数的矩阵。

## 2. 加性范畴中可检验的条件

对不可分解对象取范畴根基 \(R\)，作图，\(i\to j\) 表示 \(R(i,j)/R^2(i,j)\ne0\)。在本例每个箭空间 \(R(i,j)\) 都二维，\(R^2(i,j)\) 一维。给每支箭 \(a\) 选一支代表 \(F_a\in R\setminus R^2\)，另取 \(G_a\) 张成 \(R^2\)。

考虑图中满足下列两条的有序顶点对 \((i,j)\)。

1. \(i\) 的所有直接后继与 \(j\) 的所有直接前驱为相同非空集合 \(S\)。
2. 只对这一对顶点，能够选取各支不可约代表，使得
   \[
                    \sum_{k\in S} F_{k\to j} F_{i\to k}=0 .
   \]

问是否能给全图每支箭各选一个代表，同时满足所有这样的等式。这个问题只用加法、复合及范畴根基，故答案为普通加性等价不变量。尤其无需预设等价保留某套基或 \(k\) 的作用。

## 3. 核验表与奇偶性障碍

先对 18 个对象的 324 对分别求 Hom，商去经两种投射分解的箭。两个 \(c\) 的各个位置维数相同，维数为 \(0,1,2,3\) 的位置数分别为 \(72,180,66,6\)。独立求 \(R,R^2\) 得到两端同一图，共 30 支箭。满足 §2 条件 1 的有 24 对，其中下列 6 对的唯一路径的两个代表无论如何选取，复合都非零。
\[
     E_0 E_1,\ E_1 E_2,\ E_2 L_0,\ L_0 L_1,\ L_1 L_2,\ L_2 E_0 .
\]
其余 18 对如下。中间一列依次列出两步路径经过的全部顶点。

| 起点 | 中间 | 终点 |
|---|---|---|
| \(F\) | \(Q_{00}\) | \(Q_{10}\) |
| \(E_0\) | \(M_0\) | \(L_1\) |
| \(E_1\) | \(M_2\) | \(L_2\) |
| \(E_2\) | \(Q_{02}\) | \(E_0\) |
| \(L_0\) | \(M_0\) | \(E_1\) |
| \(L_1\) | \(M_2\) | \(E_2\) |
| \(L_2\) | \(Q_{02}\) | \(L_0\) |
| \(Q_{00}\) | \(Q_{01},Q_{10}\) | \(Q_{11}\) |
| \(Q_{01}\) | \(Q_{02},Q_{11}\) | \(Q_{12}\) |
| \(Q_{02}\) | \(E_0,L_0,Q_{12}\) | \(M_0\) |
| \(Q_{10}\) | \(Q_{11}\) | \(Q_{21}\) |
| \(Q_{11}\) | \(Q_{12},Q_{21}\) | \(Q_{22}\) |
| \(Q_{12}\) | \(Q_{22},M_0\) | \(M_1\) |
| \(Q_{21}\) | \(Q_{22}\) | \(F\) |
| \(Q_{22}\) | \(F,M_1\) | \(Q_{00}\) |
| \(M_0\) | \(E_1,L_1,M_1\) | \(M_2\) |
| \(M_1\) | \(Q_{00},M_2\) | \(Q_{01}\) |
| \(M_2\) | \(E_2,L_2,Q_{01}\) | \(Q_{02}\) |

对表中每行，以下核验选出的 \(F_a,G_a\) 满足如下关系。若本行有 \(d\) 条路径，用 \(a,b\) 表示任一路径上前后两箭，则有一支只依赖于该行的非零箭 \(z\)，使
\[
         G_b F_a=F_bG_a=z,\qquad G_bG_a=0,\qquad
               \sum_{(a,b)} F_bF_a=\epsilon z .
\]
各 \(F_bF_a\) 模去 \(kz\) 后张成 \(d-1\) 维，故模 \(kz\) 的唯一关系是它们的和。这里 \(\epsilon=0\)，唯一的例外为 \(c=1\) 时第 11 行的 \(\epsilon=1\)。每行单独都可消去 \(\epsilon\)，例如换一支 \(F_a\) 为 \(F_a+\epsilon G_a\)。因此这些行恰满足 §2 两个条件。

可直接看出第 11 行残差的来源。在 \(Q_{10},Q_{11},Q_{21}\) 上的 \(V\) 都是 \(k[t]/(t^2)\)。沿两支箭可在 \(V\) 上分别用恒等和乘 \(t\) 为两支基。由 \(Q_{10}\) 到 \(Q_{21}\) 的箭在 \(V\) 上经 \(P_e\) 的贡献为零。经 \(P_f\) 的贡献由 \(1+ct\) 张成，因到 \(P_f\) 时首向量须被 \(B\) 杀掉，故只能落在 \(k(a+c at)\)，此映射可取到，且从 \(P_f\) 可令 \(a\mapsto1\)。在 \(U\) 上这两端之间的箭只能为零。故在这一稳定 Hom 中恒等矩阵的类等于 \(c\) 倍的乘 \(t\) 的类。

任取新代表 \(\lambda_a(F_a+u_aG_a)\)，\(\lambda_a\ne0,\ u_a\in k\)。一行等式若成立，先模去 \(kz\)，得到该行各路径的 \(\lambda_a\lambda_b\) 都相等。再约去此非零公因子，就要求
\[
                      \sum_{(a,b)}(u_a+u_b)=\epsilon .
\]
每支箭在表中恰出现两次。特征二下将 18 个等式相加，左边恒为零。\(c=1\) 时右边为一，故不可能。而 \(c=0\) 时取原代表已同时成立。因此不存在加性稳定等价。

## 4. 可复核的精确有限计算

下列纯 Python 代码不需要第三方包。向量用整数的二进制位表示，坐标零为最低位，矩阵按列打包。求 Hom 是四个矩阵交换条件的核。所有方程、基及秩计算都在素域上，扩域到 \(k\) 后这些核、像、商和乘法表均由同一组基给出。最后对任意 \(k\) 中的代表作比较用的是 §3 的等式，不是只枚举素域上的代表。

执行时两次均得 18 项、30 箭、6 行排除、18 行保留、关联矩阵秩 17。两套残差之和分别为 0 和 1。代码最后检验了 324 个维数、箭及各行的关联均相同。

```python
from functools import lru_cache
from itertools import product
cache = lru_cache(None)

# Vector spaces over F_2. A vector is a bit string, with bit 0 first.
def std(n):
    return [1 << i for i in range(n)]

def lin(C, x):
    y = 0
    while x:
        j = x.bit_length() - 1
        y ^= C[j]
        x ^= 1 << j
    return y

def rem(x, B):
    for b in B:
        if x & (1 << (b.bit_length()-1)):
            x ^= b
    return x

def span(C):
    B = []
    for x in C:
        r = rem(x, B)
        if r:
            B.append(r)
    return B

def ker(C):
    # Input columns C. Keep the original vector for each pivot.
    piv = {}
    for i, c in enumerate(C):
        x, y = c, 1 << i
        while x:
            j = x.bit_length()
            if j not in piv:
                piv[j] = (x, y)
                break
            u, v = piv[j]
            x, y = x ^ u, y ^ v
        if not x:
            yield y

def pack(C, height):
    return sum(x << (i*height) for i,x in enumerate(C))

def cols(x, width, height):
    mask = (1 << height)-1
    return [(x >> (i*height)) & mask for i in range(width)]

def product_matrix(x,y,r,s,t):
    # x: r -> s, y: s -> t, return y x
    Y = cols(y,s,t)
    return pack([lin(Y,c) for c in cols(x,r,s)],t)

# Modules on V + U. Store e,t,a,b as full matrices.
def module(J,A,B):
    n,m = len(J),len(A)
    Z = [0]*m
    return [std(n)+Z, J+Z, [0]*n+A, [u << n for u in B]+Z]

def chain(n):
    return std(n)[1:] + [0]

def flag(J,H,K):
    n = len(J)
    J2 = [lin(J,x) for x in J]
    # Choose H/J^2V, then a complement of K in V.
    h = span(J2+H)[len(span(J2)):]
    basis = span(K+std(n))
    s = len(span(K))
    assert len(basis)==n
    B = [next(y for y in range(1 << n) if lin(basis,y)==x) >> s
         for x in std(n)]
    A = [lin(J2,x) for x in basis[s:]] + h
    assert all(lin(A,u)==v for u,v in zip(B,J2))
    assert all(lin(B,v)==lin(B,lin(J,v))==0 for v in A)
    return module(J,A,B)

X = {'F':module([], [0], [])}
for n,p in [(1,'E'),(3,'L')]:
    J = chain(n)
    for a in range(3):
        h = [1 << (n//2)]
        X[p+str(a)] = flag(J,h*(a==2),h*(a>=1)+[lin(J,x) for x in J])
for a,b in product(range(3),repeat=2):
    if (a,b)!=(2,0):
        X['Q'+str(a)+str(b)] = flag(chain(2),
            [1]*(a==2)+[2]*(b==2), [1]*(a>0)+[2]*(b>0))
for a in range(3):
    X['M'+str(a)] = flag([0,4,8,0], [5]*(a!=0), [8,5]+[1]*(a==2))

O = list(X)
assert len(O)==18
X['Pe'] = module(chain(4), [4,8], [1,2,0,0])
X['Pf0'] = module(chain(2), [1,0], [0,2])
X['Pf1'] = module(chain(2), [1,0], [2,2])
d = {i:len(X[i][0]) for i in X}

@cache
def ordinary(i,j):
    m,n = d[i],d[j]
    C = []
    for x in std(m*n):
        R = []
        for a,b in zip(X[i],X[j]):
            R.append(product_matrix(pack(a,m),x,m,m,n)
                     ^ product_matrix(x,pack(b,n),m,n,n))
        C.append(pack(R,m*n))
    return list(ker(C))

def check(c):
    @cache
    def through(i,j):
        return span(product_matrix(x,y,d[i],d[p],d[j])
                    for p in ['Pe','Pf'+str(c)]
                    for x in ordinary(i,p) for y in ordinary(p,j))

    def q(i,j,x):
        return rem(x,through(i,j))

    @cache
    def H(i,j):
        return span(q(i,j,x) for x in ordinary(i,j))

    @cache
    def rad(i,j):
        if i!=j:
            return H(i,j)
        unit = q(i,i,pack(std(d[i]),d[i]))
        assert unit & 1
        R = span(x ^ (x & 1)*unit for x in H(i,i))
        assert len(R)+1==len(H(i,i))
        return R

    def mul(i,k,j,x,y):
        return q(i,j,product_matrix(x,y,d[i],d[k],d[j]))

    A = {}
    for i,j in product(O,repeat=2):
        R2 = span(mul(i,k,j,x,y) for k in O
                  for x in rad(i,k) for y in rad(k,j))
        if len(R2)==len(rad(i,j)):
            continue
        assert len(rad(i,j))==2 and len(R2)==1
        F = next(x for x in rad(i,j) if rem(x,R2))
        A[i,j] = F,R2[0]
    assert len(A)==30
    edges = list(A)
    rows,delta,invalid = [],[],[]
    for i,j in product(O,repeat=2):
        S = [k for k in O if (i,k) in A]
        if not S or S!=[k for k in O if (k,j) in A]:
            continue
        fx,zs,row = [],[],0
        for k in S:
            F,G = A[i,k]
            U,V = A[k,j]
            ff,fg,gf,gg = [mul(i,k,j,x,y) for x,y in product((F,G),(U,V))]
            assert fg==gf and gg==0
            fx.append(ff)
            zs.append(fg)
            row ^= (1 << edges.index((i,k))) ^ (1 << edges.index((k,j)))
        assert len(set(zs))==1
        z = zs[0]
        if not z:
            assert len(S)==1 and fx[0]
            invalid.append((i,j))
            continue
        assert len(span([z]+fx))==len(S)
        total = lin(fx,(1 << len(S))-1)
        assert total in [0,z]
        if c: print(i, S, j,int(total!=0))
        rows.append(row)
        delta.append(int(total!=0))
    assert len(invalid)==6 and len(rows)==18
    assert all(sum((row >> j)&1 for row in rows)==2 for j in range(30))
    assert len(span(rows))==17
    print(c, len(O),len(A),len(invalid),len(rows),len(span(rows)),
          sum(delta)%2,delta)
    print(invalid, {m:sum(len(H(i,j))==m for i,j in product(O,repeat=2)) for m in range(4)})
    assert sum(delta)%2==c
    return [len(H(i,j)) for i,j in product(O,repeat=2)],edges,rows

assert check(0)==check(1)
```
