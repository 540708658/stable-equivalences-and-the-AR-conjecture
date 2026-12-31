# 双侧一次 Ext 条件下的中间角

2026-12-16 续研。接 [上次的 Bass 数笔记](LOCAL-391bcc8590.md) 第 3–4 节。本文在项目 1 的三角矩阵分解上给出完整一次 Ext 条件的判据和维数公式。用到的原稿是 StAR-1.zip 中 outputs/AR-Bass.tex 的 BN1–16。本次证明在下面明列的矩阵输入下独立成立。它不预设两个自入射角的单模数相同。

## 1. 输入与结论

固定代数闭域 $k$，取有限维基本代数和有限维左模，$D=\operatorname{Hom}_k(-,k)$。箭 $i\to j$ 属于 $e_jJe_i$。设
\[
 R=\begin{pmatrix}
 A&M&P\oplus(M\otimes_H N)\\
 0&H&N\\
 0&0&B
 \end{pmatrix},
 \qquad 1=e+g+f,\quad p=g+f,\quad
 R_0=pRp=\begin{pmatrix}H&N\\0&B\end{pmatrix}.
\]
两个非对角块的乘积是到张量直和项的自然映射。假设如下。

- $A,B$ 为无半单块的自入射代数，$F=P\otimes_B-$ 给出 Morita 型稳定等价，允许 $P$ 本身有投射双模直和项。$L\dashv F\dashv G$ 为普通模范畴上的伴随。
- $H$ 遗传，$M,N$ 分别为 $A$-$H$、$H$-$B$ 投射双模。对 $H$ 的每个源点 $s$ 有 $u_sN\ne0$，每个汇点 $t$ 有 $Mu_t\ne0$，其中 $u_i$ 为中间点幂等元。

这是原稿 BN4 形式在两侧无投射单模、删掉自入射直积因子后的输入。原稿从两侧自内射维数至多一及较弱的 BN3 得到矩阵形式，使用了奇异范畴厚子范畴的等号链。下面只从所列矩阵出发。

对 $R$ 和 $R^{\mathrm{op}}$ 分别用 $S_R,T_R$ 表示左正则模的极小内射分解第零、一次项的底去掉重数之后的直和。考察
\[
 \operatorname{Ext}^1_R(S_R\oplus D\operatorname{Ext}^1_R(T_R,R),T_R)=0. \tag{1}
\]

**结论。** 两侧都满足 (1) 当且仅当下列各项都成立。

1. $H$ 半单。设 $H=k^d$，$M_i=Mu_i$，$N_i=u_iN$。
2. $\dim_k\operatorname{Hom}_A(M_i,M_j)=\delta_{ij}$，$\dim_k\operatorname{Hom}_{B^{\mathrm{op}}}(N_i,N_j)=\delta_{ij}$。因而存在本原幂等元 $a_i\in A,b_i\in B$ 使 $M_i\simeq Aa_i$，$N_i\simeq b_iB$。
3. 对所有 $i,j$ 有 $a_i P b_j=0$。
4. 对每个 $j$，单位 $Bb_j\to GF(Bb_j)$ 为同构。对对立代数也要求相同条件，即用 $P^{\mathrm{op}}\otimes_{A^{\mathrm{op}}}-$ 及其右伴随，在 $a_i A$ 上检验单位。

允许 $H=0$，此时列表中的顶点条件为空。若中间角非零，则两端至少各有 $d$ 个可匹配单模，且 $Bb_j$ 的每个组成因子都被 $F$ 送到单模。后者可能比只匹配 $d$ 个顶点强。

## 2. 取角与余核

先说明输入为何可按上述两组点检验。对两块三角代数 $\left(\begin{smallmatrix}C&U\\0&E\end{smallmatrix}\right)$，记 $I$ 为第一块延零，$J$ 为第二块诱导。每个模 $(X,Y,\alpha)$ 有列
\[
 0\to I(U\otimes_E Y)\to I X\oplus JY\to(X,Y,\alpha)\to0 .
\]
先用于 $R_0$。$N\otimes_B Y$ 左 $H$-投射，$H$ 遗传、$B$ 自入射，故左自内射维数至多一。再用于 $R$ 的两块 $A,R_0$。$eRp$ 左 $A$-投射，右侧分解为 $(M\otimes_H gR_0)\oplus(P\otimes_B fR_0)$，故右 $R_0$-投射。第一块诱导的模向 $R$ 测全部正次 Ext 为零。第二块诱导时在次数大于一为零。由此 $R$ 左自内射维数至多一，对立侧同理。

$A$ 单模延零嵌入 $R$。$B$ 单模 $Y$ 延零为 $WY$，因 $F$ 忠实而 $\operatorname{Hom}_R(WY,R)=0$。这里 $F$ 忠实是因为正合且没有单模被杀掉，后者由自入射无半单块和稳定等价得到。对 $H$ 单模 $X$，其延零有列
\[
 0\to I(M\otimes_H X)\to Rg\otimes_H X\to\widetilde X\to0 .
\]
首项投射，中项投射维数至多一。若 $\widetilde X$ 投射，则 $X$ 投射且 $M\otimes_H X=0$，与汇点条件相悖。因此 $\widetilde X$ 投射维数一，不能嵌入投射模。结合自内射维数至多一时的双对偶判据，$S_R$ 恰支撑在 $e$，$T_R$ 恰支撑在 $p$。对立侧相应为 $f$ 和 $e+g$。两侧 (1) 中 $\operatorname{Ext}^1(S_R,T_R)$ 已由矩阵形状为零。

取 $p$ 分量正合保投射，右伴随为延零。于是以任一 $p$ 上单模 $Z$ 的延零作源，记
\[
 E_Z=\operatorname{Ext}^1_R(Z,R)p .
\]
(1) 要求的余下条件就是每个 $E_Z$ 都是内射右 $R_0$-模。具体地，对任一 $p$ 上单模 $V$，
\[
 \operatorname{Ext}^1_R(D\operatorname{Ext}^1_R(Z,R),V)
 \simeq\operatorname{Ext}^1_{R_0^{\mathrm{op}}}(DV,E_Z). \tag{2}
\]

记 $NY=N\otimes_B Y$。从自然满射 $Rf\otimes_B Y\to WY$ 的核得
\[
 0\to I(FY)\oplus(Rg\otimes_H NY)\to Rf\otimes_B Y\to WY\to0 .
\]
向 $Rp$ 施 Hom，中项的一次 Ext 由 $\operatorname{Ext}^1_B(Y,B)=0$ 消失。由于 $eRp$ 的双模分解和 $gR_0$ 左 $H$-投射，得到
\[
 \begin{split}
 E_{WY}\simeq&
 \big(\operatorname{Hom}_A(FY,M)\oplus\operatorname{Hom}_H(NY,H)\big)\otimes_H gR_0
 \oplus(0,C_Y),\\
 C_Y={}&\operatorname{Hom}_A(FY,P)/F\operatorname{Hom}_B(Y,B).
 \end{split}\tag{3}
\]
这里 $(0,C_Y)$ 表示右模支撑在 $f$。特别要核实取商不改变第一直和项。取商前 $\operatorname{Hom}_B(Y,B)$ 的箭投影到 $\operatorname{Hom}_A(FY,P)$ 正是 $h\mapsto Fh$。它是单射，余核为投射右 $B$-模。事实上 $LFY\to Y$ 是满射，因为 $F$ 忠实正合，施 $F$ 后有截面。它在稳定范畴可逆，故核投射。满射的稳定逆可通过沿满射提升经过投射的误差调整为普通截面。用伴随即得 $C_Y\simeq\operatorname{Hom}_B(\ker(LFY\to Y),B)$。因而可在第二项选右 $B$-线性回缩，通过减去第一项中的图像将商化成 (3)。这只用逐对象分裂。

## 3. 中间箭的排除

取 $H$ 的源点 $s$，则 $u_sH=k u_s$。选 $B$ 单模 $Y$ 使 $u_sNY\ne0$。$NY$ 左 $H$-投射而且含 $Hu_s$ 为直和项。由 (3)，$u_sR_0$ 必为内射右模。对右 $R_0$ 单模 $D\widetilde S_s$ 有覆盖列
\[
 0\longrightarrow(0,u_sN)\longrightarrow u_sR_0\longrightarrow D\widetilde S_s\longrightarrow0.
\]
将核到 $u_sR_0$ 的任意箭沿包含延拓，可知
\[
 ku_s\simeq\operatorname{End}_{R_0^{\mathrm{op}}}(u_sR_0)
 \longrightarrow\operatorname{End}_{B^{\mathrm{op}}}(u_sN)
\]
为满射。这只能保证 $u_sN$ 为砖。还须检验**其他**顶点到 $u_sR_0$ 的延拓。

若有出箭 $s\to t$，则 $u_tN$ 作为右 $B$-模含 $u_sN$ 为直和项。事实上投射双模 $N$ 中由 $Hu_s$ 给出的部分为 $Hu_s\otimes_k u_sN$，且 $u_t H u_s\ne0$。于是 $(0,u_tN)$ 到 $u_sR_0$ 有非零箭。内射性要求它沿 $(0,u_tN)\subseteq u_tR_0$ 延拓，但
\[
 \operatorname{Hom}_{R_0^{\mathrm{op}}}(u_tR_0,u_sR_0)\simeq u_s H u_t=0.
\]
矛盾。有限维基本遗传代数的箭图无圈，例如沿箭 $i\to j$，投射模 $Hu_j$ 是 $\operatorname{rad}Hu_i$ 的直和项，长度严格下降。因此若有箭则必有带出箭的源点。$H$ 半单。这个证明只需要 (1) 的第二项在 $WY$ 上成立和前述矩阵输入。

## 4. 逐对单模的维数公式

现在 $H=k^d$。记 $U_i$ 为中间单模，$M_i,N_i$ 均非零且分别单侧投射。定义
\[
 \alpha_{li}=\dim\operatorname{Hom}_A(M_l,M_i)-\delta_{li},\qquad
 \beta_{ji}=\dim\operatorname{Hom}_{B^{\mathrm{op}}}(N_j,N_i)-\delta_{ji},\qquad
 c_{Yi}=\dim\operatorname{Hom}_A(FY,M_i)+\dim(N_i\otimes_B Y).
\]
三者非负。由 (3)，$E_{WY}$ 的第一部分中 $u_iR_0$ 重数为 $c_{Yi}$。由 $U_l$ 的覆盖列同样得到
\[
 E_{U_l}\simeq
 \bigoplus_i(u_iR_0)^{\alpha_{li}}\oplus(0,\operatorname{Hom}_A(M_l,P)).
\]
事实上 $\operatorname{Hom}_R(Ru_l,Rp)=u_lR_0$ 的限制恰落在 $\operatorname{id}_{M_l}$ 所在的那一份。乘法落在 $M\otimes_H N$ 中，故到 $P$ 部分为零。

右 $R_0$ 单模 $DU_j$ 的覆盖核为 $(0,N_j)$。因此
\[
 \dim\operatorname{Ext}^1_{R_0^{\mathrm{op}}}(DU_j,u_iR_0)=\beta_{ji},\qquad
 \operatorname{Ext}^1_{R_0^{\mathrm{op}}}(DU_j,(0,Z))\simeq\operatorname{Hom}_{B^{\mathrm{op}}}(N_j,Z).
\]
在第一式中 $j=i$ 时限制的像是恒等箭的标量倍。对来自 $B^{\mathrm{op}}$ 的单模，上述各项的一次 Ext 都为零，因为对应的右 $B$ 分量 $N_i,C_Y,\operatorname{Hom}_A(M_l,P)$ 都是投射内射模，且从 $B^{\mathrm{op}}$ 延零保投射。于是若 $\epsilon(Z,V)$ 表示 (2) 的维数，则
\[
 \begin{aligned}
 \epsilon(WY,U_j)&=\sum_i c_{Yi}\beta_{ji}+
       \dim\operatorname{Hom}_{B^{\mathrm{op}}}(N_j,C_Y),\\
 \epsilon(U_l,U_j)&=\sum_i\alpha_{li}\beta_{ji}+
       \dim\operatorname{Hom}_{B^{\mathrm{op}}}(N_j,\operatorname{Hom}_A(M_l,P)),\\
 \epsilon(Z,WY)&=0 .
 \end{aligned}\tag{4}
\]
这给出了所有可能的非零项。每个 $i$ 都有某个单模 $Y$ 使 $c_{Yi}>0$，故左侧 (1) 强迫 $\beta=0$，对立侧强迫 $\alpha=0$。此时 $M_i=Aa_i,N_j=b_jB$ 到同构，第二式的余项等于 $\dim a_lPb_j$。对立侧也是同一个角。

第一式的余项为 $\dim C_Y b_j$，即
\[
 \dim\operatorname{coker}\big(\operatorname{Hom}_B(Y,Bb_j)
 \longrightarrow\operatorname{Hom}_B(Y,GF(Bb_j))\big).
\]
此箭由伴随单位给出。单位在每个模上单，因为 $F$ 忠实正合，且施 $F$ 后分裂。$Bb_j$ 内射，故此处单位分裂。余核非零便有非零单底，能被某一个 $Y$ 测出。这就证明了第 1 节列出的双向判据。

## 5. 匹配的含义和局限

函子 $\operatorname{coker}(1\to GF)$ 正合，由正合函子之间的逐对象单射及蛇引理得到。因此它在 $Bb_j$ 上消失时也在它的全部组成因子上消失。若 $S$ 为其中之一，$GF(S)\simeq S$ 单。$G$ 忠实正合，原因同 $F$，于是 $FS$ 必单。不同 $S$ 不会给出同构的 $FS$。反向对于右模另作同一计算。计数时不能把正反两组直接相加，它们可能有重合。

若要把原 Morita 型输入限制到更小的角，先删去双模中的投射双模项。此前已匹配的单模不会因此消失，因为其像是非投射单模。再用 [Hu–Xi，引理 3.1(2)、(5)、(6) 及推论 4.4 前说明 (ii)](https://arxiv.org/pdf/1412.7301)。两端无半单直积因子、双模没有投射双模项，且半单商可分。投射修正项支撑角外的单模匹配，角内的单模像非单。于是若取自入射两端单模总数最小的非零差输入，(1) 的这种表示不能有非零中间角。

这没有排除两块情形。每一份原始差值都已由 $H=0$ 的矩阵实现。在添加投射双模项之前能匹配的单模，也可能因添加而不再满足这里的普通单位同构。不能把该条件在稳定范畴中自动成立当作普通同构。

## 6. 独立计算

脚本 [StAR-Bass-check.py](../VL/StAR-Bass-check.py.txt) 只依赖 Python 标准库。运行 python -B StAR-Bass-check.py --sweep 可重算。脚本的顶点从 0 起，数学例子从 1 起。算法先用规约路径基和乘法表检验结合律。每个单模的投射覆盖和从各出箭给出的第一项确定前两步，以所有零乘积和同像路径的差作下一步生成元。先算 $\operatorname{Ext}^1_R(S_i,R)$ 及其实际右作用，再对对立代数算 $\operatorname{Ext}^1_{R^{\mathrm{op}}}(DS_j,\operatorname{Ext}^1_R(S_i,R))$。另用 $\dim I^0-\dim I^1=\dim R$ 检验自内射维数至多一。此算法不调用 (3)、(4)。脚本中的 predicted 函数另由 (4) 计算预言值。

取 $A=B$ 为定向三圈的根基平方零代数，箭 $1\to2\to3\to1$，$P=A,H=k,M=Ae_1,N=e_2B$。有 $e_1P e_2=0$，两个端环均为 $k$，单位都是同构。故任意代数闭域上两侧 (1) 均成立，中间单模的投射、内射维数均为一。该代数有七个顶点，维数 27，左右 $b_0$ 都等于三。

按 $A_1,A_2,A_3,B_1,B_2,B_3,g$ 排列，在特征 2、3、101 分别直接算得以下重数。

| 正则模 | 零次内射项 | 一次内射项 |
|---|---|---|
| 左 | $(2,5,2,0,0,0,0)$ | $(0,0,0,1,7,1,4)$ |
| 右 | $(0,0,0,5,2,2,0)$ | $(7,1,1,0,0,0,4)$ |

把 $N$ 改成 $e_1B$，两侧 $\epsilon(U_g,U_g)$ 都为一。把单个中间点改成 $s\to t$，入口在 $s$，出口在 $t$，左侧 $\epsilon(W S_{B_2},U_t)=1$，对立侧相应源为 $A_1$ 的右单模，靶为 $s$，也为一。在原例给 $P$ 加 $Ae_1\otimes_k e_1B$，左侧仍满足 (1)，右侧失败。另取 100 组固定种子的截断定向圈、半单中间块和额外投射双模输入，每组在选定的一个素域上计算。两侧全部非零项的位置和维数与 (4) 一致。有限检验只作交叉检查。
