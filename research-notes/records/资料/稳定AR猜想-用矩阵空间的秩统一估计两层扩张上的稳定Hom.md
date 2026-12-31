# 用矩阵空间的秩统一估计两层扩张上的稳定 Hom

2026 年 12 月 15 日。这里把问题放在 \(k\)-线性 Hom 有限的 Krull–Schmidt 三角范畴 \(\mathcal C\) 中，先取 \(k\) 代数闭。用 \(\Sigma\) 表示悬移。固定对象 \(T\)，写 \(w(X)=\dim_k\mathcal C(X,T)\)。这一节不要求 \(T\) 的直和项之间正交。

**主要结论。** 假设 \(w(X)>0\) 对每个非零 \(X\) 成立。固定两份有限列表 \(U_1,\ldots,U_p\) 和 \(V_1,\ldots,V_q\)，每份由两两不同构的非零不可分解对象组成。在所有三角
\[
        V(b)\longrightarrow X\longrightarrow U(a)
                    \xrightarrow{f}\Sigma V(b),\qquad
        U(a)=\bigoplus_i U_i^{a_i},\quad V(b)=\bigoplus_j V_j^{b_j}           \tag{1}
\]
中，只要 \(f\) 属于范畴根基，就有统一常数 \(c>0\) 使
\[
                   w(X)\ \ge\ c\left(\sum_i a_i+\sum_j b_j\right).           \tag{2}
\]
右边也给出同阶的上界，常数取各 \(w(U_i),w(V_j)\) 的最大值即可。若有同构直和项，先将它们从 \(f\) 中消去，\(X\) 不变。这只用连接态射的极小性。\(f\) 无须不可约。第 2 节还给出 (2) 的最佳常数、达到它的重数上界及有限检验法。

在自入射代数的稳定范畴中，(2) 蕴含 \(w(X)\ge c'\dim X\)，取无投射直和项代表。因此若全部对象都有 (1) 的表示，例如表示维数至多三，则每个有限 weak SMS 都是 SMS。更一般地，若只在[相邻点判据](稳定AR猜想-用AR相邻点的稳定Hom维数判定有限weak-SMS的生成性.md) 中需要检验的那批对象有这样的表示，也足够。对任意自入射代数，所有 Loewy 长度至多二的对象都有这一估计，对 \(T\) 没有长度假设。

## 1. 一个固定矩阵空间的公式

给定有限维向量空间 \(D_j,E_i\) 及子空间
\[
                     \mathcal L_{ij}\subseteq\operatorname{Hom}_k(D_j,E_i).
\]
给定非负整数向量 \(a,b\)，取分块矩阵空间
\[
   \mathcal M(a,b)=
          \bigoplus_{i,j}\operatorname{Mat}_{a_i\times b_j}(k)
                                     \otimes\mathcal L_{ij}
       \ \subseteq\ \operatorname{Hom}_k
        \left(\bigoplus_j k^{b_j}\otimes D_j,\ \bigoplus_i k^{a_i}\otimes E_i\right).
\]
对 \(D'_j\subseteq D_j\)，记 \(E'_i=\sum_j\mathcal L_{ij}D'_j\)。置
\[
                \delta(a,b)=
                   \max_{(D'_j)}\biggl(\sum_j b_j\dim D'_j
                                              -\sum_i a_i\dim E'_i\biggr).  \tag{3}
\]
零子空间给出零值。这里只出现有限多个整数系数向量，故也定义了非负实向量上的连续分段线性齐次函数。

任意 \(M\in\mathcal M(a,b)\) 都有 \(\dim\ker M\ge\delta(a,b)\)，只要限制到 \(\bigoplus_j k^{b_j}\otimes D'_j\) 即得。另一方面，记
\[
             C_D=\sum_j\lfloor(\dim D_j)^2/4\rfloor .
\]
则对任意整数 \(m>C_D\)，有
\[
             \min_{M\in\mathcal M(ma,mb)}\dim\ker M=m\delta(a,b).           \tag{4}
\]

**证明。** 考虑所有 \((M,x)\) 满足 \(Mx=0\) 的关联簇。把 \(x_j\in k^{mb_j}\otimes D_j\) 的系数向量张成的空间记为 \(D'_j\)。按 \(u_j=\dim D'_j\) 和 \(v_i=\dim E'_i\) 分层。每一层的 \(x\) 参数维数至多
\[
                \sum_j u_j(\dim D_j-u_j)+m\sum_j b_j u_j.
\]
第一项来自各 Grassmann 簇。固定 \(x\) 时，映射 \(M\mapsto Mx\) 的像恰为 \(\bigoplus_i k^{ma_i}\otimes E'_i\)，因为每一行、每一块的系数可独立变动。故该层的维数至多
\[
                       \dim\mathcal M(ma,mb)+C_D+m\delta(a,b).
\]
在最大秩的非空开集上，核给出一个向量丛，所以最小核维数至多 \(C_D+m\delta(a,b)\)。

最后，交换张量因子的次序可知 \(\mathcal M(ma,mb)\) 正是 \(\mathcal M(a,b)\) 的 \((m,m)\) tensor blow-up。由 Ivanyos–Qiao–Subrahmanyam 的秩整除引理，最大秩为 \(m\) 的倍数，见 [Derksen–Makam，Proposition 1.7](https://arxiv.org/pdf/1606.06701)。此处只用无限域的结论，长方形矩阵也可补零行或零列。故最小核维数是 \(m\) 的倍数，与上下界合并即得 (4)。

这与 [Crawley-Boevey，Corollary 1](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/boevey.pdf) 中固定表示到一般表示的渐近 Hom 公式有相似之处。该文的 Corollary 1 给的是极限。上面直接对任意分块线性空间作参数估计，并利用整除性，以便在两个同时出现的核上取同一重数。

## 2. 两个核与最佳常数

每一对 \(i,j\) 固定根基空间
\[
                       B_{ji}=\operatorname{rad}_{\mathcal C}(U_i,\Sigma V_j).
\]
在 (1) 中 \(f\) 的各个分量可在这些空间内独立变动。将 \(\mathcal C(-,T)\) 作用于三角，得到
\[
 \begin{aligned}
    w(X)&=\dim\ker A(f)^*+\dim\ker B(f),\\
    A(f)&:\mathcal C(\Sigma V(b),T)\longrightarrow \mathcal C(U(a),T),\\
    B(f)&:\mathcal C(V(b),T)\longrightarrow\mathcal C(\Sigma^{-1}U(a),T).
 \end{aligned}                                                               \tag{5}
\]
上标星表示 \(k\)-对偶。两支箭分别由 \(f\) 和 \(\Sigma^{-1}f\) 预合成。对 \(A(f)^*\) 取分块空间
\[
              \mathcal C(U_i,T)^*\longrightarrow\mathcal C(\Sigma V_j,T)^*
\]
中由 \(B_{ji}\) 诱导的像。对 \(B(f)\) 取
\[
              \mathcal C(V_j,T)\longrightarrow\mathcal C(\Sigma^{-1}U_i,T)
\]
中由同一 \(B_{ji}\) 诱导的像。在这两个空间上分别按 (3) 计算，前者源重数为 \(a\)、靶重数为 \(b\)，后者源重数为 \(b\)、靶重数为 \(a\)。记两值之和为 \(\rho(a,b)\)。于是每个 (1) 中的 \(w(X)\ge\rho(a,b)\)。

取 \(m\) 大于两个 \(C_D\)。尽管 (5) 中两矩阵由同一个 \(f\) 决定，它们同时达到最小核维数。事实上对每一个单独的矩阵，全部根基映射到相应分块矩阵空间的参数映射是满的。各自最大秩条件在原来的根基映射空间上都是非空开集，它们的交仍非空。故
\[
         \min_{f\in\operatorname{rad}(U(ma),\Sigma V(mb))} w(X_f)
                                      =m\rho(a,b),                           \tag{6}
\]
其中 \(X_f\) 为 (1) 的中项。

设两列表不同时为空。令 \(\Delta\) 是所有分量非负、总和为一的实单形。则
\[
                            c=\min_{(a,b)\in\Delta}\rho(a,b)                 \tag{7}
\]
就是 (2) 中的最佳常数。事实上 \(\rho\) 为有限多个整系数线性函数的最大值。因此 (7) 是有理线性规划，在某个有理点达到。清分母并用 (6) 便在真实三角上达到该比值。若 \(c=0\)，得非零端点总重数和一支根基映射 \(f\) 满足 \(w(X_f)=0\)。检测性给出 \(X_f=0\)，于是 \(f\) 是同构，根基中的同构只能在零对象上出现，矛盾。故 \(c>0\)。同一论证表明，只要求 \(T\) 检测这两列表所给出的全部非零中项就足够。

**显式有限范围。** 令 \(r=p+q\)，令 \(d\ge1\) 为 (5) 中每种单项 Hom 空间维数和 \(1\) 的最大值。每个 \(\rho\) 的线性片段系数的绝对值至多 \(d\)，因为每个坐标的系数是一个源子空间维数减去另一个靶像空间维数。引入目标值变量 \(z\)，将所有片段写为 \(\ell(a,b)\le z\)。在最优顶点取 \(r+1\) 条独立的等式，其中包括总和为一的等式。按最后一列及总和行展开行列式，清分母所需的正整数至多
\[
                        D=(r+1)!\,d^{\,r-1}.
\]
所以检测成立时可以取 \(c\ge1/D\)。若只想检验检测性，有反例就有总重数至多
\[
                 D\left(1+\max\{C_{\mathcal C(U,T)^*},C_{\mathcal C(V,T)}\}\right)
\]
的反例。其中两个 \(C\) 都按第 1 节对相应列表逐项求和。这一界只为说明有限性，通常远大于实际的最小重数。给定重数时只须检验两个矩阵的泛秩。

## 3. 自入射代数及表示维数

令 \(\mathcal C=\underline{\mathrm{mod}}\,A\)，其中 \(A\) 为有限维自入射代数。以 \(|X|\) 表示无投射直和项代表的 \(k\)-维数。对 (1) 用给定的两端代表实现一次扩张，删去中项的投射直和项，故
\[
         |X|\le\sum_i a_i|U_i|+\sum_j b_j|V_j| .
\]
如果初始连接态射不是根基态射，先用行列变换分出可逆分量，一次去掉一对同构直和项，剩余连接态射在根基中。三角直和分解说明中项没有变。于是对所有这样的 \(X\)，
\[
       w(X)\ge\frac{c}{\max\{|U_i|,|V_j|\}}\,|X|.                           \tag{8}
\]
在有限多个这样的列表对之间可取下界的最小值。

特别地，若存在 \(M\) 使每个无投射项的 \(X\) 都有普通短正合列
\[
                     0\longrightarrow M_1\longrightarrow M_0
                                      \longrightarrow X\longrightarrow0,
                       \qquad M_0,M_1\in\operatorname{add}M,
\]
旋转三角即可取 \(V\) 来自 \(M\)，\(U\) 来自 \(\Sigma M\)。因此 \(w(X)\) 对这些 \(X\) 满足统一的 (8)。这个条件对 \(\operatorname{repdim}A\le3\) 成立。具体地，取生成余生成元 \(M\) 使 \(\operatorname{gl.dim}\operatorname{End}_A(M)\le3\)，参看 [Ringel，On the representation dimension of artin algebras](https://arxiv.org/pdf/1107.1861)。给 \(X\) 取两项内射余呈示。施加 \(\operatorname{Hom}_A(M,-)\) 后得到两个投射模之间映射的核 \(\operatorname{Hom}_A(M,X)\)，故这个核的投射维数至多一。取 \(M_0\to X\) 为右 \(\operatorname{add}M\) 逼近，因为 \(M\) 生成，它是满射。其核 \(M_1\) 满足 \(\operatorname{Hom}_A(M,M_1)\) 为投射模，所以 \(M_1\in\operatorname{add}M\)。最后一步也可直接将一个同构 \(\operatorname{Hom}_A(M,M')\to\operatorname{Hom}_A(M,M_1)\) 沿 \(M'\in\operatorname{add}M\) 提升，得到的 \(M'\to M_1\) 是同构，因为 \(M\) 生成。

故在这类代数上，每个有限 weak SMS 都是 SMS，直接应用[项目稿 Theorem 3.4（参见公开稿）](https://arxiv.org/abs/2612.34085)。这里的线性估计对于任意检测对象都成立。在应用于生成性时才取有限正交系统的直和。此结论不含任意 SMS 项数相同的断言。

如果只知道一个对象为 (1) 中某个中项的**直和项**，上述不等式未必能单独控制它。也不能允许 \(U_i,V_j\) 任取无限多种移位后仍沿用同一个 \(c\)。所以这里没有从一般的 Rouquier 维数至多一直接推出这个结论。

## 4. 不限制代数时，哪些顶点已受控制

* 对所有 \(XJ^2=0\) 的 \(X\)，取顶与根基的短正合列，两个列表均可取普通非投射单模。这个推论限制的是待检验的源模 \(X\)。[短成员记录](稳定AR猜想-任意自入射代数上Loewy长度至多二的有限weak-SMS.md) 则是限制系统中的靶模，那里同时得到了项数。
* 更一般地，若有一对固定的有限表示型商代数，使某族模均有子模和商模分别是这两个商代数上的模，也适用 (8)。例如有理想 \(I_1,I_2\) 满足 \(I_1I_2\subseteq\operatorname{soc}A\)，而 \(A/I_1,A/I_2\) 都为有限表示型，则任取无投射项的 \(X\)，取子模 \(XI_1\) 即可。
* 固定有限个稳定自等价，可以把上述列表分别施加这些自等价，取并集。因此只要每个需要检查的顶点都能由这有限种变换之一送到上述两项扩张范围，就有统一下界。特别地，在[准单模判据](稳定AR猜想-用准单模判定可用分支与SMS的可能项数.md) 适用时可只对有关的口部顶点做这件事。
* 如果一个有限 weak SMS 不是 SMS，取 \(T\) 为其直和，则一定有 \(w(X)=1\) 而 \(w(\tau^{-1}X)\) 任意大的顶点，见[相邻点记录第 1、7 节](稳定AR猜想-用AR相邻点的稳定Hom维数判定有限weak-SMS的生成性.md)。这样的序列最终离开任意预先给出的有限两列表扩张范围。因为留在范围内的顶点由 (8) 具有有界的模维数，它们的 \(\tau^{-1}\) 像维数也有界。若全部稳定分支为管或 \(\mathbb ZA_\infty\)，这样的反常增长还可在准单模上检验。

## 5. 极小性的作用及一个秩差

设 \(A\) 是基本自入射代数。一个非零稳定映射的源、靶维数比可以任意大，例如表示无限时取维数无界的不可分解模到其顶单模的投影。这些投影甚至是满射，且因源模不可分解而右极小。它们都不经投射分解。所以只把普通映射改为稳定映射，或只要求右极小，均不足以把端点的模维数比限制住。

(2) 在三角上控制的是检测函数。若需要所有模上的另一种表述，取 \(T\) 的投射盖 \(P_T\to T\)，写 \(J_T=\Omega T\)。给定投射模间的映射 \(f:P_1\to P_0\)，记 \(r_W(f)\) 为 \(\operatorname{Hom}_A(f,W)\) 的秩。则
\[
     h(\operatorname{coker}f,T)
         = r_{P_T}(f)-r_{J_T}(f)-r_T(f)
         = h(\operatorname{im}f,J_T).                                       \tag{9}
\]
第一式由稳定 Hom 等于普通 Hom 减去经 \(P_T\) 分解的像，以及 \(P_0\) 的投射性立即得到。第二式由合冲得到。若 \(f\) 是非零根基映射，像非零且无投射项，所以检测性恰给出右侧严格为正。这些像遍历全部非零无投射项的模，因为可取投射盖到内射包的复合，而该复合没有可逆直和分量。

这里有一处关键差别。(5) 是两个非负核维数的和，可以在同一个开集上同时极小化。(9) 含有相反符号的秩，各秩同时达到泛秩不能说明秩差已达到最小值。因此 (9) 尚不能用 (4) 直接推出全部自入射代数的线性下界。
