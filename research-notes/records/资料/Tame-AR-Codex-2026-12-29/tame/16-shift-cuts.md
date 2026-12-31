# 正向切分的障碍、反向切分消元和一般投射根基公式

2026 年 12 月 27 日。沿用[第 14 稿](14-finite-relations.md)的 $D,E,H,j,L$，其中 $D$、$E$ 分别是本端及另一端普通组成矩阵，$H$ 在另一端计算单底。以下先给出一般公式，再作四个算例的移位自等价检验。

## 1. 两种切分能怎样同时用

取非单 $X_i$ 的真切分 $U\subset X_i$，$V=X_i/U$，定义
\[
 j_i^+(U)=\langle U\rangle-\langle\Omega V\rangle,\qquad
 j_i^-(U)=\langle V\rangle-\langle\Sigma U\rangle .
\]
这两个向量先在全部稳定对象的分裂群上取。它们在 $E$ 下都给出 $e_i$。在本端
\[
 D j_i^+(U)=d_A X_i-C_A t(V),\qquad
 D j_i^-(U)=d_A X_i-C_A^{\mathsf T}s(U),
\]
$t,s$ 分别为顶、底重数。正向给 $H j_i^+(U)=0$。反向满足
\[
 H j_i^-(U)= e_i-b(U),\quad
 b_j(U)=\operatorname{rk}(\operatorname{Ext}^1_A(X_j,U)
                      \longrightarrow\operatorname{Ext}^1_A(X_j,X_i)).
                                                                    \tag{1}
\]
事实上，稳定 Hom 长正合列中 $H(X_j,U)\to H(X_j,X_i)$ 为零，故从 $H(X_j,X_i)$ 到 $H(X_j,V)$ 的箭单，而下一箭的余核维数是 $b_j(U)$。

将任意这些向量减去本标号的 $j(e_i)$，拼成列矩阵 $K$。记 $K_{\rm out}$ 为清单 $\mathcal D$ 以外的坐标。允许使用任意有限个切分，也允许同一标号反复出现。则
\[
 b=\dim D(\ker E\cap\ker H)_{\mathbb Q}\ \ge\
 \operatorname{rank}\begin{pmatrix} K_{\rm out}\\ HK\\ DK\end{pmatrix}
 -\operatorname{rank}\binom{K_{\rm out}}{HK}.                         \tag{2}
\]
因为每列在 $E$ 下为零，先消去外部坐标和 $H$ 坐标后才能计入 $b$。这里 $H,D$ 在外部按相同定义延拓。若只用完全在清单上的列，首块可删除。要求 $\nu$ 固定部分时，对经过所有相应有限平移闭合的列取固定子空间。也可直接在 $L$ 内取满足外部消零的全部组合，再在有限群作用下取固定子空间。

## 2. 移位自等价的反例和修补

在 $AA,BB$ 中取实际等价 $F=\Sigma$，故 $X_i=W_i=\Omega S_i=\operatorname{rad}P_i$。以下用 $Q_{ij}$ 数 $i\to j$ 的箭，$C$ 为底代数的对称 Cartan 矩阵。$n$ 为底图点数，$r=\operatorname{rank}C$。没有匹配点。$H(W_i)=e_i$，$G=H$ 的秩为 $n$。对任意约化模 $Z$，
\[
 E(Z)=Cs(Z)-d_A Z,\qquad H(Z)_i=\dim\operatorname{Ext}^1_A(S_i,Z).
\]

**正向差的障碍。** 若 $U\subsetneq W_i$ 且 $U$ 属于 $\operatorname{add}\mathcal D$，则 $U\subseteq\operatorname{rad} W_i$。确实，$U$ 不能有整个投射根基作直和项，因为投射根基嵌入约化模必分裂，$W_i$ 不可分解。故它被所有 $\alpha f\alpha$ 消去，见[清单计算 §2](15-thresholds.md)。若 $U$ 含有一个在 $W_i$ 顶上的 $\alpha$ 坐标非零的向量，右乘 $(f\alpha)(f^2\alpha)$ 得到非零单底路径的倍数。另一出箭的贡献为零，因为先按 $g$ 再按 $f$ 走，根基更深部分也给零。这就矛盾。因此 $t(V)=t(W_i)$，所有直接留在清单中的正向切分差均有 $D$ 像零。

**不用大清单测量 $r_*$。** 对每条 $g$ 圈长大于三的箭 $\gamma:j\to k$，令 $Z_\gamma$ 为只让该箭从顶 $S_j$ 映到单底 $S_k$ 的长二模。若为环，取长二 Jordan 块。它是心模的商，因 $g^{-1}\gamma$ 的生成元可只保留长臂的第一步。记 $a=s(f^{-1}\gamma)$、$u=s(g^{-1}\gamma)$，这里箭的 $s$ 表示起点。则
\[
 H(Z_\gamma)=Qe_k+e_u-e_j .
\]
证明用 $0\to W_i\to P_i\to S_i\to0$。$W_i\to Z_\gamma$ 中所有落在底的箭贡献 $Q_{ik}$。在顶非零的箭必须由 $g^{-1}\gamma$ 的生成元给出。另一前驱的短箭若要非零，须和另一条最长段在同一位置取值，而 $Z_\gamma$ 没有这种第二支箭。长臂长度大于一，故所需分量确实可取。普通 Hom 的长正合列再减去 $(d_A Z_\gamma)_i$ 加上 $s_i(Z_\gamma)$ 即得公式。

对 $z_\gamma=\langle Z_\gamma\rangle-\langle S_j\rangle-\langle S_k\rangle$，$w_i=\langle W_i\rangle-\sum_l (C-I)_{li}\langle S_l\rangle$，有 $Dz_\gamma=Dw_i=0$ 且
\[
 \binom{E}{H}z_\gamma=
       \binom{-Ce_j}{-e_j-e_a},\qquad
 \binom{E}{H}w_i=
       \binom{(2C-C^2)e_i}{(I+Q-QC)e_i}.                            \tag{3}
\]
上部符号来自 $E(S_j)=(C-I)e_j$，下部用了两条进入 $j$ 的箭。由[整数秩程序](../checks/outputs/check_shift.py)核实下表。按[第 14 稿 (2)](14-finite-relations.md)，$r_*$ 是 $\binom EH$ 在 $\ker D$ 的秩，且 $r_*\le r+n$，所以下表已经给出精确值。

| 底例 | 仅 (3) 的 $z_\gamma$ | 再加 $w_i$ | $g$ | $r_*-g$ |
|---|---:|---:|---:|---:|
| $AA$ | 15 | 16 | 12 | 4 |
| $BB$ | 11 | 12 | 10 | 2 |

因此即使是 $AA$ 自己的真实移位自等价，估计 $r_*\le g+3$ 也不成立。在右侧加上所有清单内正向切分差的 $D$ 像秩仍不成立。这精确排除了用这两种方式省去 $b$。

**反向切分的修补。** 对同一支 $\gamma:j\to k$，取投射 $P_j$ 到 $Z_\gamma$ 的满射，核为 $U$。它位于 $W_j$ 且有同一单底，所以 $W_j/U=S_k$，$\Sigma U=Z_\gamma$。故 $j_j^-(U)$ 两个位置都在清单内，尽管对应的 $U$ 可以不在清单内。令 $k_\gamma=j_j^-(U)-j(e_j)$。有
\[
       E k_\gamma=0,\qquad H k_\gamma=e_j-e_u,\qquad
       D k_\gamma=C(Q^{\mathsf T}-I)e_j.                             \tag{4}
\]
特别地，$H$ 方程是以 $u\to j$ 为边的关联矩阵方程。沿闭路或取一般有符号循环流可消去这些行。记 $K$ 由 (4) 全部列组成，直接计算
\[
\begin{array}{c|ccc}
 &\operatorname{rank}\binom{DK}{HK}&\operatorname{rank}HK&
      \dim D K(\ker HK)\\ \hline
 AA&15&11&4\\
 BB&11&9&2
\end{array}
\]
由 (2) 给 $b\ge r$，又因 $E$ 零类在稳定群中为零，$D$ 像落在 $C\mathbb Z^n$，故 $b=r$。这次的计算不需要提前使用两端等数。两个二重覆盖和四重覆盖的固定部分给出相同结果。确实，对每个所用模取各层提升的整轨和，普通组成向量折叠为底模向量，$W_i$ 的 Hom 由所有度的模映射的直和给出底模的 Hom。短列和长二模按层提升，故 (3)、(4) 在轨道和基下均为底图公式。

## 3. 一般切分的另一组有限列

下面恢复一般 $X_i$。对任意约化模 $U$ 定义
\[
 W(U)=\operatorname{rad}I_A(U),\qquad
 P_{\mathcal D}(U)=\langle W(U)\rangle-\langle W(U)/U\rangle\in L .
\]
$U$ 本身不必在清单中。若 $0\ne U\subsetneq X_i$ 且 $V=X_i/U\in\operatorname{add}\mathcal D$，则
\[
 z_i(U)=P_{\mathcal D}(U)+\langle V\rangle\in L,\qquad
             D z_i(U)=d_A X_i,\qquad E z_i(U)=e_i.                    \tag{5}
\]
特别是所有单顶商都适用。

**证明。** 把 $U\subset X_i$ 和 $U\subset W(U)$ 对应的普通短正合列转到另一端，按[第 14 稿 §2](14-finite-relations.md)的核维数公式求中项补上的内射项。前一列在 $H(X_j,-)$ 上的包含秩为零。后一列也为零。确实，$X_j\to U$ 复合到 $X_i$ 后经投射，故它在底上为零。再复合至 $W(U)$ 后，按第 14 稿 (3) 的延拓论证经投射分解。两列的中项补项完全相同，相减即得 (5)。

令
\[
 b^0_j(U)=\dim\ker\left(
  \operatorname{im}\big(\mathcal T_A(\Omega X_j,U)\to\mathcal T_A(\Omega X_j,X_i)\big)
       \longrightarrow\mathcal T_A(\Omega X_j,\operatorname{rad}I_A(X_i))\right).
\]
后箭由 $X_i\to\operatorname{rad}I_A(X_i)$ 引起。可选 $I_A(U)\subseteq I_A(X_i)$ 为直和项，使它沿 $U$ 含入。故
\[
                  H z_i(U)=e_i-b^0(U).                              \tag{6}
\]
事实上两短列对 $H(X_j,-)$ 的长正合列相减，$H(X_j,U)$ 两边的贡献相同。留下 $\mathcal T_A(\Omega X_j,U)$ 映入 $X_i$ 和映入 $W(U)$ 的两个秩之差，恰是上面的核维数。$b^0_j(U)$ 只计可由在 $\Omega X_j$ 底上为零的代表给出的那部分扩张，故 $0\le b^0_j(U)\le b_j(U)$。

把 $z_i(U)-j(e_i)$ 加入 (2) 的列，底层行是 $C_A t(X_i)$，$H$ 行是 $e_i-b^0(U)$。这里底层行指该矩阵最下方的 $D$ 块。若 $U$ 改变，$b^0(U)$ 可改变，故同一标号的多列也有用。对每个给定标号，可行的单顶商虽未必只有有限多个，但所得整向量有限，因为它们支撑于固定清单且各模长度有界。不同类型的切分要合并在同一次秩计算中。本稿只验证了真实移位例上的闭合，尚未在任意像族上给出同样的秩下界。

