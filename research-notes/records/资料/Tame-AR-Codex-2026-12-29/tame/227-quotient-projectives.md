# 去掉单轨内部无箭假设，投射限制由外点商的投射模控制

2026 年 12 月 28 日。沿用第 225 稿。$A$ 为实际基本连通表示无限 tame 自入射代数，$\mathcal O$ 为 $\nu$ 与 $\tau_A^2$ 保持的一批普通单模，$D=eAe$ 为非空余角。令 $\Gamma=A/AeA$ 为外点商，$G_j=e_j\Gamma$，$J_j$ 为 $\Gamma$ 上 $S_j$ 的内射包，$P_j=e_j A$。用 $\rho$ 表示 $\tau_A^2$ 在外点单模上的置换。除第 1 节外，先假设 $\Gamma$ 自入射。第 4 节说明删单条 $\nu$ 轨时这是结论。

## 1　平移平方逐件传送外点商的投射模

不要求 $\Gamma$ 自入射，均有
\[
              \tau_A^2 G_j=G_{\rho j},\qquad
              \tau_A^2 J_j=J_{\rho j}
                       \quad\text{在稳定范畴内}.                   \tag{1}
\]
取 $\Gamma$ 的根基 $R$。从 $S_j$ 起构造 $G_j/G_jR^l$。从第 $l$ 层截断到第 $l+1$ 层截断的中项，是用外点单模全体作核、各自按一次扩张空间的全基得到的扩张。因为对任一外点单模 $S_t$，原端一次扩张即 $\Gamma$ 一次扩张，所有中项仍支撑在外点。在 $\Gamma$ 中用投射盖计算，
\[
      \operatorname{Ext}^1_\Gamma(G_j/G_jR^l,S_t)
           =\operatorname{Hom}_\Gamma(G_jR^l/G_jR^{l+1},S_t)
                   \qquad(l\ge1).
\]
对应的连接箭是到 $\Sigma S_t$ 的全基。施加 $\tau_A^2$ 后仍是置换后外点的全基，故锥对象保持这种递推。$l$ 足够大即得投射式，内射式对偶。此处在实际端内部使用自身平移的三角结构。

## 2　投射、内射比较无需猜测管内位置

以下假设 $\Gamma$ 自入射，$\operatorname{soc}G_j=S_{\pi j}$。对所有外点 $j$，
\[
 \boxed{\begin{aligned}
       F W_j&=\Omega_A G_j,\qquad
           I W_j=\Sigma_A J_{\nu^{-1}j},\\
       K\Omega_D W_j&=\Omega_A^2 G_j,\qquad
           \tau_D W_j=W_{\pi\rho j},\qquad W_j=P_j e .
 \end{aligned}}                                                      \tag{2}
\]
右下角的置换也可写 $\rho\pi$，在这里只需所列顺序。

由 Serre 对偶及 (1) 有
\[
 \dim\operatorname{Ext}^2_A(G_j,S_t)
       =h_A(S_t,\Omega_A^3\nu G_j)
       =\dim\operatorname{Ext}^1_A(S_t,\nu^{-1}G_{\rho j})=0 .
\]
最后一步由中项全在外点及 $\Gamma$ 自入射。$\Omega_A G_j=P_j e A$，由内点生成，故 $FW_j\to\Omega_A G_j$ 满，核 $N$ 在外点。$FW_j$ 的顶全在内点，故任一 $\operatorname{Hom}_A(N,S_t)$ 单入上述二次扩张。于是 $N=0$。对偶在反代数用 $\tau^{-2}$ 得 $IW_j=\Sigma_A J_{\nu^{-1}j}$。这里 $\nu^{-1}j$ 是 $P_j$ 的普通单底标号。

第 164 稿的 $\Omega F=K\Omega_D$ 给下左式。再算
\[
   I\tau_D W_j=\tau_A F W_j
        =\tau_A^{-1}\Omega_A G_{\rho j}
        =\Sigma_A\nu^{-1} G_{\rho j}
        = I W_{\pi\rho j}.
\]
限制到角即得 (2)，用到 $\nu$ 保持 $\Gamma$，故与其顶底置换交换。$W_j$ 没有投射直和项。$W_j=0$ 恰当 $G_j$ 为 $A$ 投射。非零时 $W_j$ 不可分解，因 $FW_j$ 不可分解。不同外点的非零 $W_j$ 不同构，由 $G_j$ 的顶区分。

还有带复合的同构
\[
            H_D(W_i,W_j)=H_A(G_i,G_j).                              \tag{3}
\]
因为 $F$ 在稳定层全忠实，见第 86 稿 (3)，再用 (2) 和 $\Omega_A$ 的等价。故这些 $W$ 的稳定端环代数是 $\Gamma$ 的商。这一结论不需要先假定普通外点左乘给出所有稳定箭。

## 3　整管上的数值

在每条含 $W$ 的表示无限块的管 $C$ 上，按 (2)，只要有一件准长 $l$ 的 $W_j$，就有该层的全部 $r_C$ 件，且每件恰一次。因而
\[
       N_C=r_C L_C,\qquad
       L_C=\max\{\text{本管的 }W_j\text{ 准长}\}.
\]
结合第 225 稿
\[
             \sum_i\kappa_i^D-\sum_i\kappa_i^A=\sum_C L_C/r_C .     \tag{4}
\]
同一管不同层时只计最大层。按项目 2 [管内长链稿](../support/zo/StAR-tame-tube-flags-2026-12-28.md) 与第 166 稿的核查，$L_C\le2$。

## 4　只删一条 Nakayama 轨

若 $\mathcal O$ 是一条 $\nu$ 轨，且 $\tau^2$ 保持此轨，则 $\Gamma$ 自动自入射。事实上每个顶点的内部出度相同，内部入度也相同，且两者相等。每个至多一，因为达到二时，其内部箭矩阵已在全一列达到算子范数二。原箭图还有接触边，作用在只支持此轨的全一列或用转置作用便会严格超过二，违背 tame 的根基平方零商估计。故或半单，或为一入一出有向圈的并。后者每个投射是单列，$\nu$ 传递使长度相同，因而是自入射 Nakayama 代数。

此时 $W_j$ 全部非零。若全部零则 $A$ 连通性及投射顶底对偶矛盾，且 $\nu$ 置换这些限制。每个角内连通块都与某件 $W_j$ 相接。否则该块投射和外点投射互相正交，由顶底对偶及角内各块间正交得到 $A$ 分块。这里若角内块被 $\nu$ 置换，仍因 $e$ 稳定且角自入射，$\nu$ 在角上为角自身的 Nakayama 置换，它在每个直积块内作用。因此若有一个表示无限角块，全部 $W_j$ 均在表示无限块，因为它们不可分解且受 $\nu$ 传递置换。此时 $D$ 实际连通。

在这一情形，各 $W_j$ 的管秩为同一 $r$，准长为同一 $l$，且 $r$ 为 $\pi\rho$ 在该轨上的循环长度。若 $a=|\mathcal O|$，得
\[
       \boxed{\quad
              \sum_i\kappa_i^D-\sum_i\kappa_i^A
                     =\frac {a\,l}{r^2},\qquad l\in\{1,2\}.
                             \quad}                                 \tag{5}
\]
若 $D$ 全为表示有限块，则无增长项，原端也没有方向。特别只要原端有非周期对象，就必为 (5) 的分支。这里没有把一般 $r$ 误认为原端单模所在的管秩。

第 221 稿的独立秩二轨满足 $\pi=\rho=1$，$l=1$，故回到原来的等数增量。未对 $\Gamma$ 无自入射性的一般合删集合使用 (2)。
