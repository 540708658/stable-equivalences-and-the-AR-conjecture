# 多项式增长输入的稳定单模数　独立审稿与修补

2026 年 12 月 28 日。本文复核项目 2 的遗传提升、多项式增长及去底商三稿。全篇 $k$ 代数闭，代数有限维自入射，右模，$s$ 只数非投射单模同构类。给定的稳定等价只假设普通加性。以下分开证明计数与核对分类，不以所审三稿的结论互证。

**审稿结论**　计数主链通过。第 5 节从原始分型定理独立处理全部 tubular 去底变形。第 6 节指出综述后附唯一性的反例和总分类的证据边界。第 7 节列明仍缺独立证明的唯一分类蕴涵。

## 1　普通加性等价提供的资料　通过

先取基本代数并去掉半单块。记约化为无投射直和项，$h(X,Y)=\dim_k\underline{\operatorname{Hom}}(X,Y)$，$\Sigma=\Omega^{-1}$，$\mathbb S$ 为稳定 Serre。稳定不可分解同构类与普通约化不可分解同构类一一对应。

* 源 $X$ 不可分解时，$h(X,Y)$ 是稳定 Hom 在稳定源端环上的长度，因为局部端环的剩余除环是 $k$。这给出普通加性不变性，不用标量作用相容。
* 协变可表 $\underline{\operatorname{Hom}}(X,-)$ 是 $\underline{\operatorname{Hom}}(-,\mathbb S X)$ 的对偶，其简单底的支撑给出 $\mathbb S X$。对非孤立 $X$ 的 AR 三角 $\tau X\to E\to X\to\mathbb S X$，$E\ne0$。在逆变简单函子以 $X$ 为支撑的极小投射分解开头，可表项依次由 $X,E,\tau X,\Omega X$ 给出。正合性来自长正合列，极小性来自极小几乎分裂箭及非同构的移位连接箭。故能恢复三个函子的对象值，也能恢复 $\nu=\mathbb S\Sigma$。没有主张给定等价自然地与这些函子交换。
* 约化模到普通单顶、从普通单底来的非零箭稳定非零。前者若通过投射则约化模会满到不可分解投射，后者用单底本质嵌入对偶证明。若一项稳定孤立，必为单模。它的投射盖去底、内射包去顶都是约化不可分解，只能为该单模。孤立性沿 $\Omega^{\pm1}$ 传播，所以该连通块为根基平方零的定向圈。孤立对象逐个计数即可，不能比较其跨端 $\nu$ 循环型，如有向二圈的根基平方零代数与两份双数代数的积。
* 在无孤立部分，一个连通代数块恰是一个由双向非零稳定 Hom 连成的分支。确实 $\mathbb S$ 由 $h(X,\mathbb S X)>0$ 保持分支，$\tau$ 经非零 AR 中项与 $X$ 同分支，故 $\Omega=\tau\mathbb S^{-1}$ 也保持分支。相邻单模由 $h(\Omega S_i,S_j)=\dim\operatorname{Ext}^1(S_i,S_j)$ 相连，每项又收到一个普通单底的箭。由此分块比较有效，且不要求给定等价有代数分块提升。

在一块内取 $\mathcal Z$ 为普通单模系或对端非投射单模的约化原像。两个系统均有
\[
 h(Z_i,Z_j)=\delta_{ij},\qquad \nu\mathcal Z=\mathcal Z,\qquad
 l(Y):=\sum_i h(Z_i,Y)>0\quad (0\ne Y\text{ 约化}).
\]
此外 $l(Y)$ 有界蕴涵约化 $Y$ 的普通维数有界。普通单模系中 $l$ 是底长，用内射包控制维数。对原像系先在对端作同一估计，再将到原端普通单模的稳定 Hom 维数搬回，得到原端顶长有界，用投射盖控制维数。这说明 $h(Y,Y)$ 也有界。最后这个性质是排圈所需，不能只凭正交假设它。

## 2　提升的计数定理　通过，满射可以减弱

设遗传阿贝尔范畴 $\mathcal H$ 的 Hom、一次扩张有限维，$K_0$ 秩为有限数 $m$，$\mathcal D=D^b(\mathcal H)$ 有 Serre 函子 $\tau[1]$，$\tau$ 保心且为心的自等价。只需一个不可分解同构类映射 $\pi$ 到已知端稳定范畴，交换 $[1],\tau[1]$ 与 $\Sigma,\mathbb S$ 的对象值。要求两套系统的每一项都有提升，且对于 $X,Y\in\operatorname{ind}\mathcal D$，
\[
 h(\pi X,\pi Y)=
 \sum_{\pi X'=\pi X}\dim\operatorname{Hom}_{\mathcal D}(X',Y)=
 \sum_{\pi Y'=\pi Y}\dim\operatorname{Hom}_{\mathcal D}(X,Y'). \tag{1}
\]
纤维按同构类求和。只要求一方也够，另一方用 Serre 对偶。这里两套系统可以是满足 §1 三个条件及端环有界性的有限系统，其中一套为普通单模。下文不会取任意稳定对象的提升。

### 2.1　两个不同的群作用

置 $G=\tau[2]$，故 $\pi G=\nu\pi$。$G$ 无须是原来的覆盖变换。取 $\mathcal C$ 为两份 $\mathcal H$ 的直积阿贝尔范畴，将其不可分解表示为第 $0,1$ 层。每一 $G$ 轨道有唯一这种代表，上移再取代表为
\[
 R(X,0)=(X,1),\qquad R(X,1)=(\tau^{-1}X,0),\qquad R^2=\tau^{-1}.
\]
以 $d$ 指 $\mathcal C$ 内 Hom 维数。直接计算得
\[
 h_G(U,V):=\sum_j\dim\operatorname{Hom}_{\mathcal D}(G^jU,V)
 =d(U,V)+d(V,R^{-1}U). \tag{2}
\]
例如 $U$ 在第 1 层、$V$ 在第 0 层时第二项为 $\dim\operatorname{Ext}^1_{\mathcal H}(\tau^{-1}U,V)=\dim\operatorname{Hom}_{\mathcal H}(V,U)$，这里右边略去层标记。另一方向的第二项为 $\dim\operatorname{Hom}_{\mathcal H}(V,\tau U)$。

记 $\mathcal L$ 为 $\pi^{-1}\mathcal Z$ 在 $G$ 下的代表。由 (1) 不同提升相互 Hom 为零，同标号的不同提升亦然，因为恒等已经用尽一维。于是
\[
 h_G(L_i,L_j)=\delta_{ij},\quad
 d(RL_i,L_j)=\dim\operatorname{Ext}^1_{\mathcal C}(RL_i,L_j)=0,\qquad
 \sum_{L\in\mathcal L} h_G(L,Y)=l(\pi Y). \tag{3}
\]
最后一式先对不可分解 $Y$ 用源纤维公式，再对直和逐项相加。第二个消失由 $\tau R=R^{-1}$ 和 (2) 得到。

### 2.2　排除同层扩张圈

若有圈，取周期 $r$ 的列 $A_j\in\mathcal L$，使 $\operatorname{Ext}^1(A_{j+1},A_j)\ne0$，自圈也允许。构造 $M_0=0$ 及 $0\to M_{j-1}\to M_j\to A_j\to0$，每一步沿 $M_{j-1}\twoheadrightarrow A_{j-1}$ 推出为非分裂。前 $r+1$ 步用遗传性提升相邻非零类。令 $p_r=0$，$p_{r+1}:M_{r+1}\to M_1$ 为顶层投影。以后用满射 $p_{j-1}:M_{j-1}\to M_{j-1-r}$ 在一次扩张上诱导的满射，提升第 $j-r$ 步的类。推出方图给满射 $p_j:M_j\to M_{j-r}$，限制为 $p_{j-1}$，并在新顶层给恒等。因此相邻非分裂性一直保持。

对 $L\in\mathcal L$ 施 Hom，旧层的 Hom 单射，新层恒等被非零边界检出，其余为零。故 $\sum_L d(L,M_j)=1$。又 $\operatorname{Ext}^1(RL,M_j)=0$，由 (2)(3) 和检测性，$M_j$ 只能有一个不可分解项且 $l(\pi M_j)=1$。这一步没有预设 $\pi$ 作用在扩张或箭上。令 $u_j$ 为 $p_j$ 后接塔内包含，其第 $a$ 次幂的像是 $M_{\max(0,j-ar)}$，由限制相容性归纳即得。因此
\[
 h(\pi M_j,\pi M_j)\ \ge\ \dim\operatorname{End}_{\mathcal C}(M_j)
 \ \ge\ \lceil j/r\rceil ,
\]
与端环有界性矛盾。故无圈。

### 2.3　满例外序列和权重

有限个 $L_i$ 按扩张箭拓扑序排列，后接相同次序的 $RL_i$，Euler 矩阵是单位上三角。故每个有限子集的大小至多 $m$，从而 $\mathcal L$ 有限。全序列在 $D^b(\mathcal C)$ 的右正交为零，因为遗传性把复形分成上同调的移位，逐项用 $d(L,Y)=\dim\operatorname{Ext}^1(RL,Y)=0$ 及 (2)(3)。对任意复形从末项向首项依次评价，即从各移位的当项按 Hom 基映入当前复形并取锥。当项为例外对象，所以取锥后与当项右正交，已消去项由半正交性仍消失。终项为零，故在 $K_0$ 上逐步回代即得整生成，不需从取直和项的生成性猜测秩。于是
\[
 |\pi^{-1}\mathcal Z/G|=|\mathcal L|=m.
\]

取公共正整数 $a$ 使 $\nu^a$ 逐项固定两系统，置 $w(U)=|\pi^{-1}U/G^a|$。每套系统的总权均为 $am$，因 $G$ 在不可分解类上自由。各项权有限且正，$w(\Omega U)=w(U)$。取 $G^a$ 代表集 $P_U,P_V$，由 (1)
\[
 w(U)h(U,V)=\sum_{X\in P_U,Y\in P_V,j\in\mathbb Z}
        \dim\operatorname{Hom}_{\mathcal D}(X,G^{aj}Y)=w(V)h(U,V).
\]
两式中间把平移从靶移到源，所有和有限。普通单模间由一次扩张及 $\Omega$ 得同权，每个其他标号接收一个普通单模的非零稳定箭，也得同权。故总权相同给出项数相等。这里若删去“标号均可提升”，零权重将破坏结论。

## 3　怎样把原像系送到另一个实现　通过

### 3.1　去底商同构和退化联合保证标记

设 $A^\circ$ 是 $A$ 在同维含幺代数簇中的几何退化，两者基本自入射，无半单块，未标记去底商同构。要证明可以选择一个商同构，使投射从顶到底的置换 $\eta$ 相同。

同构时取该同构。否则取穿过特殊点、一般点落在原轨道的不可约曲线，正规化、在特殊点上方局部化并完备化。曲线选择可在轨道闭包中用一般超平面逐次截过给定点，使边界维数也下降，最后取不在边界中的曲线分支。一般纤维的同构只需有限分式域扩张，取其上方的离散赋值环，剩余域仍为 $k$。在自由代数族 $\mathscr A$ 中取一般根基和一般底的饱和交 $\mathscr J,\mathscr I$。若维数为 $d$、单模数为 $n$，则两理想秩为 $d-n,n$。饱和性保证特化仍为相同维数的子空间。$\mathscr J$ 幂零，故特化为根基。$\mathscr I\mathscr J=0$，故特化为底。两端基本自入射及没有半单块在此保证维数吻合和去底不减少单模数。

提升特殊纤维的有序完全本原幂等元系，在完备环上逐个进余角提升即可。一般纤维有 $n$ 个非零正交幂等元，必各自本原。$e_i\mathscr I e_j$ 是自由直和项，其秩恰为 $[\eta(i)=j]$，因而两端相同。

还要在商代数里保留这个顺序。在商的自由基上同时标记乘法和幂等元系，特殊点在给定标记的一般类型轨道闭包中。一般纤维的标记可共轭到常数标记的某个排列，故这里确实是一个定义在 $k$ 上的轨道的闭包。两个未标记商同构，同一基本代数中的完全本原系只差内共轭与排列。逐个固定标记的群维数因此相同，排列不改变逐个固定的条件。轨道等维且有闭包包含，只能同轨。得到所需的有序商同构。没有证明任意预给的商同构都能工作。

### 3.2　原像系及其一次移位为开轨道

今写 $\Lambda=A/\operatorname{soc}A=A^\circ/\operatorname{soc} A^\circ$，且 $\eta$ 匹配。两端约化模均恰为 $\Lambda$ 模。若底作用非零，则某个不可分解投射到模上的箭在其单底上非零，必为分裂单射，反向直接。

对固定约化源 $U$ 和固定维数向量的 $\Lambda$ 模 $Y$，普通 Hom 维数上半连续。经投射的箭空间维数 $p_A(U,Y)$ 下半连续。具体地，固定 $P\twoheadrightarrow U\hookrightarrow I$，其中 $P$ 投射，$I$ 投射内射。取 $\operatorname{Hom}_A(I,Y)\to\operatorname{Hom}_A(P,Y)$，其像维数就是 $p_A(U,Y)$，因经投射的箭均可从 $I$ 延拓得到，且前接投射盖是单射。该矩阵的源靶可按各顶点写成固定向量空间，条目随 $Y$ 正则变化。故 $h_A(U,-)$ 上半连续。

在 $Z_i$ 邻域同时令各 $h_A(Z_j,-)$ 不增。检测性迫使唯一非零处保持一维，普通 $\operatorname{Hom}(Z_i,-)$ 与 $p_A(Z_i,-)$ 也分别恒定。普通 Hom 由常秩线性方程给出，在局部把恒等解延拓为一族解。行列式在更小邻域非零，得 $Z_i$ 轨道开。$\Omega_A\mathcal Z$ 仍正交且检测，故同证其各项开。这里不要求无自扩张。

### 3.3　开轨道保持两向数值

固定开轨道模 $X$，记 $T$ 为顶，$U$ 为根基，$P$ 为顶的 $A$ 投射盖。置
\[
 Q=P/\operatorname{soc}P,\quad H=\operatorname{rad}Q,\quad W=\operatorname{rad}P.
\]
$Q$ 是 $T$ 的 $\Lambda$ 投射盖。$W$ 是 $P$ 中被底理想杀掉的最大子模，等于 $\operatorname{Hom}_A(\Lambda,P)$，所以为 $\Lambda$ 内射，底由 $\eta$ 决定。另一实现的 $Q,H$ 可取成同一对象，且有 $\Lambda$ 同构 $c:W\to W^\circ$，下降为 $g:H\to H$。

在 $H$ 上，$\operatorname{Aut}_\Lambda Q$ 的限制像 $G_0$ 恰是 $\operatorname{Aut}_\Lambda W$ 的下降像。前者可沿 $P\to Q$ 提升，在顶可逆故可逆。后者可沿 $W\hookrightarrow P$ 延拓，在本质底上可逆故可逆。另端相同，故 $g$ 正规化 $G_0$。

取满射 $f:H\to U$ 使 $Q/\ker f=X$。在 $\operatorname{Hom}_\Lambda(H,U)$ 的非空满射开集上，商同构等价于同一 $\operatorname{Aut}(U)\times G_0$ 轨道，因商同构可提升至投射盖。取顶基的提升，把商写在固定的 $T\oplus U$ 上，根基作用在顶基上的像经 $f$ 给出，因此商的模簇坐标正则变化。$f$ 的轨道为开，满射开集不可约，故只有这一条开轨道。于是 $fg^{-1}$ 与 $f$ 同轨，存在 $r\in G_0$ 使 $rg(\ker f)=\ker f$。在 $W^\circ$ 提升 $r$ 并接在 $c$ 后，得到两个核的同构
\[
                  \Omega_A X\simeq\Omega_{A^\circ} X
                  \quad\text{作为 }\Lambda\text{ 模}.
\]
这里两核是 $\ker f$ 在 $W,W^\circ$ 的完整原像。于是对任意约化 $Y$，
\[
 p_A(Y,X)=\dim\operatorname{Hom}_\Lambda(Y,W)-
             \dim\operatorname{Hom}_\Lambda(Y,\Omega_A X)
          =p_{A^\circ}(Y,X).
\]
对反代数与向量空间对偶重复，置换换为逆置换，得 $\Sigma$ 及另一方向的 $p$ 相同。因此开轨道项两向 $h$ 都相同。这个结论不识别具体经投射箭空间，更未给出两稳定范畴的等价。

### 3.4　不调用抽象生成性来恢复 Nakayama 标号

若 $\nu_A Z_i=Z_j$，在 $A^\circ$ 记 $M=\mathbb S Z_i$，$N=\Omega Z_j$。先对 $Z_i$ 的出射应用上节，再对 $\Omega_A Z_j$ 的入射应用上节，结合两端 Serre 对偶，得 $h(-,M)=h(-,N)$。只知道 $Z_i$ 开还不够，必须用到移位开。

对 AR 三角 $\tau V\to E\to V\to\mathbb S V$，对任一不可分解 $M$ 的列有
\[
 h(\tau V,M)+h(V,M)-h(E,M)=[M=\tau V]+[M=\mathbb S V].
\]
两端缺项即几乎分裂箭给出的简单函子值，剩余除环为 $k$。以 $\tau V$ 为指标，得到分裂群中 $[M]+[\Omega M]=[N]+[\Omega N]$。若 $M\ne N$，则 $\Omega M=N$，即 $M=Z_j$。由 $h(Z_i,M)=1$ 得 $i=j$。此时 $\mathbb S Z_i=Z_i$，AR 连接箭是砖的非零自箭，必为同构，迫使该点孤立。在表示无限连通块中不可能。故 $M=N$，得到 $\nu_{A^\circ}Z_i=Z_j$。

由于两向 $h$ 保持，原像系在新实现仍正交、检测，且 $l(Y)$ 有界推出约化模普通维数有界，继而其稳定端环维数有界。至此可直接使用 §2。无须把原像系公理化为任意 sms，也没有把几何退化误用成稳定等价。

## 4　重复范畴覆盖的检验　通过，另给不用稠密性的证明

设 $A^\circ=\widehat D/\langle\gamma\rangle$，$D$ 有限整体维数，群无限循环，在对象上自由，商只有有限多个对象。下推记为 $F$，上方只取有限支撑有限维模。若已知 $D$ 是 Euclidean 型倾斜代数或 tubular 代数，以下假设满足。

### 4.1　逐项核对

* 普通 Hom 的两向覆盖式直接由矩阵分量按两个提升间的相对群元分组得到。取每个对象轨道的一名代表，下推的值为纤维直和。要求与每支齐次箭交换，恰好要求每一相对位移部分给出上方模箭。有限支撑保证有贡献的位移有限。
* 不可分解 $X$ 的各 $\gamma^iX$ 互异，否则其非空有限支撑被非平凡平移保持。$\operatorname{End}(FX)$ 中将零次分量投到上方局部端环的剩余除环，得到满环同态。非零相反次数相乘落入根基，因它们通过不同不可分解。核幂零，理由是展开一个长乘积，非零项的每一个前段都是 $X$ 到某个 $\gamma^iX$ 的非零箭，故所有中间对象只在有限个与原支撑相交的平移中变化。它们的直和的端环根基幂零，而核的每一分量均为根基箭。于是下推保持不可分解。若 $FX\simeq FY$，把逆复合的零次分量写成经过各 $\gamma^iY$ 的和。局部性迫使有一项可逆，故 $X\simeq\gamma^iY$。反向明确。
* 每个不可分解投射是某个上方不可分解投射的下推，内射也一样。故非投射不可分解不变成投射。若下方箭经投射分解，把中间项拆成下推投射，把两支箭作齐次分解，逐对平移对齐再复合。每个分量在上方通过投射，反向由下推保持投射即得。因此两向普通 Hom 公式都可逐分量取稳定商。上一步保证按同构类求和恰计一次。
* $F$ 正合保投射内射，稳定商上交换 $\Omega,\Sigma$。在投射 $P_x$ 上，$F\nu P_x=F I_x\simeq I_{\bar x}=\nu F P_x$。这是与投射间箭相容的同构，由表示函子的下推直和分解和其对偶给出，有限支撑保证对偶可交换直和。对投射表示取余核，得一般模上的 Nakayama 相容，因而也得 $\mathbb S=\Omega\nu$ 的对象相容。也可用下推保持 AR 列与 $\mathbb S=\Sigma\tau$。
* 下推稠密性的文献条件见 [Skowroński，§2 定理 2.2、2.3 及 §4 定理 4.1，页 71、75](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1709-09.pdf#page=4)。前者区分无挠可容许作用和局部支撑有限，后者在拟倾斜及可容许无挠条件下给无限循环、局部支撑有限和稠密性。tubular 的原始分支论证另见 [Białkowski–Skowroński 2004，§2 页 690](https://www.jstage.jst.go.jp/article/jmath1948/56/3/56_3_687/_pdf#page=4)，在那里群的循环性引自 1989 年命题 2.2，与下文有反例的 §2.1 不同。

### 4.2　只提升开轨道，绕开完整稠密性

上述前三点没有用稠密性。事实上若只掌握循环轨道表示，仍可直接满足 §2 的提升要求。选轨道代表给 $A^\circ$ 整数分次，次数记相对位移。$\operatorname{soc} A^\circ$ 为齐次理想，因为所有标量扭转 $a_d\mapsto t^d a_d$ 保持底，域无限。开轨道的 $\Lambda$ 模 $X$ 在全部标量扭转下同构。确实同构成立的 $t\in k^\times$ 是含单位的开子群，由不可约性必等于全群。

取有限个齐次生成元，绝对次数不超过 $b$，包含顶点幂等元。令 $n=\dim X$，取与特征互素、$q>2n(b+1)$ 的素数，$t$ 为本原 $q$ 次根。一个同构给出线性自同构 $u$ 使
\[
 u(xa_d)=t^d u(x)a_d.
\]
故生成元把 $u$ 的广义特征空间 $X_\lambda$ 送到 $X_{t^d\lambda}$。以非零空间为顶点，每个非零作用为一条带整数 $d$ 的有向边，反走记 $-d$。一条简单闭路的标记和是 $q$ 的倍数且绝对值至多 $nb$，必为零。沿生成森林赋予整数高度，所有边的高度差就是 $d$。合并等高空间给出 $X$ 的整数分次，不用无限阶域元素。按次数放回不同层即得上方有限支撑模，若原模不可分解，提升也不可分解。普通单模和移来的原像均开，所以均可提升。

这一补证移除了对所有模下推稠密性的依赖，保留了具体的无限循环轨道表示条件。对于非循环群不能照抄这一论证。

### 4.3　上方的遗传心

[Happel–Keller–Reiten，导言第 1 页](https://arxiv.org/pdf/math/0702302#page=1) 明确给出有限整体维数时 $D^b(\operatorname{mod}D)\simeq\underline{\operatorname{mod}}\widehat D$ 的三角等价，原始来源为 Happel 的重复代数定理。它与给定的普通加性稳定等价是两件事。

* **Euclidean**　由倾斜等价返回表示无限 Euclidean 遗传代数。取 $\mathcal I$ 为预内射部分，$\mathcal F$ 为其余部分，利用分离有 $\operatorname{Hom}(\mathcal I,\mathcal F)=0$ 和 $\operatorname{Ext}^1(\mathcal F,\mathcal I)=0$。相应分裂扭对的心为 $\mathcal F\oplus\mathcal I[-1]$。旧心遗传，故每个不可分解恰落在新心的一次整数移位。导出 $\tau$ 在投射处送到相应内射的 $[-1]$，在其余项按通常平移，故双向保新心。新心内任意两项的导出二次及更高 Hom 均为零，唯一需另看的二次项是上面的 $\operatorname{Ext}^1(\mathcal F,\mathcal I)$。用一次 Yoneda 扩张等于导出一次 Hom，将二步扩张的后段沿前段满射提升，得新心遗传。$K_0$ 有限秩来自有界心。§2 在这种表述下只用新心各移位间的 Hom 和分裂，不需另假设任意心都有导出实现等价。
* **tubular**　采用 Ringel 的 tubular extension 含义，其导出范畴等价于相应 tubular 典范代数的导出范畴，继而等价于加权射影线的凝聚层导出范畴。参见 [Oppermann，Remarks 2.1(1) 与 Fact 2.2，页 3](https://opperman.folk.ntnu.no/elliptic.pdf#page=3)，该处明确追溯 Ringel 第 5 章与 Geigle–Lenzing 第 4 节。[Jasso，定理 2.1(a)(b) 与页 12 的典范倾斜层](https://arxiv.org/pdf/1402.6036#page=11) 给出遗传性、正合的平移及 Serre 对偶。$K_0$ 秩由导出等价获得。这里不把任意有稳定管的自入射代数称为 tubular 型。
* **Dynkin**　有限型不能照搬上述 Euclidean 心，有限层中有投射端点。独立使用 [Chan–Koenig–Liu，定理 3.6 与推论 4.6](https://arxiv.org/pdf/1305.2576#page=11)。表示有限是稳定不可分解类有限，故跨端保持。无孤立部分的稳定 AR 箭图和平移由 §1 恢复，配置的定义只用该平移箭图的网格范畴。定理 3.6 将两端各自的单模系送到同一箭图上的配置，推论 4.6 给出配置等数。这里没有要求等价在箭上是 $k$ 线性的。孤立部分如 §1。

## 5　非标准 tubular 分支能独立补到哪里

### 5.1　原文的量词

[Białkowski–Skowroński，J. Math. Soc. Japan 56 (2004), 687–716，定理 1.1，页 687–688](https://www.jstage.jst.go.jp/article/jmath1948/56/3/56_3_687/_pdf#page=1) 以**任意基本连通自入射**为量词，假设域代数闭。它给出“与某一 tubular 型自入射代数同去底商”等价于以下三类的并。这里按同文 §2 页 689 的轨道表示定义读取第一项。

1. 本身是 tubular 型轨道代数。
2. 特征 3 的 $\Lambda_1,\Lambda_2$。
3. 特征 2 的 $\Lambda_3(\lambda)$，$\lambda\notin\{0,1\}$，以及 $\Lambda_4,\ldots,\Lambda_{10}$。

我只用从同去底商到上述并集的方向，不要求三类互斥，也不依赖“凡轨道代数都标准”的断言。该文 §§3–5 有分型证明，§3 命题 3.2 先处理相对 Nakayama 平移足够长的轨道，§4 定理 4.2 分类例外轨道，§5 逐型处理去底变形。它不包含从任意非 domestic 多项式增长得到同去底商前提的证明。

[Białkowski–Holm–Skowroński，Colloq. Math. 97 (2003)，页 35–40](https://www.impan.pl/shop/en/publication/transaction/download/product/87493#page=3) 的定理 1.1 是前一定理的非标准版本。表 1 对应的 $\Lambda_i^0$ 与 $\Lambda_i$ 同去底商，定理 2.1 给出 $\Lambda_i\rightsquigarrow\Lambda_i^0$。第 10 项不能按对称代数处理。下节只对这十组对应表项核对，未引用任意同去底商代表唯一。

### 5.2　逐项检查同一个代表的退化

把上篇定理 2.1 证明里的箭伸缩重写成降滤过。表内次序以字母为准，未出现的字母略去。$L,R$ 是唯一需取最低权部分的关系 $L=R$ 两端，列出它们的权，其余非单项关系在同一赋权下齐次。维数为两个实现的共同维数。

|表项|箭顺序|非负权|$\deg L,\deg R$|维数|
|---|---|---|---|---|
|1|$\alpha,\beta,\gamma$|$1,1,1$|$3,4$|14|
|2|$\alpha,\beta,\gamma$|$1,3,0$|$3,4$|11|
|3|$\alpha,\beta,\gamma,\sigma$|$1,1,1,1$|$2,3$|12|
|4|$\alpha,\beta,\gamma,\delta$|$1,1,0,0$|$2,3$|24|
|5|$\alpha,\beta,\gamma,\delta,\sigma$|$1,2,0,3,0$|$2,3$|14|
|6|$\alpha,\beta,\gamma,\delta$|$1,1,1,0$|$2,3$|22|
|7、8|$\alpha,\beta,\gamma,\delta,\sigma$|$1,1,1,1,1$|$2,3$|各 16|
|9|$\alpha,\beta,\gamma,\delta,\varepsilon,\xi$|$1,0,1,0,0,1$|$1,2$|28|
|10|$\alpha,\beta,\gamma,\delta,\xi,\sigma,\eta,\mu$|$1,0,1,0,0,1,0,1$|$1,2$|35|

例如第 4 项的 $\delta\beta\delta=\alpha\gamma$ 两侧同权一，而变形项 $\gamma\beta\alpha=\gamma\beta\delta\beta\alpha$ 左右分别权二和三。第 10 项只在 $\sigma\delta-\gamma\xi=(\sigma\delta)^2$ 取最低项，另两对等式均同权。第 3 项的参数 $\lambda$ 保持不动。

将权至少 $j$ 的路径之像张成 $F^j$，因箭理想幂零，这是有限乘法滤过。逐项核算给满射 $\Lambda_i^0\twoheadrightarrow\operatorname{gr}_F\Lambda_i$。两端维数相同，亦可由同去底商且两个基本自入射代数底维数相同得出。因此满射为同构。以适配滤过的基按权缩放，高权项系数乘参数正次幂，零纤维为上述伴随分次。这给出确实平坦的退化，且退化目标就是同去底商的那张表的右项。§3 的标记匹配可用，毋须假设同一个任意商同构保持置换。

**所得无条件范围**　只要已经知道 $A$ 与某个 tubular 型轨道代数同去底商，便有 $s(A)=s(B)$。不需要额外提供几何退化，不要求 $B$ 也属于这张表。此项依赖有原始分型证明的 2004 年定理 1.1 与表中同去底商资料，未复算该文全部例外箭图的完备性。

## 6　总分类的出处与实质缺口

### 6.1　按来源分层

|来源|实际定位及本次判定|
|---|---|
|[Skowroński，Math. Ann. 285 (1989), 177–199](https://doi.org/10.1007/BF01443513)|即京都综述 [Sk1]。§1.5 主定理以标准性为前提。原刊页面可核书目信息，本次未能从该刊取得逐页全文。主定理适用条件又由下列 Pastuszak 与 Asashiba 的全文独立定位。不能把该刊论文列作非标准全部情形的证明。|
|[Pastuszak，§8 页 31 定理 8.1 前及其证明](https://arxiv.org/pdf/1801.05979#page=31)|对表示无限**标准**多项式增长输入，明确使用 domestic 时 $D$ 为 Euclidean 型倾斜、非 domestic 时 $D$ 为 tubular，且群为可容许无限循环。其 [54] 是 1989 年论文，[55] 是 2006 年综述。这是需要的单向引述，定理 8.1 自己的结论是 Krull–Gabriel 维数。|
|[Skowroński，Contemp. Math. 406 (2006), 169–238](https://doi.org/10.1090/conm/406/07658)|即 [Sk4]，篇名为 *Selfinjective algebras: finite and tame type*。本次核到书目及作者后文的定位，没有取得本章可逐页核验的全文。因此不虚列章内定理号，也不称已检查其完整证明。同期 [ICTP 讲义，末页文献 Sk3](https://webusers.imj-prg.fr/~bernhard.keller/ictp2006/lecturenotes/skowronski.pdf#page=67) 把另题 *Classification of selfinjective algebras of polynomial growth* 列为准备中。两份资料不能互换。|
|[Skowroński，京都综述定理 5.2，印刷页 79](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1709-09.pdf#page=12)|定理前明确使用 *announced*。正文列多项式增长、与 Dynkin 或 Euclidean 或 tubular 型同去底商、与非负 Euler 的拟倾斜严格正循环轨道同去底商三条件等价。下一段另称所取拟倾斜型代表唯一且是原代数的几何退化。此处没有证明。唯一性按该文 §4 字面定义有反例，见 §6.2。|
|[Oberwolfach Preprint 2010-18，导言印刷页 2–3 及文献 44、51](https://publications.mfo.de/bitstream/handle/mfo/1173/OWP2010_18.pdf?isAllowed=y&sequence=1#page=5)|提及去底与几何变形的组合，引文回到 1989、2006 两项。正文 §6 对已知轨道研究相应分支，不能据此独立推出全体多项式增长具有这样的轨道代表。|
|[Holm–Skowroński，Glasgow Math. J.，页 278 与文献 38–40](https://d-nb.info/1211030776/34#page=2)|正文使用已证明的说法，但直接的全分类证据 [38] 是标为 *in preparation* 的稿件。[39]、[40] 另列 1989 年论文和 2006 年综述。故此处是存在性主张的重要旁证，未给出可检查的独立证明。|
|[Białkowski 2013 报告，第 15、17 张](https://www.math.nagoya-u.ac.jp/~iyama/Yamagata65/Bialkowski.pdf#page=16) 及 [Białkowski–Erdmann–Skowroński，J. Algebra 443 (2015), 200–269](https://doi.org/10.1016/j.jalgebra.2015.05.033)|报告把 domestic 与非 domestic 两个方向归给 1989、2006，再用于周期性。期刊摘要的对象是已给多项式增长时的周期代数判别，着重证明 tubular 去底变形推出周期。既不能预设任意非 domestic 输入已周期，也不能从同一分类引出的周期性逆用来认证分类。本次期刊部分只核到摘要，没有把报告当作期刊全文。|

### 6.2　需要修正与不能混用的反例

[Asashiba 2026 年 11 月修订本，Theorem A 及 §1](https://arxiv.org/html/2610.34119v2#S1) 对特征不为 2 的 $\Omega(1)$ 给出可容许无限循环的重复 Kronecker 轨道表示，并证明它仍非标准。它指出早期非标准性证明的缺口，反驳了“Euclidean 轨道型推出标准”的方向及 1989 年 §2.1 的标准性结论。它并未反驳以标准性为假设的 §1.5 主定理。这也是本文不将“有合适轨道表示”改写成“标准”的理由。该文为预印本，计数的修正不依赖接纳它的非标准性证明。

另有一个不依赖该证明的直接反例，见[第 249 稿](249-orbit-uniqueness.md)。同一四维局部代数的去底商，可以来自两个不同构的拟倾斜型轨道代数，甚至两者都在原代数轨道闭包内。因而定理 5.2 后的唯一性按字面不能用，换一个同去底商代表也不能保证退化方向。这个反例没有否定定理 5.2 内的存在性。§5 选择配对的同一表项恰好避开了这点。

关于 domestic，[Bocian–Holm–Skowroński，定理 2.1 与末页书目](https://arxiv.org/pdf/math/0507433#page=5) 把非标准表示无限 domestic 写为 $\Omega(T)$ 族，援引去底变形工作及另一份当时的预印本。可查到[专论 Euclidean 去底变形的后续论文](https://doi.org/10.1080/00927870600877902)。由于上述更正，不能假设这族和 Euclidean 轨道族互斥。当前项目已有独立 domestic 结论，拼接时直接使用该结论，不要求由这两份文献推出 domestic 的全部标准性分解。

[Ladkani，Remark 7.10](https://arxiv.org/pdf/1608.00321#page=41) 与[指数增长的周期例](https://arxiv.org/pdf/1309.2708#page=2) 涉及更大的 tame 全周期范围。它们防止把全周期或全稳定管直接替代多项式增长，不能用来否定这里的有限增长分类。检索未找到为非标准、非 domestic 的全覆盖方向补出证明的勘误或后续全文。这是本次可以核验的文献边界，不能据此声称从未发表。

## 7　可以采用的定理版本

**计数定理本身通过。** 在代数闭域上，对任意有限维自入射对端，普通加性稳定等价保持下列已知端各块的非投射单模数。

* 表示有限块，及按本项目另有结论的 domestic 块。
* 具有 §2 双向维数覆盖且两套标号能提升的块。特别包括 §4 中的 Euclidean 和 tubular 重复轨道块。按 1989 年主定理所需的单向引用，也包括标准多项式增长的表示无限块。
* 与上述表示无限轨道块同去底商且能匹配投射顶底置换的块。能同时给出同一代表的几何退化即足够。由 §5 的分型原始定理，和任一 tubular 型轨道代数同去底商即已足够。

**全部多项式增长的结论有一个尚未独立核实的分类输入。** 接受已有的 domestic 结论后，最少只需补下列单方向，连唯一性和总退化声明都无需假定。
\[
 \begin{gathered}
 A\text{ 基本连通、自入射、非标准、非 domestic、多项式增长}\\
 \Longrightarrow A/\operatorname{soc}A\simeq
 (\widehat D/\langle\gamma\rangle)/\operatorname{soc}(\widehat D/\langle\gamma\rangle)
 \quad\text{对某个 tubular }D\text{ 及可容许无限循环作用。}
 \end{gathered}
\]
标准分支、十组去底变形、周期性判别各自的已核内容没有推出这条前提。若明确引用所宣布的这一方向，全部多项式增长的结论随即成立。若要求每项分类有可定位的完整证明，本次不建议无条件写“已独立复核全部多项式增长”。这并非找到该计数结论的反例。

本报告对应的审稿范围是项目 2 的 StAR-tame-hereditary-lift、StAR-tame-polynomial、StAR-socle-open 三份 2026 年 12 月 28 日稿中此次计数所需的链条。遗传商秩及其他后续一般计数草稿不在上述证明的依赖链中。
