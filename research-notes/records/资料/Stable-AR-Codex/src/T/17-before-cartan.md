# 在乘 Cartan 矩阵前比较两端的投射分解秩

2026 年 12 月 27 日。下面把[第 14 稿](14-finite-relations.md)的双层秩式降到单层，并给出可以在已知端检验的补充限制。基本想法是同时保留两端的普通组成向量和经投射分解的 Hom 维数。特别用到[第 16 稿 §3](16-shift-cuts.md)的任意子模替换。所有结论都针对实际加性稳定等价，不对抽象滤过族主张代数实现。

## 1. 整变换

设 $F:\mathcal T_A\to\mathcal T_B$ 为加性等价，去掉半单及稳定孤立部分。仍取基本自入射代数的右模。令 $S_a,T_i$ 为单模，$X_i=F^{-1}T_i$，$Y_a=FS_a$，均取无投射项代表。行数 $n=s(A),m=s(B)$。记 $p_A(M,N)$ 为经投射分解的普通 Hom 空间维数。对无投射项模的分裂群定义列
\[
 D(Z)=d_A Z,\quad E(Z)=d_B(FZ),\quad
 U(Z)_i=p_A(X_i,Z),\quad V(Z)_a=p_B(Y_a,FZ).
\]
用 $D_X,E_S,U_0,V_0$ 分别记 $D(X),E(S),U(X),V(S)$，括号中的族按列展开。$U(S)=0,V(X)=0$。从而 $U_0$ 是 $X$ 族的普通 Hom 矩阵减去单位矩阵，$V_0$ 对 $Y$ 同理。

**命题 1.** 在全部分裂群上有
\[
 \begin{aligned}
 E&=E_S D-C_B^{\mathsf T}U,&\qquad V&=V_0 D-E_S^{\mathsf T}U,\\
 D&=D_X E-C_A^{\mathsf T}V,&\qquad U&=U_0 E-D_X^{\mathsf T}V .
 \end{aligned}                                                       \tag{1}
\]
因此限制在任何同一列集上，$\binom DU$ 与 $\binom EV$ 的**整数行格相同**，即使把列限制为任意有限个虚模也成立。

**证明。** 对 $A$ 端无投射项之间的短列 $0\to L\xrightarrow f M\to N\to0$，置 $b=\langle L\rangle+\langle N\rangle-\langle M\rangle$。对任一测试模 $Z$ 有
\[
 p_A(Z,b)=-\dim\ker\mathcal T_A(Z,f).
\]
因为经投射分解到 $N$ 的箭可沿满射提升，$M$ 中的核比经投射分解到 $L$ 的部分多出右边的核维数。记 $k_i=\dim\ker\mathcal T_A(X_i,f)$。则 $U(b)=-k$。把 $Ff$ 补成普通单射，分裂掉余核的投射项，按[第 14 稿 §2](14-finite-relations.md)恰得
\[
 0\to FL\to FM\oplus I_B(k)\to FN\to0 .
\]
这里内射重数按底标号计。$Y_a$ 对该列的稳定核为零，因为它对应 $S_a$ 对单射 $f$ 的稳定核。故 $E(b)=C_B^{\mathsf T}k$，$V(b)=E_S^{\mathsf T}k$。这给出第一行在普通短列关系上的等式。它在各 $S_a$ 上也成立，取普通组成列即得一般情形。第二行交换两端。这里传递的只有稳定对象、箭及其复合秩和锥对象。相对稿中 $p$ 的核公式也可用同一个普通提升论证得到。

## 2. 不增加清单的零补项提升

取 $\mathcal D=\operatorname{ind}\operatorname{Fac}J_A$，$L=\mathbb Z^{\mathcal D}$。本节在一般自入射端成立，tame 时清单有限。对 $X_i$ 非单，任取 $0\ne L_i\subsetneq X_i$ 且 $N_i=X_i/L_i\in\operatorname{add}\mathcal D$。可取单顶商。令 $W_i=\operatorname{rad}I_A(L_i)$，
\[
 z_i=\langle W_i\rangle-\langle W_i/L_i\rangle+\langle N_i\rangle .
\]
若 $X_i$ 为单模则取 $z_i=\langle X_i\rangle$。这些向量属于 $L$，且
\[
                 Dz=D_X,\quad Uz=U_0,\quad Ez=I_m,\quad Vz=0 .       \tag{2}
\]
事实上 $X_j\to L_i\hookrightarrow X_i$ 的稳定复合恒零，所以原映射杀掉 $X_j$ 的底，复合至 $W_i$ 也经投射分解，见[第 16 稿 (5)](16-shift-cuts.md)。因此两条普通短列的 $k$ 完全相同，按 (1) 的证明同时得四式。取 $L_i=\operatorname{rad}X_i$ 时可按 $\nu$ 等变选列。特别地 $V(\ker E|_L)=V(L)$。这比只给出 $Ez=I_m$ 强。

对 $Z\in\mathcal D\setminus\{\operatorname{rad}P_a\}$ 取第 14 稿的整核基列 $c_Z$。设 $N$ 的第 $Z$ 列为 $n_X(Z,\operatorname{soc} Z)$。则
\[
 U c_Z=-N_Z,\qquad V c_Z=E_S^{\mathsf T}N_Z,\qquad
 U(L)=\operatorname{im}_{\mathbb Z}N,\quad
 V(L)=\operatorname{im}_{\mathbb Z}[V_0,\ E_S^{\mathsf T}N] .           \tag{3}
\]
第一式由两条包含的核公式相减，第二式用 (1)。后两式用 $S$ 列和 $c_Z$ 合成 $L$ 的整基。未匹配 $X_i$ 的 $N_{iZ}$ 正是稳定箭 $X_i\to Z$ 中经过普通单模族的子空间维数。匹配行全零。

**命题 2.** 任意域 $K$ 上对这些整矩阵取秩，均有
\[
 \boxed{\quad m-n=\operatorname{rk}_K N
           -\operatorname{rk}_K[\,V_0,\ E_S^{\mathsf T}N\,].\quad}      \tag{4}
\]
由于 (1)，两边叠阵总秩相等。左叠阵由 $S$ 列给出 $n$ 个主元，右叠阵由 (2) 给出 $m$ 个主元，余下分别为 (3)。取特征零时还可按 $\nu$ 特征空间作上式，用对应置换模的维数替换 $m,n$。

仅保留 $S,z$ 列即有
\[
 m-n=\operatorname{rk}_K U_0-\operatorname{rk}_K V_0 .                 \tag{5}
\]
更具体地，$I_n\oplus U_0$ 与 $I_m\oplus V_0$ 有相同的非零 Smith 因子。事实上 (1) 给同一整行格，分别对两矩阵作幺模列消元即可。因而扩大清单后 $N$ 超过 $U_0$ 的额外秩，必与 $[V_0,E_S^{\mathsf T}N]$ 超过 $V_0$ 的额外秩相同。两种增量不能当作独立收益。

## 3. 一端可计算的限制

记 $P_A,P_B$ 为 $\nu$ 对单模基的置换，$T=(t_A X_i)_i$，$R=(s_A X_i)_i$ 分别为 $n\times m$ 的顶、底矩阵。令 $T_*$ 把匹配列置零。则
\[
      P_A^{-1}\operatorname{im}_{\mathbb Z} T_*
                     \subseteq V(L),\qquad
      \operatorname{im}_{\mathbb Z}T_*^{\mathsf T}\subseteq U(L).        \tag{6}
\]
第二式直接把 $Z=S_a$ 代入 (3)。若有 $S_a\simeq\operatorname{rad}P_b$，则该单模上的复合本就为零。第一式用第 13 稿 $j_i^+$ 的根基切分。记 $L_i=\operatorname{rad}X_i$，$N_i=\operatorname{top} X_i$。对非单列，$F(\Omega N_i)\to F L_i$ 有普通单射代表且余核 $T_i$。由第 1 节核公式，
\[
 V(\langle L_i\rangle-\langle\Omega N_i\rangle)_a
     =\dim\ker\mathcal T_A(S_a,\Omega N_i\to L_i)
     =s_A(\Omega N_i)_a .
\]
最后一步因从投射盖到 $X_i$ 的箭杀底。故此列为 $P_A^{-1}t_A X_i$。一般的真切分 $L_i\subsetneq X_i$ 也给 $P_A^{-1}t_A(X_i/L_i)$，前提是这两个分裂坐标仍在清单中。配合 (2) 可在不乘 $C_A$ 的情况下保留这些方向，且无须再消去 $H$ 坐标。

还有一组列对每个 $S_a$ 都适用。将所有 $\Omega S_a$ 作为 $W$ 列，则
\[
 U(W)=D_X^{\mathsf T}P_A^{-1}-P_B^{-1}R^{\mathsf T}.                  \tag{7}
\]
事实上在任一端，$0\to\Omega Z\to P(Z)\to Z\to0$ 使
\[
 p(M,\Omega Z)=d(M)^{\mathsf T}s(P(Z))-h(M,\Omega Z)-p(M,Z).
\]
在 $A$ 端代入 $M=X_i,Z=S_a$ 即得 (7)，因为 $h(X_i,\Omega S_a)=h(S_a,\nu X_i)$。在 $B$ 端取 $M=Y_b,Z=Y_a$ 时还保留 $p(Y_b,Y_a)$。此时 $h(Y_b,\Omega Y_a)=h(S_b,\Omega S_a)$，因而
\[
 \boxed{\quad V(W)+V_0=E_S^{\mathsf T}P_B^{-1}R^{\mathsf T}-P_A^{-1}.\quad}   \tag{8}
\]
这里 $t_B Y_a$ 是 $R^{\mathsf T}$ 的第 $a$ 列。由 (8) 可把 $I_n-(R E_S)^{\mathsf T}$ 的列也加入 $V(L)$ 的下界，置换与所有矩阵相容。

**消去未知 $E_S$ 的办法。** 在 (1) 中对 $V$ 取任一左零向量 $w$。由 (6)、(8) 得 $T_*^{\mathsf T}w=0$ 且 $R E_S w=w$。又 $V_0$ 的左右核相同，因为自入射代数有 $p(M,N)=p(N,\nu M)$，故 $V_0 w=0$。代入 (1) 在 $S$ 上给 $D_X E_S w=w$。令 $u=E_S w$，有
\[
   (D_X-R)u=0,\quad N^{\mathsf T}u=0,\quad w=Ru .                     \tag{9}
\]
事实上这是精确对应。若 $N^{\mathsf T}u=0$，则 $U_0^{\mathsf T}u=0$，因 (2) 得 $U_0$ 各列属于 $\operatorname{im}N$。同理 $U_0 u=0$。由 (1) 在 $X$ 上得 $E_S D_Xu=u$，再将 $u^{\mathsf T}$ 作用于 (1) 的最后一式得到 $(D_Xu)^{\mathsf T}V=0$。因此 (9) 给出
\[
    \ker N^{\mathsf T}\xrightarrow[\ \sim\ ]{\,R=D_X\text{ 在此核上}\,}
          \ker(V|_L)^{\mathsf T},\qquad\text{逆映射为 } E_S.           \tag{10}
\]
特别地在已知端单独有
$\ker N^{\mathsf T}\subseteq\ker(D_X-R)\cap\ker T_*$，并且 $R$ 在这个核上单。对偶清单交换顶、底给出另一套检验。

## 4. 能否闭合

对[第 15 稿](15-thresholds.md)的四组算例，在固定子空间中只需证明
\[
 \operatorname{rk}N\le 3+\operatorname{rk}[V_0,E_S^{\mathsf T}N].
\]
这里的秩都是同一个固定子空间上的秩。使用 (6) 给出的较强充分条件是 $\operatorname{rk}N\le 3+\operatorname{rk}T_* $。这条充分条件要用真实等价检验，不能由 (10) 单独推出。尤其 (10) 仅识别两边未检测子空间，不能把它们维数相同误当作两边总秩相同。

(1)、(2) 表明有限清单上有两种不同的整主元。$j_i$ 给 $E$ 单位、$H$ 非单行零，$z_i$ 给 $E$ 单位、$V$ 零。以上计算没有把两种主元的贡献重叠计算。
