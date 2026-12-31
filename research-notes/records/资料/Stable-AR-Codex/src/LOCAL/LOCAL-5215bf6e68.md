# 两个子代数按任一顺序相乘均为向量空间同构时的 Tor

2026-12-17。研究稿。这里给出一个直接用相对 bar 分辨率的证明，供后面的多重分次代数使用。没有要求两个子代数逐元交换。

设 $E=\prod_{i=1}^r k e_i$，$G$ 为有限维 $\mathbb N^2$ 分次代数，$G_{0,0}=E$，置
\[
                    X=\bigoplus_a G_{a,0},\qquad
                    Y=\bigoplus_b G_{0,b}.
\]
假定乘法
\[
                  X\otimes_E Y\longrightarrow G,\qquad
                  Y\otimes_E X\longrightarrow G                     \tag{1}
\]
均为向量空间同构。以下不标底环的张量积都在 $E$ 上。则按左右顶点及内部双次数有
\[
 \operatorname{Tor}^{G}_m(E,E)\cong
      \bigoplus_{p+q=m}\operatorname{Tor}^{X}_p(E,E)
                         \otimes_E\operatorname{Tor}^{Y}_q(E,E).    \tag{2}
\]
特别地，以两端顶点为行、列记录单模 Betti 数，右边的维数按通常矩阵乘法及同调次数卷积。若 (1) 同时保持更细的分次，(2) 也保留这些分次。

## 1. 改变相邻两项的顺序

写 $U=\operatorname{rad}X,\ V=\operatorname{rad}Y$。由 (1) 先相乘再逆用相反顺序的同构，得到
\[
                           \tau:X\otimes Y\to Y\otimes X.
\]
它是 $E$-双模同构，保持双次数，特别 $\tau(U\otimes V)=V\otimes U$。以 $m_X,m_Y$ 记乘法，有
\[
\begin{aligned}
 \tau(m_X\otimes 1)
            &=(1\otimes m_X)(\tau\otimes1)(1\otimes\tau),\\
 \tau(1\otimes m_Y)
            &=(m_Y\otimes1)(1\otimes\tau)(\tau\otimes1).
\end{aligned}                                                       \tag{3}
\]
第一行的源为 $X\otimes X\otimes Y$，第二行为 $X\otimes Y\otimes Y$。将两边再按 $Y\otimes X\to G$ 相乘，均由结合律得到同一三重积，所以等式成立。规定 $\tau_q:X\otimes V^{\otimes q}\to V^{\otimes q}\otimes X$ 为依次使用 $\tau$ 将 $X$ 移到右端的映射，$q=0$ 时为自然同构。

## 2. 分辨率

取 $E$-左、$G$-右双模
\[
                       P_{p,q}=U^{\otimes p}\otimes
                                      V^{\otimes q}\otimes G .
\]
它们是右 $G$-投射模，因为前面各因子的张量积是右 $E$-投射模。约定零次张量幂为 $E$。垂直微分为 $V$ 的约化 bar 微分，即依次把相邻两个 $V$ 相乘，末项将最后一个 $V$ 乘到 $G$。水平微分同样合并相邻两个 $U$，末项先将最右一个 $U$ 用 $\tau_q$ 移过 $V^{\otimes q}$，再乘到 $G$。每一方向内部的各项从左到右用交替符号，第一项为正，次数为零时该方向微分取零。

水平末项两次合并最后的 $U$ 与先合并最后两个 $U$ 相容，这是 (3) 第一行逐个越过 $V$ 的结果，故水平微分平方为零。垂直方向为通常的 bar 微分。两个微分交换，因为在不同位置的合并相容，水平末项与垂直内部合并用 (3) 第二行，两个末项相容则由 $\tau$ 在 $G$ 中保持乘积和结合律得到。取总微分 $d_h+(-1)^p d_v$。

先取垂直同调。沿 $Y$ 用约化 bar 分辨率再张量 $G$，由 (1) 的 $Y\otimes X$ 次序，$G$ 是左 $Y$-投射，故垂直同调集中于 $q=0$，该行等于
\[
                    U^{\otimes p}\otimes (E\otimes_Y G)
                          \cong U^{\otimes p}\otimes X .
\]
这里 $VG$ 正是第二个次数严格为正的部分，商为 $X$。在 $q=0$ 行，水平末项就是通常的 $X$ 乘法，诱导的水平复形为 $X$ 的约化 bar 分辨率。因此第一象限总复形以 $P_{0,0}=G\to E$ 增广后正合，给出右 $G$-模 $E$ 的投射分辨率。

## 3. 模去根基

对总复形施 $-\otimes_G E$。两个方向的末项均消失，水平末项也如此，因为 $\tau_q$ 仍将正 $X$ 次数的因子送到正 $X$ 次数。余下的是各自计算 $\operatorname{Tor}^X(E,E)$ 和 $\operatorname{Tor}^Y(E,E)$ 的约化 bar 复形在 $E$ 上的张量积。逐个中间顶点看，张量积在域 $k$ 上进行，故同调按 (2) 分解。各次的顶点及内部次数在构造中都保持。

**推广。** 对 $\mathbb N^b$ 分次，若任意两个不交的坐标子集所给子代数按两种顺序相乘都给出并集子代数的向量空间同构，可逐个分离坐标，得到所有单坐标子代数的同调卷积。
