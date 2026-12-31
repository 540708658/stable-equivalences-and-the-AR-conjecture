# Bass 数判据与中间点

2026-12-16 暂停稿。P1-0563，StAR-1.zip 内 outputs/AR-Bass.tex，页标 BN1–20。第 1、2 节是对原稿的复核，第 3、4 节是本次推导，仍待第二次独立检查。尚未得到计数相等。

## 1. 互补时可以避开奇异范畴

设 $k$ 代数闭，$\Lambda$ 有限维基本，左右自内射维数至多一，左右均无投射单模。对 $R=\Lambda,\Lambda^{\mathrm{op}}$，$S_R,T_R$ 分别为左正则模极小内射分解第零、一次项的底去重后的直和。$b_i(R)$ 数相应项中不可分解内射的种数。两侧都假设
\[
 \operatorname{Ext}^1_R(S_R\oplus D\operatorname{Ext}^1_R(T_R,R),T_R)=0.\tag{*}
\]
按 BN8，单模若嵌入正则模，则由移维一次 Ext 为零。反过来若两次 Hom、Ext 都为零，导出投射对偶为零，违背双对偶。双对偶用有上界有限型投射分解和另一侧有限长内射分解计算。故 $S_R,T_R$ 在同侧划分单模，$b_0+b_1=n$。

先另设 $S_\Lambda$ 和 $DS_{\Lambda^{\mathrm{op}}}$ 互补，点集记 $e,f$。第一项消失排除从 $e$ 到 $f$ 的箭，得
\[
 \Lambda=\begin{pmatrix}A&P\\0&B\end{pmatrix}.
\]
在 $e$ 延零正合保投射。向 $\Lambda$ 测一次 Ext，得 $\operatorname{Ext}^1_A(X,A\oplus P)=0$，先对单模再对所有模。另一侧同理。故 $A,B$ 自入射，无半单块，$P$ 两侧投射。若 $P\otimes_B Y=0$ 对某个单模成立，则其延零 $WY$ 是诱导模，向 $\Lambda$ 的一次 Ext 为零，与属于 $T_\Lambda$ 矛盾。对立侧同理，得双侧生成。

写 $L\dashv F\dashv G$，$F=P\otimes_B-$。令 $K(Y)=\ker(LFY\to Y)$，余单位满由 $F$ 忠实正合得到。对列 $0\to I FY\to\Lambda f\otimes_B Y\to WY\to0$ 向 $\Lambda f$ 作 Hom，得到
\[
 0\to\operatorname{Hom}_B(Y,B)\to\operatorname{Hom}_A(FY,P)
 \to\operatorname{Ext}^1_\Lambda(WY,\Lambda f)\to0 .
\]
首箭经伴随是前合成余单位。因此 $fD\operatorname{Ext}^1_\Lambda(WY,\Lambda)=\nu_B K(Y)$，$\nu_B=D\operatorname{Hom}_B(-,B)$。取 $f$ 分量正合保投射，右伴随为 $W$，故再向 $WV$ 测一次 Ext 相当于在 $B$ 上测试 $\nu_B K(Y)$。对所有单模 $Y,V$ 消失等价于 $K(Y)$ 都投射。

取 $Y=B$ 的余单位列在右 $B$ 上分裂，核张任一 $Y$ 正是 $K(Y)$。由双模覆盖模去右根基的判据，核为投射双模。$B^e$ 自入射，故列在双模上分裂。对立侧得到另一个余单位 $FG\to1$。两式分别为
\[
 P^\ell\otimes_A P\simeq B\oplus Q_B,\qquad
 P\otimes_B P^r\simeq A\oplus Q_A,
\]
其中 $P^\ell=\operatorname{Hom}_{B^{\mathrm{op}}}(P,B)$，$P^r=\operatorname{Hom}_A(P,A)$。把三重张量 $P^\ell\otimes_A P\otimes_B P^r$ 按两种次序计算，消去投射双模项，即可取同一个逆。反过来若稳定张量函子已经是等价，两个余单位在稳定范畴是同构，普通满射可调整出截面，核投射。这里不需要预设左右伴随双模相同。

由任意自入射两端的 Morita 型输入 $P_0$ 出发，置 $P=P_0\oplus(A\otimes_k B)^{\oplus2}$。BN7 标准短正合列给出双侧自内射维数至多一。两底互补，故恰为一，两个陪加项使代数连通且排除投射内射项。两端单模各自限制到自入射角，投射维数、内射维数均无限。这样得
\[
 b_0(\Lambda)-b_0(\Lambda^{\mathrm{op}})=n(A)-n(B)=b_1(\Lambda^{\mathrm{op}})-b_1(\Lambda).
\]
一般 Morita 型输入先按 BN18 和 [Hu–Xi，引理 3.1 及推论 4.4 前的说明 (ii)](https://arxiv.org/pdf/1412.7301) 去半单块、投射双模项并取修正项支撑角。角外单模配对且投射性对应，角内单模非投射。这里保留的是有符号差。BN19 取 $A=(k[x]/(x^2))^{m+1}$ 的直积、$B=k[x]/(x^2)$ 和第一分量嵌入，再加两个投射双模，单侧检验能通过且差为任意 $m>0$。另一侧恰失败，不能去掉。

## 2. 没有互补假设时真正需要的论证

按 BN8–15，去掉 $ef$ 所对应的自入射直积因子后，令 $g=1-e-f$，$p=g+f$，$D_0=p\Lambda p$。在奇异范畴记 $\mathcal U_J$ 为点集 $J$ 上单模生成的厚子范畴，$\mathbb S=(D\mathbf R\operatorname{Hom}_\Lambda(-,\Lambda))[-1]$。两侧有限自内射维数保证它是自等价。$(*)$ 第二项等价于 $pD\operatorname{Ext}^1_\Lambda(T_\Lambda,\Lambda)$ 左 $D_0$-投射。放宽为 BN3 的二次 Ext 时只得投射维数至多一。延零 $D_0$ 保完美，因为 $e\Lambda p$ 左 $A$-投射。对立侧用 $D\mathbb S^{-1}\simeq\mathbb S_{\Lambda^{\mathrm{op}}}D$。于是
\[
 \mathbb S\mathcal U_{1-e}\subseteq\mathcal U_e\subseteq
 \mathcal U_{1-f}\subseteq\mathbb S\mathcal U_f\subseteq\mathbb S\mathcal U_{1-e}.
\]
这串包含均为等号。取 $e$ 分量的伴随给 $\operatorname{Hom}(\mathcal U_e,\mathcal U_{1-e})=0$，故每个 $g$ 单模在奇异商中为零，投射和内射维数至多一。这里没有用完整的 Serre 对偶，也不能据此断定 $g=0$。

令 $P=e\Lambda f/e\Lambda g\Lambda f$。取 $\Lambda f\otimes_B Y\to WY$ 的核向 $\Lambda e$ 作 Hom 得
\[
 eD\operatorname{Ext}^1_\Lambda(WY,\Lambda)\simeq\nu_A(P\otimes_B Y).
\]
左边正合，两侧分别推出 $P$ 单侧投射。由上面等号链及两角延零的全忠实性，右边在稳定范畴上为等价。故第 1 节的双模论证可用，不必预先假设乘法单射。

BN14–15 再由 $\operatorname{Ext}^2_\Lambda(W_0Y,\Lambda e)=0$ 得 $\operatorname{Tor}^{D_0}_1(e\Lambda p,Y)=0$。取中间单模的长度一投射分解限制到 $g$，得 $H=g\Lambda g$ 遗传。$M=e\Lambda g,N=g\Lambda f$ 为投射双模，乘法 $M\otimes_H N\to e\Lambda f$ 单且在双模上分裂。于是
\[
 \Lambda=\begin{pmatrix}A&M&P\oplus(M\otimes_HN)\\0&H&N\\0&0&B\end{pmatrix}.
\]
此处 $P$ 已经代表全部计数困难。只要考察第 1 节的两块情形就能实现全部差值。

## 3. 本次推导，完整的一次 Ext 条件可能强迫 $H$ 半单

以下保留两侧无投射单模以及 $(*)$。与 BN3 的弱条件区别在于，必须有右 $D_0$-模 $\operatorname{Ext}^1_\Lambda(Z,\Lambda)p$ 内射，$Z$ 遍历 $g,f$ 单模。由两角无半单块，$P$ 张量给出稳定等价，$F$ 忠实。

对 $Z=WY$，记 $NY=N\otimes_B Y$。由第 2 节矩阵的乘法，有
\[
 0\to I(FY)\oplus(\Lambda g\otimes_H NY)\to\Lambda f\otimes_B Y\to WY\to0.
\]
向 $\Lambda p$ 作 Hom，中项的一次 Ext 为零。得到的余核可写成
\[
 \operatorname{Ext}^1_\Lambda(WY,\Lambda)p\simeq
 \big(\operatorname{Hom}_A(FY,M)\oplus\operatorname{Hom}_H(NY,H)\big)
 \otimes_H gD_0\ \oplus\ (0,C_Y),
\]
\[
 C_Y=\operatorname{Hom}_A(FY,P)/\operatorname{im}\operatorname{Hom}_B(Y,B).
\]
这里 $(0,C_Y)$ 表示只支撑在 $B$ 上的右模。关键是取商前到 $\operatorname{Hom}_A(FY,P)$ 的投影是 $h\mapsto Fh$，单射且余核是投射右 $B$-模，由第 1 节的 $K(Y)$ 投射可知。选右 $B$-分裂便能消掉往另一分量的图像。把第一部分提出 $gD_0$ 用到它在左 $H$ 上投射。此分解只需逐对象成立。

现取 $H$ 的源点 $s$，记本原幂等元为 $u_s$，采用箭 $i\to j$ 属于 $u_jJu_i$ 的约定。于是 $u_sH=k u_s$。右侧无投射单模给 $u_sN\ne0$。取某个单模 $Y$ 使 $u_sNY\ne0$。$NY$ 左 $H$-投射，故含 $Hu_s$，上式使 $u_sD_0$ 成为内射右模。其 $B$ 分量 $u_sN$ 非零，所以它必须是从 $B$ 余诱导的不可分解内射，特别
\[
 u_sH \xrightarrow{\sim}\operatorname{Hom}_{B^{\mathrm{op}}}(N,u_sN).
\]
这里右边表示右 $B$-线性映射。若有箭从 $s$ 出发，$N$ 的投射双模分解中对应 $s$ 的部分为 $Hu_s\otimes_k u_sN$，作为右模至少有两份 $u_sN$。上式右边维数至少二，矛盾。有限维基本遗传代数的箭图无圈，故只要有箭便有带出箭的源点。由此得到 $H$ 半单这一候选加强。

在 $H=k^d$ 时，上式还要求 $N_i=u_iN$ 两两 Hom 正交且自同态环为 $k$，对立侧同样要求 $M_i=Mu_i$ 满足此性质。对于 $g$ 点的单模，向 $\Lambda p$ 测覆盖列，$\operatorname{Hom}_A(M_i,M_j)$ 的这些条件消掉来自 $u_iD_0$ 的部分，留下 $(0,\operatorname{Hom}_A(M_i,P))$。它若内射则须 $\operatorname{Hom}_{B^{\mathrm{op}}}(N,\operatorname{Hom}_A(M_i,P))=0$。此外还需 $\operatorname{Hom}_{B^{\mathrm{op}}}(N,C_Y)=0$ 及对立侧条件。

**暂停处。** 若 $N_i=v_jB$，最后一个条件给 $C_Yv_j=0$。按右伴随，这说明单位 $Bv_j\to GF(Bv_j)$ 在从各单模出发的 Hom 上满。此单位单，由 $F$ 忠实。因 $Bv_j$ 内射，单位分裂，余项无底故为零。再由单位在各模上单、$GF$ 正合，可得 $Bv_j$ 每个组成因子 $S$ 都满足 $GF(S)\simeq S$，因而 $FS$ 为单模。余核分解、源点方向及单位论证仍待复核。即使成立，也只给与中间点相接的匹配，不能沿连通性无条件传遍所有顶点。

## 4. 单个中间点的检验例

候选例取 $A=B=kQ/J^2$，$Q$ 为 $1\to2\to3\to1$，此处 $J$ 为箭理想。取 $P=A$ 为恒等双模，$H=k$，$M=Ae_1$，$N=e_2 B$，乘法如第 2 节。两端自入射，$M,N$ 分别是不可分解投射，端环均为 $k$，且 $e_1Pe_2=0$。由 BN16 的标准列得双侧自内射维数至多一，两底恰为两端。中间单模的投射、内射维数均为一，无投射单模。

对 $WY$，$C_Y=0$，其余只剩 $gD_0$ 的直和。$gD_0=(k,N)$ 是从 $N$ 余诱导的内射，因为 $\operatorname{End}_{B^{\mathrm{op}}}(N)=k$。中间单模得到 $(0,e_1 B)$，它也内射，因为 $e_1 B$ 内射且 $e_1 B e_2=0$。对立侧交换两端和两个指标，零角仍为同一个。故按上述计算两侧 $(*)$ 均成立，而 $g\ne0$。左右 $b_0$ 都是三。这是检验“中间点能否存在”的例子，没有非零计数差。尚未用独立的矩阵计算复核。
