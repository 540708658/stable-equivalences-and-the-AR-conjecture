# 多点商的逐阶比较与箭数下界

2026-12-16。接 [三次扩张公式](LOCAL-c4f09e1de9.md) 和 [角的低次比较](LOCAL-42b8c81332.md)。本次推导用同一条短正合列处理所有次数。前两节也适用于不来自本文构造的角。代数均在代数闭域上，左模有限维。

## 1. 先给不要求箭图形状的下界

令 $S$ 自入射，$e$ 满足 $\operatorname{add}Se=\operatorname{add}D(eS)$，$C=eSe$，$B=S/SeS$。记
\[
 j_!X=Se\otimes_C X,\quad j_*X=\operatorname{Hom}_C(eS,X),\quad
 cX=\operatorname{im}(j_!X\to j_*X),\quad Q_X=j_*X/cX .
\]
设 $T$ 包含 $C$ 全部单模，$X$ 遍历全部 $C$-模，$Y\in\operatorname{add}T$。若
\[
             \operatorname{Ext}_S^i(cX,cY)=0\quad(i=1,2,3),       \tag{1}
\]
则在 $B$ 上，$Q_{L_i}$ 构成普通 Hom 正交且一次 Ext 为零的砖族，其中 $L_i$ 为不同的非投射 $C$-单模。

事实上低次比较给出
\[
 H_C(Z,Y)=\operatorname{Hom}_B(Q_Z,Q_Y)
\]
对任意 $Z$ 成立，因为稳定范畴中 $Z$ 可写为 $\Omega X$。由
\[
 0\to c\Omega X\to\Omega_S cX\to Q_{\Omega X}\to0
\]
得 $\operatorname{Ext}^2_S(Q_Z,cY)=0$。再由 $0\to Q_Y\to j_!\Sigma Y\to c\Sigma Y\to0$ 及 $\operatorname{Hom}_S(Q_Z,c\Sigma Y)=0$，得到
\[
 \operatorname{Ext}^1_B(Q_Z,Q_Y)=\operatorname{Ext}^1_S(Q_Z,Q_Y)
         \hookrightarrow\operatorname{Ext}^1_S(Q_Z,j_!\Sigma Y)
         =\operatorname{Ext}^2_S(Q_Z,cY)=0 .
\]
这里 $H_C$ 为稳定 Hom，$\Sigma$ 为稳定余合痕。$Q$ 在投射模上为零。

特别地若 $B$ 遗传，则这些砖的组成重数向量在 Euler 型下的配对矩阵为单位阵，故 $C$ 的非投射单模数不超过 $n(B)$。若 $B$ 是只有两点的无环箭图的商代数，则没有长度二的路，自动遗传。因此保留三个以上旧非投射单模时，两个新点加无环商不能统一实现 (1)。此处要对任意第一变量成立，只在旧单模之间检查不能替代此前提。

## 2. 一个适合归纳的短正合列

以下设 $S$ 基本，$g_1,\ldots,g_d$ 为 $1-e$ 中的本原幂等元，均由 Nakayama 置换固定。记 $I=SeS$，假定 $\operatorname{Ann}_S I\subseteq I$，取左右公共零化子。上文多点构造满足此条件，因为 $B$ 忠实地作用在旧角上各列 $V_i=eSg_i$ 的稳定直和上，并且 Frobenius 配对把 $I$ 的正交空间变成公共零化子。写
\[
       P_i=Bg_i,\qquad I_i=D(g_iB),\qquad V_i=eSg_i .
\]
有短正合列
\[
 0\to I g_i\to Sg_i\to P_i\to0,\qquad
 0\to I_i\to I g_i\to cV_i\to0 .                              \tag{2}
\]
第二列由 $Sg_i\to j_*V_i$ 在 $Ig_i$ 上的限制得到。其像为 $cV_i$，因为 $Ig_i$ 是 $Se\otimes_C V_i$ 的像。其核为在 $Sg_i$ 中被 $eS$ 杀掉的部分，按假设已包含于 $I g_i$。这是 $\operatorname{Hom}_S(B,Sg_i)$，因 $Sg_i$ 在相应点上为内射包，恰是 $I_i$。若 $g_i$ 受非平凡置换，必须相应更换内射下标。

若对所用的 $Y$ 以及全部 $X$ 已有前 $p$ 阶消失，$p\ge2$，则
\[
 \operatorname{Ext}^p_S(P_i,cY)
       \cong\operatorname{Ext}^{p-1}_S(I_i,cY),\qquad
 \operatorname{Ext}^{p+1}_S(cX,cY)
       \cong\operatorname{Ext}^{p}_S(Q_{\Omega X},cY).          \tag{3}
\]
第一式依次用 (2)，第二式用第 1 节的合痕短列。两个等式的右边都以 $B$-模为第一变量。对于每个 $B$-模 $M$，低次有
\[
 \operatorname{Hom}_S(M,cY)=0,\qquad
 \operatorname{Ext}^1_S(M,cY)=\operatorname{Hom}_B(M,Q_Y).
\]

## 3. 逐阶比较

设 $d\ge2$，$B$ 的所有箭均由较小标号指向较大标号。假定

1. 每个 $Q_Z$ 有投射分解，第 $l$ 项只用 $P_j$ 中的 $j\le1+l$。每个 $I_i$ 有投射分解，第 $l$ 项只用 $j\le i+l$。
2. 对 $s<d-i$，有 $\operatorname{Ext}^s_B(I_i,Q_Y)=0$，包括 $s=0$。
3. 对 $1\le s\le d-2$，有 $\operatorname{Ext}^s_B(Q_Z,Q_Y)=0$。
4. 对任意 $X$，$\operatorname{Ext}^{1,2}_S(cX,cY)=0$。

则
\[
\begin{gathered}
 \operatorname{Ext}^j_S(cX,cY)=0\quad(1\le j\le d),\\
 \operatorname{Ext}^{d+1}_S(cX,cY)
      \cong\operatorname{Ext}^{d-1}_B(Q_{\Omega X},Q_Y).         \tag{4}
\end{gathered}
\]
如果只假定前两条及第四条，则在已取得前 $p$ 阶消失时，仍可作第 $p+1$ 阶比较，直至 $p=d$。特别地，前 $d+1$ 阶全消失反过来也迫使第三条和第 $d-1$ 阶消失。

证明中使用如下计算。设 $M_\bullet\to M$ 为 $B$-投射分解，其项作为 $S$-模未必投射。对 $cY$ 取 $S$-内射分解，由双复形得到
\[
 E_1^{l,q}=\operatorname{Ext}_S^q(M_l,cY)
       \quad\Longrightarrow\quad\operatorname{Ext}_S^{l+q}(M,cY).
\]
第零行全零，第一行是到 $Q_Y$ 的 $B$-Hom 复形。若 $q\ge2,\ l+q\le b$ 时全零，则
\[
       \operatorname{Ext}^b_S(M,cY)
         \cong\operatorname{Ext}^{b-1}_B(M,Q_Y).                \tag{5}
\]
确实总次数 $b$ 仅余 $(b-1,1)$，第二页起进入它的微分来自总次数 $b-1$ 的较高行，出去的微分落到零行或更低。此处要求的是分解各项的消失，不能只用 $M$ 自己的消失代替。

从 $p=2$ 开始。假设到第 $p$ 阶为止 $cX$ 到 $cY$ 已消失，同时在 $2\le q<p$ 时已知
\[
 \operatorname{Ext}_S^q(P_j,cY)=0\quad(j\le d-q+1).           \tag{6}
\]
对 $i\le d-p+1$，以 $M=I_i,b=p-1$ 用 (5)。当 $l+q\le p-1$ 且 $q\ge2$ 时，出现的下标满足 $j\le i+l\le d-q$，可用 (6)。于是由 (3)
\[
       \operatorname{Ext}_S^p(P_i,cY)
        \cong\operatorname{Ext}_B^{p-2}(I_i,Q_Y)=0 ,
\]
最后用 $p-2<d-i$。这就将 (6) 推至 $q=p$。

再取 $M=Q_{\Omega X},b=p$。此时 $j\le1+l\le d-q+1$，故仍可用 (5)。得到
\[
 \operatorname{Ext}^{p+1}_S(cX,cY)
       \cong\operatorname{Ext}^{p-1}_B(Q_{\Omega X},Q_Y).
\]
当 $p<d$ 用第三条继续归纳，$p=d$ 时保留等式。逆向结论由相同归纳逐次读出。

**一个最小点数结论。** 若 $T$ 含所有旧单模、$C$ 无半单块且 $n(C)>d$，在上述第一、二条下不可能再要求全部第一变量的前 $d+1$ 阶消失。否则 $Q_{L_i}$ 在 $B$ 上的全部正次 Ext 为零，因为无环有向的 $d$ 点代数整体维数至多 $d-1$。由第 1 节的 Hom 比较，Euler 配对矩阵为 $n(C)$ 阶单位阵，与 $K_0(B)$ 秩 $d$ 矛盾。这里的最小性只适用于所写的比较条件。
