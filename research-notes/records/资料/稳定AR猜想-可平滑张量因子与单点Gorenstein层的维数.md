# 可平滑张量因子与单点 Gorenstein 层的维数

2026 年 12 月 26 日。下文 \(k\) 代数闭，特征任意，代数均有限维。项目内推导，依赖[高度一篇](<稳定AR猜想-中心扩张在高度一处的单生成条件与完整SMS.md>)、[完全交篇](<稳定AR猜想-中心完全交扩张与一般纤维的固定单模.md>)及其前置结果。

## 1. 范围

设 \(D\) 为任意代数，\(E\) 为交换局部 Gorenstein 代数，长度 \(n\ge2\)，嵌入维数 \(r\)。这里取普通张量积 \(A=D\otimes_k E\)。假设 \(E\) 可平滑，即以 \(r\) 个元给出的点在 \(\operatorname{Hilb}^n(\mathbb A^r)\) 的互异点开集的闭包中。考虑以下任一范围。

* \(n\le15\)。
* \(n\le17,\ r\le6\)。

则与 \(A\) 普通稳定等价的代数有相同数目的非投射单模。若 \(D\) 自入射，\(A\) 的每个完整 SMS 有 \(\ell(D)\) 项。以无半单块的基本自入射代数 \(B\) 经两侧投射双模实现时，\(C_B\) 的所有条目均被 \(n\) 整除。

当特征不等于二和三时，\(n\le13\) 或 \(n=14,\ r\le5\) 可删去可平滑的假设。这一步使用 [Casnati–Jelisiejew–Notari, Theorem A](https://arxiv.org/pdf/1405.7678)，即该范围内的 Gorenstein 开子概形不可约。对 \(r\le3\) 或完全交，参见[三生成元篇](<稳定AR猜想-中心三生成元Gorenstein扩张与高度一纤维.md>)中允许中心系数的结果。

## 2. 只须估计单点层

高度一篇 §1 的 \(R\) 可以换成剩余域为 \(k\) 的完备 Noether 正规局部整域，要求为 \(k\)-代数，且维数为正。完全交篇 §3 的双模提升只在各 \(\mathfrak m^i/\mathfrak m^{i+1}\) 上消去 Hochschild 二次圈。判别式非零非单位，仍有高度一的零点。高度一局部化是等特征 DVR，可先完备化再扩剩余域。在分式域内对所有高度一局部化求交仍得到 \(R\)，见 [Stacks, 031O](https://stacks.math.columbia.edu/tag/031O)。其余分解矩阵和块对应的论证不变。

取互异点开集闭包的既约结构 \(X\)，不可约且维数 \(nr\)。过给定点取 Gorenstein 开邻域。若非单生成的几何纤维在此开邻域内组成的闭集维数至多 \(nr-2\)，则可取 \(R\) 为 \(X\) 正规化中给定点上方任一闭点处的完备局部环。正规化有限，完备化后仍正规，见 [Stacks, 07QS](https://stacks.math.columbia.edu/tag/07QS)。有限映射不增大该闭集的维数，完备化是平坦的，故其原像不含高度一点。闭性也可由通用有限族的相对微分至少需要两个生成元的点的像得出。通用代数拉回给出有限自由 \(R\)-代数 \(S\)，一般纤维可分。令 \(\mathcal T=Z(D)\otimes_k S\)，正好适用上述推广。

对连通自入射非半单底代数，结论即得。半单底的基本连通情形用三生成元篇 §4 的整数关系格论证，所需 DVR 可在 \(X\) 上取过给定点且遇到互异点开集的曲线，再作正规化和完备化。任意底代数的去节点和取 Frobenius 部分同完全交篇 §6。

为估计坏集，只需在每个长度 \(a\le n\) 上证明以下断言。固定支点为原点，嵌入维数 \(d\ge2\)，则 \(\mathbb A^r\) 内长度 \(a\) 的这类 Gorenstein 子概形组成的层的维数至多
\[
 r(a-1)-2. \tag{1}
\]
事实上，单生成、长度 \(a\ge2\) 的单点层维数为 \((r-1)(a-1)\)，因为可取其中一个坐标为 \(k[t]/t^a\) 的参数。长度一时维数为零。每个支点的移动贡献 \(r\) 维。逐支点相加即可。证明 (1) 时从坐标中选 \(d\) 个在余切空间中构成基，其余坐标各自由取极大理想中的元，故可令 \(r=d\)。

## 3. 乘法秩与切空间

记 \(Q=k[X_1,\ldots,X_d]\)，\(\mathfrak m=(X_1,\ldots,X_d)\)，\(Q_i\) 为 \(i\) 次齐次部分。固定底度 \(g\)，即商中 \(\mathfrak m^{g+1}=0\) 且 \(\mathfrak m^g\ne0\)。因 \(d\ge2\)，有 \(g\ge2\)。用
\[
 F\in (Q/\mathfrak m^{g+1})^*,\qquad I_F=\{u:F(uQ)=0\}
\]
参数化 Gorenstein 商。取 \(\dim Q/I_F=a\) 且嵌入维数为 \(d\) 的层。纤维是商的对偶空间中在底上非零的开集，维数为 \(a\)。因而只需证明这些 \(F\) 的参数维数至多
\[
 T(d,a)=(d+1)a-d-2. \tag{2}
\]
这里的对偶空间不用普通微分算子，适用于正特征。

进一步固定全部矩阵 \((u,v)\mapsto F(uv)\) 在 \(\mathfrak m^i\times\mathfrak m^j\) 上的秩 \(r_{ij}\)。写
\[
 H_{ij}=r_{ij}-r_{i+1,j}-r_{i,j+1}+r_{i+1,j+1}.
\]
设 \(K_{ij}\subseteq Q_i\) 为满足 \(F(u\mathfrak m^j)=0\) 的 \(u\in\mathfrak m^i\) 的 \(i\) 次部分构成的子空间。则
\[
 \operatorname{codim} K_{ij}=r_{ij}-r_{i+1,j}=\sum_{v\ge j}H_{iv}.
\]
故 \(H\) 对称非负，行和为相应 Hilbert 函数值 \(h_i\)，总和为 \(a\)。\(i+j>g\) 时 \(H_{ij}=0\)，而 \(H_{i,g-i}>0\)，这是因为底次有非零单项式。第零行只有 \(H_{0g}=1\)。

若 \(G\) 是这一层在 \(F\) 处的切向量，则
\[
 G(uv)=0\quad
 (u\in\mathfrak m^i,\ v\in\mathfrak m^j,\ 
 F(u\mathfrak m^j)=F(v\mathfrak m^i)=0).
\]
这是秩至多 \(r_{ij}\) 的子式的一次项，选可逆的主块后看其余块即可。按 \(G\) 消去 \(\mathfrak m^{q+1}\) 滤过切空间。于是 \(i+j=q\) 时其第 \(q\) 次部分消去 \(K_{ij}K_{ji}\)。

置 \(N_i(x)=\binom{x+i-1}{i}\)，并写
\[
 x_q=\sum_{j\ge q-1}H_{1j},\qquad
 b_i=\sum_{j\ge2}H_{ij}\quad(i\ge2).
\]
对 \(3\le q\le g\)，取 \(K_{1,q-1}\) 的补空间 \(U\)，维数为 \(x=x_q\)。含 \(K_{1,q-1}\) 中变量的项至多贡献 \((d-x)h_{q-1}\) 维，因为与每个该空间基向量相乘的泛函须消去 \(K_{q-1,1}\)。只含 \(U\) 的项至多贡献 \(N_q(x)-L_q\) 维。这里 \(L_3=0\)，其余的下界 \(L_q\) 如下选取。

* 对 \(i,j\ge2,\ i+j=q\)，\(K_{ij}\cap\operatorname{Sym}^i U\) 维数至少为 \(v_i=N_i(x)-b_i\)，另一边同理。若 \(v_i,v_j>0\)，两空间的乘积至少有 \(v_i+v_j-1\) 维。按首单项式递增排列两组基，先沿第一组走，再沿第二组走，所取乘积的首项严格递增。\(q\ge5\) 时取这些下界与零的最大值。
* \(q=4\) 时，在 \(x\) 个变量的二次单项式中取 \(\max(0,N_2(x)-b_2)\) 个，计其两两乘积（允许重复因子）中不同单项式的个数，取所有选择的最小值作 \(L_4\)。理由仍是首项。

因此这一层的维数至多
\[
 B=\binom{d+2}{2}+\sum_{q=3}^g\bigl(N_q(x_q)+(d-x_q)h_{q-1}-L_q\bigr). \tag{3}
\]
这是在固定秩层上取切空间的上界，无需断言 Hilbert 概形在该点光滑。

## 4. 缩减到有限个整数列

当 \(g=2\) 时 \(a=d+2\)，直接有 \(B\le T(d,a)\)。以下设 \(g\ge3\)。记 \(t=H_{11}\)，\(a_i=H_{1i}\ (2\le i\le g-1)\)，并置
\[
 d'=d-t=\sum_{i=2}^{g-1}a_i,\qquad
 a'=a-t=2+2d'+\sum_{i=2}^{g-1}b_i .
\]
有 \(d'\ge1,\ a_{g-1}\ge1\)，\(h_i=a_i+b_i\ (2\le i\le g-1)\)。在 (3) 中用 \(d'\) 替换 \(d\)，其余各次 \(x_q,h_{q-1},L_q\) 保持不变，所得数记作 \(B'\)。直接计算得
\[
 B-B'=t(a'-1)+t(t+1)/2,\qquad
 T(d,a)-T(d',a')=t(a'+d'+t).
\]
故证明 \(B'\le T(d',a')\) 足够。

因 \(K_{1,2} Q_{i-1}\subseteq K_{i,1}\) 对 \(i\ge2\) 成立，\(d'=1\) 时 \(h_i\le1\ (i\ge2)\)，故 \(a'=g+1,\ B'\le g+1\)，所需不等式成立。余下 \(d'\ge2\)。有 \(b_i\ge1\ (2\le i\le g-2)\)，\(b_{g-1}=0\)，且 \(g\ge4\) 时 \(b_{g-2}\le b_2\)，由 \(H\) 的对称性和反对角线上方的零得出。还有
\[
 h_{i+1}\le
 \begin{cases} b_i& b_i\le i,\\ \binom{b_i+1}{2}&b_i>i\end{cases}
 \quad(2\le i\le g-2). \tag{4}
\]

确实，\(K_{i,2}Q_1\subseteq K_{i+1,1}\)。取首单项式，右边的余维至多是所有 \(i\) 次因子均在指定的 \(b_i\) 个单项式中的 \(i+1\) 次单项式数。每个这样的单项式可由两个不同的 \(i\) 次因子的最小公倍数恢复，纯幂时取重复的一对，得第二个界。第一个界可如下证明。以这些 \(i+1\) 次单项式为顶点，共有 \(i\) 次因子时连边。若有至少 \(i+1\) 个点的连通分支，依次取 \(i+1\) 个顶点，使每个新点与前面的某点相连。每步最大公因式的次数至多降一，故它们有公变量，各除去该变量给出 \(i+1\) 个不同的 \(i\) 次因子，矛盾。于是每个分支均可同样消去一个公变量，而不同分支所用的因子不交，得第一界。

## 5. 有限核算与边界

现在 \(2d'+2\le a'\le17\)，\(3\le g\le a'-2d'+1\)。依次枚举上面必要条件允许的两行 \(a_i,b_i\)。未要求每组数据均能实现。所得三列为 \(d'\)、整数列对的数目、\(B'-T(d',a')\) 的最大值。

| \(d'\) | 数目 | 最大值 |
|---|---:|---:|
| 2 | 581 | −4 |
| 3 | 378 | −7 |
| 4 | 168 | −8 |
| 5 | 57 | −4 |
| 6 | 14 | −5 |
| 7 | 2 | 1 |

以下为复算所用的全部程序，已运行。变量 n 和 d 分别为 \(a'\) 和 \(d'\)。

```python
from itertools import combinations, combinations_with_replacement
from math import comb as C
from functools import lru_cache

@lru_cache(None)
def L4(x, b):
    mon = list(combinations_with_replacement(range(x), 2))
    if b >= len(mon):
        return 0
    return min(len({tuple(sorted(u+v)) for u in A for v in A})
               for A in combinations(mon, len(mon)-b))

def parts(m, length):
    if length == 1:
        yield (m,)
        return
    for u in range(m+1):
        for v in parts(m-u, length-1):
            yield (u,) + v

def rows(n, d, g):
    if g == 3:
        if n == 2*d+2:
            yield [0, 0, d], [0, 0, 0]
        return
    for u in parts(d-1, g-2):
        a = [0, 0] + list(u)
        a[-1] += 1
        for v in parts(n-2*d-2-(g-3), g-3):
            b = [0, 0] + [w+1 for w in v] + [0]
            if b[g-2] > b[2]:
                continue
            if any(a[i+1]+b[i+1] > (b[i] if b[i] <= i else C(b[i]+1, 2))
                   for i in range(2, g-1)):
                continue
            yield a, b

def check(d):
    for n in range(2*d+2, 18):
        for g in range(3, n-2*d+2):
            for a, b in rows(n, d, g):
                B = C(d+2, 2) + C(d+2, 3)
                for q in range(4, g+1):
                    x = sum(a[q-1:])
                    v = [C(x+i-1, i)-b[i] for i in range(2, q-1)]
                    L = L4(x, b[2]) if q == 4 else max(
                        [0]+[s+t-1 for s, t in zip(v, reversed(v)) if min(s, t)>0])
                    B += C(x+q-1, q)+(d-x)*(a[q-1]+b[q-1])-L
                yield B-((d+1)*n-d-2), n, g, a[2:], b[2:]

for d in range(2, 8):
    W = list(check(d))
    print(d, len(W), max(z[0] for z in W), [z for z in W if z[0] > 0])
```

唯一正差出现在 \((d',a',g)=(7,16,3)\)，两行分别为 \((7),(0)\)。§4 的差公式在 \(t>0\) 时足以吸收一维，故真正未排除的是长度十六、Hilbert 函数 \((1,7,7,1)\) 的单点层。§1 两个范围均不含这样的局部因子，(1) 及本文的结论随之得证。

这里的例外有实际含义。在七个变量中，底度三且最高次三次型用到所有变量的泛函构成 \(120\) 维开集，单点层维数为 \(120-16=104\)，支点自由移动后为 \(111=7\cdot16-1\)。特征零时，由 [Bertone–Cioffi–Roggero, Theorem 3.6 与 Corollary 3.8](https://iris.unito.it/retrieve/e27ce42c-60ca-2581-e053-d805fe0acbaa/SmoothableGorensteinBCRArxiv.pdf)，这一层确实在可平滑分支内。故直接要求所有高度一纤维都是单生成的办法在这里遇到障碍。这不说明存在违反计数的例子。
