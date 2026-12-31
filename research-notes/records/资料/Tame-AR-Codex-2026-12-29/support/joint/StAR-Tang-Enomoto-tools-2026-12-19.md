# 从 Tang、Enomoto 的预印本到两个稳定 AR 项目的可检验问题

2026 年 12 月 19 日 · 供复核

这里的稳定 AR 猜想问稳定等价是否保持非投射单模的同构类数。Enomoto 的两篇新稿讨论自扩张消失的同调 AR 猜想。以下标为“推论”或“引理”的计算由我为这两个项目整理，不归于原作者，也没有证明单模等数。

## 1　项目 1 可以先检查删点后的额外同调

**原稿中的工具。** Enomoto 在 [代数球面与道路纤维化稿的原文](https://hexagonmath.org/2612.03868v1)（[TeX 源码](https://hexagonmath.org/src/2612.03868v1/files)，第 6、7 节）中给代数 $\Gamma$ 添一个点 $e$。所得 $\Lambda$ 满足
$$
 e\Lambda e=k,\qquad \Lambda/\Lambda e\Lambda=\Gamma,\qquad
 \ker(\Lambda e\otimes_k e\Lambda\xrightarrow{\mu}\Lambda)
 \cong {}_\Gamma\Gamma_\Gamma .
$$
这里 $\mu(x\otimes y)=xy$。引理 7.1 算出每个正偶次的 $\operatorname{Tor}^\Lambda_{2r}(\Gamma,\Gamma)$ 都同构于 $\Gamma$。即使第 7 节的微分能消去特定模的高次自扩张，只要 $\Gamma\ne0$，所得 $\Lambda$ 的整体维数就无穷。

**可直接应用的推论。** 设 $\Lambda$ 是域 $k$ 上有限维分裂基本代数，$e$ 是一组本原正交幂等元中非空真子集之和，$C=e\Lambda e$，$\Gamma=\Lambda/\Lambda e\Lambda$。先看最常见的情形
$$
 (\Lambda e)_C\ \text{投射},\qquad
 K=\ker(\Lambda e\otimes_C e\Lambda\xrightarrow{\mu}\Lambda),\qquad
 K_\Gamma\ \text{投射}.
$$
乘法在左乘 $e$ 或右乘 $e$ 后成为同构，故 $K$ 是 $\Gamma$ 双模。此时
$$
 \operatorname{Tor}^\Lambda_{2r+1}(\Gamma,\Gamma)=0,\quad
 \operatorname{Tor}^\Lambda_{2r}(\Gamma,\Gamma)\cong K^{\otimes_\Gamma r}
 \quad (r\ge0),\qquad K^{\otimes_\Gamma 0}=\Gamma .
$$
$\Lambda$ 有限整体维数当且仅当 $C,\Gamma$ 都有有限整体维数且存在 $t\ge1$ 使 $K^{\otimes_\Gamma t}=0$。成立时
$$
 \boxed{\det C_\Lambda=\det C_C\det C_\Gamma.}
$$
这里 $C_R=(\dim_k e_i R e_j)_{ij}$ 是代数 $R$ 的 Cartan 矩阵。若两端行列式为 $+1$，这个构造无法产生第一个负号。交换左右的版本可直接用对立代数。

### 1.1　推广到单个额外同调次数，并证明推论

采用上链复形，移位约定 $H^i(W[d])=H^{i+d}(W)$。令
$$
 E=\operatorname{Cone}\bigl(\Lambda e\otimes_C^{\mathbf L}e\Lambda
       \xrightarrow{\mu}\Lambda\bigr).
$$
假设 $p=\operatorname{pd}(\Lambda e)_C<\infty$。除 $H^0(E)=\Gamma$ 外，允许 $E$ 仅在 $-d$ 次有非零同调，其中 $d\ge1$。记 $K=H^{-d}(E)$，仍要求 $K_\Gamma$ 投射。因为 $eE$ 和 $Ee$ 都无同调，$K$ 上的两侧作用都通过 $\Gamma$。若 $(\Lambda e)_C$ 投射，便可取 $d=1$，$K$ 正是上面的乘法核。

在这些假设下，前述整体维数判据与行列式公式仍成立。商代数的 Tor 第 $r$ 个可能非零的正次数从 $2r$ 改为 $(d+1)r$。

**第一步，计算 Tor。** 对任意左 $\Gamma$ 模 $X$，因 $eX=0$ 且 $e\Lambda$ 在右侧投射，有 $E\otimes_\Lambda^{\mathbf L}X\simeq X$。给截断三角
$$
 K[d]\longrightarrow E\longrightarrow\Gamma\longrightarrow K[d+1]
$$
在右边导出张量 $X$。取同调得 $1\le j\le d$ 时 $\operatorname{Tor}_j^\Lambda(\Gamma,X)=0$，而 $j\ge d+1$ 时
$$
 \operatorname{Tor}_j^\Lambda(\Gamma,X)
 \cong \operatorname{Tor}_{j-d-1}^\Lambda(K,X)
 \cong K\otimes_\Gamma\operatorname{Tor}_{j-d-1}^\Lambda(\Gamma,X).
$$
末个同构可先取 $X$ 的左 $\Lambda$ 投射分解，再用 $K_\Gamma$ 投射使 $K\otimes_\Gamma-$ 与取同调交换。递推得到
$$
 \operatorname{Tor}_{(d+1)r}^\Lambda(\Gamma,X)
 \cong K^{\otimes_\Gamma r}\otimes_\Gamma X\quad (r\ge0),
$$
其余次数为零。取 $X=\Gamma$ 得所需双模公式。

**第二步，从 $\Lambda$ 有限整体维数推出三个必要条件。** 取 $X=\Gamma$，高次 Tor 消失，故 $K$ 的某个张量幂为零。任取有限维右 $C$ 模 $V$，把 $V\otimes_C e\Lambda$ 的有限右 $\Lambda$ 投射分解乘上 $e$，得 $V$ 的正合分解，各项都是 $(\Lambda e)_C$ 的有限直和的直和项，投射维数至多 $p$。故 $C$ 有限整体维数。

再证 $\Gamma$ 有限整体维数。对任意非零有限维左 $\Gamma$ 模 $X$，按使 $K^{\otimes_\Gamma h}\otimes_\Gamma X=0$ 的最小正整数 $h$ 归纳。复形 $\Gamma\otimes_\Lambda^{\mathbf L}X$ 是有界有限生成投射 $\Gamma$ 模复形的同构像。若 $h=1$，它仅有同调 $X$。若 $h>1$，第一步表明负次的每个非零同调模都具有更小的 $h$，由归纳假设都有有限投射维数。依次截去这些同调，剩余的 $X$ 也有有限投射维数。对有限多个单模应用这一结论即可。

**第三步，从三个条件推出 $\Lambda$ 有限整体维数。** 对任意左 $\Lambda$ 模 $Y$，$E\otimes_\Lambda^{\mathbf L}Y$ 的同调集中于 $[-p-1,0]$，因为其定义中只需用 $(\Lambda e)_C$ 的长度 $p$ 的投射分解计算 $\Lambda e\otimes_C^{\mathbf L}eY$。因此 $j\ge\max\{p+3,d+1\}$ 时，第一步的 Tor 递推对 $Y$ 也成立。连续使用 $t$ 次便知 $\operatorname{Tor}_j^\Lambda(\Gamma,Y)$ 在一致足够高的次数为零，故 $\Gamma_\Lambda$ 有限投射维数。

由于 $\Gamma$ 有限整体维数，每个有限维右 $\Gamma$ 模限制到 $\Lambda$ 后都具有有限投射维数。对任意有限维右 $\Lambda$ 模 $Z$，取乘法
$$
 Ze\otimes_C^{\mathbf L}e\Lambda\longrightarrow Z .
$$
左边由 $C$ 的有限整体维数可知是完美复形。映射锥右乘 $e$ 后无同调，所以其有限多个同调模都通过 $\Gamma$ 作用，锥也是完美复形。故 $Z$ 有限投射维数，特别地所有右单模都如此。

**第四步，算行列式。** 令 $f=1-e$，按 $e,f$ 分块写
$$
 C_\Lambda=
 \begin{pmatrix}C_C&B_{ef}\\ B_{fe}&B_{ff}\end{pmatrix}.
$$
已知 $C$ 有限整体维数，故 $C_C$ 可逆。令 $[K]_{ij}=\dim_k e_iKe_j$，其中 $i,j$ 在 $f$ 的各个点中取值。对每个 $e_i\Lambda e$ 的右 $C$ 投射分解取各投射重数的交错和，排成矩阵 $W$。在各个 $e_j$ 上比较维数得 $W C_C=B_{fe}$，再张量 $e\Lambda f$ 得到交错维数矩阵 $W B_{ef}$。这给出 $fEf$ 的两种 Euler 特征计算
$$
 B_{ff}-B_{fe}C_C^{-1}B_{ef}=C_\Gamma+(-1)^d[K].
$$
写 $e_iK\simeq\bigoplus_j(e_j\Gamma)^{U_{ij}}$。于是 $[K]=U C_\Gamma$，而 $K^{\otimes_\Gamma t}$ 的投射重数矩阵为 $U^t$。因此
$$
 \det C_\Lambda
 =\det C_C\cdot\det(I+(-1)^dU)\cdot\det C_\Gamma .
$$
有限整体维数迫使 $U^t=0$，中间因子等于 $1$。更便于实验的做法是画出 $U_{ij}>0$ 的箭 $i\to j$。非负整数矩阵 $U$ 幂零当且仅当这张图无有向圈。Enomoto 的原构造给 $d=1$、$U=I$，因而在分裂基本情形 Schur 补为零。

**适用边界。** 若 $K$ 在商代数上不满足所需投射性，或 $E$ 有多个负同调次数，上面的 Tor 递推没有给出相同结论。另一个可直接用于筛选的结果来自 Tang 的 [Cartan 行列式短文主定理](https://hexagonmath.org/2610.00537v1)（[原稿](https://hexagonmath.org/src/2610.00537v1/files)）。若 Artin 代数 $R$ 的整体维数至多 $2$，非零角代数 $aRa$ 也有有限整体维数，则 $\det C_{aRa}=1$。两种判据的假设不同，应用前应分别核对。

### 1.2　若当前候选是满到两个代数的直积

此时要先区分商的类型。设 $\Lambda\twoheadrightarrow H=H_1\times H_2$ 的核为 $I$。若 $I$ 在根基内，商保留所有顶点，第 1.1 节删除非空点集的结论不能直接套用。下面的平方零情形用来说明边界，与项目 1 [已有的平方零构造](../ca/StAR-divided.md)有重叠。这个版本不需要代数截面。

若 $I^2=0$ 且 $I_H$ 投射，则对任意左 $H$ 模 $X$ 有
$$
 \operatorname{Tor}_j^\Lambda(H,X)\cong I^{\otimes_H j}\otimes_H X\qquad(j\ge0).
$$
证明只需在 $0\to I\to\Lambda\to H\to0$ 上取 Tor。一次时 $I\otimes_\Lambda X\to X$ 是零映射。更高次时 $\operatorname{Tor}_{j-1}^\Lambda(I,X)\cong I\otimes_H\operatorname{Tor}_{j-1}^\Lambda(H,X)$，故可迭代。若 $\Lambda$ 有限整体维数，取 $X=H$ 得 $I$ 张量幂零。用 $U_{ij}$ 表示 $e_iI$ 的右 $H$ 投射重数，则 $C_\Lambda=(1+U)C_H$，从而
$$
 \det C_\Lambda=\det C_{H_1}\det C_{H_2}.
$$
因此，若想在两端正号时产生负号，须先检查核是否平方零，以及核在商上是否至少单侧投射。两项条件同时成立就可排除该实现，无须另设商模投射维数的上界。一般满射的核不自动满足这些条件。

## 2　项目 2 可以把所有独立测试放在同一族投射模退化中

设 $B$ 是有限维分裂基本自入射 $k$ 代数，以下用有限维左模。令 $D=\operatorname{Hom}_k(-,k)$，$\underline{\operatorname{Hom}}$ 表示模去经投射模分解的态射。取 $X_1,\ldots,X_n$ 满足
$$
 \underline{\operatorname{Hom}}_B(X_i,X_j)\simeq k^{\delta_{ij}} .
$$
例如，$X_i$ 可以是 Morita 型稳定等价下各非投射单模的像。对任意模 $V$，记 $\Omega V$ 为投射覆盖的核，$D\Omega V$ 为相应的右模。

**引理。** 取 $R=k[[t_1,\ldots,t_n]]$，$B_R=B\otimes_kR$，常模的标量扩张用下标 $R$ 表示。记 $P_i\to X_i$ 为投射覆盖，构造
$$
 \mathcal L=\bigoplus_i\big((\Omega X_i)_R+t_i(P_i)_R\big)
 \ \subseteq\ \bigoplus_i(P_i)_R .
$$
$\mathcal L$ 在 $R$ 上自由，一般纤维投射，在原点的特殊纤维是 $\bigoplus_i(\Omega X_i\oplus X_i)$。任取 $V$，定义
$$
 \mathscr D_V(\mathcal L)
 =\operatorname{tors}_R\big((D\Omega V)_R\otimes_{B_R}\mathcal L\big),
$$
其中 $\operatorname{tors}_R$ 取被某个非零 $R$ 元消灭的所有元素。则有 $R$ 模同构
$$
 \boxed{\mathscr D_V(\mathcal L)
 \ \simeq\ \bigoplus_i D\underline{\operatorname{Hom}}_B(X_i,V)
                    \otimes_k R/(t_i).}
$$
特别地，$\mathscr D_{X_j}(\mathcal L)\simeq R/(t_j)$。删去第 $j$ 项测试时，其他测试都看不到 $t_j$。

**证明。** 选 $k$ 向量空间分解 $P_i=\Omega X_i\oplus W_i$。第 $i$ 个子格为 $(\Omega X_i)_R\oplus t_i(W_i)_R$，因此自由。在所有变量都置零的纤维，$w\in W_i$ 所代表的 $X_i$ 中的元素是 $t_iw$ 的类，$B$ 的作用从该层到 $\Omega X_i$ 的分量含有因子 $t_i$，故两部分分裂。商模为
$$
 T=\left(\bigoplus_i(P_i)_R\right)/\mathcal L
   \simeq\bigoplus_i X_i\otimes_k R/(t_i).
$$
对 $N=D\Omega V$，把 $N_R$ 张量到定义 $T$ 的短正合列。因中间项投射，得到单射
$$
 \operatorname{Tor}^{B_R}_1(N_R,T)
 \longrightarrow N_R\otimes_{B_R}\mathcal L
$$
且该单射的余核嵌入自由 $R$ 模 $\bigoplus_i(N\otimes_B P_i)_R$。取 $N$ 的右 $B$ 投射分解并扩张标量，可将左端逐项写为
$$
 \bigoplus_i\operatorname{Tor}^B_1(N,X_i)\otimes_k R/(t_i).
$$
故左端恰是全部挠子模。有限维对偶给出
$$
 \operatorname{Tor}^B_1(D\Omega V,X_i)
 \cong D\operatorname{Ext}^1_B(X_i,\Omega V)
 \cong D\underline{\operatorname{Hom}}_B(X_i,V).
$$
最后的同构使用 $0\to\Omega V\to P_V\to V\to0$，其中 $P_V$ 投射且内射，所有经投射模分解的 $X_i\to V$ 都经 $P_V$ 分解。这就证明了公式。

### 2.1　用矩阵实施，或只用一个参数

取 $D\Omega V$ 的右投射表示 $Q_1\xrightarrow{h}Q_0\to D\Omega V\to0$。计算 $h\otimes_B\mathcal L$ 的余核的 $R$ 挠子模即可。若 $V=T_b$ 是第 $b$ 个单模，记 $J=\operatorname{rad}B$，取 $s_b$ 张成 $\operatorname{soc}(Be_b)\cong T_{\sigma(b)}$，则
$$
 D\Omega T_b\simeq e_{\sigma(b)}B/s_b B .
$$
事实上 $D(Be_b)\simeq e_{\sigma(b)}B$，且 $s_b$ 在右边也被 $J$ 消灭，因为 $e_{\sigma(b)}\operatorname{soc}({}_BB)$ 一维，右乘 $J$ 在此空间上幂零。故只需算
$$
 s_b:e_b\mathcal L\longrightarrow e_{\sigma(b)}\mathcal L,\qquad x\longmapsto s_bx
$$
的余核挠子模。

取 $R=k[[t]]$ 并直接用 $t^{a_i}$ 替代构造中的 $t_i$，其中 $a_i>0$，同一证明把 $R/(t_i)$ 换成 $R/(t^{a_i})$。于是上述矩阵的 Smith 形中，正指数 $a_i$ 出现 $\dim_k\underline{\operatorname{Hom}}_B(X_i,V)$ 次，重合的指数按重数相加。

更一般地，若 $\mathcal L\subseteq P_R$ 是任意满秩 $B_R$ 子格，$P$ 投射，$T=P_R/\mathcal L$，则
$$
 \mathscr D_V(\mathcal L)
 \cong D\underline{\operatorname{Hom}}_B(T,V).
$$
这里 $T$ 是有限维 $B$ 模，$t$ 在 $T$ 上的作用记为 $u$，右端 $t$ 的作用是 $g\mapsto g u$ 的对偶。证明仍用上面的 Tor 正合列。这给出一个实用的比较法。若 $F$ 是自入射代数间实现 Morita 型稳定等价的正合张量函子，$F_R$ 是其标量扩张，则商模变成 $FT$，且
$$
 \mathscr D_{FV}(F_R\mathcal L)\simeq\mathscr D_V(\mathcal L).
$$
这里等式使用两端各自的投射覆盖。给 $FV$ 加上或删去投射直和项不影响公式。

### 2.2　检验例中所有目标顶点都可以读到同一组参数

取 $n\ge2$ 个点。每对有序顶点 $i,j$ 各有一支箭 $i\to j$，包括环。设所有长三的路为零，所有不返回起点的长二的路为零，从 $i$ 出发返回 $i$ 的所有长二的路等于同一元素 $s_i$。所得代数 $B$ 对称。取所有 $s_i$ 的系数之和为迹，则每个 $e_i$ 与 $s_i$ 配对，每支箭与反向箭配对，给出对称非退化结合双线性型。记 $P_i=Be_i$，$T_i=P_i/JP_i$。有
$$
 JP_i/J^2P_i\cong\bigoplus_{b=1}^nT_b .
$$

取合痕自等价 $F=\Omega$ 的正合实现，令 $S=\bigoplus_i k e_i$，$M=\ker(B\otimes_S B\to B)$，$F=M\otimes_B-$，则 $F T_i=JP_i$。这个实现确为 Morita 型。双模 $B\otimes_S B$ 是各 $Be_i\otimes_k e_iB$ 的直和，故双模投射。取双模正合列 $0\to B\to I\to N\to0$，其中 $I$ 投射内射。两条定义列在每个单侧都分裂，$M,N$ 在两侧分别投射。把定义 $M$ 的列分别与 $N$ 左右张量，所得到 $N$ 的两个投射满射的核分别为 $N\otimes_B M$ 和 $M\otimes_B N$。与 $I\to N$ 比较，Schanuel 引理给出两者都稳定同构于正则双模 $B$。由于该代数连通且非半单，正则双模不可分解且非投射，故两者均为 $B$ 加投射双模。

从单模族 $T_i$ 按第 2 节取 $\mathcal L$。把定义子格的正合列作用 $F_R$ 后，中间项仍投射，商变成 $\bigoplus_i JP_i\otimes_k R/(t_i)$，同一证明仍适用。因为 $JP_i$ 没有投射直和项，从 $JP_i$ 到单模的态射只要经过投射模就为零。于是
$$
 \dim_k\underline{\operatorname{Hom}}_B(JP_i,T_b)=1
 \qquad\text{对所有 }i,b.
$$
另一方面，$\Omega$ 是稳定自等价，所以 $\dim_k\underline{\operatorname{Hom}}_B(JP_i,JP_j)=\delta_{ij}$。比较三种读数
$$
 \mathscr D_{T_i}(\mathcal L)=R/(t_i),\qquad
 \mathscr D_{T_b}(F_R\mathcal L)\simeq\bigoplus_i R/(t_i),\qquad
 \mathscr D_{JP_j}(F_R\mathcal L)\simeq R/(t_j).
$$

取两个点和 $(a_1,a_2)=(1,3)$。源端的两个单模测试分别给出 $\{1\}$ 和 $\{3\}$。目标端的两个单模测试均给出 $\{1,3\}$。交换 $a_1,a_2$ 不改变任何目标端单模测试的正指数，也不改变一般纤维和特殊纤维的同构类。改用 $JP_1,JP_2$ 测试又能区分这两个指数。

**对计数的意义。** 单模像测试可以把各标号区分开。上述例子表明，换成目标端单模测试时，仅凭每个顶点的全部初等因子也未必能恢复原标号的分配。例子两端点数相同，不能用来断言这些数据永远不能限制点数。若源端与目标端分别有 $n,m$ 个非投射单模，想得到 $n\le m$，还须解释 $n$ 个独立测试为何会占用 $m$ 个顶点中的不同方向。逐点统计消失阶本身没有提供这一步。

## 3　原文的其他工具与优先级

- Tang 的 [Morita 型稳定等价短文第 2 节](https://hexagonmath.org/pdf/2611.00192v2#page=2) 给出自然的上链映射左逆。设 $F,G$ 是实现等价的两个张量函子，$\iota:1\to GF$、$\pi:GF\to1$ 来自双模分裂，$L_\bullet\to X$ 是投射分解。对 $h:F L_i\to F Y$ 取 $\pi_Y G(h)\iota_{L_i}:L_i\to Y$，便得到施加 $F$ 的左逆。自然性允许同时跟踪一个给定的自同态。它不要求先证明两个函子双伴随。上面第 2 节是另外的 Tor 计算，未用到该文的主定理。
- Enomoto [代数球面稿](https://hexagonmath.org/2612.03868v1)第 4 节的拼接可以比较两条不同的函子。若两支都取同一 $F$ 且对象取对角拼接，比较映射就是 $(a,b)\mapsto F(a)-F(b)$。自入射 Morita 型情形中正次 Ext 已同构，所以一次扩张中新出现的部分仅为 $\operatorname{Hom}(FX,FY)/F\operatorname{Hom}(X,Y)$。对非投射单模 $X,Y$，这恰好恢复经投射分解的态射空间。暂时没有新增计数约束。
- Enomoto [整系数稿的设定 2.6 与定理 2.7](https://hexagonmath.org/pdf/2612.03817v1#page=9) 依赖特殊的导出函子及消失条件。尚未从两个项目现有的稳定等价构造中得到这些输入。暂不建议为此改线。
