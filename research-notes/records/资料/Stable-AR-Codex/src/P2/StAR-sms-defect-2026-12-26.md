# 任意 sms 的重数缺额公式及压缩引理

项目 2 · 2026 年 12 月 26 日 · 研究稿

## 1　最短滤过的重数

设 $\mathcal C$ 是 $k$ 线性 Hom 有限的 Krull–Schmidt 三角范畴，悬移为 $\Sigma$。令 $\mathcal X=\{X_1,\ldots,X_m\}$ 为有限正交砖族，假设 $\mathcal C(X_i,X_j)=k\delta_{ij}$，且 $\mathcal X$ 在扩张、有限直和及直和项下生成 $\mathcal C$。写
\[
        H_i(U)=\mathcal C(X_i,U),\qquad
        h(U)=(\dim_k H_i(U))_{i=1}^m .
\]

用三角 $X_i\xrightarrow f U\to U'\to\Sigma X_i$ 和非零的 $f$ 将 $U$ 换成 $U'$，记一次标号 $i$。从任意 $U$ 出发都在有限步终止于零，且记录的重数列 $d(U)\in\mathbb N^m$ 与选择无关。这是最短滤过的弱 Jordan–Hölder 性质，可对照 [Wang–Wei–Zhang–Zhang, Semibricks and the Jordan–Hölder property，命题 2.1、定理 3.5](https://www.researchgate.net/publication/381491063_Semibricks_and_the_Jordan-Holder_property) 和 [Wang–Wei–Zhang–Zhou 关于长度范畴的定理 3.9](https://arxiv.org/pdf/2502.07367#page=10)。以下给一个三角情形的直接证明，以便核对所用的生成性。

非零对象总能作下一步，否则从 $\mathcal X$ 到它的箭全零，扩张生成便迫使恒等为零。两种首步 $f:X_i\to U$ 和 $g:X_j\to U$ 若只差源的同构，则余项同构。否则 $g$ 在 $\operatorname{cone} f$ 中的复合非零，因为消失就需经 $f$ 分解。反向同理。由八面体公理，两条路径交换先后次序各走两步后都到 $\operatorname{cone}(f,g)$，其中 $(f,g):X_i\oplus X_j\to U$。

称存在一条有限归零路径的对象为可约对象。对已知归零路径长度归纳，用上一个交换方块，知任意首步后都可按缩短一的长度归零，且沿途总重数相同。故可约对象的任何路径均终止且重数唯一。可约性传给直和项，因为总能先在指定非零直和项内继续，另一项不动。它也对扩张封闭。若 $U\to V\to W\to\Sigma U$ 两端可约，对 $U$ 的归零长度归纳。取首步 $X_i\to U$，记余项为 $U'$。则复合 $X_i\to V$ 的锥是 $U'$ 和 $W$ 的扩张，故可约。复合为零时 $V$ 是此锥的直和项，非零时直接归零。因而全部对象可约。若允许首箭为零的滤过，则这一步的余项含原对象为直和项，所以不可能比上述路径更短。

特别地
\[
 d(U\oplus V)=d(U)+d(V),\qquad d(U)=0\iff U=0,\qquad
 d(U)=\mathbf e_i\iff U\simeq X_i.                                  \tag{1}
\]

## 2　任意三角的逐项缺额

记 $C_{\mathcal X}$ 的第 $i$ 列为 $\mathbf e_i+d(\Sigma X_i)$。则每个三角
$U\xrightarrow a V\to W\to\Sigma U$ 都满足
\[
 \boxed{\quad d(U)+d(W)-d(V)
      = C_{\mathcal X} \big(\dim_k\ker H_i(a)\big)_i .\quad}          \tag{2}
\]
这里的矩阵是按内射包方向排列的。$\mathcal X$ 不需要来自另一个代数。

**证明。** 若某 $f:X_i\to U$ 满足 $af\ne0$，分别以 $f,af$ 做一次归零步骤，得 $U',V'$。八面体给三角 $U'\xrightarrow{a'}V'\to W\to\Sigma U'$，且两个首步三角之间的竖箭依次为 $1,a,a',1$。由 (1) 和首步计数，(2) 左侧不变。对任意 $j$ 有
\[
                      \ker H_j(a)\simeq\ker H_j(a').
\]
事实上右边的元素在 $H_j(\Sigma X_i)$ 像为零，故来自 $H_j(U)$。其提升经 $a$ 后在 $H_j(V)$ 内来自 $H_j(X_i)$，减掉对应的 $f$ 的复合就落在左核。单性来自 $H_j(af)$ 的单性。故可迭代到 $H_i(a)=0$ 对全部 $i$ 成立。

这个论证先给出一个特例。若起初 $H_i(a)$ 全单，则最后 $U'=0$，因而
\[
                        d(V)=d(U)+d(W).                             \tag{3}
\]
对任意 $U$，取按各 $H_i(U)$ 的基给出的求值箭 $T=\bigoplus_i X_i^{h_i(U)}\to U$，补成三角 $T\to U\to D\to\Sigma T$。求值箭在每个 $H_i$ 上为同构，因此 $D\to\Sigma T$ 在每个 $H_i$ 上为单。对这两支箭分别用 (3)，得
\[
                  d(U)+d(\Sigma U)=d(T)+d(\Sigma T)=C_{\mathcal X}h(U).
                                                                        \tag{4}
\]
最后在全部 $H_i(a)=0$ 时，旋转一次，$V\to W$ 在每个 $H_i$ 上为单。因此
$d(W)=d(V)+d(\Sigma U)$，代入 (4) 即是 (2)。证毕。

## 3　自入射代数上的普通秩公式

现设 $\mathcal C=\underline{A\text{-mod}}$，$A$ 是代数闭域上基本有限维自入射代数，去半单直因子。$S_v$ 为普通单模，$[Z]$ 是普通组成重数列，$p(M,N)$ 是普通同态中经投射因子化的子空间维数。令 $K$ 的第 $v$ 列为 $d(S_v)$。对任意普通模 $Z$，允许有投射项，有
\[
 \boxed{\qquad d(\underline Z)=K[Z]-C_{\mathcal X}
                               \big(p(X_i,Z)\big)_i .\qquad}          \tag{5}
\]
事实上对短正合列 $0\to U\xrightarrow a V\to W\to0$，从 $X_i$ 出发经投射的箭到 $W$ 都能提升为到 $V$ 的经投射箭。后者投到 $W$ 为零的部分就是所有到 $U$ 且经 $a$ 复合后稳定为零的箭。故
\[
      p(X_i,V)-p(X_i,U)-p(X_i,W)=\dim\ker H_i(\underline a).
\]
结合 (2) 可知 $d(\underline Z)+C_{\mathcal X}(p(X_i,Z))_i$ 对普通短列可加。在单模上 $p(X_i,S_v)=0$，即得 (5)。

**压缩引理。** 取无投射直和项的非零 $Z$。若
\[
               [Z]\le[X_j],\qquad p(X_i,Z)\ge p(X_i,X_j)
                                      \quad\text{对全部 }i,          \tag{6}
\]
则 $Z\simeq X_j$。因为 (5) 给出 $0\ne d(\underline Z)\le\mathbf e_j$，用 (1) 即得。也可把 (6) 中的秩改为 $p(Z,X_i)\ge p(X_j,X_i)$，因 $p(U,V)=p(V,\nu U)$，而 $\nu$ 置换 sms，见 [Chen–Xing–Zhang 引理 2.5](https://arxiv.org/pdf/2612.34085#page=5)。$\nu X_i$ 与相应成员的同构在无投射项代表之间也成立。

**更强的整族形式。** 设 $a\ge0$ 是整数列，$X^a=\bigoplus X_i^{a_i}$。若 $Z$ 是无投射项代表且 $[Z]=[X^a]$、$p(X_i,Z)\ge p(X_i,X^a)$ 对每个 $i$ 成立，则全部秩取等，$d(Z)=a$，并且 $Z$ 有各 $X_i$ 依次出现 $a_i$ 次的普通滤过。证明如下。先有 $d(Z)\le a$。沿非零首箭归零时，每个三角 $X_i\to Z'\to Z''\to\Sigma X_i$ 可写成普通短列 $0\to X_i\to Z'\oplus P\to Z''\to0$，其中 $P$ 投射，三项非投射部分取已选代表。具体可补入核的内射包并延拓第一箭，此时余核无投射项。若余核有投射项，拆下它，得到的仍是相同的非投射三角。于是
\[
                 [Z]\le\sum_i d_i(Z)[X_i]\le [X^a]=[Z].
\]
所有步骤中的投射项均为零，各标号数取等，再由 (5) 及 $C_{\mathcal X}$ 的正对角得到全部投射秩取等。若一开始只知道 $[Z]\le[X^a]$，仍有 $d(Z)\le a$ 和 $[Z]\le\sum_i d_i(Z)[X_i]$，此时不能仅由这两式断言各步没有投射项。

(5) 和 (6) 为仅有 sms 时提供了[交叉支撑计数稿](StAR-crossed-layers-2026-12-26.md)所需的压缩。它们本身未给出任意 sms 的计数不等式。
