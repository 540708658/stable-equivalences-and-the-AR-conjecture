# 量子完全交的有限阿贝尔群覆盖与普通稳定等价计数

2026-12-17。研究稿，建议优先复核。这里把[第 179 项](LOCAL-aaa0712b7e.md)的所有变量都沿同一圈前进一步，放宽为每个变量可有自己的顶点移动量。允许环箭、平行箭、不同长度的路终点相同以及任意底域特征，仍假设底域代数闭。

## 1. 定理

取有限阿贝尔群 $L$，加法记号，及生成该群的一列 $c_1,\ldots,c_n$，$n\ge2$，允许重复和零。取整数 $d_u\ge2$ 和非零标量 $q_{vu}$。以 $L$ 为顶点集，顶点 $i$ 处对每个 $u$ 有一支 $x_u:i\to i+c_u$。在所有起点取关系
\[
                   x_u^{d_u}=0,\qquad x_v x_u=q_{vu} x_u x_v
                                      \quad (u<v).
\]
各乘积按实际路的顺序书写，省去箭上的起点。所得代数记为 $\Lambda$，置
\[
             s=\sum_u(d_u-1),\qquad
             \delta=\sum_u(d_u-1)c_u\in L .
\]
由第 178 项 §1 的标准单项式乘法及补单项式配对，$\Lambda$ 基本连通自入射，投射单底置换为 $i\mapsto i+\delta$。不同指数向量给出独立基元，即使终点相同。

设 $A,B$ 为同一代数闭域上基本连通非半单有限维自入射代数，普通稳定模范畴加性等价。假定
\[
 A/\operatorname{soc}A\ \text{有正整数分次},\qquad
 B/\operatorname{soc}B\cong D=\Lambda/\operatorname{soc}\Lambda .
\]
则 $A$ 有 $|L|$ 个单模。两端置换的循环型相同。若 $s\ge3$，该循环型恰为 $|L|/\operatorname{ord}(\delta)$ 个长度 $\operatorname{ord}(\delta)$ 的循环，零元的阶为一。

当 $s=2$ 时仅断言两端循环型相同。从给定单底商读取 $\Lambda$ 的置换再赋给 $B$ 需要另外论证。

## 2. 两端根基层的数据

按第 179 项 §2 的证明，$B$ 每个投射的 Loewy 长度为 $s+1$，根基列与单底列反向重合。该证明只用单项式的补乘和不同指数向量的独立性，同样适用。$s\le3$ 时计数及两端循环型相同由第 134 项。$s\ge3$ 时 $B$ 的置换在下节确定。

若 $s\ge4$，按第 179 项 §3 取 $A',C_0,R=C_1$。$R$ 是 $A'$ 的实际 Morita 型稳定等价伙伴。$B,R$ 间传递全部投射的根基层及单底层组成重数、置换和单模 Betti 数，故 $R$ 的两列也反向重合。以下同时考虑
\[
                  G=\operatorname{gr} B\quad\text{或}\quad
                  G=\operatorname{gr} R
\]
的根基相伴分次，前者也允许 $s=3$。两者均为标准分次自入射代数，单底恰为次数 $s$ 的整层，置换为取相伴分次前的置换。模去单底后得到原单底商的根基相伴分次。

以 $T$ 记各不同的移动量，令
\[
             h_c=\sum_{u:c_u=c}(d_u-1),\quad
             \mathbf h=(h_c)_{c\in T}.
\]
对从 $i$ 出发的一列移动量 $c^{(1)},\ldots,c^{(a)}$，把沿它们走的全部路在 $G_a$ 中张成的空间记为 $W_i(c^{(1)},\ldots,c^{(a)})$。若 $a<s$，这空间只依赖各移动量的出现次数 $\mathbf m=(m_c)$，记为 $W_i(\mathbf m)$。不同 $\mathbf m$ 给出直和分解，且
\[
       \dim W_i(\mathbf m)
            =\prod_{c\in T} [t^{m_c}]
                    \prod_{u:c_u=c}(1+t+\cdots+t^{d_u-1}).           \tag{1}
\]
右端每个 $c$ 先单独取系数，再乘起来。

在 $D$ 上这由变量交换和单项式基直接得到。对 $G=\operatorname{gr}R$，用第 91、140 项的理想格对应。确切地，取各单底商中的顶点理想 $E_j$ 和根基 $J$，将
\[
                       E_i J E_{i_1} J\cdots J E_{i_a}
\]
加上 $J^{a+1}$ 后在第 $a$ 层取 $(i,i_a)$ 角。这里 $i_b=i+\sum_{j=1}^b c^{(j)}$。所得恰是指定空间。该式只含顶点理想及根基的乘法。和、包含、角维数被保留，故在 $D$ 上同一重数组给出的空间相等以及不同重数组之间的直和性都传到另一端。即使终点相同也按此区分。此步尚未使用第 174 项的线性性。

## 3. 最高次及置换

若 $|T|=1$，置换由所有长 $s$ 的路终点相同直接得到。以下设 $|T|\ge2$ 且 $s\ge3$。因相邻两个不同移动量交换前后的二次路空间相同，任一较长路中可以在张成空间意义下任意调换相邻组。此处仍只用二次空间在次数 $2<s$ 时的等式，然后在 $G$ 内左右乘前后各段。故也可对长 $s$ 的路如此处理。

若长 $s$ 的重数组不同于 $\mathbf h$，必有一组 $c$ 出现至少 $h_c+1$ 次。只要 $h_c+1<s$，将这些步放到一起，便由 (1) 得零。唯一可能的额外情形是 $h_c=s-1$ 且整条路只含 $c$。

选取 $b$ 使 $\mathbf h-\mathbf e_b$ 仍有至少两个正坐标。这总可行，若只有两组则从重数至少二的一组中去掉一步。由 (1)，每个起点上该次高层非零。非零元能再右乘一支箭到达最高层，因为次数 $s-1$ 中没有单底。上段已经排除了所有非 $\mathbf h$ 的混合重数组，故补上的箭必取移动量 $b$。于是单底终点为 $i+\delta$，也确定了 $B$ 的置换。若存在 $h_c=s-1$ 的情形，记剩余的一步为 $c'\ne c$，则 $s c\ne(s-1)c+c'=\delta$，所以前段剩下的纯 $c$ 路也为零。

至此 $G$ 有按移动量重数的 $\mathbb N^T$ 分次。最高层恰在 $\mathbf h$，式 (1) 在此层也成立。所有顺序的重数组相同的路张成同一空间。

## 4. 分组相乘与单组代数

对 $S\subseteq T$，记 $G_S$ 为次数向量支撑在 $S$ 内的子代数，零次均为 $E=\prod_i k e_i$。若 $S_1,S_2$ 不交，则
\[
                 G_{S_1}\otimes_E G_{S_2}\longrightarrow G_{S_1\cup S_2}
                                                                    \tag{2}
\]
是向量空间同构，反向顺序也成立。固定起点及总重数组后，两组的重数组和中间顶点都唯一确定。可把第一组的全部步排在前面，所以满射。两边维数由 (1) 相同。对 $\Lambda$ 本身也有同一结论。

每个 $G_{\{c\}}$ 是标准分次自入射代数，单底在 $h_c$ 次，置换为 $i\mapsto i+h_c c$。事实上对单组次数 $a$ 上从某点出发的非零齐次元，利用 $G$ 的 Frobenius 配对可右乘到最高层，且只需取互补重数组。由 (2) 可先乘本组 $h_c-a$ 步，所以本组内可右乘到最高次。该次每行一维，终点按上述置换给出。取该层各坐标之和作泛函，非零右理想都与单底非零相交，且不同起点的最高项有不同终点，故其核不含非零右理想。这给出所需 Frobenius 性。

## 5. 比较各组的 Betti 数

记 $\Lambda_{\{c\}}$ 为原覆盖的相应单组子代数。$G=\operatorname{gr}R$ 时，比较 $G_{\{c\}}$ 与 $\Lambda_{\{c\}}$。每个 $c$ 轨道上所有箭都向下一点，轨道允许只有一个点。组内只有一个变量时，(1) 及按一次生成直接给出截断有向圈代数，两端相同。下面设组内变量至少两个。

对 $a<h_c$，该组的次数 $a$ 空间是 (1) 中 $W_i(a\mathbf e_c)$。第 100、174 项给出的逐角半线性、线性同构限制到这些空间，因 §2 所用理想也相应。对组内的 $v$，第 178 项式 (1) 仍成立。右乘整组一次空间只需原端从相接顶点到该顶点加 $c$ 的所有箭，恰为一个角。对于另一式，即限制末支箭、在左边只取本组 $a-1$ 层，使用 §2 的路径理想来替代整个根基幂。此路径理想由顶点理想和根基乘得，所以第 140 项仍保持它与任意理想的乘积。在次数 $a$ 取角正好得到所需空间。由此可在每一组单独使用第 178 项。若有共同标量自同构，先按它变换原交换系数。

具体地，当 $h_c\ge4$，第 178 项和第 179 项 §§3–4 的比较直接给出相同的逐点 Betti 数。仅有一点的轨道仍可用相同证明，递推按整数内部次数前后进行。当 $h_c=2$，两端单底商均为同一根基平方零的代数，直接用第 127 项。当 $h_c=3$，只需比较二次层。若有三个平方零变量，第 178 项 §§2–3 的 $a=2$ 证明仍原样适用，混合二次单项式均存在。若为两个指数 $2,3$ 的变量，则第 178 项 §4 的二次秩检验与第 179 项 §4 的递推适用，取 $d=3$ 即可。各情形中都是先比较单底商及置换，再用第 127 项，必要时接分次模等价。$h_c=1$ 只能是一个变量，已在上文处理。

## 6. 计数

对 $s\ge4$，由[第 180 项](LOCAL-5215bf6e68.md)和 (2) 得 $G=\operatorname{gr}R$ 与 $\Lambda$ 的各阶 Betti 数按点相同。由 §3 的置换及第 127 项，$\Lambda$ 与 $B$ 的 Betti 数相同，$B,R$ 的 Betti 数又相同。因此 $\operatorname{gr}R$ 相比 $R$ 没有多出的 Tor。按第 179 项 §5 在 $R,A'$ 上用转移来的分次及 Euler 等式得到循环型相同，传回 $A,B$ 即得结论。

若所有移动量互不相同，单组均为单变量，全文只需理想格对根基和顶点理想乘积的保持，不用第 173–175 项的参数及射影直线论证。此时可用第 132 项的两次固定实现。

## 7. 最高次的有限自检

在 $\mathbb Z/2,\mathbb Z/3,\mathbb Z/4,(\mathbb Z/2)^2$ 上按下面的脚本取 $2\le n\le4$，$2\le d_u\le4$，$3\le s\le7$，至少两种移动量。共 2870 组输入，其中 1457 组在同长度下有不同重数组同终点，672 组有 §3 的额外纯组候选。逐个用次高层的所有补步求可能终点的交，均只剩 $\delta$。这只检查 §3 的组合推理，没有枚举稳定等价或核验一般 Tor 公式。

```python
from itertools import product,combinations_with_replacement
from collections import Counter
groups=[(2,),(3,),(4,),(2,2)]
for mod in groups:
    G=list(product(*(range(z) for z in mod)))
    def loc(cs,m):
        return tuple(sum(c[j]*a for c,a in zip(cs,m))%z for j,z in enumerate(mod))
    tests=Counter()
    for n in (2,3,4):
      for weights in combinations_with_replacement(G,n):
        C=sorted(set(weights))
        if len(C)<2 or {loc(C,m) for m in product(range(len(G)),repeat=len(C))}!=set(G):continue
        for hvar in product((1,2,3),repeat=n):
          s=sum(hvar)
          if not 3<=s<=7:continue
          H=[sum(a for c,a in zip(weights,hvar) if c==j) for j in C]
          shift=loc(C,H)
          assert shift==loc(weights,hvar)
          tabs=Counter()
          for m in product(*(range(a+1) for a in H)):tabs[sum(m),loc(C,m)]+=1
          tests['same-endpoint']+=int(max(tabs.values())>1)
          tests['repeat']+=int(len(C)<n)
          tests['loop']+=int(G[0] in C)
          def possible(m):
            return all(a<=b or b+1==s for a,b in zip(m,H))
          cand=set(G)
          for j in range(len(C)):
            m=H.copy(); m[j]-=1
            ends=set()
            for k in range(len(C)):
                p=m.copy();p[k]+=1
                if possible(p):ends.add(loc(C,p))
            cand &= ends
          assert cand=={shift},(C,H,shift,cand)
          if s-1 in H:
              j=H.index(s-1);p=[0]*len(C);p[j]=s
              assert loc(C,p)!=shift
              tests['extra-pure']+=1
          tests['total']+=1
    print(mod,dict(tests))
```
