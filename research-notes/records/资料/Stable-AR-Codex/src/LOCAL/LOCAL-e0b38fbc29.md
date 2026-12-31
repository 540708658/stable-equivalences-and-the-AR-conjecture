# 两点伙伴中角间模的开轨道与等长交叉模的排除

2026-12-16。研究推导，供独立复核。设 $k$ 为特征零代数闭域，$A$ 为非半单有限维交换局部自入射代数，$L=\dim_k A$。设基本连通两点对称代数 $B$ 与 $A$ 有 Morita 型稳定等价，且
\[
               C_B=\begin{pmatrix}L&Lq\\Lq&Lq^2+1\end{pmatrix},
                         \qquad q\in\mathbb Z_{\ge1}.                  \tag{1}
\]
取右模，记 $E=eBe,\ F=fBf,\ X=fBe,\ Y=eBf$，其中 $e,f$ 依次为两个本原幂等元，$e+f=1$。

**定理。** $E\cong A$，$X$ 是 $E$ 上的稳定砖。$X$ 在固定维数的 $E/\operatorname{soc}E$ 表示簇上有开轨道。写 $t=\dim\operatorname{top}_E X,\ s=\dim\operatorname{soc}_E X,\ r=\dim\operatorname{rad}E/\operatorname{rad}^2 E$。从 $\operatorname{soc}X$ 到 $\operatorname{top}X$ 的线性映射空间内，有一个维数为 $r$ 的线性子空间，每个非零映射的秩都是 $q$。特别地
\[
                                     q\ne1.                            \tag{2}
\]

所以当两点的 Cartan 矩阵为 $\left(\begin{smallmatrix}L&L\\ L&L+1\end{smallmatrix}\right)$ 时，实际等价不可能存在。不再限制 $r+1$ 的因子或中心比较的误差。这比 [原先用二阶子式的限制](LOCAL-b90203532b.md) 强。本文没有证明 (1) 的全部 $q$ 不可能，更未将一般两点情形预设成 (1)。

**依赖。** 首先用 [等长本原角的识别与中心提升复核](LOCAL-b6dbf20980.md) 得 $E=eZ(B)\cong A$ 及两个点均无环箭。再由 [交换局部端的导子检测](LOCAL-c8047ed3ab.md) 得 $X$ 是稳定砖，且 $HH^1(B)\to HH^1(E)$ 单。这里 $X$ 非零，被 $E$ 的底消去，故没有投射直和项。由于实际等价给出 $HH^1(B)\cong HH^1(A)$，见该篇 (4)，而 $E\cong A$，这个限制映射实际上是同构。

主要思想是让 $X$ 的变形带动整个 $B$ 变形。用双模从 $B$ 一侧反向提升出交换局部一侧的变形，再在几何一般纤维使用同一个等长角识别定理。最后取参数导数，直接在幂级数环内解线性方程。这一步不把一般纤维上的同构矩阵当成整系数矩阵。

## 1. 从角间模的变形得到对称代数族

置 $R=k[[z]],\ K=k((z))$，$\overline K$ 为代数闭包。取任意 $R$-有限自由的 $E_R=E\otimes_k R$ 右模 $\mathcal X$，特殊纤维为 $X$，并要求 $I=\operatorname{soc}E$ 消去 $\mathcal X$。记 $\mathcal Y=\operatorname{Hom}_{E_R}(\mathcal X,E_R)$，通过 $B$ 的对称化迹 $\lambda$ 在 $E$ 上的限制，这就是 $\mathcal X$ 的 $R$-对偶。两纤维都与取对偶相容。

考虑 $\mathcal X\otimes_R\mathcal Y\to\operatorname{End}_R\mathcal X$，$x\otimes y\mapsto x y$，这里 $x y$ 表算子 $u\mapsto x y(u)$。记其像为 $\mathcal P$。到域上的纤维，重新作此复合所得为投射分解空间。其维数从特殊到一般只能增加，普通自同态维数只能减少。但特殊纤维两数之差为一，一般纤维仍被 $I$ 消去，故两数之差至少为一，必须分别相等。用一个单位最大子式消元，$\mathcal P$ 是底空间的自由直和项，换底后恰为所需的投射分解空间。普通端环也同样与换底相容。

用 $R$-双线性形式
\[
                 \langle x y,p\rangle=\lambda(y(p x)),\qquad
                             p\in\mathcal P .
\]
取 $p=x'y'$ 可知这是对称式，故良定义，并有 $\langle ab,c\rangle=\langle a,bc\rangle$。特殊纤维非退化，因为 $\lambda\circ y$ 遍历全部底空间的对偶，故在 $R$ 上完美。置
\[
 \begin{gathered}
      \mathcal F=R f\oplus\mathcal P\oplus R \sigma,\qquad
      (p+c\sigma)(p'+c'\sigma)=pp'+\langle p,p'\rangle\sigma,\\
      \mathcal B=\begin{pmatrix}E_R&\mathcal Y\\
                                 \mathcal X&\mathcal F\end{pmatrix}.
 \end{gathered}
\]
$f$ 是第二角单位，$\mathcal F$ 通过算子作用于 $\mathcal X$，以预复合作用于 $\mathcal Y$。两种剩余乘法为 $y\cdot x=y(x)$ 及 $x\cdot y=x y+\lambda(y(x))\sigma$。结合律来自 $(x\cdot y)x'=x y(x')$、对偶式及上述双线性配对的定义。没有要求 $\mathcal P$ 交换。取第一角的 $\lambda$ 与第二角的 $\sigma$ 系数相加，得到完美对称化迹。

特殊纤维就是原来的 $B$。由 $Y=\operatorname{Hom}_E(X,E)$ 和 $\operatorname{rad}F=XY$，将 $c\in\operatorname{rad}F$ 送到它在 $X$ 上的作用加 $\lambda(c)\sigma$。若两部分都为零，则 $\lambda(cF)=0$，故 $c=0$。作用像是 $\mathcal P$ 的特殊纤维，而 $\operatorname{soc}F$ 消去 $X$ 且迹非零，所以这是同构。配对和交叉乘法都由原来的乘法及 $\lambda$ 恢复。

在几何一般纤维上，记模、代数为 $X',B'$ 等。$X'$ 稳定端环仍为域，所以不可分解。其投射分解理想包含在普通端环的根基内，因而幂零。故 $F'$ 局部，第一角仍为 $E_{\overline K}$。两个幂等元不等价，因为 $Y'X'$ 在第一角根基中。两种非对角乘积仍分别张满两角的根基，因为特殊纤维如此，对满射用 Nakayama 引理即可。由此 $B'$ 基本连通、对称、两点无环箭且 Cartan 矩阵仍为 (1)。

还有
\[
                         \dim_{\overline K} Z(B')=L+1.               \tag{3}
\]
确实，$E_{\overline K}$ 的每个根基元的乘法在 $X'$ 上稳定为零，因它是幂零标量。可在 $\operatorname{rad}F'$ 取给出相同作用的元素 $c$。于是 $c$ 与全部 $xy$ 交换，这是因为 $cx=xa$ 和 $yc=ay$，其中 $a$ 为该根基元。故 $(a,c)$ 属于全中心。投影到第一角满，核为 $F'$ 中杀掉 $X'$ 的中心元，恰为 $\overline K\sigma$，这就证明了 (3)。

## 2. 反向提升到 $A$，并识别一般纤维

以下重写《稳定AR猜想-局部形变中由一般纤维的SMS得到特殊纤维的计数》§§2–3 的子代数提升，用的是与该处相反的一端。从一开始给定真实等价，故不使用该记录 §1 的实现命题。

取 [等长角识别](LOCAL-b6dbf20980.md) §2 的双模 $\,{}_B N_A$。左 $B$-投射模 $N$ 是 $Be_i$ 的直和，将它按同一重数提升到左 $\mathcal B$-投射模 $\mathcal N$。令
\[
              \mathcal D=\operatorname{End}_{\mathcal B}(\mathcal N)^{\mathrm{op}} .
\]
它是有限自由 $R$-代数，由角的矩阵给出，特殊纤维记为 $D$。由 (3) 型的双伴随分解，$A\subset D$ 是右作用的含幺嵌入，$D/A$ 是投射兼内射的 $A$-双模。

在 $\mathcal D$ 内提升 $A$ 为含幺、作为 $R$-模为直和项的子代数 $\mathcal A$。若已提升到模 $z^m$，任取包含单位的一组基的提升到模 $z^{m+1}$。相乘后模掉提升子空间的缺陷落在 $z^m$ 层，对应一个规范化二次上链 $A\otimes_k A\to D/A$。由结合律是圈，改变基的 $z^m$ 项即加上余边界。因 $D/A$ 是内射双模，$HH^2(A,D/A)=0$，故可校正。单位可保持不变，因为规范化的余边界来自在单位上为零的一次上链。逐阶保持基的相容性，取极限即得所需子代数。

$\mathcal N$ 在右边是自由 $\mathcal A$-模。提升特殊纤维的一组自由基给出自由模到它的映射，底环上模 $z$ 为同构，即为同构。$\mathcal D$ 有自然对称化迹，从 $\mathcal B$ 的对称化迹在投射模端环上取矩阵迹得到，限制到 $\mathcal A$ 仍完美。为说明最后一句，只需检查特殊纤维。在 $D\cong A\oplus P$ 的双模分解下，$D\to D_k D$ 是双模同构，$P$ 和其对偶投射，故限制 $A\to D_k A$ 是稳定双模同构。$A$ 作为正则双模不可分解且非投射，故此限制已是实际同构。由底环的行列式判据得 $\mathcal A$ 对称。

两个方向的作用嵌入
\[
     \mathcal A\longrightarrow\mathcal D,\qquad
     \mathcal B\longrightarrow\operatorname{End}_{\mathcal A}(\mathcal N)
\]
在底环上均为分裂单射，因模 $z$ 后为单射。余核为有限自由 $R$-模，模 $z$ 后是相应的投射双模，故余核本身为投射双模。可将特殊纤维的投射模写为本原外积投射项的直和，用已选的 $\mathcal B$ 幂等元或 $\mathcal A$ 一侧的单位提升，再从此投射模提升特殊纤维上的同构，底环上用模 $z$ 的同构判定即得。又余核投射使上述两列在双模意义下分裂。两代数对称，取 $\mathcal N$ 的 $R$-对偶作逆向双模，由两端 Hom 与张量的同构，几何一般纤维 $A',B'$ 之间仍为 Morita 型稳定等价。

这里不能直接假设 $A'$ 局部或交换。考虑根基类
\[
                 \frac{\operatorname{rad}B'}{[B',B']}
             \longrightarrow
                \frac{\operatorname{rad} A'+[A',A']}{[A',A']} .
\]
这是双模迹转移给出的单射。事实上在任意简单模上取迹，根基元张量后仍作用幂零，故投到半单商的每个矩阵块的迹均为零。矩阵块中无迹矩阵恰为交换子空间。反向转移复合后投射双模项在根基上贡献零，故得单射。由 (3) 及对称性，左边维数为 $L-1$。右边不超过 $\dim\operatorname{rad} A'$，而 $\dim A'=L$。所以 $A'$ 的半单商维数一，且 $[A',A']=0$，因为此时全部交换子都在根基中，比较维数可知。$A'$ 因此是交换局部非半单自入射代数。

现在对几何一般纤维使用等长角识别定理，全部假设均已验证，得到
\[
                         A'\cong e B' e=E_{\overline K}
                                      \cong A_{\overline K}.          \tag{4}
\]
这里并未先把两次稳定等价之间的中心提升选择作相容性假设。

## 3. 回到幂级数环上的变形

在固定的 $R$-基下，记 $\mathcal A$ 的乘法为 $m(z)$。$\overline K$ 上的 (4) 说明该乘法在一般点由常值乘法换基而来。$d/dz$ 在特征零下延到代数闭包，故求导得到
\[
          \dot m(a,b)=H(m(a,b))-m(Ha,b)-m(a,Hb)                      \tag{5}
\]
在 $\overline K$ 上对某个矩阵 $H$ 成立。右端作为 $H$ 的线性方程组，特殊和一般的秩相同，因为两端乘法同构。其系数矩阵有一个相应大小的单位子式。故 (5) 已可在 $R$ 上求解，用该子式消元即可，剩余等式由在分式域内相容得到。解 $\dot G=H G,\ G(0)=1$，逐阶只须除以正整数，由 (5) 即得 $G$ 把常值乘法送到 $m(z)$。所以 $\mathcal A$ 可取为常值，换基约化为恒等。

把 $\mathcal N$ 写成固定的右 $A_R$-自由模。此时 $\mathcal B$ 嵌入一个常值矩阵代数 $\mathcal C=\operatorname{End}_{A_R}(\mathcal N)$。特殊纤维 $C_0$ 中 $B$ 的余核为投射双模，故嵌入有 $B$-双模退缩 $\pi:C_0\to B$。于是 $\mathcal B$ 的抽象代数变形也平凡。为避免假定嵌入本身不动，以下给出具体归纳。

假设乘法已与原乘法模 $z^n$ 相同，且嵌入也已模 $z^n$ 固定，起始 $n=1$。令 $\mu_n$ 为乘法第 $n$ 项，$h_n$ 为嵌入的第 $n$ 项。由保乘法，
\[
                 \mu_n(b,c)=b h_n(c)-h_n(bc)+h_n(b)c
                                  \quad\text{在 }C_0\text{ 中}.
\]
施 $\pi$ 后 $\mu_n$ 成为 $B$ 内的余边界，用一次换基消去。更新后的嵌入第 $n$ 项是到 $C_0$ 的导子。再用 $B$ 内的导子换基消去它在 $B$ 分量的投影，剩余项在投射兼内射双模中，故是内导子，可由环境矩阵代数中恒等加 $z^n$ 倍矩阵的共轭消去。归纳收敛，得到 $\mathcal B\cong B_R$，模 $z$ 化为恒等。

可以让这个同构保持两个幂等元。确实，两套模 $z$ 后相同的正交幂等元组之间，取对应幂等元乘积之和即得模 $z$ 为单位的交织算子。调整后，在第一角 $E_R$ 上得到模 $z$ 为恒等的自同构。它能提升到保持两个幂等元的 $B_R$-自同构。逐阶看，首个尚未消去的系数是 $E$ 的导子。由 §1 之前指出的 $HH^1$ 限制满射，且 $E$ 交换，可取保持两个幂等元的 $B$-导子使限制恰为它。用该导子乘相应的 $z$ 幂后取指数并复合，即消去这一阶。完备性和特征零保证可逐阶进行。于是可要求整个同构在第一角为恒等。取 $f(-)e$ 即得
\[
                              \mathcal X\cong X\otimes_k R
                                \quad\text{作为右 }E_R\text{-模}.       \tag{6}
\]
这已足以作下面的核变形。它也说明 $X$ 在 $E/I$ 表示簇中有开轨道。若不是，轨道外的闭包经过该点，取穿过该点而一般点在轨道外的代数曲线，正规化后在该点完成即得违反 (6) 的族。这里可先在轨道外的构造集中取一个不可约局部闭片，使其闭包含该点，再按过点的一般超平面截到曲线，避免曲线落在该片的边界。开轨道针对约化表示簇，不是说全部抽象一次自扩张为零。

## 4. 零伦的秩与排除 $q=1$

记 $J=\operatorname{rad}E$，$p:P\to X$ 为极小投射盖，$K_1=\ker p$，$T=\operatorname{top}X$，$U=\operatorname{soc}X$。这里 $K_1$ 表示一个模。因 $I$ 消去 $X$ 且 $\dim X=qL$，从顶和底分别计量得到 $t,s\ge q+1$。$K_1$ 不可分解且维数 $(t-q)L$，故也非单。

先说明各个 $K_1\to X$ 中经普通单模直和分解的态射稳定为零。对 $y\in P$ 满足 $p(y)\in U$ 有
\[
                            Jy\subseteq J K_1.
\]
确实 $y\in JP$，每个 $a\in J$ 在稳定砖 $X$ 上作用为零，可写 $ph=a_X$，其中 $h:X\to P$。于是 $ay=(a_P-hp)y+hp(y)\in J K_1+IP=J K_1$。最后用 $\operatorname{soc} P=\operatorname{soc}K_1\subseteq J K_1$。取 $K_1$ 的任一顶泛函 $\ell$，在 $P_R$ 中用
\[
                              v-z\ell(v)y\quad(v\in K_1)
\]
张成的空间取商。由上述包含这是子模，因为 $Jy$ 仍在 $\ker\ell\cap K_1$ 中。模 $z$ 为原嵌入，故商自由，且 $IP$ 仍在核内。由 (6) 该族平凡，模 $z^2$ 的扩张分裂。其一阶类由 $K_1\to X,\ v\mapsto\ell(v)p(y)$ 给出。于是断言成立。

在 $X$ 的极小完全分辨率上按同调下标记 $d_0:P_0=P\to P_{-1}$ 为盖接极小内射包，顶空间按次序写作 $T,U$，后一个用内射包的单底基和顶基对应。任一 $\Sigma X\to\Omega X$ 在顶上为零。确实，刚证的经单模分解的 $K_1\to X$ 在稳定范畴为零，它们在 Serre 配对下检测 $X\to\Omega^2 X$ 在底上的作用。把后者取一次逆合痕，底作用就是所述顶作用。也可核对 [负二次态射证明 §1](LOCAL-4650b8479c.md) 末段的矩形配对。

对 $a\in J$ 取乘法零伦，在 $P_{-1}\to P_0$ 及 $P_0\to P_1$ 的顶上分别记为 $H_a,H'_a$。因零伦的平方为次数加二的链映射，上一段给出 $H'_a H_a=0$。对 $\xi\in(J/J^2)^*$，把 $d_0,d_1$ 的一次矩阵沿 $\xi$ 取值，分别记为 $D_\xi,D'_\xi$。零伦方程给出
\[
             D'_\xi H'_a+H_a D_\xi=\xi(a)1_T,\qquad
                           H_a D_\xi H_a=\xi(a)H_a.                  \tag{7}
\]
所以当 $\xi(a)=1$ 时，$H_a D_\xi$ 为幂等，像恰为 $\operatorname{im}H_a$。

还要算其迹。只对 $J/J^2$ 选线性截面，并对其中的 $a$ 线性选取全代数中心元 $(a,b)$，其中 $b\in\operatorname{rad}F$。由两个角的一次比较，若 $b=\sum_l u_l y_l$，$u_l\in X,\ y_l\in Y$，则
\[
                            \sum_l y_l u_l\equiv q a\pmod {J^2}.       \tag{8}
\]
确实在交换子商中 $[b]=[\sum y_lu_l]$。第一角根基到该商为同构，它将根基平方经迹送到 $\mathfrak m_A^2$ 并恰好送满，由等长角识别 §2 的 (4) 和 §3 的 (6) 得到。中心在第一角的投影满，提升差在第二角的底，故不改变一次层。两个权重的比例为 $q$，于是有 (8)。

取 $\widetilde u_l\in P_0$ 提升 $u_l$。在 $X$ 上，$a$ 的乘法等于 $b$ 的作用，故 $v\mapsto\sum_l\widetilde u_l y_l(v)$ 是到投射盖的提升。把它延拓到 $P_{-1}\to P_0$ 作零伦的这个分量，再向两端补齐。以上可按 $a$ 线性选取。将此分量和 $d_0$ 复合，在 $P_0$ 上取迹，得到 $\sum_l y_lu_l$。取一次项即得
\[
                             \operatorname{Tr}(H_a D_\xi)=q\,\xi(a).
\]
结合 (7) 和特征零，所有非零一次方向的 $H_a:U\to T$ 都有秩 $q$，故给出定理中的 $r$ 维线性子空间。

最后设 $q=1$。$F_0=f Z(B)$ 是 $F$ 中余维一的中心子代数，维数 $L$，且含 $\operatorname{soc}F$。$F_0$ 局部，故在一维商 $F/F_0$ 上，其根基作用为零。更明确地，取对称化迹下的正交补 $k u$，因迹限制在 $F_0$ 上非退化，$k u$ 是该商的一个 $F_0$-模实现。$F_0/\operatorname{soc}F=E/I$。由角限制证明及稳定砖性，
\[
                  \operatorname{End}_E X=F/\operatorname{soc}F
                            \cong E/I\oplus k u
                                 \qquad\text{作为 }E\text{-模}.
\]
所以顶到底映射的总维数 $ts$，等于右边被 $J$ 消去的部分维数，即 $r+1$。这里 $L>2$，而 $(0:_E J^2)/I$ 的维数为 $r$。

但秩至多一的线性矩阵空间维数至多 $\max(t,s)$。若取两张非零秩一矩阵，它们的像与行空间不能同时不同，否则其和秩二。若有两个像不同，行空间必须相同，其余任一非零矩阵与其中至少一张像不同，故也有同一行空间。若所有像相同则另一种界直接成立。因此
\[
                  ts-1=r\le\max(t,s),
\]
与 $t,s\ge2$ 矛盾。这就排除了 $q=1$。

**范围。** 证明中的开轨道只在固定 $E/I$ 上，使用了实际等价双模和特征零。若没有真实等价，在 [八维和九维的例子](LOCAL-ec556964e3.md) 中甚至稳定砖结论就已失败。若 $q>1$，第二角不再只比中心像多一维，最后的维数等式不能沿用。
