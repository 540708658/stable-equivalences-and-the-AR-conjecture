# SMS方向研究记录（相关章节摘录）

以下保留原节号，范围为 §1、§4、§9。其余章节未收入本专题。

## 1. Loewy 长度至多二的 SMS 成员给出本原迷向子格

2026 年 11 月 27 日。设 \(k\) 代数闭，\(A\) 是有限维基本对称 \(k\)-代数，按块处理，略去局部块和半单块。以下用左模，\(R=\operatorname{rad}A\)。设 \(\mathcal S\) 是 \(\underline{\mathrm{mod}}\,A\) 中的 SMS，每项取不可分解非投射代表。任取顶点集 \(J\)，置
\[
\mathcal U_J=\{U\in\mathcal S:R^2U=0,\ \operatorname{supp}U\subseteq J\}.
\]
则 \(\lvert\mathcal U_J\rvert\leq\lvert J\rvert\)。更精确地，以 \(t_U,w_U\) 分别表示 \(\operatorname{top}U,RU\) 的重数向量。向量 \(d_U=(t_U,w_U)\) 在 \(\mathbb Z^J\oplus\mathbb Z^J\) 中生成秩为 \(\lvert\mathcal U_J\rvert\) 的本原迷向子格，其中
\[
\omega((t,w),(t',w'))=t^{\mathsf T}w'-{t'}^{\mathsf T}w.
\]
因此可从这些成员的普通组成因子中分别选出互异的标号。这一结论允许短成员与长成员共属一个 SMS。对 \(A\) 的根基幂次没有额外假设，也无须假定 SMS 来自张量等价。

### 分离箭图与辛形式

记 \(H\) 为 \(A/R^2\) 的分离箭图。每个普通顶点 \(i\) 给出 \(i^+,i^-\)，原箭图的一支箭 \(i\to j\) 给出 \(i^+\to j^-\)。对满足 \(R^2X=0\) 的模写 \(\sigma X=(\operatorname{top}X,RX)\)，箭映射由原作用诱导。若 \(X\) 不含普通单模直和项，则 \(\operatorname{soc}X=RX\)。这是因为一个不含于根基的简单子模会经顶投影分裂出去。选取各顶点处的向量空间补后可见，\(\operatorname{Hom}_A(X,Y)\to\operatorname{Hom}_{kH}(\sigma X,\sigma Y)\) 满射，核是 \(\operatorname{Hom}_{A/R}(\operatorname{top}X,RY)\)。反过来可把分离表示在每个 \(i\) 的两个空间作直和，使箭只从正层作用到负层，得到一个 \(A/R^2\)-模。这个构造是正合的。若负层由箭像张成、正层的出箭共同核为零，分离所得模便恢复原表示。这两个条件在分离表示的短正合列中由两端传给中项。

记 \(\mathcal P(X,Y)\) 为经 \(A\)-投射模分解的映射空间。对无投射项的 \(X\)，从 \(X\) 到任一不可分解投射模 \(P\) 的映射落入 \(RP\)，否则满射到 \(P\) 并分裂。因此对短模 \(X,Y\)，其中 \(X\) 无投射项，有 \(\mathcal P(X,Y)\subseteq\ker\sigma\)。对短的非单 SMS 成员 \(U,V\)，恒等在分离后非零，稳定 Hom 为 \(k\delta_{UV}\)。遂有
\[
\dim\operatorname{Hom}_{kH}(\sigma U,\sigma V)=\delta_{UV},
\qquad
\mathcal P(U,V)=\ker\sigma,\qquad
\dim\mathcal P(U,V)=t_U^{\mathsf T}w_V.
\tag{1}
\]

对称性给出 \(\dim\mathcal P(X,Y)=\dim\mathcal P(Y,X)\)。具体地，对称化迹的一对对偶基 \(a_\nu,b_\nu\) 给出相对迹 \(f\mapsto\sum_\nu a_\nu f b_\nu\)，其像为 \(\mathcal P(X,Y)\)。此像公式也可直接检查。迹映射的输出经 \(A\otimes_k X\) 分解；反之，若 \(X\to A\to Y\) 给为 \(x\mapsto h(x)y\)，取 \(f(x)=\lambda(h(x))y\)，其相对迹恰为所给复合。由 \(\sum a_\nu\otimes b_\nu=\sum b_\nu\otimes a_\nu\) 和通常线性迹的循环性，正反相对迹互为转置，故秩相同。代入 (1) 即得 \(\omega(d_U,d_V)=0\)。[Broué，Higman criterion revisited](https://webusers.imj-prg.fr/~michel.broue/Higman.pdf)

### SMS 的生成性排除分离箭图表示之间的一次扩张圈

先给出所用的幂零性。称稳定映射 \(f:X\to Y\) 有如下性质：对每个 \(S\in\mathcal S\)，复合 \(f\) 给出的 \(\underline{\operatorname{Hom}}(Y,S)\to\underline{\operatorname{Hom}}(X,S)\) 为零。这些映射形成一个幂零理想。事实上，每个普通单模可用有限层的 \(\operatorname{add}\mathcal S\) 扩张得到。取各单模所需层数的最大值 \(s\)。任一 \(A\)-模有至多 \(\operatorname{LL}(A)\) 层普通根基滤过，故它在稳定范畴中至多需要 \(N=s\operatorname{LL}(A)\) 层 \(\operatorname{add}\mathcal S\) 扩张。扩张层数可以相加，有限直和可以并入同一层。在三角 \(Z'\to Z\to S'\to\) 中若 \(S'\in\operatorname{add}\mathcal S\)，对任意终止于 \(Z\) 的映射再预合成一支上述映射，所得复合经 \(Z'\) 分解。按层数归纳，任意 \(N\) 支上述映射的复合为零。这是此处使用的 coghost 引理。[Dugas，§2](https://arxiv.org/pdf/1207.7338)；[Koenig–Liu，Definition 2.1 与 §5](https://arxiv.org/pdf/1009.1427)

假设一组短的非单成员的分离表示之间有有向 \(\operatorname{Ext}^1_{kH}\) 圈，允许自环。在 \(H\) 上沿圈倒序构造单射
\[
Z_1\hookrightarrow Z_2\hookrightarrow\cdots
\]
以及满射 \(Z_m\twoheadrightarrow\sigma U_{i_m}\)，使得对圈上每项 \(\sigma V\)，从 \(Z_m\) 到 \(\sigma V\) 的映射都经此满射分解。由 (1) 可从 \(Z_1=\sigma U_{i_1}\) 起步。选非零类 \(\xi\in\operatorname{Ext}^1_{kH}(\sigma U_{i_{m+1}},\sigma U_{i_m})\)。因 \(kH\) 遗传，\(\xi\) 可沿上述满射提升为以 \(Z_m\) 为子模的扩张，取中项为 \(Z_{m+1}\)。在对 \(\sigma U_{i_m}\) 的 Hom 长正合列中，原满射由连结映射送到 \(\xi\)，因而圈上各 \(\operatorname{Hom}_{kH}(Z_{m+1},\sigma V)\to\operatorname{Hom}_{kH}(Z_m,\sigma V)\) 都为零。新的末商满足同一归纳条件。

把该链在正负两层取直和得到短 \(A\)-模链 \(Y_m\hookrightarrow Y_{m+1}\)，其中 \(\sigma Y_m=Z_m\)，且 \(Y_m\) 由圈上的 \(U\) 作普通扩张得到。各 \(Y_m\) 都没有投射直和项。否则存在 Loewy 长度至多二的不可分解投射 \(Ae_i\)；在非半单对称块中，它的顶与简单 socle 同为 \(S_i\)，所以这样的投射只支撑在 \(i\)。对称性给出 \(\dim e_iAe_j=\dim e_jAe_i\)，故 \(i\) 构成局部块，已排除。

对圈上每项 \(V\) 还有 \(\mathcal P(Y_m,V)=\ker\sigma_{Y_m,V}\)。证明用 (1) 归纳。短正合列 \(0\to X'\to X\to X''\to0\) 中，每个经投射分解的 \(X'\to V\) 都可通过同一个投射延拓到 \(X\)，因为 \(A\)-投射也是内射。又有 \(\mathcal P(X'',V)\) 嵌入限制映射的核，故 \(\dim\mathcal P(X,V)\ge\dim\mathcal P(X',V)+\dim\mathcal P(X'',V)\)。在所构造的链上，\(\dim\ker\sigma_{X,V}=t_X^{\mathsf T}w_V\) 对短正合列可加。结合 \(\mathcal P\subseteq\ker\sigma\) 即得等号。因此，对圈上成员，每一支 \(Y_m\hookrightarrow Y_{m+1}\) 预合成都使到该成员的稳定 Hom 为零。对不在圈上的 SMS 成员，这些稳定 Hom 本来就为零，因为 \(Y_m\) 由圈上的成员滤过。于是链中每一支映射都属于上段的幂零理想。可是任意有限复合在分离表示上仍为非零单射，从而在 \(A\) 的稳定范畴中也非零，矛盾。

因此分离表示的一次扩张图无圈。按拓扑序排列这些表示，遗传 Euler 配对矩阵 \((\langle d_U,d_V\rangle_H)\) 是对角全为 \(1\) 的三角整矩阵。它给出这些列的线性无关性和本原性。具体地，若列矩阵为 \(D\)、Euler 矩阵为 \(E\)，则 \((D^{\mathsf T}ED)^{-1}D^{\mathsf T}E\) 是 \(D\) 的整左逆。结合前面的迷向性即得所需上界。

若 \(S_j\) 自身是所取 SMS 的一项，其他成员的顶、socle 都不含 \(S_j\)。到 \(S_j\) 的顶投影若经不可分解投射分解，则源模必须有投射直和项。来自 \(S_j\) 的 socle 嵌入若经投射分解，则某个从不可分解投射到目标的映射在其简单 socle 上非零，必为分裂单射。故对其他短成员，\(j\) 从两个向量中同时消失。给 \(S_j\) 配上 \((e_j,0)\) 就能把这些普通单模一起计入原来的迷向子格。最后对任意子族取其组成支撑之并，应用以上维数界及 Hall 定理，即得组成因子的互异匹配。

### 长成员在同一个辛格中满足的条件

取 \(J\) 为全部 \(n=\ell(A)\) 个顶点，记 \(W\) 为短成员生成的迷向子格，\(s=\operatorname{rank} W\)。对同一 SMS 中的每个长成员 \(V\)，令 \(v_V=(\dim\operatorname{top}V,\dim\operatorname{soc}V)\)，两处维数均取顶点重数向量。则 \(v_V\in W^\perp\)。

事实上，对不同成员 \(X,Y\)，所有 \(X\to Y\) 都经投射分解。这种映射的像落入 \(RY\)，且它在 \(\operatorname{soc}X\) 上为零。前一条由 \(X\) 无投射项得到，后一条由 \(Y\) 无投射项得到，因为从不可分解内射投射 \(P\) 到 \(Y\) 的映射必杀掉 \(\operatorname{soc}P\)。若 \(U\) 是非单的短成员，\(RU=\operatorname{soc}U\)。由此两个方向的普通 Hom 都可以直接计算：
\[
\dim\operatorname{Hom}_A(V,U)=t_V^{\mathsf T}w_U,\qquad
\dim\operatorname{Hom}_A(U,V)=t_U^{\mathsf T}\dim\operatorname{soc}V .
\]
两者又是正反投射因子空间的维数，因对称性相等。若 \(U=S_j\) 是普通单模，上一节已证 \(t_V\) 和 \(\dim\operatorname{soc}V\) 在 \(j\) 上都为零。故每个长成员都给出辛约化 \(W^\perp/W\) 中的一个整类。此格秩为 \(2(n-s)\)。

对两个不同的长成员 \(X,Y\)，令 \(c(X,Y)\) 为 \(\operatorname{Hom}_A(X,Y)\) 模掉经 \(\operatorname{top}X\) 映入 \(\operatorname{soc}Y\) 的子空间所得的维数。由同一相对迹等式，
\[
\omega(v_X,v_Y)=c(Y,X)-c(X,Y).
\]
这给出长成员之间辛正交的确切障碍。还可核实，直接取这些 \(v_V\) 无法保证线性无关。[主研究记录第 97 节](../稳定AR猜想-研究记录-2026-11-21.md) 的连通对称代数有一个实际的 \(\Omega^2\) 自等价。用该例的右模约定，任意给定的 \(t\ge3\) 个单模像都有三层，其顶同为 \(S_p\)、socle 同为 \(S_q\)。具体地，第 \(i\) 项由 \(r_i\) 生成，最下一层由 \(e_q^*\) 生成，中间层为 \(b_j^*\)（\(j\ne i\)）。作用 \(r_i a_j=r_i(u_j)b_j^*\) 与 \(b_j^* b_j=e_q^*\) 给出这三层。故这些成员在辛约化中的类也完全相同。要从 \(n-s\) 得到长成员数的上界，仍需保留中间层信息，或另用整体计数。

### 例子与到一般猜想的距离

取 \(Q\) 有两支箭 \(1\rightrightarrows2\)，再有一条链 \(2\to3\to\cdots\to t\)，\(t\ge3\)。令 \(A=T(kQ)\)。支撑在 \(1,2\) 上、顶与根基分别为 \(S_1,S_2\)、两支箭为 \(1,\lambda\) 而其余箭及平凡扩张对偶部分作用为零的模 \(X_\lambda\)，互为普通正交砖。它们在分离箭图上的非零坐标为 \(1^+,2^-\)，两点之间有两支箭。其 Euler 自配对为 \(1+1-2=0\)，故分离表示有一维自扩张。上述无圈结论排除每一个 \(X_\lambda\) 成为 \(A\) 的任一 SMS 的成员。链增长时 \(A\) 的 Loewy 长度无界。

若 \(F:\underline{\mathrm{mod}}\,B\to\underline{\mathrm{mod}}\,A\) 是 Morita 型稳定等价，且所有 \(F(S_b)\) 的无投射直和项代表满足 \(R^2F(S_b)=0\)，对全部顶点取 \(J\) 即得 \(\ell(B)\le\ell(A)\)。对逆向也有这个条件就得等号。此前对固定真实等价所得的遗传支撑商判据只用到给定张量函子。本节的辛形式与幂零性适用于任意 SMS，并且在全支撑上直接给出短成员总数上界。若 \(A/A(1-e_J)A\) 根平方为零，支撑在 \(J\) 的所有成员都自动满足条件。

一般情形还须控制 \(R^2U\ne0\) 的成员。取定向二圈 \(Q'\)，以 \(\mathfrak a\) 表示 \(kQ'\) 的箭理想，令 \(A'=kQ'/\mathfrak a^{2m+1}\)，其中 \(m\ge2\)。这个对称 Nakayama 代数的 \(\Omega\) 自等价把两个单模都送到 Loewy 长度 \(2m\) 的模。长成员完全可能占满给定等价的单模像。对长成员，映到投射再映出的复合可以在中间根基层非零，顶与根基不再给出上述分离表示。当前的上界未证明一般 AR 猜想。


## 4. 从完整 SMS 到有限长度心及其稳定像

2026 年 11 月 27 日。此次独立核查[主研究记录第 5 节](../稳定AR猜想-研究记录-2026-11-21.md)的前半段，以正合函子的稳定像本质满为终点。设 \(k\) 代数闭，\(A\) 是有限维自入射 \(k\)-代数，无半单直因子，考虑有限生成左模。设 \(\mathcal S=\{T_1,\ldots,T_r\}\) 是通常意义的完整 SMS，各项取无投射直和项的普通代表。以下证出一个有限长度 \(k\)-线性阿贝尔范畴 \(\mathcal H\) 及正合函子 \(G:\mathcal H\to\mathrm{mod}\,A\)。其简单对象 \(E_i\) 满足 \(G E_i\cong T_i\)，且 \(G\) 后接稳定投影所得的函子是满函子并且本质满。

所用的 SMS 假设是稳定正交性与有限扩张生成性。在代数闭域上，有限维除代数是 \(k\)，故 \(\underline{\operatorname{Hom}}_A(T_i,T_j)=k\delta_{ij}\)。若从 Koenig–Liu 的原定义起步，Proposition 2.7 给出 SMS 有限并包含所有 nodes。Corollary 2.8 对任一不可分解非投射 \(X\) 给出一个投射 \(P\)，使 \(X\oplus P\) 有因子在 \(\operatorname{add}\mathcal S\) 中的有限普通滤过。因此在稳定范畴中确有这里所用的扩张生成性。这一步允许无限表示型。[Koenig–Liu，Definition 2.1、Proposition 2.7、Corollary 2.8](https://arxiv.org/pdf/1009.1427)

### dg 代数、心与正合函子

取集中于非正次的有限生成投射分解 \(P_i^\bullet\to T_i\)，令 \(P^\bullet=\bigoplus_iP_i^\bullet\)。记 \(D=\operatorname{End}_A^\bullet(P^\bullet)\)，取通常的 Hom 复形，次数 \(m\) 包含各次数分量的直积，微分为 \(d(f)=d_Pf-(-1)^m f d_P\)。链投影 \(e_i\) 张成 \(D^0\) 中的子代数 \(R_0=\bigoplus_i k e_i\)。取 \(R_0\)-双模分解 \(D^1=d(D^0)\oplus C\)，可以逐个 \((e_j,e_i)\) 分量选补空间。令
\[
 D_+^m=
 \begin{cases}
 0&m<0,\\
 R_0&m=0,\\
 C&m=1,\\
 D^m&m\ge2 .
 \end{cases}
\]
这是含单位的子 dg 代数。零次的微分为零，零次乘法保持 \(C\)，正次数相乘落在未改变的次数。一次循环有分解 \(Z^1D=d(D^0)\oplus(C\cap Z^1D)\)，且 \(dC=d(D^1)\)。所以 \(H^0(D_+)=R_0\)，包含映射在每一正次都给出同构。补空间的选取只用于得到一个这样的模型。

令 \(E_i=e_iD_+\) 为右 dg 模。它是自由右 dg 模 \(D_+\) 的直和项，故
\[
\operatorname{Hom}_{D(D_+)}(E_i,E_j[q])=H^q(e_jD_+e_i).
\]
特别地，负次为零，零次为 \(k\delta_{ij}\)。先取由 \(E_i\) 在 \(D(D_+)\) 中三角生成的全子范畴 \(\mathcal T\)。这样满足 Rickard–Rouquier §3.2 的 Hypothesis 1，包括其中的三角生成条件。其 Proposition 3.4 给出有界 \(t\)-结构，Proposition 3.5 后的说明给出有限长度心 \(\mathcal H\)，简单对象恰为 \(E_i\)。具有有界 \(t\)-结构的三角范畴幂等完备，因此 \(\mathcal T=\operatorname{thick}(E_1,\ldots,E_r)=\operatorname{per}D_+\)。这里可用 Le–Chen 的 Karoubi 完备性定理。这一步避免把三角生成与厚生成直接等同。[Rickard–Rouquier，§3.2.1，Propositions 3.4–3.5](https://www.math.ucla.edu/~rouquier/papers/stable.pdf)；[Le–Chen，Karoubianness of a triangulated category](https://www.sciencedirect.com/science/article/pii/S0021869306008076)

由评价作用，\(P^\bullet\) 是左 \(D_+\)-模，这个作用与原有左 \(A\)-作用交换。三角函子
\[
L=(-)\otimes^{\mathbf L}_{D_+}P^\bullet
\]
将 \(E_i\) 送到 \(e_iP^\bullet=P_i^\bullet\simeq T_i[0]\)。因 \(T_i[0]\) 在 \(D^b(\mathrm{mod}\,A)\) 中，有限三角构造给出 \(L:\mathcal T\to D^b(\mathrm{mod}\,A)\)，即使 \(P_i^\bullet\) 在负方向无界也成立。在 \(\mathcal H\) 内按组成长度归纳：短正合列给出三角，若两端经 \(L\) 后只在次数零有上同调，长正合列说明中项亦然，且零次上同调构成短正合列。因此 \(G=H_A^0 L|_{\mathcal H}\) 正合，并有函子性的 \(L(U)\cong G(U)[0]\)。

### 比较映射和两个变量的长度归纳

记 \(\pi U=\underline{G(U)}\)，稳定悬移取 \([1]=\Omega_A^{-1}\)。将 \(L\) 后接奇异范畴的商函子 \(D^b(\mathrm{mod}\,A)\to D^b(\mathrm{mod}\,A)/K^b(\mathrm{proj}\,A)\)，再用自入射情形中茎复形给出的稳定范畴三角等价的准逆，得到三角函子 \(\Phi:\mathcal T\to\underline{\mathrm{mod}}\,A\)。它在心上自然同构于 \(\pi\)。所以对任意整数 \(q\) 有一个双函子自然的比较
\[
c^q_{U,V}: A^q(U,V):=\operatorname{Hom}_{\mathcal T}(U,V[q])
\longrightarrow B^q(U,V):=\underline{\operatorname{Hom}}_A(\pi U,(\pi V)[q]).
\]
这里 \(\underline{\operatorname{Hom}}_A\) 表示稳定范畴的 Hom。这些比较同时与两个变量的三角长正合列及其连结映射相容。[Rickard，Derived categories and stable equivalence](https://doi.org/10.1016/0022-4049(89)90081-9)

先对 \(E_i,E_j\) 计算。上有界的投射复形 \(P_i^\bullet\) 是 \(K\)-投射，故 \(H^q(e_jDe_i)=\operatorname{Hom}_{D^b(A)}(T_i,T_j[q])\)。在 \(q\ge1\) 时，\(c^q_{E_i,E_j}\) 是以下三步复合：
\[
H^q(e_jD_+e_i)\ \xrightarrow{\ \sim\ }\ H^q(e_jDe_i)
\ \cong\ \operatorname{Ext}^q_A(T_i,T_j)
\ \xrightarrow{\ \sim\ }\ \underline{\operatorname{Hom}}_A(T_i,\Omega^{-q}T_j).
\]
第一支箭就是包含。具体地，右 dg 模之间的映射由 \(e_i\) 的像决定，张量评价把代表循环送到相应的 \(P_i^\bullet\to P_j^\bullet[q]\)。末箭由自入射性及维数移位给出。对 \(q=1\)，可取 \(0\to T_j\to I_j\to\Omega^{-1}T_j\to0\)，其中 \(I_j\) 既内射又投射，所得到的商正是稳定 Hom。进而迭代即可。零次比较把 \(e_i\) 送到 \(T_i\) 的稳定恒等，由稳定正交性也是同构。

对一般 \(U,V\)，所要保持的性质为 \(c^0\) 满、对所有 \(q\ge1\) 有 \(c^q\) 同构。先固定 \(U=E_i\)，对 \(V\) 的长度归纳。对 \(0\to V'\to V\to V''\to0\) 使用
\[
A^{q-1}(U,V'')\longrightarrow A^q(U,V')\longrightarrow
A^q(U,V)\longrightarrow A^q(U,V'')\longrightarrow A^{q+1}(U,V'),
\]
以及将 \(A^\bullet\) 换成 \(B^\bullet\) 的长正合列。然后固定任意 \(V\)，对 \(U\) 的长度归纳。对 \(0\to U'\to U\to U''\to0\) 使用
\[
A^{q-1}(U',V)\longrightarrow A^q(U'',V)\longrightarrow
A^q(U,V)\longrightarrow A^q(U',V)\longrightarrow A^{q+1}(U'',V),
\]
以及相应的 \(B^\bullet\) 行。两处都是把中项拆成更短的两个端项，第二次归纳的简单源初值已由第一次归纳给出。

具体地，把每一行的五项顺次记为 \(K^{q-1}\to H^q\to M^q\to K^q\to H^{q+1}\)，上下行同样记号并用竖箭比较。

- **中间竖箭的满性，\(q\ge0\)。** 给定下行 \(M^q\) 的元素，将其像提升到上行 \(K^q\)。该提升在上行 \(H^{q+1}\) 的边界为零，因为下行边界为零且这里的 \(H^{q+1}\) 竖箭单。故它来自上行 \(M^q\)。与原元素的差来自下行 \(H^q\)，再用 \(H^q\) 竖箭的满性修正即可。
- **中间竖箭的单性，\(q\ge1\)。** 上行 \(M^q\) 中一个映到零的元素，在上行 \(K^q\) 中的像为零，因为 \(K^q\) 竖箭单。把它写成上行 \(H^q\) 中某元素的像。该元素映到下行后属于从 \(K^{q-1}\) 过来的边界。用 \(K^{q-1}\) 竖箭的满性提升该原像并减去其边界，再用 \(H^q\) 竖箭的单性，即知原来的 \(M^q\) 元素为零。

特别在 \(q=1\)，最后一步只用 \(K^0\) 的满性。在 \(q=0\)，满性证明只用 \(H^0,K^0\) 满及 \(H^1\) 单。两个归纳都不需要负次比较，亦未使用一般对象的零次比较单射。

### 扩张、直和项与本质满性

心的短正合列与其所在三角范畴中的一次连结态射给出自然同构 \(\operatorname{Ext}^1_{\mathcal H}(U,V)\cong\operatorname{Hom}_{\mathcal T}(U,V[1])\)。给定稳定三角 \(\pi V\to Z\to\pi U\xrightarrow{\delta}(\pi V)[1]\)，由 \(c^1\) 的满性提升 \(\delta\)，得心中的短正合列 \(0\to V\to H\to U\to0\)。取其像，并将两个三角旋转至以 \(\delta\) 开头，可知 \(Z\cong\pi H\)。故稳定本质像对扩张封闭。

心中每个对象是有限个不可分解对象的直和。不可分解对象 \(H\) 的自同态环由有限长度范畴的 Fitting 引理为局部环。满射 \(c^0_{H,H}\) 是保单位环同态，故 \(\pi H\) 为零或其自同态环仍局部。目标稳定范畴是 Krull–Schmidt 范畴。将心对象分解后，任何稳定直和项同构于所得非零像中的一个子直和，按重数取回相应的心对象即可。此处不要求一个任取的幂等元的原像也幂等。

稳定本质像包含全部 \(T_i\)，又对有限直和、扩张及直和项封闭，故由 SMS 的生成性等于 \(\underline{\mathrm{mod}}\,A\)。也可直接对 Koenig–Liu Corollary 2.8 中的滤过逐层提升，最后 \(X\oplus P\cong X\) 在稳定范畴中成立。故主记录第 5 节截至 \(\pi\) 本质满的推导成立。这里 \(q\ge2\) 的左端一直是 \(\operatorname{Hom}_{\mathcal T}(U,V[q])\)，不需要把它认作心自身的高次 Yoneda 扩张。本次结论本身尚未把 \(\mathcal H\) 表为某个自入射代数的模范畴，也未将 \(G\) 判为 Morita 型稳定等价。


## 9. Tame 自入射代数有非零次齐次 Frobenius 泛函时的单模数与 Nakayama 置换

**命题。** 设 \(k\) 代数闭，\(A,B\) 为有限维基本自入射代数，删去半单直因子，给定 Morita 型稳定等价。若 \(A\) 是 tame，且有一个整数分次和一个集中于非零次数的齐次 Frobenius 泛函，则 \(A,B\) 的 Nakayama 置换有相同的循环型。特别地，两端的非投射单模数相等。可以逐个连通块应用此命题，每块的次数可以不同。没有关于 Loewy 长度、分次的正性、Nakayama 自同构的阶或基域特征的附加条件。

用 \(P_i=e_iC\) 记右投射模，\(\pi(i)\) 由 \(\operatorname{soc}P_i\cong S_{\pi(i)}\) 确定。投射模上的 Nakayama 函子 \(N\) 给出逆置换，二者的不动子空间相同。本节先证 Cartan 型在该子空间半正定，再用分次将两个不动子空间嵌入一个正负惯性指数相等的实空间。改变有限分次覆盖的层数即可分开各个循环长度。

### Tame 性给出的非负 Euler 型

设 \(C\) 为自入射代数，满足对每个整投射类 \(x\) 均有 \(E(x,x)=0\)。这对每个 tame 代数成立，包含有限表示型。取 \(x=[P^+]-[P^-]\)，两项无公共不可分解直和项。对 \(f:P^-\to P^+\) 写 \(T_f\) 为相应两项复形。上述等式表示，在呈示空间 \(\operatorname{Hom}(P^-,P^+)^2\) 内，对一般的 \((f,h)\) 有 \(\operatorname{Hom}_{K^b}(T_f,T_h[1])=0\)。这里的两个呈示可分别选取。[Plamondon–Yurikusa，Theorem 3.8](https://arxiv.org/pdf/2007.04215)；[Asai–Iyama，Proposition 6.5(b)](https://arxiv.org/pdf/2112.14908)

若 \(Nx=x\)，则 \(NP^\pm\cong P^\pm\)。固定这两个同构，\((f,h)\mapsto(h,Nf)\) 是上述仿射空间的自同构。两个稠密开集相交，故可同时令
\[
 \operatorname{Hom}_{K^b}(T_f,T_h[1])=0,\qquad
 \operatorname{Hom}_{K^b}(T_h,NT_f[1])=0.
\]
第二个空间是 \(\operatorname{Hom}_{K^b}(T_f,T_h[-1])\) 的对偶。两项复形之间在其余非零次数的 Hom 均为零，得
\[
 x^{\mathsf T} C_C x=\chi(T_f,T_h)
       =\dim_k\operatorname{Hom}_{K^b}(T_f,T_h)\ \ge0 .
\]
不动子空间由各轨道的整向量和张成，结论按有理缩放与连续性推广到实数。Cartan 矩阵和其转置在该空间给出相同的对称型，这也直接来自投射模的 Nakayama 对偶。这个引理本身不需要分次。

### 将两端置于相同的 Frobenius 次数

设 \(A\) 的泛函集中在次数 \(g\ne0\)，反转分次后可取 \(g>0\)。按块选取约化的等价双模。Rouquier 的 Théorème 6.1 给 \(B\) 和等价双模相容的整数分次。两端的分次稳定范畴等价，且与内部平移交换。分次根基商是集中在零次的 \(k^n\)，因为分次的乘法群作用逐点固定其有限个本原幂等元。顶点取在零次。[Rouquier，Théorème 6.1](https://arxiv.org/pdf/1008.1971)

把 \(B\) 的 \(P_i\) 的 socle 次数记为 \(d_i\)，约定 \(\langle a\rangle\) 使支撑增加 \(a\)。分次 Nakayama 函子送 \(S_{\pi i}\) 到 \(S_i\langle-d_i\rangle\)。稳定范畴的 Serre 函子是 \(\Omega N\)，故分次三角等价交换两端的 \(N\)。在 \(B\) 的一条长度 \(h\) 的轨道上，迭代 \(N^h\) 把单模平移 \(-\sum d_i\)。在 \(A\) 端，\(N^h\) 是保次数的自同构扭曲复合平移 \(-hg\)。单模像去掉投射项的分次代表有有限非空支撑，稳定同构的这种代表实际同构，比较最低次数即得 \(\sum d_i=hg\)。因此可逐轨道取整数 \(c_i\) 满足 \(c_{\pi i}-c_i=d_i-g\)。在 \(e_i B e_j\) 上把次数加上 \(c_i-c_j\)，每个投射的 socle 遂均在次数 \(g\)。相容地移动双模的顶点分量即可保留原张量函子。这时在次数 \(g\) 上取对每个本原 socle 都非零的泛函，向其余次数延为零，即为 Frobenius 泛函。事实上每个非零右理想含简单子模，而正则右模的 socle 是两两非同构单模各一份。

对任意分次代数 \(C\) 及 \(q\ge1\)，其 \(q\) 层覆盖的 \((r,s)\) 项为 \(\bigoplus_{d\equiv s-r\bmod q} C_d\)，乘法为矩阵乘法。分次双模逐块作同一构造，与张量交换：齐次 \(x\otimes y\) 在 \((r,u)\) 项的中间层唯一为 \(s=r+\deg x\bmod q\)，平衡关系恰在该中间层成立。次数 \(d\) 的投射双模生成元在覆盖上分成按 \(r\) 编号的投射生成元，其两个标号所在层为 \(r,r+d\)。从而分次 Morita 型等价也提升为覆盖间的 Morita 型等价。这里可用分次伴随的单位及余单位选取正则双模的零次直和项。具体地，取实现双模及其带 Hom 分次的右伴随。普通双伴随及 Morita 型分解使单位、余单位在稳定模范畴为同构。投影到正则双模分量所得中心元在各非半单连通块上均为单位，否则在非投射普通单模上将诱导零态射。故单位为分裂单射、余单位为分裂满射，余核、核为投射双模。它们作为分次模也投射，可将普通分裂映射取零次分量。有限覆盖按层分解此投射误差，无需群平均。[Dugas–Martínez-Villa，Corollary 3.1](https://web.math.ucsb.edu/~asdugas/Research/MoritaSE.pdf)

先取 \(q=g\)，层标用 \(0,\dots,q-1\)。对 \((r,s)\) 项原次数 \(d\) 赋新次数 \((r+d-s)/q\)，这是乘法可加的整数。对角项上原泛函之和给出次数一的 Frobenius 泛函，因为原次数 \(d\) 与 \(g-d\) 的互补矩阵位置相反。每个原顶点有 \(q\) 个提升，其投射的 socle 仍在同一层，所以原来每一条 Nakayama 轨道都恰好重复 \(q\) 次。每个覆盖的半单商为原半单商的 \(q\) 份直积，且没有新投射单模。由 Krause 的稳定等价不变性，原 \(B\) 也 tame。有限分次覆盖是平衡的 Galois 覆盖，故两端的覆盖仍 tame，用到的方向是从底代数到覆盖。这也适用于下面第二次覆盖。[Krause](https://ems.press/journals/cmh/articles/193)；[de la Peña–Redondo，Theorem 0.2(b)](https://arxiv.org/pdf/0803.4442)

### 在 Nakayama 不动子空间比较签名

先考虑任意一对具有相容 Morita 型稳定等价、两端均有次数一齐次 Frobenius 泛函的代数 \(R,S\)。令 \(F:\mathrm{mod}\,S\to\mathrm{mod}\,R\) 为张量函子，取 \(T=(P_i^R,F(S_j^S))\)，用相容的分次提升，记 \(\mathcal P_R\) 为经投射分解的态射。与《三维砖与正交约化》§§170–171 相同，取
\[
 H(z)_{ij}=\sum_d\dim_k\mathcal P_R(T_i,T_j)_d\,z^d .
\]
令 \(P\) 为保次数的 Nakayama 扭曲在各标号上的置换。这是投射或简单模上普通 Nakayama 函子的置换，用 socle 置换的逆同样得到以下不动空间。该保次数扭曲置换所取的 \(F(S_j^S)\) 且不带额外次数平移。可由两端迹次数同为一及 Nakayama 交换同构验证。具体地，约化等价双模与其两端同时施 Nakayama 扭曲的双模普通同构，且分次支撑相同。将同构及逆分成齐次分量，由局部端环至少有一项是齐次同构，有限支撑使其次数为零。有限覆盖上的这一同构也可直接逐层传递，在两端同时施加相应层平移。[Dugas–Martínez-Villa，Lemma 3.3](https://web.math.ucsb.edu/~asdugas/Research/MoritaSE.pdf)；[项目的分次矩阵](三维砖与正交约化-研究记录.md)

投射盖 \(P_X\to X\) 与内射包络 \(X\to I_X\) 给出的 \(\operatorname{Hom}(I_X,Y)\to\operatorname{Hom}(P_X,Y)\) 的秩即为 \(\dim\mathcal P(X,Y)\)。对这个线性映射逐次数作投射 Nakayama 对偶，得到
\[
 H(z^{-1})^{\mathsf T}=z^{-1} H(z)P,\qquad H(z)P=PH(z).
\]
再核查这里所需的可逆性及逆矩阵的投射块。以 \(w(Y)\) 记由 \(T_i\) 到 \(Y\) 的投射分解 Hom 的 Hilbert 列。若 \(G\) 为 \(F\) 的分次右伴随，写 \(GF=\operatorname{Id}\oplus Q\)，其中 \(Q\) 由分次投射双模实现。伴随和稳定全忠实性逐次给出
\[
 \dim\mathcal P_R(FS_i,FY)_d
 =\dim\mathcal P_S(S_i,Y)_d+\dim\operatorname{Hom}_S(S_i,QY)_d .
\]
后一项在分次短正合列上可加，因为 \(Q\) 将其送到投射模间的分裂列。\(w(FY)\) 的上部是分次组成重数，同样可加。故 \(w(FY)\) 减去各分次组成因子的 \(w(FS_i\langle a\rangle)\) 的和，恰为下部的 \(\mathcal P_S(S_i,Y)\) Hilbert 列。这里所有单模均非投射。令 \(Y=P_j^S\)，这个差为下部的 \(z e_{\pi_S j}\)，从而
\[
 H(z)\begin{pmatrix} L(z)\\-C_S(z)\end{pmatrix}
     =\begin{pmatrix}0\\z\Pi_S\end{pmatrix}.
\]
其中 \(L(z)\) 记录 \(F(P_j^S)\) 的分次投射重数，\(C_S(z)\) 按列记录 \(P_j^S\) 的分次组成重数，\(\Pi_S e_j=e_{\pi_S j}\)。此式给出全部下部标准基在 Laurent 列模中。对 \(Y=G(S_i^R)\) 用同一组成列恒等式，而 \(FG(S_i^R)\) 是 \(S_i^R\) 与分次投射项的直和，得 \(w(S_i^R)\) 也在列模中。扣去下部后得全部上部标准基。因此 \(H(z)\) 在 \(\mathbb Z[z,z^{-1}]\) 上可逆。

令 \(V=V_R\oplus V_S\) 为实坐标空间中 \(P\) 的不动子空间，以通常点积限制其上。\(V_R,V_S\) 的维数分别是两端的 Nakayama 轨道数。\(H(z)\) 及其逆保持 \(V\) 的复化。于是
\[
 e^{-i\theta/2}H(e^{i\theta})\big|_{V_\mathbb C},\qquad 0\le\theta\le2\pi,
\]
是非退化 Hermitian 矩阵族，从 \(H(1)|_V\) 接到它的负。故实对称型 \(H(1)|_V\) 的惯性指数为 \((s,s)\)。其在 \(V_R\) 上的限制为 \(C_R\) 的不动限制型。其正交补为 \(H(1)^{-1}(0,V_S)\)。在这组参数下，正交补的型为 \(-C_S|_{V_S}\)，因为上面的列等式在 \(z=1\) 给出逆矩阵右下块 \(-C_S\Pi_S^{-1}\)，而 \(\Pi_S\) 在 \(V_S\) 上为恒等。所用的是继承的实点积，也可用归一化轨道和为正交基。

只要这两个 Cartan 不动限制型均半正定，\(V_R\) 是非负子空间，\(H(1)^{-1}(0,V_S)\) 是非正子空间，它们的维数分别至多 \(s\)。两维数之和为 \(2s\)，故两者均为 \(s\)。允许 Cartan 奇异。由第一段的 Euler 引理可知，特别是当两端均 tame 时，两端的 Nakayama 轨道数相同。

### 有限多个覆盖分开全部轨道长度

对已经归一化为次数一的两端，任取正整数 \(m\)，再作一次 \(m\) 层覆盖。此处**保留原整数次数**。对某齐次元所在的各矩阵位置 \((r,r+1)\) 的次数一部分取原泛函并求和，得到次数一的完美 Frobenius 泛函。原次数 \(d\) 的 \((r,s)\) 项与原次数 \(1-d\) 的 \((s,r+1)\) 项完美配对。新投射的 socle 置换是
\[
 (r,i)\longmapsto (r+1,\pi(i)).
\]
因此每条原来长度 \(e\) 的轨道现在给出 \(\gcd(m,e)\) 条轨道。两端覆盖仍是 tame 自入射代数，前段签名论证给出
\[
 \sum_e\gcd(m,e)a_e(R)=\sum_e\gcd(m,e)a_e(S)
 \qquad(m\ge1),
\]
其中 \(a_e\) 表示长度恰为 \(e\) 的轨道数。取两端轨道长度的任一公倍数 \(D\)，只用 \(m\mid D\) 即足够。因为 \(\gcd(m,e)=\sum_{d\mid m,\,d\mid e}\varphi(d)\)，先按整除序恢复 \(\sum_{d\mid e}a_e\)，再按 \(e\) 从大到小相减，就恢复全部 \(a_e\)。若只求单模数，直接取 \(m=D\)，等式本身就是 \(\sum_e e a_e\) 在两端相等。第一次覆盖将每种轨道重复 \(g\) 份，故原两端的轨道个数也逐长度相等。这里所有签名均在实数上计算，所有覆盖由矩阵位置给出，包括特征整除层数的情形。

**适用边界。** 当不存在已知非零次数的齐次 Frobenius 泛函时，矩阵路径未必以相反的型为终点。对 wild 代数，其有限覆盖也未必满足所用的 \(E(x,x)=0\)。后一个假设实际只需在用于计数的有限覆盖及其 Nakayama 不动整格上核验。以上证明只用 Morita 型张量双模的分次提升和生成实际模的简单组成列，没有用完整 SMS 的项目内实现定理。

对上述任一层数 \(m\)，即使没有 tame 假设，两端不动 Cartan 型也有相同的签名和零指数。事实上在 \(H(1)|_V\) 中，子空间 \(V_R\) 与其正交补有相同的根基，即两者的交。分出该根基及其对偶构成的双曲空间，再用总签名为零便得到签名相等。因此有精确公式
\[
 \dim V_R-\dim V_S
   =2\bigl(n_-(C_R|_{V_R})-n_-(C_S|_{V_S})\bigr),
\]
其中 \(n_-\) 为负惯性指数。取 \(m\) 为归一化后两端全部轨道长度的公倍数，则左边为原单模数差的 \(g\) 倍。只要 \(R\) 端在这一次覆盖的不动空间上半正定，就给出 \(\ell(A)\le\ell(B)\)。右端覆盖也半正定才从这一论证得到等号。依本项目 §4 及《张量积方向研究记录》§10 的完整 SMS 实现定理，若 \(A\) 满足本节的 tame 和非零次假设，则 \(A\) 上的每个完整 SMS 均恰有 \(\ell(A)\) 项；此推论另外使用了项目内的实现定理。[实现定理的后半段](张量积方向研究记录.md)

上述单侧判据可完全在给定的一端计算。令 \(R\) 为 \(A\) 的第一次覆盖，泛函次数为一，置
\[
 D(R)_{ij}=\sum_d\dim_k e_iR_d\nu_R^d(e_j).
\]
取 \(m\) 为两端置换阶的公倍数。在第二次覆盖的不动格中，每个向量恰可写为 \(w_{r,i}=x_{\pi^{-r}i}\)。令 \(c^d_{ij}=\dim e_iR_de_j\)，则同时移两个顶点标号保持该维数。利用 \(\nu_R(e_j)\) 与 \(e_{\pi j}\) 在零次子代数中共轭，得到
\[
 w^{\mathsf T}C_{\mathrm{cover}}w
 =\sum_{r,d,i,j} x_{\pi^{-r}i}x_{\pi^{-(r+d)}j}\,c^d_{ij}
 =m\,x^{\mathsf T}D(R)x .
\]
该矩阵对称，亦可由次数 \(d,1-d\) 的 Frobenius 配对得到。于是对归一化后的两端 \(R,S\) 有
\[
 |g|\bigl(\ell(A)-\ell(B)\bigr)=2\bigl(n_-(D(R))-n_-(D(S))\bigr).
\]
特别地，\(D(R)\) 半正定给出每个伙伴的 \(\ell(B)\ge\ell(A)\)。实际核查 \(A\) 的这个充分条件只用其原分次，无须先给出伙伴或选择层数 \(m\)。

例如取 \(C\) 的顶点为 \(1,\ldots,n\)，\(n\ge3\)。从 \(1\) 向 \(2\) 取三箭，其余相邻顶点从小到大各取一箭。各点加一环 \(t_i\)，规定 \(t_i^4=0\)，以及含非环箭的所有长度二路径为零。令 \(A=C\ltimes(DC)_\sigma\)，其中 \(\sigma\) 将 \(t_1\) 乘一个非零且异于一的标量，其余箭固定。此 \(A\) 有投到三箭 Kronecker 代数的满射，故为 wild。它连通、\(J(A)^3\ne0\)，且 \(\sigma\) 改变中心元 \(t_1\)，所以 \(A\) 非对称。标准分次已有 \(g=1\)。按下一节的显式扭乘，\(D(A)\) 即 \(T(C)\) 的 Cartan 矩阵（按右模约定可取转置）。对角为八，异点角为所列边的重数，各行严格对角占优，故正定。因而任一与此 \(A\) Morita 型稳定等价的自入射代数都有至少 \(n\) 个非投射单模。这是单侧结论，未计算伙伴的负惯性指数。

