# 原代数上只取单模像时连续两层的整数左逆

2026-12-16。续 [原代数上两层列关系与整数左逆](LOCAL-2336e55f08.md)。本篇给出完整论证，包括上篇留下的特征值一的情形。出发点是项目 2 交接 P2-0087、QH-AR-tails 定理 9 和工作日志第 128 行。以下证明直接在原代数上进行，未用高次移位定理。这是本次的研究推导。

## 1. 定理与坐标

设 $k$ 为代数闭域，$A,B$ 为有限维基本自入射代数，无半单直积因子，取有限维左模。设 $F:A\text{-mod}\to B\text{-mod}$ 和 $G:B\text{-mod}\to A\text{-mod}$ 由没有投射双模直和项的 Morita 型稳定等价给出。所需性质是二者正合保投射、互为左右伴随、稳定范畴上互逆，且
\[
 X_i=FS_i\quad (1\le i\le n=n(A))
\]
不可分解非投射。这里 $S_i$ 是 $A$ 的全部单模，$T_v$ 是 $B$ 的全部单模，$m=n(B)$。可用 [Hu–Xi，引理 3.1](https://arxiv.org/pdf/1412.7301)。(5)、(6) 中分开处理两类单模，半单商可分由域假设保证。

令 $D=B/\operatorname{soc}B$，在 $K^{\mathrm{sp}}_0(D)$ 中只取直和关系。$T$ 取顶重数，$\iota$ 送向量到半单模类，$\omega$ 为 $\Omega_D$ 诱导的可加算子。$\Pi$ 为由 $B$-投射顶到相应单底的置换矩阵。每个无投射项 $B$-模 $L$ 都被 $\operatorname{soc}B$ 杀掉。记
\[
 P_L\twoheadrightarrow L,\quad Z_L=\Omega_B L,\quad
 W_L=\operatorname{soc}P_L=\operatorname{soc} Z_L,\quad
 K_L=\Omega_D L=Z_L/W_L .
\]
第一箭是极小 $B$-投射覆盖。置
\[
 v_L=(p_L,[K_L]),\quad p_L=T[L],\qquad
 R(p,k)=(Tk,\omega k-\iota\Pi p).
\]

**定理。** 下列 $2n$ 列在 $\mathbb Z^m\oplus K^{\mathrm{sp}}_0(D)$ 中有整数左逆。
\[
 \boxed{\quad
 \begin{pmatrix}
 p_{X_i} & T[K_{X_i}]\\
 [K_{X_i}] & [\Omega_D K_{X_i}]-\iota\Pi p_{X_i}
 \end{pmatrix}_{i=1}^n
 \quad} \tag{1}
\]
也就是说，$v_{X_i}$ 与 $Rv_{X_i}$ 联合生成一个秩为 $2n$ 的自由直和项。在任意辅助域上均满列秩。这里第二列是删点递推给出的形式列，不要求它等于 $v_{\Omega_B X_i}$。这里只取像族，不能把目标端全部单模也一起加入。

**证明的构造。** 先用 $Z_{X_j}$ 分开两层，得到可读取两组系数之差的整数线性映射。于是只需给和列 $v_{X_i}+Rv_{X_i}$ 作左逆。为此取一个商代数 $H$，它的模在 $F$ 下有两个性质，即没有投射直和项，且取顶保持短正合列。检验和列的函数恰给出 $H$ 上零次和一次 Ext 的差。以 $H$ 的单模的内射包作靶即可逐项分开。

## 2. 两个可加检验

记 $h(L,Y)=\dim_k\operatorname{Hom}_B(L,Y)$，$q(L,Y)$ 为其中经 $B$-投射分解部分的维数。对无投射项的 $L,Y$，这些箭杀掉底且在顶上为零。记 $r_t(L,Y)$ 为稳定 Hom 在顶上作用的秩，$r_{ts}$ 为顶、底联合作用的秩，$k_t,k_{ts}$ 为相应核的维数。下标 $ts$ 始终指同一支箭同时检验，不是两个秩相加。

$C_A,C_B$ 的列取各不可分解投射的组成重数。令 $P(p)$ 为按 $p$ 取的投射形式和，$[\,]_{\mathrm{c}}$ 表示组成重数。对 $v=(p,k)$ 和无投射项的固定 $Y$，定义
\[
 \begin{aligned}
 d(v)&=(C_B-\Pi)p-[k]_{\mathrm c},\\
 B_Y(v)&=h(P(p),Y)-h(k,Y),\\
 A_Y(v)&=h(d(v),P_Y)-B_{Z_Y}(v).
 \end{aligned}\tag{2}
\]
$h(k,Y)$ 按直和可加性延拓。$P_Y$ 内射，故 $h(d(v),P_Y)$ 可按源的组成向量计算。我们使用
\[
\begin{array}{ll}
 d(v_L)=[L]_{\rm c}, &d(Rv_L)=[Z_L]_{\rm c},\\
 B_{Z_Y}(v_L)=h(L,Z_Y)-k_t(L,Y),&
 B_{Z_Y}(Rv_L)=h(Z_L,Z_Y)-k_{ts}(Z_L,Y),\\
 A_Y(v_L)=h(L,Y)-r_t(L,Y),&
 A_Y(Rv_L)=h(Z_L,Y)-r_{ts}(Z_L,Y).
\end{array}\tag{3}
\]

第一行用覆盖列计算。对第二行第一式，$B_{Z_Y}(v_L)=h(L,Z_Y)-\dim\operatorname{Ext}^1_D(L,Z_Y)$。$D$ 上的扩张按两个覆盖的核计算，恰对应稳定箭 $Z_L\to Z_Y$ 中杀掉 $W_L$ 的部分。由 $P_L$ 限制的所有边界都杀掉 $W_L$。沿 $B$-合痕同构回到 $L\to Y$，覆盖之间提升的箭在单底上的作用是原箭在顶上的作用按 $\Pi$ 重编号。故该 Ext 的维数等于 $k_t(L,Y)$。同时
\[
 h(L,P_Y)-h(L,Z_Y)=q(L,Y),
\]
从而 $A_Y(v_L)=q(L,Y)+k_t(L,Y)=h(L,Y)-r_t(L,Y)$。

对第二列，由 $Rv_L=v_{K_L}-(0,[W_L])$，$P_Y$ 和 $Z_Y$ 底相同，得到 $A_Y(Rv_L)=A_Y(v_{K_L})$。预合成 $Z_L\to K_L$ 把 $\operatorname{Hom}_B(K_L,Y)$ 送到 $\operatorname{Hom}_B(Z_L,Y)$ 中杀底的整个子空间。该满射在顶上亦满。因此 $h(K_L,Y)-r_t(K_L,Y)$ 正是 $h(Z_L,Y)-r_{ts}(Z_L,Y)$。再用 (2) 得第二行第二式。特别地，对
\[
 w_i=v_{X_i}+Rv_{X_i}
\]
有一个重要公式
\[
 A_Y(w_i)=p_{X_i}^{\mathsf t}[Y]_{\mathrm c}
          + k_{ts}(Z_{X_i},Y)-r_t(X_i,Y). \tag{4}
\]
事实上 $h(X_i,Y)+h(Z_{X_i},Y)=h(P_{X_i},Y)+\dim\underline{\operatorname{Hom}}_B(Z_{X_i},Y)$，这是 $B$ 上的覆盖列及自入射性。

## 3. 分开两层

令 $Z_i=Z_{X_i}$。对 $(p,k)$，若 $Z_j$ 为单模 $T_v$，下面的 $\lambda_j$ 取 $p$ 在对应单模处的坐标，否则 $\lambda_j=0$。定义
\[
 \Lambda_j=B_{Z_j}-A_{Z_j}-\lambda_j,\qquad
 U_{ji}=k_{ts}(Z_i,X_j).
\]
则
\[
 \Lambda_j(v_{X_i})=0,\qquad
 \Lambda_j(Rv_{X_i})=\delta_{ji}-U_{ji}. \tag{5}
\]
为看清修正项，先不减 $\lambda_j$。由 (3)，第一项的值为 $r_t(X_i,Z_j)$，因为 $k_t(X_i,X_j)=0$。第二项的值为 $\delta_{ji}-U_{ji}$，因为 $r_{ts}(Z_i,Z_j)=\delta_{ij}$。两处都用了稳定正交性。

若 $Z_j$ 非单，则 $r_t(X_i,Z_j)=0$。事实上由稳定 Serre 对偶，$\underline{\operatorname{Hom}}_B(X_i,Z_j)$ 的对偶为 $\underline{\operatorname{Hom}}_B(Z_j,\Omega_B\nu_B X_i)$。稳定三角等价与平移及 Serre 函子交换，故 $\nu_B$ 置换像族。后一空间或为零，或由一个同构张成。若某箭 $X_i\to Z_j$ 在顶上非零，则后合成到某个单模仍稳定非零。由配对自然性，后一空间中就有一支经单模分解的稳定同构。这迫使 $Z_j$ 为单模，矛盾。

若 $Z_j=T_v$，则 $r_t(X_i,Z_j)=(p_{X_i})_v$，而 $T[K_{X_i}]$ 在 $v$ 处恒为零。否则由 $Z_i\to K_{X_i}\to T_v$ 得非零稳定箭 $Z_i\to Z_j$，必有 $i=j$，这与 $K_{X_j}=0$ 矛盾。故 (5) 也覆盖单合痕情形。

令 $E$ 为 $G$ 的组成矩阵，$A_X=(A_{X_j})_j$，$\Lambda=(\Lambda_j)_j$。则
\[
 \Psi=E d-C_A(A_X+\Lambda)
 \quad\text{满足}\quad
 \Psi(v_{X_i})=\mathbf e_i,\qquad \Psi(Rv_{X_i})=-\mathbf e_i .\tag{6}
\]
确实，$q(L,X_j)$ 由伴随 $G\dashv F$ 等于 $GL$ 中顶为 $S_j$ 的投射项重数。伴随两方向均把投射因子化送到投射因子化，到单模的此类箭在无投射项代表上为零。由 (3) 得
\[
 A_{X_j}(v_{X_i})=q(X_i,X_j),\qquad
 A_{X_j}(Rv_{X_i})=q(Z_i,X_j)+U_{ji}.
\]
从 $GX_i$ 和 $G Z_i$ 去掉投射项分别得 $S_i,\Omega_A S_i$。代入 (5) 即得 (6)，不需要 $C_A$ 或 $C_B$ 可逆。

## 4. 选择可以同时控制顶和投射项的商代数

令 $\mathcal C$ 为满足下列条件的 $A$-模 $M$ 的全子范畴。
\[
 FM\text{ 无投射项},\qquad
 [\operatorname{top}FM]_{\mathrm c}=\sum_i [M:S_i]p_{X_i}.\tag{7}
\]
$\mathcal C$ 包含所有单模，并对有限直和、子模和商模封闭。事实上第一条等价于 $\operatorname{soc} B$ 杀掉 $FM$，因而在子商中保持。对于任意列 $0\to M'\to M\to M''\to0$，正合 $F$ 后取顶为右正合，故
\[
 [\operatorname{top}FM]_{\mathrm c}\le
 [\operatorname{top}FM']_{\mathrm c}+[\operatorname{top}FM'']_{\mathrm c}
 \le\sum_i[M:S_i]p_{X_i}.
\]
第二个不等式沿组成列归纳。若最外两端相等，中间各处必取等。于是 (7) 对子商成立，且 $\operatorname{top}F$ 在 $\mathcal C$ 中的短正合列上正合。

置 $I=\bigcap_{M\in\mathcal C}\operatorname{Ann}_A(M)$。由有限维性可取有限个模的直和 $M_0\in\mathcal C$ 实现此交。$H=A/I$ 作为左模嵌入有限份 $M_0$ 的直和，取 $M_0$ 的一组向量空间基并同时作用即可。因此 $H\in\mathcal C$，而每个有限维 $H$-模都是有限份 $H$ 的直和的商，故
\[
 \mathcal C=H\text{-mod}.
\]
这个结论没有要求 $\mathcal C$ 在 $A$-mod 中扩张封闭。$I\subseteq J_A$，所以 $H$ 有同一组单模。若需由给定双模计算 $H$，第一条可令 $\operatorname{soc}B$ 在 $F(A)$ 上左乘所得的向量的全部右投射坐标作用为零。第二条可对右 $A$-模 $F(A)/J_BF(A)$ 取投射覆盖，令覆盖核的全部右投射坐标作用为零。两者生成的双侧理想就是 $I$。这是因为覆盖张单模后在顶上给同构，张 $M$ 后达到最大维数恰当覆盖核张 $M$ 的像为零。

对任意 $H$-模 $M$，有
\[
 \begin{aligned}
 r_t(X_i,FM)&=\dim\operatorname{Hom}_H(S_i,M),\\
 k_{ts}(Z_i,FM)&=\dim\operatorname{Ext}^1_H(S_i,M).
 \end{aligned}\tag{8}
\]

**第一式。** $M$ 无投射项，否则 $FM$ 有非零投射项。故从 $S_i$ 到 $M$ 的非零箭均稳定非零。每支这样的箭都是单射，施 $F$ 再取顶仍单，因为该短正合列在 $\mathcal C$ 内。稳定等价给从 $S_i$ 到 $M$ 与从 $X_i$ 到 $FM$ 的稳定 Hom 同构。由此顶上作用的秩即为右边的普通 Hom 维数。

**第二式。** 正合函子 $F$ 诱导
\[
 \operatorname{Ext}^1_A(S_i,M)\simeq\operatorname{Ext}^1_B(X_i,FM),
\]
因为两端自入射，稳定范畴上 $F$ 给三角等价，连接箭与施 $F$ 相容。在左端来自 $\operatorname{Ext}^1_H$ 的子空间恰含中项 $N$ 被 $I$ 杀掉的那些类。扩张等价的箭自动为 $H$-线性。由 (7)，这恰要求右端列
\[
 0\to FM\to FN\to X_i\to0 \tag{9}
\]
的中项无投射项且取顶正合。

用 $f:Z_i\to FM$ 从覆盖列推出 (9)。中项为 $(FM\oplus P_{X_i})/\{(f(z),-z):z\in Z_i\}$。因 $\operatorname{soc} B$ 杀掉 $FM$，它在中项上的像恰为 $f(W_{X_i})$，故第一个条件等价于 $f$ 杀底。又 $Z_i\subseteq J_BP_{X_i}$，将中项模去根基可见取顶正合恰要求 $f(Z_i)\subseteq J_BFM$，即 $f$ 在顶上为零。两项条件都不受投射因子化影响。于是得到 (8)，同时验证了两个方向。

## 5. 逐个恢复和列的系数

令 $I_j$ 为 $S_j$ 在 **$H$-mod** 中的内射包，置 $c_{lj}=[I_j:S_l]$。由 (4)、(8) 得
\[
 A_{F I_j}(w_i)=p_{X_i}^{\mathsf t}[F I_j]_{\mathrm c}-\delta_{ji}.
\]
另一方面，由 (4)、(5) 得
\[
 (A_{X_l}+\Lambda_l)(w_i)=p_{X_i}^{\mathsf t}[X_l]_{\mathrm c}.
\]
因为 $[F I_j]_{\mathrm c}=\sum_l c_{lj}[X_l]_{\mathrm c}$，作差可知
\[
 \Theta_j=\sum_l c_{lj}(A_{X_l}+\Lambda_l)-A_{F I_j},
 \qquad \Theta_j(w_i)=\delta_{ji}. \tag{10}
\]
至此若 $v=\sum_i a_i v_{X_i}+\sum_i b_i Rv_{X_i}$，则 $\Psi(v)=a-b$。扣去 $\sum_i\Psi(v)_i v_{X_i}$ 后只余 $\sum_i b_i w_i$，施 $\Theta=(\Theta_j)_j$ 便得 $b$，最后取 $a=\Psi(v)+b$。全过程为整数线性运算，遂得 (1) 的整数左逆。

还可直接验证 $\Theta_j(v_{X_i})=0$。确实 $A_{F I_j}(v_{X_i})=q(X_i,F I_j)$ 由 (8) 第一式成立。由 $F\dashv G$，它等于 $GF I_j$ 的投射项中以 $S_i$ 为底的重数。若 $GF\simeq 1\oplus Q\otimes_A-$，则这些项正是 $Q\otimes_A I_j$，沿 $I_j$ 的组成列逐项相加即可，因为 $Q$ 为投射双模。故 $\Theta(v)=b$，$\Psi(v)+\Theta(v)=a$。

## 6. 另一种理解及计数缺口

在 (8) 中取 $M=S_j$ 可知 $U$ 正是 $H$ 的一次 Ext 矩阵。只在单模上检验得到 $I-U$，它若奇异就不能据此读出全部系数。改在 $H$ 的内射包上检验时，一次 Ext 全部消失，零次 Hom 给单位矩阵。这一步并未使用 $n=m$。

若 (1) 下半块出现的不同非单不可分解模共 $c$ 种，得到原代数上的
\[
 2n\le 2m+c .
\]
可以把 $c$ 换成该部分矩阵的秩。如果 $\Omega_D X_i,\Omega_D^2 X_i$ 全为半单，便有 $n\le m$。反向要对 $G T_v$ 另做一次。特别当 $J_B^3=0$ 时 $J_D^2=0$，上述半单条件自动成立。若还要从单边条件推出相等，需另证另一方向或使用额外定理。

这里消除了对辅助点和高次移位的依赖，保留了非单核坐标。整数左逆中的 $h(k,Y)$ 真正使用了不可分解模的类型。没有证明这些函数能在所需列空间上通过维数向量分解，也未得一般稳定 AR。合并 $X_i$ 和全部 $T_v$ 时 (5) 用到的稳定正交性通常失败，故与上一轮四列秩二的例子相容。
