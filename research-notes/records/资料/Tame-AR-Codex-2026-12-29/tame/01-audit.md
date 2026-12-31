# 稳定 Auslander–Reiten 猜想的独立复核

2026 年 12 月 27 日。审计对象是非投射单模数的稳定不变性。代数均为代数闭域 $k$ 上有限维自入射代数，取有限维右模。$\mathcal T_D=\underline{\mathrm{mod}}\,D$ 的态射为普通模同态模去经投射分解的态射，$\Sigma=\Omega^{-1}$。$s(D)$ 只数非投射单模同构类。以下各等价仅假定加性。

## 结论与证据等级

| 交接位置 | 判定 | 范围或须补的条件 |
|---|---|---|
| 四周期稿 §2 | 通过 | $\mathbb S,\tau,\Omega$ 只恢复对象同构类，后两者须处理孤立点。$\Omega$ 还能从简单函子分解的第 3 项直接读出，编号从 0 起。 |
| §3 | 通过 | 秩不必周期，交替和的端点有界即可。两次整数矩阵分解给非零 Smith 因子，不能得零因子个数。 |
| §4 | 通过 | 计数为 $s+b$。$b$ 只数底层 $f$ 的不动点。删箭条件是成对删除反向箭，另可删自环。 |
| §5 | 通过，需限定模型 | 无孤立点时锥对象与三角 $K_0$ 可恢复。若只知道有导出模型，须在正确的非半单块上计数。 |
| §6 | 需限定引用 | 早期无虚箭定理、含虚箭的勘误版本、分类定理和指定导出族不能互相替换。见[文献附录](04-literature.md)。 |
| tame 稿 §§1–6 | 通过 | 结论是三种抽象对象分别同构。双模稳定中心不在此被视为任意加性稳定等价的不变量。没有构造等价。见[参数族复核](02-families.md)。 |
| tame 稿 §7 | 通过，可加强 | 用维数比较及 $\tau$ 的恢复即可将另一端的有限性纳入。证明见下文。 |
| tame 稿 §8 | 有限计算通过 | 原程序 20 例通过，另用不同的置换构造和整消元复算，包含额外 510 个带边界选择的字。有限计算不证明周期、管基数或中心。 |
| 一般 tame 结论 | 未证明 | 缺少在任意另一端恢复 Cartan 单位因子个数的论证。给出[替代配对和反例](03-euler.md)、[特征 3 的检验](05-char3.md)与[任意特征的满有向圈限制](06-cycles.md)。 |

不作首创性断言。文献中的同名 Ext 消失问题不参与任何推论。Crawley–Boevey 1988 年原刊全文及 Liu–Zhou–Zimmermann 作者站完整版本未能直接取得。前者按出版记录与后文对 Theorem D 的明确重述核查，后者对照可检索段落并补写独立证明。

### 可单独使用的四项结论

* 对连通三角剖分箭图，设底层有 $n$ 个顶点、$b$ 个 $f$ 固定环、$d$ 个 $g$ 轨道。则 $Q^{\mathsf T}-Q$ 的 Smith 形为 $1^\rho,2^{n-d-\rho},0^d$，其中 $\rho=2(n+b)/3-2$。给定的 18、24 点例的 $\rho$ 分别为 10、14，排除加性稳定等价。另有 12、10 点例的稳定平移箭图相同，连同整数 Euler 形的稳定 $K_0$ 也等距，但双模稳定中心不同。
* 取 $G$ 为对所有移位测试对象作稳定 Hom 所得的两类态射秩序列的整张成，$T$ 为序列平移。序列 $n\mapsto h(\Omega^n X,Y)$ 在 $G/(1+T)G$ 中的类给出不需有界性的三角双可加配对。在特征二的 $k[x,y]/(x^2,y^2)$ 上，单模自配对恰有四阶，实数值的三角双可加配对却全为零。
* 在 tame 情形，正向 Betti 数有界对象恰为 $\tau$ 周期对象，组成厚子范畴 $\mathcal U$。交错均值给出 $K_0(\mathcal U)\times K_0(\mathcal T_A)\to\mathbb Q$。对非周期对象，实数平均可能不收敛，即使沿偶数阶截断有极限也可能不满足三角可加性。
* 若一端为普通势的有限维完备 Jacobian 代数且无孤立点，另一端基本化后每个满有向 $\ell$ 圈的支撑商都必须是 $kC_\ell/J_\ell^{q\ell-1}$，其中 $J_\ell$ 为箭理想，$q\ge1$ 且 $q\,1_k\ne0$。这一局部限制不要求另一端有曲面模型。在特征三，单环处的双数商被排除。配合有相应关系的另一端曲面模型，可消去其固定环数。

## 1. 不依赖标量的恢复与孤立点

可先作基本化。半单块对稳定范畴与 $s$ 的贡献均为零。自入射代数的投射单模也是内射，其对应的基本代数块为半单块。去掉半单块后，稳定范畴的不可分解对象由无投射项的普通不可分解模唯一代表。原因是经投射分解的不可分解非投射模自同态不可能可逆，故属于局部环的根基，稳定逆可以提升为同构。

设 $F:\mathcal T_A\to\mathcal T_B$ 为加性等价，$h(X,Y)=\dim_k\mathcal T_D(X,Y)$。不可分解 $X$ 的稳定端环 $E_X$ 有剩余除环 $k$，所以 $h(X,Y)$ 等于右 $E_X$ 模 $\mathcal T_D(X,Y)$ 的长度。$F$ 保持复合与端环，保持该长度。一般 $X$ 按直和展开。对 $u:Y\to Z$，映射 $\mathcal T_D(X,u)$ 的像也是右 $E_X$ 模，故像的维数也保持。对 $\mathcal T_D(u,X)$ 用左模。这一论证没有用 $k$ 线性。

使用自入射稳定范畴的标准 AR 对偶 $\mathbb S=\Omega\nu=\Sigma\tau$，其中 $\nu$ 是 Nakayama 函子。对不可分解 $X$，$\mathcal T_D(X,-)$ 的底为支撑在 $\mathbb S X$ 的简单函子。事实上，$\mathcal T_D(X,-)\cong D_k\mathcal T_D(-,\mathbb S X)$，其中 $D_k$ 是点态 $k$ 对偶，右侧取对偶前的函子有唯一简单顶。即使在取值于阿贝尔群的加性函子中，可表函子的子函子也在各点自动对标量封闭，因为标量恒等态射属于范畴。故 $F$ 保持支撑，给出 $F(\mathbb S X)\simeq\mathbb S(FX)$。

令 $H_X=\mathcal T_D(-,X)$，$L_X=H_X/\operatorname{rad}(-,X)$。对 AR 三角 $\tau X\stackrel a\longrightarrow E\stackrel b\longrightarrow X\stackrel c\longrightarrow\Sigma\tau X$，长正合列给出
\[
 H_{\Omega E}\longrightarrow H_{\Omega X}\longrightarrow
 H_{\tau X}\longrightarrow H_E\longrightarrow H_X\longrightarrow L_X\longrightarrow0 .
\]
当 $E\ne0$ 时，$a,b$ 均在范畴根基中，$c$ 在不可分解对象之间且非同构，也属于根基。对上述序列中从 $H_X$ 到 $H_{\Omega X}$ 的每一项，向其右侧像的满射的核包含于该项的根基，故为投射盖。这里可用 Yoneda 与有限直和上的 Nakayama 引理检验右极小性。因而第 2、3 项唯一给出 $\tau X,\Omega X$。$F$ 通过预合成拟逆保持该分解。于是也能恢复 $\nu=\Sigma\mathbb S$ 的对象置换。

**孤立点不可直接略去。** 若 $E=0$，任意不可分解对象到 $X$ 的非同构均为零。故 $X$ 的单底中的某个简单子模 $S$ 必与 $X$ 同构。这里 $S\hookrightarrow X$ 不经投射分解，因为从不可分解投射到无投射项模的映射杀去前者的单底，否则该映射为分裂单射。又 $\Sigma\tau X\simeq X$，所以 $\mathbb S X\simeq X$，由 Serre 对偶得到从 $X$ 出发的非同构也为零。反之无入箭的点正是 $E=0$ 的点。平移与悬移在各自一端置换孤立点。从三角 $S\to0\to\Sigma S\to\Sigma S$ 可知孤立部分本身仍依赖悬移。计算 $s$ 时只需加回孤立点个数。非孤立部分对移位、取锥封闭，因与孤立部分双向正交，长正合列可检测锥不含孤立直和项。

**反例。** 取二点有向二圈的路径代数模去箭理想平方，以及两个 $k[t]/(t^2)$ 的直积。两端稳定范畴均是有两个简单对象的半单加性范畴。前者的 $\Omega$ 交换两点，后者固定两点。其三角 $K_0$ 分别为 $\mathbb Z$ 和 $(\mathbb Z/2)^2$，可直接由 Cartan 矩阵 $\left(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\right)$ 和 $2I_2$ 计算。故无条件声称加性等价保持全部对象的悬移或整个三角 $K_0$ 是错误的。交接四周期定理的无孤立点假设已排除本例。

## 2. 锥对象与三角关系

以下限制在无孤立部分。给定 $u:X\to Y$，写 $X=X'\oplus X_0$、$u=(u',0)$，其中 $u'$ 右极小。若右极小性失败，取不可逆的 $a:X\to X$ 满足 $ua=u$，用 Fitting 分解分出 $a$ 幂零而 $u$ 消失的非零直和项，有限步即得该分解。

取三角 $X'\xrightarrow{u'}Y\xrightarrow v Z'\xrightarrow w\Sigma X'$。逆变 Hom 长正合列说明 $v$ 为弱余核。若 $p:Z'\to D$ 是非零直和项投影且 $pv=0$，则存在 $h:\Sigma X'\to D$ 使 $p=hw$。取截面 $i:D\to Z'$，得 $hwi=1_D$，所以 $wi$ 分裂单且 $(\Sigma u')wi=0$，与 $u'$ 右极小矛盾。再用 Fitting 分解知 $v$ 左极小。两个左极小弱余核互相经对方分解，两个复合都可逆，故靶同构。直和三角给出 $\operatorname{Cone}(u)\simeq Z'\oplus\Sigma X_0$。$F$ 保持极小性、弱余核与 $\Sigma X_0$ 的同构类，故保持该锥对象。

三角关系 $[Y]=[X]+[\operatorname{Cone}(u)]$ 及拟逆给出三角 Grothendieck 群同构。这里没有证明三个像态射能共同构成给定三角。对无半单块的自入射 $D$，以不可分解投射的组成向量为列定义 $C_D$，则
\[
 K_0(\mathcal T_D)=\mathbb Z^{s(D)}/C_D\mathbb Z^{s(D)}.
\]
这是因为短正合列给出三角，稳定三角同构于短正合列给出的三角，而投射项恰被杀掉。对孤立部分分离后，同样可用非孤立单模。具体而言，孤立单模 $S$ 的内射包 $I(S)$ 满足 $I(S)/S\simeq\Sigma S$ 是简单模。全部孤立单模的内射包长为二，且顶置换该有限集合，故其投射盖也全长为二。没有 Ext 箭跨越该集合与补集，可分块处理。

## 3. 四周期配对的逐步核查

假设 $A$ 对称、$\Sigma^4 X\simeq X$ 对所有 $X$ 成立且无孤立点。由第 1 节，$B$ 端逐对象满足 $\mathbb S X\simeq\Omega X$ 和 $\Sigma^4 X\simeq X$。特别地 $\nu X\simeq X$，这仅给出对象层面结论，不给出 $B$ 对称。

令 $h_i(X,Y)=h(X,\Sigma^iY)$。对三角 $U\to V\to W\xrightarrow{\delta}\Sigma U$ 定义
\[
 c_i=\operatorname{rk}_k\big(\mathcal T_D(X,\Sigma^iW)
 \xrightarrow{(\Sigma^i\delta)_*}\mathcal T_D(X,\Sigma^{i+1}U)\big).
\]
则 $d_i=h_i(X,U)+h_i(X,W)-h_i(X,V)=c_{i-1}+c_i$。$d_i$ 四周期，$0\le c_i\le\max_{0\le j<4}h_j(X,W)$。任意 $m\ge1$ 满足
\[
 m\sum_{i=0}^3(-1)^i d_i
 =\sum_{i=0}^{4m-1}(-1)^i(c_{i-1}+c_i)=c_{-1}-c_{4m-1}.
\]
左边除以 $m$ 后取极限，得 $\chi(X,Y)=\sum_{i=0}^3(-1)^i h_i(X,Y)$ 在第二个变量三角可加。Serre 对偶给出 $h_i(X,Y)=h(Y,\Sigma^{-1-i}X)=h_{3-i}(Y,X)$，所以 $\chi$ 反对称，也在第一个变量可加。

对非投射单模 $S_i,S_j$，稳定恒等非零，故 $h_0=h_3=\delta_{ij}$。令 $q_{ij}=\dim_k\operatorname{Ext}_D^1(S_i,S_j)$，有 $h_1=q_{ij},h_2=q_{ji}$，从而 $L_D=(\chi(S_i,S_j))=Q_D^{\mathsf T}-Q_D$。这里没有用 $B$ 的双模周期。若 $P$ 的列为 $F(S_i)$ 在 $B$ 的无投射项代表的组成向量，$R$ 为拟逆的对应矩阵，沿各自一端的组成列展开得
\[
 L_A=P^{\mathsf T}L_BP,\qquad L_B=R^{\mathsf T}L_AR .
\]
对阶数 $u\ge1$，第一式用两次 Cauchy–Binet 给出 $L_A$ 的 $u$ 阶子式理想包含于 $L_B$ 的同阶理想，第二式给反包含。于是两端非零 Smith 因子逐项相等，模各素数的秩相等。矩阵可以是不同大小，$P,R$ 也无需互逆。

## 4. 计数公式与能推出的单边界

设连通二正则箭图有 $n$ 个顶点。箭置换 $f$ 满足 $s(f\alpha)=t(\alpha)$、$f^3=1$，其中 $s,t$ 在箭上指源与靶。设三循环数为 $t_3$，固定环数为 $b$，则 $a=t_3+b=2(n+b)/3$ 为偶数。用 $M$ 记录每个 $f$ 轨道中各源点的出现重数模 2。一个三循环在不同顶点 $v,w$ 间的无向箭数是两者出现重数之积，含重复字母也成立。固定环不贡献非对角元，各列和为零给出对角元为零。删自环或成对反向箭不改变结果。因此
\[
 Q+Q^{\mathsf T}=M^{\mathsf T}M\ \text{于 }\mathbb F_2.
\]
把 $f$ 轨道作为顶点，原箭图每个顶点的两次出现连成边。新图连通，因为原图中每一支箭的两端都关联其 $f$ 轨道。沿路相加得到 $\operatorname{im}M=\mathbf1^\perp$，$\ker M^{\mathsf T}=\langle\mathbf1\rangle$。由于 $a$ 偶，交空间的维数为一。于是
\[
 \rho=a-2,\qquad n+b=\tfrac32(\rho+2).
\]
[参数族附录](02-families.md)给出整 Smith 形的加强。多块须逐块扣除常数 $2$。若通过导出模型使用公式，两端的稳定等价要与该模型导出的稳定等价复合。导出等价保持普通 $K_0$ 秩，半单块须剔除或另核对。不能把带边界的 $b$ 当成任意 Gabriel 箭图的自环总数。

对任意另一端，设 $G=K_0(\mathcal T_A)$，令 $\mu(G)$ 为有限生成阿贝尔群的最小生成元数。由 Smith 分解
\[
 \mu(G)=\max_{p\ \mathrm{prime}}\dim_{\mathbb F_p}(G/pG)
       = s(A)-\min_p\operatorname{rk}_{\mathbb F_p}C_A\le s(B).
\]
若 $A$ 有无固定环模型且 $B$ 有允许固定环的模型，则 $s(B)=s(A)-b_B$，故
\[
 0\le b_B\le\min_p\operatorname{rk}_{\mathbb F_p}C_A.
\]
若某素数整除 $C_A$ 的全部元素，右端为零。一般两端都有模型时可写为 $b_B-b_A\le\min_p\operatorname{rk}_{\mathbb F_p} C_A$。纯粹从 $G$ 到无挠群的双线性配对必穿过 $G/\operatorname{tors}G$，所以不能把配对秩再加到 $\mu(G)$ 上作为下界。

## 5. tame 性和混合幂零性

这里完全去掉另一端预设 tame 的条件。设 $F:\mathcal T_B\to\mathcal T_A$，$X$ 为非投射不可分解 $B$ 模，$Y$ 为 $FX$ 的无投射项代表。设 $S_i$ 为 $A$ 的单模，$P_i$ 是对应投射盖，$X_i$ 是 $F^{-1}S_i$ 的无投射项代表。从无投射项模到单模的经投射分解映射为零，因为进入每个不可分解投射的分量均落入根基。于是
\[
 \dim_kY\le(\max_i\dim_kP_i)\sum_i h(Y,S_i)
       \le(\max_i\dim_kP_i)\big(\sum_i\dim_kX_i\big)\dim_kX .
\]
空范畴单独给出 $s=0$。固定 $\dim X$，非孤立且 $\tau X\not\simeq X$ 的对象被送到有统一维数上界的非齐次不可分解模，故由 Crawley–Boevey 齐次性只有有限个。孤立对象有限。按 [Chen–Chen–Wen–Xia §1、§5](https://arxiv.org/pdf/2611.41684) 采用的定义，$B$ 是 $\tau$-tame，并可由其正逆定理得 tame。下段只需该预印本 Proposition 5.2 与 Remark 5.3 的 $\tau$-tame 版本，右模用对偶或对边代数。独立的表示型不变性来源见 [Krause](https://ems.press/journals/cmh/articles/193)。

令 $\mathcal S=\{S_i\}$，$\mathcal X=F(\operatorname{simples}B)$。对 $\mathcal U=\mathcal S,\mathcal X$ 设
\[
 I_{\mathcal U}(M,N)=\{f\in\mathcal T_A(M,N)\mid gf=0
 \text{ 对所有 }U\in\mathcal U,\ g\in\mathcal T_A(N,U)\}.
\]
若 $f\in I_\mathcal S(M,N)$，普通代表的像落在 $NJ_A$，$J_A=\operatorname{rad}A$。包含 $b:NJ_A\to N$ 属于范畴根基，因为对任意 $a:N\to NJ_A$，$1_N-ba$ 在顶上为恒等，从而可逆。由上述文献，全部 $NJ_A$ 落在一个有限模 $D_A$ 的加性闭包。$I_\mathcal X$ 由 $B$ 端同一结论经 $F$ 传来。记 $D=D_A\oplus F(D_B)$，均取稳定像。和理想内任一映射可分解为 $M\to D'\to N$，其中 $D'\in\operatorname{add}D$，第二箭属于根基。令 $(\operatorname{rad}\operatorname{End}_{\mathcal T_A}D)^L=0$，$L\ge1$。复合 $L+1$ 个这样的分解，中间出现 $L$ 个 $\operatorname{add}D$ 内的根基态射，按矩阵分量相乘全为零，故 $(I_\mathcal S+I_\mathcal X)^{L+1}=0$。若 $D=0$ 则和理想已经为零。该证明不把整个无限根基当成幂零理想。

## 6. 独立计算与可追溯性

原件只读，分别在独立工作区复制后核对 SHA-256。交接顺序的摘要如下。

| 文件 | SHA-256 |
|---|---|
| StAR-period-four-Euler-2026-12-27.md | A17C47CF8160EA2791E4454F728B3C7DCAAE878A662B967F95361D60DB349B88 |
| StAR-tame-2026-12-27.md | A572DCB88E4CB263BAA1A9CC16ED0A8138BE2E9D6AF29FF64742D5A7E2C45F51 |
| verify_tame_tubes.py | A03A8FEE3EE2851965225F583800EB254457F58E4A6A66C471EC53A64C360196 |

交接程序的主元消元每次非零余数会严格降低正主元。清完行列后若尾块尚有不整除项，把对应行加到主元行再取余数，即再次降主元。已处理的对角块不被改变。脚本只针对这里的方阵。另附[独立验证程序](../checks/outputs/independent.py)和[两份运行记录](../checks/outputs/verification.txt)。独立程序使用局部路线拼接而后检查 $g=\bar{\phantom a}f$，以稀疏整数消元计算两个 Smith 形，运行时请保留 Python 断言。

**仍缺的步骤。** 就算 $A$ 有给定模型，$B$ 的 $\nu$ 固定对象并不证明 $B$ 对称。若 $B$ 未知有三角剖分模型，不能给 $B$ 指定 $b_B$。即使带整数 Euler 的抽象群相同，附录中的带边界例也表明纯群论数据不能总是分开 $s$ 与 $b$。以上结论均没有证明一般 tame 稳定 AR 猜想。
