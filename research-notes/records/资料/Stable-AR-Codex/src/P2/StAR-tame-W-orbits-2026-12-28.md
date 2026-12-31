# 共口、异口及相邻移位的统一扣除

项目 2，2026 年 12 月 28 日。研究稿。接[两次消失稿 (2)](StAR-tame-W-threshold-2026-12-28.md)及[实现稿](StAR-tame-W-realization-2026-12-28.md)。取有实际总秩一对象的情形，每个单独的限制项均可实现。仍在一个实际端计算，写 $S_*$ 为普通单模之和，含所有 $\mathcal W$ 单模测试，$\Sigma=\Omega^{-1}$。$P$ 遍历全部秩一限制项，记
\[
 \begin{aligned}
   b(P)&=[\Phi(P,M_{S_*})=0],\\
   \mathcal H&=\{P:\Phi(P,M_{S_*})=\Phi(M_{S_*},P)=0\},\\
   \mathcal F&=\{P:b(\Sigma^jP)=1,\ j=0,1,2,3\}.
 \end{aligned}
\]
$b$ 在本稿只表示这个布尔值。$\mathcal N,\mathcal D,\mathcal E$ 如两次消失稿，$a=|\mathcal N|,\ d_0=|\mathcal D|/2,\ c_0=|\mathcal E|$。用 $z_w$ 表示非 (B) 普通单模数。

## 1　精确的四步表

有如下不交并及计数
\[
 \begin{aligned}
 \mathcal H&=\mathcal N\ \sqcup\ \Omega\mathcal D\
                                        \sqcup\ \Omega\mathcal E,\\
 \mathcal F&=\bigcup_{j=0}^3\Sigma^j
                   \{P\in\mathcal N:\tau P\in\mathcal N\},\\
 |\mathcal F|&=4(d_0+c_0),\qquad
           |\mathcal N\cap\mathcal F|=2d_0+3c_0,\\
 \boxed{\quad 2s=\sum_i r_i+\tfrac34|\mathcal F|
                          +|\mathcal H\setminus\mathcal F|+2z_w.\quad}   \tag{1}
 \end{aligned}
\]
这些集合仍随 $S_*$ 而定。式 (1) 说明在满四步的部分，共口及异口的配对类型改变不会额外改变总数。

**证明。** $\nu$ 置换所有单模，也置换三个有标记集合并保持箭向。$\Phi$ 的 Serre 对偶及 $\mathbb S^{-1}=\Sigma\nu^{-1}$ 给 $P\in\mathcal H$ 等价于 $b(P)b(\Sigma P)=1$，故第一行由两次消失稿 (2) 作合痕即得。因 $\Sigma^2=\tau^{-1}\nu$，而秩一项上 $\tau^2=1$ 到同构，故 $\Sigma^4P=\nu^2P$。所有布尔值在每四步后重复，**不用假定 $\nu$ 逐点固定，也不要求四个位置各异**。

若 $P,\tau P$ 都在 $\mathcal N$，则 $P,\Sigma^2P$ 都在 $\mathcal H$，四个 $b$ 全是一。反之，固定 $P\in\mathcal F$，以 $j=0,1,2,3$ 对四个位置 $\Sigma^jP$ 写 $n_j,d_j,e_j$ 表示属于 $\mathcal N,\mathcal D,\mathcal E$ 的示性值。第一行给
\[
                         1=n_{j-1}+d_j+e_j .
\]
当 $n_j=n_{j+2}=1$ 时，对应实际两件的相反项同时被用到。它们要么 $d_j=d_{j+2}=1$，要么恰一个位置有 $e=1$。其余位置 $d=e=0$。这是因 $\Sigma^2P=\nu\tau P$ 且 $\nu$ 逐件保持分类。若没有对位的一对一，等式反而使 $n$ 全为一，矛盾。若两对对位全为一，也与等式矛盾。故恰有一对。共口时另一对两处皆空，异口时另一对恰有一处属于 $\mathcal N$。即每四个位置上
\[
  (\textstyle\sum n,\sum d,\sum e)=(2,2,0)
                              \quad\text{或}\quad(3,0,1).
\]
这给第二行和有限性。对 $\mathcal F$ 内每个起点都写一张表再求和，各步都是置换，各示性值恰好被计算四次，得第三行。$\mathcal H\setminus\mathcal F=\mathcal N\setminus\mathcal F$。最后代入[标号稿 (2)](StAR-tame-W-labels-2026-12-28.md) 即得。

## 2　两条直接限制

第一，$\mathcal H$ 全族内部 $\Phi$ 双向消失。两件来自 $\mathcal N$ 时用普通正交，两件来自 $\Omega(\mathcal D\sqcup\mathcal E)$ 时同时撤掉合痕，交叉时用 $\mathcal H$ 定义。$\mathcal F$ 对所有移位封闭，故其任意两项的任意相对移位仍无误差。

第二，若双位置混合单模的限制为平移交换的一对 $P\oplus\tau P$，则 $P,\tau P\in\mathcal F$。事实上它们都在 $\mathcal H$。于是整条移位轨已经有一对相反的单位置标号，不会在四步表中另造新轨。对顶底都在混合点的 $C$ 模也一样，只要其限制含有这样的一对。此时对混合单模的 $\Phi$ 消失用[迹商稿 (3)](StAR-tame-W-traceheart-2026-12-28.md)，对 $\mathcal W$ 单模的消失用顶底。这个结论没有断言双位置标号不可能出现。

对于 $P=M_S\in\mathcal N$，$P\in\mathcal F$ 还等价于 $S$ 在 $C$ 中没有任何 $\Phi$ 贡献的一次入箭或出箭。确实另外两个布尔值就是 $\Phi(\tau P,M_{S_*})$ 和 $\Phi(M_{S_*},\tau P)$ 的消失。对同一套单模用[短角稿 (5)](StAR-tame-W-short-2026-12-28.md)和标号稿 §5，包括 $w$ 端点即可。两端比较仍须控制 $\mathcal F$、未满四步的 $\mathcal H$ 以及 $w$ 项之间的补偿。
