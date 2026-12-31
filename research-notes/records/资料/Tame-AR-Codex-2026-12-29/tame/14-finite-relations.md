# 在同一份有限清单上对齐切分、复合秩和 Cartan 格

2026 年 12 月 27 日。接[交叉复核稿](13-cross-audit.md)。以下给出三个可同时实施的线性约束，包括对任意子模的四项公式。无须假定子模本身属于 $\operatorname{Fac}J$。最后的秩差给出剩余计数问题，尚未证明其符号。

设 $F:\mathcal T_A\to\mathcal T_B$ 是加性等价，$A,B$ 基本自入射，$A$ tame，且已去掉半单与稳定孤立部分。$S_a,T_i$ 分别为两端单模，$X_i=F^{-1}T_i$。记 $\mathcal D=\operatorname{ind}\operatorname{Fac}J_A$，$L=\mathbb Z^\mathcal D$，$n=s(A)$，$m=s(B)$。普通组成矩阵 $D=d_A|_L$，$E=d_F|_L$。令
\[
 H_{iZ}=h_A(X_i,Z),\qquad h_A(X,Y)=\dim_k\mathcal T_A(X,Y).
\]
$P_M$ 为 $m$ 阶对角投影，仅在匹配标号上取一。$j$ 为第 13 稿的分裂单射。

## 1. 直接留在清单上的真切分

对非单 $X_i$，取 $U$ 为任一非零真子模，$V=X_i/U$。若 $U$ 和 $\Omega V$ 的全部不可分解项属于 $\mathcal D$，则可直接取 $j_i(U)=\langle U\rangle-\langle\Omega V\rangle\in L$。这些条件应分别检验。由[真切分证明](13-cross-audit.md)，
\[
 Ej=1,\quad Hj=P_M,\qquad
 E j_i(U)= e_i,\quad H j_i(U)=0.
\]
令 $\Delta_0$ 为所有这些 $j_i(U)-j(e_i)$ 张成的子群，$G=H-P_M E$。则
\[
 \Delta_0\subseteq\ker E\cap\ker H,\qquad
 \operatorname{rank}\binom{E}{H}=m+\operatorname{rank}G .                \tag{1}
\]
后式由列 $j$ 上 $E$ 取恒等、$G$ 取零得到。因此
\[
            m\le |\mathcal D|-\operatorname{rank}G-\operatorname{rank}\Delta_0 .
\]
还可以用[第 12 稿 §§3–4](12-radical-bound.md)的底层及理想矩阵。此时每一种切分可有不同高度。只有各切分在同一行上都取相同值，才可让其差进入相应核。如果不能同时保证，就用矩阵在 $\Delta_0$ 上的实际核。所有秩默认在 $\mathbb Q$ 上取。

## 2. 任意子模的四项公式

令 $Z\in\operatorname{add}\mathcal D$，$W=\operatorname{rad}I_A(Z)$，用内射包将 $Z$ 看成 $W$ 的子模。因为 $Z$ 无投射项，嵌入 $I_A(Z)$ 的像确实在根基中。对任意子模 $U\subseteq Z$，包括端点，定义
\[
 c(Z,U)=\langle Z\rangle-\langle Z/U\rangle-\langle W\rangle+\langle W/U\rangle .
\]
四个位置都属于 $L$ 的记号范围，因为 $W$ 是投射根基，$\operatorname{Fac}J_A$ 对商封闭。对任意约化测试模 $M$ 定义
\[
 n_M(Z,U)=
 \operatorname{rk}\mathcal T_A(M,U\hookrightarrow Z)
 -\operatorname{rk}\mathcal T_A(M,U\hookrightarrow W).
\]
后一箭经过前一箭，故差非负。记 $N(Z,U)=(n_{X_i}(Z,U))_i$，$N'(Z,U)=(n_{\Omega X_i}(Z,U))_i$。则
\[
 \boxed{\quad
 Dc(Z,U)=0,\qquad Ec(Z,U)=C_B^{\mathsf T} N(Z,U),\qquad
 Hc(Z,U)=N(Z,U)+N'(Z,U).
 \quad}                                                              \tag{2}
\]
$C_B$ 的第 $i$ 列为 $T_i$ 的投射盖的普通组成向量。

**证明。** 第一式来自同一个 $U$ 的普通组成向量相消。为证第二式，给任一约化模的单射 $u:U\to Z$，取 $F u$ 的普通代表补成单射，分出余核投射项，得
\[
 0\longrightarrow FU\longrightarrow FZ\oplus I_B(p)
    \longrightarrow F(Z/U)\longrightarrow0 .
\]
在此只用锥对象恢复，未指定其余两支箭。$p_i$ 恰等于 $\mathcal T_B(T_i,F u)$ 的核维数。事实上 $I_B(p)$ 的整个底必在第一箭的像中，因为从投射到约化余核的映射杀掉底。第一箭是单射，故 $FU$ 中映入 $I_B(p)$ 底的单底与这整个底一一对应。$FU\to FZ$ 在底上的秩与给定稳定箭一致。于是
\[
 p_i=h_A(X_i,U)-\operatorname{rk}\mathcal T_A(X_i,u).
\]
将 $Z$ 和 $W$ 的两式相减得第二式。这里 $C_B^{\mathsf T}$ 来自内射组成列。

对 $U\hookrightarrow Z$ 的三角，稳定 Hom 长正合列给出
\[
 h_A(M,Z)-h_A(M,Z/U)
 =\operatorname{rk}\mathcal T_A(M,U\hookrightarrow Z)
  -h_A(M,\Sigma U)+\operatorname{rk}\mathcal T_A(\Omega M,U\hookrightarrow Z).
\]
换成 $W$ 后相减即为第三式。长正合列完全在 $A$ 端使用。

**与区间秩的精确对应。** 若 $Z=R_i=X_iJ_A$，$X_i$ 非单，则 $W=\operatorname{rad}I_A(X_i)$。任意 $X_j\to U$ 接入 $X_i$ 后在稳定范畴为零，否则正交性使 $j=i$，局部端环使该真包含可分裂满。因而接入 $W$ 的稳定映射也为零。故
\[
 N(Z,U)_j=\operatorname{rk}\big(\mathcal T_A(X_j,U)\longrightarrow
                                      \mathcal T_A(X_j,R_i)\big).
\]
在经过 $U,R_i$ 的普通组成列中，这正是覆盖所选两层的区间数。可由相对部分顶稿 §3 的自然对偶改用两个商之间的反向秩。切不可把两次结果相加。对同一 $R_i$ 的任意多条子模链也只取四项向量或列矩阵的线性张成。式 (2) 对 $U$ 未落入清单的情形仍适用，这里没有将这种 $U$ 本身写为 $L$ 的元素。

## 3. 底子模给出整核基

令 $\mathcal W=\{\operatorname{rad}P_a\}$，$\mathcal V=\mathcal D\setminus\mathcal W$，$p=|\mathcal V|$，所以 $|\mathcal D|=n+p$。记
\[
 c_Z=c(Z,\operatorname{soc}Z),\qquad Z\in\mathcal V .
\]
则 $(c_Z)_{Z\in\mathcal V}$ 是 $\ker D$ 的整基，且受 $\nu$ 置换。

**证明。** 在 $L$ 定义 $Q\langle Z\rangle=\langle Z/\operatorname{soc} Z\rangle$。它对直和可加，按 Loewy 长度严格下降，故 $1-Q$ 整可逆。$D(1-Q)$ 是底重数矩阵。它在 $\mathcal W$ 上为置换矩阵，因为各投射根基有互异单底。因而其核具有基
\[
 \langle Z\rangle-\langle\operatorname{rad}I_A(Z)\rangle,\qquad Z\in\mathcal V .
\]
施加 $1-Q$ 后恰为 $c_Z$。以上每步均与 $\nu$ 交换。

以 $\mathcal V$ 为列集，记 $N,N'$ 为式 (2) 在这组基上的矩阵。对无单模项 $M$，
\[
 n_M(Z,\operatorname{soc} Z)=
 \dim_k\operatorname{im}\big(\mathcal T_A(M,\operatorname{soc} Z)
                                  \to\mathcal T_A(M,Z)\big).          \tag{3}
\]
因为从 $M$ 到 $\operatorname{soc}Z$ 的普通箭杀掉 $M$ 的底，接到 $W$ 后就经过投射分解。验证后一点可把 $M/\operatorname{soc}M$ 到 $I_A(Z)$ 的箭沿
$M/\operatorname{soc}M\hookrightarrow I_A(M)/\operatorname{soc}I_A(M)$ 延拓。再前接 $I_A(M)$ 的商映射，所得映射杀掉底，故像在 $\operatorname{rad}I_A(Z)$ 内，这便是所需分解。对于单模测试对象，两个包含在测试后都单，$n_M=0$。因此 (3) 也可描述为稳定 Hom 中经过半单模分解的部分，须事先去掉源的单模直和项。该矩阵记录实际复合的秩，并非顶、底重数的乘积。

## 4. 同一矩阵上的上下界

将 $C_B^{\mathsf T}N$ 和 $N+N'$ 纵向堆叠成 $U_*$。令
\[
 r_*=\operatorname{rank}U_*,\quad
 g=\operatorname{rank}(H-P_M E),\quad
 b=\dim_{\mathbb Q} D\big(\ker E\cap\ker H\big)_{\mathbb Q}.
\]
式中最后一项按先在有理数域取核、再取 $D$ 的像理解。由 (2) 与整核基有
\[
 \dim(\ker E\cap\ker H)_{\mathbb Q}=p-r_*+b .
\]
代入 (1) 给出精确公式
\[
 \boxed{\qquad m=n+r_*-g-b .\qquad}                                    \tag{4}
\]
这里 $b$ 与三角剖分边界环数无关。实际使用中可用 $b\ge\dim D(\Delta_0)_{\mathbb Q}$。式 (4) 中已包含 $\ker D$ 内所有四项向量的贡献。若再把 $D\Delta_0=0$ 的部分作为额外核维数减去，就会重复。对未知 $B$ 可先用
\[
 r_*\le\operatorname{rank}\binom{N}{N'},\qquad
 r_*\le m-\operatorname{rk}_{\mathbb Z}K_0(\mathcal T_A)+\operatorname{rank}(N+N')
\]
分别估计。对已给的实际像族，全部 $N,N'$ 可以只在 $A$ 中计算。$g$ 也可用未匹配部分的 $H$ 行作为下界。

**轨道分块。** 所有矩阵与 $\nu$ 等变，$X_i$ 的未知置换就是候选单模置换。在特征零上对任一根单位 $\zeta$ 取特征子空间，(1)–(4) 仍成立，将 $m,n$ 换成两端单模置换中长度被 $\operatorname{ord}\zeta$ 整除的循环数，并把其余维数也取在该特征子空间。若只用 $\Delta_0$ 的部分切分，先加上全部 $\nu$ 平移并取线性张成。对有限清单上任何列的轨道都是有限的。正特征下的 Jordan 块比较适用于已经有等变整分裂的映射，不能把它直接用于任意取核的短正合列。

**如何与格下界合用。** 若两端单模轨长全为 $q$，在 $\zeta=1$ 分块记右端修正项为 $r_{*,1}-g_1-b_1$，它恰为两端轨道数之差。对[第 11 稿](11-covers.md)中的三个覆盖及 $AA$ 本身，格下界说明该差为零或至少为四。因此若能证明
\[
 r_{*,1}\le g_1+b_1+3,
\]
便可闭合这些例子的计数。仅证明等式 (4) 没有完成这个额外的秩估计。第 12 稿的分层消去行可作为进一步的测量，但要对同一个列矩阵重新取秩。

## 5. 证据的适用范围

第一式 $Dc=0$、整核基及 $Hc=N+N'$ 都是 $A$ 内部的计算。自然配对和区间读法在相对正交及滤过条件下已有普通模证明。$Ec=C_B^{\mathsf T}N$ 及实际 $B$ 的标号、格和轨长联算使用的是给定等价。若只给一套相对标号，必须另证对应的缺额矩阵识别，不能把任意相对标号的普通端环直接当成 $B$。

