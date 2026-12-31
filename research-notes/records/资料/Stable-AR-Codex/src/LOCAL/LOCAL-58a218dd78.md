# 正分次交换局部端不存在等长角两点伙伴

2026-12-16。独立研究稿，建议重点复核。这里给出第 50 项之后的一个排除定理。特征零用在导子与整数分次的转换。分次从一开始只假设在交换局部端上。没有预设等价保分次，也没有预设两点代数的箭的次数为正。

**定理。** 设 $k$ 为特征零代数闭域，$A$ 是有限维非半单交换局部自入射 $k$-代数，有整数分次
\[
             A=\bigoplus_{i\ge0} A_i,\qquad A_0=k .
\]
不存在满足下列条件的 $B$。

* $B$ 是基本连通两点对称代数，与 $A$ 有实际 Morita 型稳定等价。
* 有一个本原幂等元 $e$ 满足 $\dim eBe=\dim A$。

**独立入口。** 以下证明只用等长角论证的结论 $E=eBe\cong A$ 及另一点 $f=1-e$ 无环箭。所以，也可直接以下述较强的假设为起点，完全略去第 50 项，即给定 $E\cong A$ 且 $B/BeB=k$。其余证明不使用第 43–49、51–53 项的刚性、变形、整数形状或长度限制。尤其没有先假定角间模的首次自扩张有限。第 54 项的 bar 比较在 §4 重新给出所需的分次形式。

**思路。** 先把 $E$ 的 Euler 导子延拓到 $B$，再沿给出的等价双模在交换局部端恢复正分次。这一步允许 $B$ 有任意负次数。证明中比较两个不变量。
一方面，在分次稳定 Grothendieck 群上，$B$ 的 Cartan 行列式必须是 $A$ 的 Hilbert 多项式乘一个次数严格为正的单项式。
另一方面，按内部次数检查取角的首个异常同调，证明所有正次 $\operatorname{Tor}^E_i(fBe,eBf)$ 都只有正内部次数。这使同一个行列式的常数项等于一。

## 1. 从角延拓分次

记 $X=fBe,\ Y=eBf,\ F=fBf$。$E$ 取给定的正分次，设其最高次为 $s>0$。单底恰为 $E_s$，因正次部分为根基且单底一维。任何对称化迹在 $E_s$ 上非零。

[导子检测 §2](LOCAL-c8047ed3ab.md) 说明 $HH^1(B)\to HH^1(E)$ 单射。由等价及 $E\cong A$，两边等维，所以是同构。取 $B$ 的导子 $\delta$，使之消去 $e,f$，且在 $E$ 上等于 Euler 导子。因 $E$ 交换，没有内导子误差。这个延拓不需要 $X$ 刚性。

把 $\delta$ 换成其半单部分。确实，广义特征空间的乘积落在特征值之和的广义特征空间，故半单部分仍为导子，且不改变在 $E$ 上的取值。此时 $X$ 是若干特征值模 $\mathbb Z$ 的同余类子模的直和。它不可分解，理由如下。$fBf$ 在 $X$ 上的像含有 $\mathcal P_E(X,X)$，由 $Y\cong\operatorname{Hom}_E(X,E)$ 的乘法配对即知。故 $X$ 无非零投射直和项，否则所对应的幂等投影属于根基 $XY$ 的像。又 $X$ 非零，因 $B$ 连通且对称。限制的稳定中心计算可直接用[导子检测 §1 的式 (1)](LOCAL-c8047ed3ab.md)，得 $\underline{\operatorname{End}}_E X$ 是局部环 $E$ 的商。因此 $X$ 不可分解。

在 $X$ 上只有一个模 $\mathbb Z$ 同余类，通过加上 $\lambda[f,-]$ 使其特征值均为整数。$Y$ 的次数也为整数，因为每个非零齐次 $y\in Y$ 都有齐次 $x\in X$ 使 $yx\ne0$，该乘积在 $E$ 上次数是整数。$F=kf+XY$ 同理。于是得到 $B$ 的整数分次，依旧写 $\delta$ 为其 Euler 导子。

$B$ 有只在次数 $s$ 非零的对称化迹。为此取原有迹在次数 $s$ 的分量。它仍然对称。在 $e$ 点的单底上非零，因为 $e$ 角的单底就是 $e$ 点的双侧单底。$f$ 点的单底生成元属于 $XY$，其在交换子商中可用 $YX$ 中的齐次元代表。更直接地，取一个 $X$ 的齐次右 $E$-单底元 $x$，选齐次 $y\in Y$ 使 $yx\ne0$。因 $yx$ 属于 $E_s$，$xy$ 亦在次数 $s$。又 $xy$ 被 $\operatorname{rad}F=XY$ 右消去，因为 $YX\subseteq J_E$。原有迹在 $xy$ 上等于其在 $yx$ 上的值而非零。故 $xy$ 张成 $F$ 的单底，也就是 $f$ 点的双侧单底。这个次数 $s$ 的迹在两点单底上均非零，故非退化。取内部次数增加 $d$ 的平移记为 $\langle d\rangle$。现在 $Y\cong D_k X\langle s\rangle$ 为分次模。

## 2. 恢复对端的正分次与等价的分次提升

取实现等价的双模 $\,{}_B N_A$ 及逆双模 $\,{}_A M_B$，有
\[
     N\otimes_A M\cong B\oplus Q,\qquad
                        M\otimes_B N\cong A\oplus P ,
\]
其中 $Q,P$ 分别为包络代数投射模。由[导子检测 §2 的联络与迹](LOCAL-c8047ed3ab.md)，有 $A$ 的导子 $\partial$ 和 $N$ 的线性算子 $H$ 满足
\[
 H(bna)=\delta(b)na+bH(n)a+bn\partial(a),\qquad
 \partial(t_N(b))=t_N(\delta b),
\]
其中 $t_N$ 是 $b$ 在右 $A$-自由模 $N$ 上作用的矩阵迹。这里只把 $A$ 当作无分次代数。

限制给出线性同构
\[
                            t_N:J_E\longrightarrow J_A .             \tag{1}
\]
事实上对任意 $a\in J_A$，将其在右 $B$-投射模 $M$ 上的左作用补零到 $B^l$，取对角元之和 $b\in B$。模根基后，每个矩阵分量都是幂零矩阵，因为左乘 $a$ 幂零，故 $b\in J_B$。在张量 $N$ 后取迹，正则项贡献 $a$，投射双模项贡献零，因为每一份 $A\otimes_k A$ 上取到的是幂零元在 $A$ 上的普通迹。于是 $t_N(b)=a$。在 $B/[B,B]$ 中非对角块为零，而 $J_F=XY$ 可换序到 $YX\subseteq J_E$。矩阵迹消去交换子，因此 $t_N(J_E)$ 包含 $J_A$。$E\cong A$ 给出维数相等，得到 (1)。

因此 $\partial$ 在 $J_A$ 上与 $E$ 的正次数 Euler 算子共轭。特征零下它给出 $A$ 的一个正分次，零次为 $k$，Hilbert 多项式与 $E$ 的一样，记为 $a(t)$。此处无需证明 $t_N$ 保乘法。顺便，(1) 使 $E\to B/[B,B]$ 单射，因 $e$ 在顶商中非零。由两个对称化迹对偶，$Z(B)\to E$ 为满射，注意 $B$ 的迹限制到 $E$ 是其对称化迹。由导子检测的稳定端环公式，$X$ 为稳定砖。故
\[
                    Be\otimes_E eB\xrightarrow{\sim}BeB              \tag{2}
\]
由乘法给出，见[单模首次自扩张 §1](LOCAL-d720f5486a.md)。也可直接计算，$F$ 在 $X$ 上的作用核是 $F$ 的单底，$\mathcal P_E(X,X)$ 为 $XY$ 的像。故 $\dim(X\otimes_E Y)=\dim\operatorname{End}_E X=1+\dim\mathcal P_E(X,X)=\dim J_F$，而乘法本已满到 $J_F$。

对 $H$ 按广义特征空间分解。左右乘齐次元使特征值各增加其次数。在每个模 $\mathbb Z$ 的同余类选一个代表并减去，便得到与两侧相容的 $N$ 的整数分次。可以取 $M=D_k N$，用对偶分次。关于取对偶作逆的条件，见 [Hu–Xi, Lemma 3.1](https://arxiv.org/pdf/1412.7301)。开始可先去掉投射双模直和项，两个代数均对称，无半单块，半单商分裂。

以上两张量的分解可以取为分次分解，其中正则双模允许一个整体平移。说明如下。遗忘分次后若有非零投射直和项，看相应的包络代数本原投射 $T$ 的单底。$T$ 可取为齐次幂等元所给的投射，单底是齐次单模。从 $T$ 到张量模的直和嵌入取一个在单底上非零的齐次分量，仍是单射，平移后由内射性分裂。把收缩取零次分量即得分次分裂。逐个去掉后，遗忘分次只剩正则双模。它不可分解，因为代数连通。两种分次差整体平移，因为普通同构和逆的齐次分量复合为恒等的和，局部自同态环保证其中有一个可逆。这样两个双模可用在分次稳定范畴上，互逆到整体次数平移。张量保分次投射，因为遗忘后投射的分次模也分次投射，此点取提升的零次分量即可。

尤其分次稳定 Grothendieck 群按平移成为 $\mathbb Z[t,t^{-1}]$-模，同构成立。还得到保内部次数的
\[
                       HH^j(B)\cong HH^j(A)\qquad(j>0).
\]
理由是左右张量对分别左右投射的分次双模给出稳定 Hom 的等价，互逆复合只差整体平移及投射双模直和项。正则双模的像为一个正则双模的平移，计算自扩张时两边的平移相消。各次合痕可由分次包络代数投射盖计算。注意 $A$ 的约化上链次数 $j>0$ 时，输入的总内部次数至少为 $j$，输出至多为 $s$。故
\[
              HH^j(B)_w=HH^j(E)_w=0
                      \qquad(j>0,\ w\ge s).                         \tag{3}
\]

## 3. 取角锥的非正内部次数

以下 $[i]$ 表示同调平移，$\langle w\rangle$ 表示内部次数平移。写 $\operatorname{Ext}$ 时保留全部内部次数。取 $R=B/BeB=D_k S\otimes_k S$，$S$ 为集中在零次的 $f$ 点右单模。写
\[
 Be\otimes_E^{\mathbf L}eB\longrightarrow B\longrightarrow\Gamma
                                              \longrightarrow .
\]
由 (2)，$H_0\Gamma=R,\ H_1\Gamma=0$。对 $j\ge2$，
\[
 H_j\Gamma=R\otimes_k V_j,\qquad
                 V_j=\operatorname{Tor}^E_{j-1}(X,Y).
\]
因 $e$ 在任一侧作用后乘法是拟同构，正次同调的作用经 $R$。我们要证明
\[
                     (V_j)_w=0\qquad(j\ge2,\ w\le0).                 \tag{4}
\]

若不然，取最小的这种 $j$，写 $V_j$ 中一个非零齐次商为 $k\langle w\rangle$，$w\le0$。先证
\[
    \operatorname{Tor}^B_l(S,D_k S)\text{ 只有严格正的内部次数}
                                    \qquad(1\le l\le j).              \tag{5}
\]
由 $S e=0$，$S\otimes_B^{\mathbf L}\Gamma\simeq S$。用第一象限谱序列
\[
 E^2_{p,q}=\operatorname{Tor}^B_p(S,H_q\Gamma)
                               \Longrightarrow H_{p+q}(S).
\]
从 $(l,0)$ 发出的微分目标为 $(l-a,a-1)$，$2\le a\le l$。此处 $a-1<j$，故由极小性和对 $l$ 的归纳，目标没有非正次数。也没有微分进入 $(l,0)$，所以非正次部分会一直保留到极限，而该处极限为零。$H_0\Gamma=R$ 给出 (5)。

下面给出从 (5) 到 Hochschild 核的论证。记 $C_i$ 为 $\Gamma$ 的保留同调次数 $0,\ldots,i$ 的标准截断。有三角
\[
      R\otimes V_j[j]\longrightarrow C_j\longrightarrow C_{j-1}
                        \xrightarrow{\ \gamma\ }R\otimes V_j[j+1].
\]
接所选的齐次商得到 $\gamma_w:C_{j-1}\to R\langle w\rangle[j+1]$。我们断言它由自然投影 $C_{j-1}\to R$ 和某个内部零次的
\[
                  \alpha:R\longrightarrow R\langle w\rangle[j+1]
\]
复合而得。事实上对 $1\le l<j$，
\[
     \operatorname{Ext}^{j+1-l}_{B^e}
          (R\otimes V_l,R\langle w\rangle)_0=0,
\]
这里置 $V_1=0$。因为 $V_l$ 只在正次，$w\le0$，而
$\operatorname{Ext}^b_{B^e}(R,R)$ 在 $1\le b\le j$ 只含负次。最后一条用左右单模投射分辨率的外张量、(5) 与域上的 Künneth 公式即可。沿截断三角归纳给出所需分解。并且 $\alpha p=0$，其中 $p:B\to R$，因为 $p$ 可以通过 $B\to C_j$ 提升，前后两箭复合为零。

令 $\iota:R\to B$ 送 $1$ 到 $f$ 处单底生成元，次数为 $s$。§4 将证明
\[
                 \iota[j+1]\alpha=0
\]
在忘记内部次数后成立，故相应的齐次类也为零。由此 $R\otimes V_j\to R\langle w\rangle\xrightarrow{\iota}B$ 在上面三角中可以延拓到 $C_j\to B[j]$，它的内部次数为 $s-w\ge s$。此态射在同调 $H_j$ 上非零，故预复合 $\Gamma\to C_j$ 仍非零。

最后对定义 $\Gamma$ 的三角向 $B$ 取 Hom，导出取角伴随给出保持内部次数的正合列
\[
      HH^{j-1}(E)\longrightarrow
          \operatorname{Hom}_{D(B^e)}(\Gamma,B[j])
                          \longrightarrow HH^j(B).
\]
$j\ge2$，故两端在内部次数 $s-w$ 均为零，见 (3)。这与刚构造的非零态射矛盾，证得 (4)。

## 4. 核对两端的连接映射

令 $d=j+1$。忘记目标上的次数平移，$\alpha$ 作为次数 $d$ 的 Ext 类，内部次数 $-w\ge0$。外张量分辨率给出的 $d$ 次 Ext 分解中，凡左右同调次数都为正的项，两个次数都不超过 $j$，故由 (5) 两个因子的内部次数都严格为负。于是 $\alpha$ 只含 $(d,0)$ 和 $(0,d)$ 两个端点的类。这正是[第 54 项 §2](LOCAL-e2a5dc90d6.md)的比较所需要的条件，此处不假设 $d$ 是普通自扩张的首次非零次数。

为独立核验，写 $K=ke\oplus kf$，$J=J_B$，以下未标下标的张量均在 $K$ 上。取左、右单模的约化相对 bar 分辨率
\[
 Q_a=B\otimes J^{\otimes a}\otimes D_k S,\qquad
 P_b=S\otimes J^{\otimes b}\otimes B .
\]
记 $T_l=S\otimes J^{\otimes l}\otimes D_k S$，取内部微分。两端点的代表可写成 $T_d$ 上的两个上圈 $u,v$。预复合 $p$ 时，把双模 bar 串在每处切开，切点取 $f$，得到 $Q\otimes_k P$ 的元素。此映射由 bar 对角复合中间的商 $p$ 给出，各切分均为正号。端点的两项于是给出 $u+v$，其所在复形为 $D_k T$。由 $\alpha p=0$，这个和是上边界。

后复合 $\iota$ 时，取次数 $s$ 的对称化迹 $\lambda$，使 $\lambda(\iota(1))=1$。用
\[
 \operatorname{Hom}_{B^e}(Q\otimes_k P,B)\cong D_k(P\otimes_B Q),
 \qquad z\longmapsto\big(p_b\otimes q_a\mapsto
                         (-1)^{ab}\lambda(z(q_a\otimes p_b))\big).
\]
交换复形的符号在两个端点均为正。用链映射 $T\to P\otimes_B Q$，在每个切点放入 $1_B$，把左右两段分别放在 $P,Q$。各切分取正号。相邻切分中向中间乘一个根基元的两项系数为 $(-1)^b$ 和 $(-1)^{b-1}$，相消。与一侧增广复合为恒等，增广为拟同构，故链映射亦为拟同构。其上读到的两个端点仍为 $u+v$，因而 $\iota[d]\alpha=0$。整个比较的符号只由同调次数决定，内部整数分次不引入额外 Koszul 符号。

## 5. 两次计算 Cartan 行列式

对分次空间 $V$ 令 $v(t)=\sum_i\dim V_i\,t^i$。按 $e,f$ 写
\[
 C_B(t)=\begin{pmatrix} a(t)&y(t)\\ x(t)&F(t)\end{pmatrix},
\]
其中 $F(t)$ 为第二角的 Hilbert 多项式，允许 Laurent 次数。由 (2)，$X\otimes_E Y\cong J_F$。用 $E$ 的严格正根基次数和约化 bar 复形，得到在整数 Laurent 级数环中
\[
    \frac{x(t)y(t)}{a(t)}
         = F(t)-1+
            \sum_{i\ge1}(-1)^i\operatorname{Hilb}
                              \operatorname{Tor}^E_i(X,Y).
\]
因为第 $i$ 项的最小可能内部次数至少为 $\min\deg X+\min\deg Y+i$，故每次只有有限项，取 Euler 和合法。由 (4)，
\[
       \frac{\det C_B(t)}{a(t)}
         = 1-\sum_{i\ge1}(-1)^i\operatorname{Hilb}
                              \operatorname{Tor}^E_i(X,Y)
                                       \in 1+t\mathbb Z[[t]].        \tag{6}
\]
特别行列式无负次，常数项为一。

反过来，分次稳定 Grothendieck 群由各普通分次单模及其平移生成，关系为各本原投射的分次组成列。确实，普通分次模的 Grothendieck 群由组成重数自由生成，稳定范畴的三角来自短正合列，再令投射为零即可。根基齐次，顶商在零次，所以这给出 $\mathbb Z[t,t^{-1}]$ 上以 $C_B(t)$ 或其转置为关系矩阵的呈示。另一端是以 $a(t)$ 为唯一关系的循环模。由 §2 的分次稳定等价，两模同构。比较零阶 Fitting 理想，得到
\[
                        \det C_B(t)=\pm t^c a(t),\quad c\in\mathbb Z .
\]
分次对称化迹给出 $C_B(t)=t^s C_B(t^{-1})^{\mathsf T}$，同时 $a(t)=t^s a(t^{-1})$。从而 $2c=s$。这与 (6) 给出的 $c=0$ 及 $s>0$ 矛盾。定理得证。

**范围与依赖。** 如直接假设 $E\cong A$ 和 $f$ 无环箭，证明只用双模联络、导子检测、单底配对和本篇的三角计算。将假设降到单独的维数相同才调用[第 50 项](LOCAL-73e10e70cc.md)。整个论证允许 $X$ 的正次自扩张全部为零，此时 (6) 的右侧直接等于一。没有排除两角维数均大于 $L$ 的情形，没有把不具正分次的代数换为相伴分次代数，也没有得到任意普通稳定等价的结论。
