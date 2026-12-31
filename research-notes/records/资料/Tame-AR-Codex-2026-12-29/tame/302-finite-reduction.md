# 不要求单位秩的有限化，实际系统给出有限的相对范畴

2026 年 12 月 28 日。承接[第 299 稿](299-detecting-table.md)、[第 300 稿](300-relative-translation.md)、[第 301 稿](301-gap-equations.md)。用 tame 实际端构造的有限表 $\mathcal F$，先只在该端没有正交单模的分量之和 $\mathcal W_0$ 上作。$S$ 为全体普通单模之和，$\mathcal G$ 是其中非零限制项表，$\mathcal E$ 把有箭的秩一项取全轨。$\mathcal Z$ 是与 $\mathcal F$ 双向 $\Phi$ 零的全部限制项。有限可表不会出现。

**定理。** $\mathcal Z$ 只有有限多个不可分解项。具体地，令 $V$ 为右模 $\operatorname{Fac}(\operatorname{rad}\Lambda_\Lambda)$ 的基本加性生成元。各不可分解项属于以下有限来源之一。

1. $M_{\mathbb S V}$ 的直和项。
2. $\mathcal E$。
3. 以 $\mathcal E$ 中同一组的两件秩一项为端点的非零连接箭的秩二不可分解中项。每个有向端点对至多给出一件。跨轨组实际不给出这类额外项。

不假设一件秩一项能单独实现为某个实际 $M_X$。$V$ 的有限性用 [Chen–Chen–Wen–Xia，Proposition 5.2、Remark 5.3 及 Proposition 5.5，第 24–27 页](https://arxiv.org/pdf/2611.41684#page=24)，右模用对偶侧。其余论证如下。

## 1　与实际单模的误差为零时

这里给出项目 2 [平方界稿](../support/zo/StAR-tame-W-square-2026-12-28.md)的零值版本。若 $\Phi(M_S,L)=0$，则 $L\in\operatorname{add} M_{\mathbb S V}$。所有函子在 $\mathcal W_0$ 上计算，$L$ 为非可表项。

在 $\mathcal W_0$ 的实际箭中记 $J_D$ 为 $H(-,D)$ 取值为零的箭。先有 $J_S\subseteq[V]$，因为普通顶零的箭落在靶根基，后者属于 $\operatorname{Fac}(\operatorname{rad}\Lambda)$。Serre 配对给 $J_{\mathbb S V}\subseteq[S]$。详细地，对 $a:R\to R'$，$H(a,\mathbb S V)=0$ 等价于 $H(V,a)=0$，故 $a$ 作为第二变量与 $[V](\mathbb S^{-1}R',R)$ 正交，因而与 $J_S(\mathbb S^{-1}R',R)$ 正交。这正是经有限份 $S$ 分解的条件，对到各单模后合的共同核取正交补即可。因此 $LJ_{\mathbb S V}=0$，因为每次经 $S$ 分解后，$S\to R'$ 再接 $M_{R'}\to L$ 在 $\Phi(M_S,L)$ 中。

为重述最后的识别，若 $LJ_D=0$，所有 $L\to M_D$ 的共同核为零。对 $x\in L(R)$，把 $L$ 写成点值元素对应可表的滤过余极限。滤过性由弱余核及 $L$ 为上同调函子得到。对 $x$ 的各种表示 $R\xrightarrow a R'\xrightarrow y L$，其中 $y\in L(R')$，子空间 $H(R',D)a\subset H(R,D)$ 向下滤过，取到最小值。此值即自然变换在 $x$ 上的全部可能值，因任一有限组自然性条件可取共同细化，线性方程的每个有限子组可解即整体可解。因此若 $x$ 落在共同核，则有表示的 $a\in J_D$，给出 $x=0$。再因 $\operatorname{Nat}(L,M_D)$ 在 $\operatorname{End}M_D$ 上有限生成，有限支测试已经给单射，由内射性分裂。这里有限生成在 $B$ 中用各支完备格及有限余维，另加有限维的 $\Phi$ 即得。取 $D=\mathbb S V$ 即证。

## 2　只有接触有箭位置的项尚待处理

$L\in\mathcal Z$ 已与 $\mathcal F$ 双向 $\Phi$ 零。若也与 $\mathcal E$ 双向为零，则属于第 1 节，因此只需处理 $\mathcal E$ 上有误差的表外项。由第 301 稿，秩一情形已经属于 $\mathcal E$。否则 $L$ 是一件秩二项，两个位置分别在同一组 $\mathcal P\subseteq\mathcal E$ 所占的两段内，允许同段。由第 301 稿 (3) 一次在相应配对位置之后，一次在另一配对位置之前。称这两处为 $u,v$，在 $u$ 的前一配对位置任取一件 $P\in\mathcal P$。从 $P$ 到 $u$ 不越过 $\mathcal F$ 标记。

## 3　从秩二项切掉一个位置

选 $i:P\to L$ 在 $B$ 内仅在 $u$ 上有非零分量，取从 $P$ 到 $u$ 的最短箭，再任取提升。第 300 稿第 1 节的分式单箭版本给出
\[
            \cdots\to P\xrightarrow i L\xrightarrow q Y
                              \xrightarrow\eta\Sigma P\to\cdots .    \tag{1}
\]
$\eta\in\Phi$，$Y$ 在 $v$ 的支上有秩一，其他各支秩零。$Y$ 同时属于 $\mathcal Z$。确实 $B(L,F)\to B(P,F)$ 对各 $F\in\mathcal F$ 满，因为 $i$ 走到 $u$ 不越过表内标记，$L\to F$ 可单独取出这一列，各行允许的最短阶数都正好相合。在实际自然变换上仍满，因为 $\Phi(P,F)=0$。对所有移位也成立，故 $\mathcal A^+(Y,F)\to B(L,F)$ 单，$\Phi(Y,F)=0$。由对偶即得 $Y\in\mathcal Z$。尤其没有额外的可表项，因此 $Y$ 是一件秩一项。

若 $\eta=0$，由内射性测试可裂出 $P$，与 $L$ 不可分解矛盾。故 $Y\notin\mathcal F$。还须证明 $Y$ 与 $v$ 同段。分式 $q$ 在 $u$ 的列为零，在 $v$ 的列是某非零标量。对每件 $F\in\mathcal F$，$B(F,L)\to B(F,Y)$ 满，因 $\Phi(F,\Sigma P)=0$。所以 $q$ 在 $v$ 的列乘上从每个表内标记到 $v$ 的最短箭，都是到 $Y$ 的最短箭。逐标记作，因为异项间矩阵行列独立。若 $v,Y$ 不同段，在两条开弧上各有一个标记，这两个标记所需的阶数差相差一，不能同时满足。单个标记时本来只有一段。由第 301 稿的隔离性，$Y$ 必为 $\mathcal P$ 中一件。

## 4　端点给有限性

在单个内箭组由第 298 稿 (1)，每个 $\Phi(Y,\Sigma P)$ 至多一维。跨轨组的各自全轨内部双向 $\Phi$ 零，跨全轨由第 296 稿 (1) 也至多一维。固定两个端点，非零连接箭故只差非零标量。若 (1) 有两件不可分解中项，按第 296 稿第 1 节，前后互作比较映射，往返保持 $i$。若两件不同则往返在根基中，幂趋零，违反 $i$ 分式非零。故至多一件。

跨轨组还可进一步排除。第一步由第 301 稿 (2) 知 $\Phi^2$ 在该组出发和结束时为零，故 $\phi(X,L)=b(TX,L)$ 且 $\phi(X,L)=b(L,TX)$，后式用 $\Phi(L,\mathbb S X)$ 及 $T^2X=\mathbb S X$。故 $u,v$ 所对应的配对位置实际相同。于是 $P,Y$ 属同一全轨，$\Phi(Y,\Sigma P)=0$，矛盾。至此定理成立。
