# 选管的基础及完全检出的计数证明

本稿为多项式增长证明的第一部分。给出[项目 2 选管稿](../support/zo/StAR-tame-orthogonal-tubes-2026-12-28.md)前七节的独立重建。第 1 节直接由一个有限表示函子的顶和底计算整层秩，不另需第 159 稿的双缺额公式。以下全部在一端的三角范畴内进行。

设 $\mathcal T$ 为基本连通表示无限 tame 自入射代数的稳定范畴，$k$ 代数闭。$H,h$ 为稳定 Hom 及其维数，$\Sigma=\Omega^{-1}$，$\mathbb S=\Sigma\tau$。取一族非空移位封闭的稳定管 $\mathcal U$，要求
\[
        b_C(V)=0\quad(C\in\mathcal U,\ V\in\mathcal U),
 \qquad b_C(V)=\lim_{n\to\infty}h(N_n(C),V)/n ,
\]
其中 $N_n$ 为准长 $n$ 的整层和。对管族也用同一记号表示其加性闭包。设 $\mathcal V$ 为无 $\mathcal U$ 直和项的对象，$\mathcal W=\mathcal U^\perp={}^\perp\mathcal U$。

**结论。** 完全检出即 $\mathcal W=0$ 时，存在一个仅用已知端及所选管定义的遗传阿贝尔范畴 $\mathcal R$。普通单模或对端单模的约化原像，每套都满足
\[
                        2|\mathcal Z|=\operatorname{rank}K_0(\mathcal R).
\]
这里的等价仅为普通加性稳定等价。第 1 至 4 节也适用于 $\mathcal W\ne0$。

## 1　逐管秩和有限路径

设 $X\xrightarrow{f}Y\to C_f\to\Sigma X$，$r_f(V)=\operatorname{rk}H(V,f)$。在不计重的不可分解对象 $V$ 处，取 AR 三角 $\tau V\to E\to V\to\mathbb S V$。则
\[
   r_f(\tau V)+r_f(V)-r_f(E)
       =[X:\tau V]_\oplus+[Y:\mathbb S V]_\oplus-[C_f:\mathbb S V]_\oplus . \tag{1}
\]
证明可在有限表示反变函子范畴中完成。记 $h_X=H(-,X)$，$L_V$ 为其在 $X=V$ 时的简单顶，$F=\operatorname{im} h_f$。先分掉三角中的分裂部分，分裂部分由恒等及零箭直接核查。余下三箭均为根基箭。$F$ 有极小投射表示 $h_{\Omega C_f}\to h_X\to F$ 及内射分解开头 $F\to h_Y\to h_{C_f}\to h_{\Sigma X}$。这是因为可表由 Serre 对偶同时内射。从 $L_V$ 的 AR 表示向 $F$ 取 Hom，在
\[
                      F(V)\longrightarrow F(E)\longrightarrow F(\tau V)
\]
的左核为 $\operatorname{Hom}(L_V,F)$，中间上同调为 $\operatorname{Ext}^1(L_V,F)$，右余核为 $F$ 在 $\tau V$ 的顶，因为 $\tau V\to E$ 左几乎分裂。用上述两个分解分别计为 $[Y:\mathbb S V]_\oplus,[C_f:\mathbb S V]_\oplus,[X:\tau V]_\oplus$。这就给 (1)。

逐层相加并令 $N_0=0$，解二阶差分得
\[
 r_f(N_n(C))=n\chi_C(f)+\sum_{j\ge1}\min(n,j)
       [X+\Omega Y-\Omega C_f:C_j]_\oplus .                         \tag{2}
\]
括号为准长 $j$ 的有号总重数，$\chi_C$ 是非负整数，亦为 $r_f(N_n)/n$ 的极限。对 $1_Y$，修正项为 $Y+\Omega Y$。因此零斜率对象在 $\mathcal V$ 内恰是 $\mathcal W$，而一般秩可逆的箭若其移位也一般可逆，则纤维只含 $\mathcal U$ 及 $\mathcal W$ 项。这里一般可逆指各方向的源靶维数相等且秩等于此数。所选管的对象本身都是零斜率。$\mathcal W$ 是厚子范畴。

记 $\mathfrak a=\operatorname{rad}^\infty$，$\mathcal L=H/\mathfrak a$。复核有限路径如下。可在管内取上升、下降箭使先升后降等于先降后升，越过口为零，见[第 267 稿第 2 节](267-mouth-general.md)。模 $\mathfrak a$ 的所有箭由这些有限路径张成，因为每个固定 Hom 中根基下降列最终稳定。固定靶 $U$ 准长 $m$，$u_n=\dim\mathcal L(N_n,U)\le\min(n,m)$，由先降后升的最低准长 $1,\dots,\min(n,m)$ 给出。对同一网格取 Hom 后模 $\mathfrak a$，在中间仍正合。确实任何落入 $\mathfrak a$ 的首项误差可以沿左几乎分裂箭用仍在 $\mathfrak a$ 中的箭延拓，沿充分高根基幂分解即可。右余核维数仍为 $[n=m]$。故 $2u_n-u_{n-1}-u_{n+1}\ge[n=m]$，非负性使所有一阶差非负，前 $m$ 个差至少一，故等号成立，全部所列路径独立。

在管内，$\mathfrak a$ 的箭可沿纯上升向高处延拓，也可对偶地沿纯下降提升。由左几乎分裂分解，先下降的一项在前一层按归纳可先上升再接一支 $\mathfrak a$ 箭，用网格把这两步换序即可。对 $V$ 在管内，模 $\mathfrak a$ 非零的 $V\to X$ 前接任意长纯下降仍非零，因最低准长路径仍独立。由 Serre 配对把此长下降移到另一边，得到该箭可与 $\mathfrak a(X,\mathbb S V)$ 配出非零值。故
\[
 E(V,X)=h(V,X)-\dim\mathcal L(V,X)-\dim\mathcal L(X,\mathbb S V)\ge0
\]
恰为配对限制在两侧无限根基后的秩。两种有限路径在各网格的缺额分别扣掉 (1) 中恒等箭产生的两个缺额，这也由前述路径基前接下降和后接上升仍单直接得到。故 $E(-,X)$ 按管口区间相加，整口和为 $b_C(X)$。特别在 $\mathcal U$ 内 $E=0$。

## 2　两个商的区别

由第 267 稿第 4、5 节，可把给出相同 $\chi_C$ 的全部管补入，内部条件仍成立。以下始终补全。方向去重后只有有限个，记为 $\chi_i$，不同方向不成正比例。每方向有无限多实际齐次口实现，任何有限批箭可在同一口上达到各自一般秩，并可排除预定有限多条管。对恒等箭写 $b_i(X)$。改变补全前的选择时重新计算 $\mathcal W$。

在 $\mathcal V$ 的 Hom 上令 $I$ 为全部 $\chi_i$ 取零的箭。由 (2)，这样的箭恰在所有所选管上求值为零。把定义扩展到整个 $\mathcal T$，按行源列靶取
\[
 \begin{array}{c|cc}
 D=H/I &\mathcal V&\mathcal U\\\hline
 \mathcal V&H/I&H\\
 \mathcal U&0&\mathcal L
 \end{array}
 \qquad
 J(X,Y)=I(Y,\mathbb S X)^\perp,\qquad d=\dim D .
\]
这是理想商。在 $\mathcal V$ 内后接到 $\mathcal U$ 的箭由 Serre 和求值判据检验。$\mathcal U$ 内的无限根基箭前接从 $\mathcal V$ 来的箭为零，因为配上任一反向箭后只见两边无限根基的配对。其余情况由表及异分支间都是无限根基箭得到。由 Serre 完美配对，$J\subset I$，$IJ=JI=0$，一端在 $\mathcal U$ 时 $J=I$，两端在 $\mathcal V$ 时 $J=[\mathcal U]$，即经所选管有限和分解的箭。$I,J$ 均在移位、平移下保持。

另一个商是
\[
             \mathcal Q=\operatorname{mod}\mathcal T
                           \big/\bigcap_i\ker\chi_i .
\]
有限表示函子均为可表间箭的像，$\chi_i$ 在其上为整层维数斜率，故在短列上可加，商是阿贝尔范畴。$\overline X$ 表 $h_X$ 的像。全部 $\chi_i$ 的和给严格正的整值长度界。$\mathcal U$ 和 $\mathcal W$ 在这里均为零。一般可逆的实际箭在 $\mathcal Q$ 中可逆。在 $D$ 上两端无选管项时只使用这种箭的前接、后接单性。

## 3　评价、插值和半单性

取有限多个不同的实际齐次口 $G$，对 $X\in\mathcal V$ 作全基评价
\[
 L_X=\bigoplus_G G^{h(G,X)}\longrightarrow X
       \xrightarrow{q_X} TX\xrightarrow{\delta_X}\Sigma L_X .
\]
对每个所选管口 $U$，$h(U,TX)=h(U,X)$。因为到 $L_X$ 和到 $\Sigma L_X$ 都只有同构和几乎消失贡献，同构块给全基，几乎消失箭后接到无选管项的对象为零。故第一箭在 $U$ 上的秩恰等于移位后第一箭的核维数，重合时仍计两项。$q_X$ 一般可逆，故由 (2) 得 $TX\in\mathcal V$。并且 $\delta_X$ 是全余评价，因 $H(G,\delta_X)$ 同构到对应的几乎消失块，Serre 配对即给各分量是基。反向同理，故 $T$ 在同构类上可逆且保持不可分解。它与 $\tau$ 交换。对实际 $f$ 有评价方块 $(Tf)q_X=q_Y f$，在 $\mathcal Q$ 内及限制到 $\mathcal W$ 上均唯一，不在 $\mathcal T$ 中要求唯一。

令 $t(X,Y)$ 为 $H(X,Y)$ 在本批口上的联合矩阵像维数，$\epsilon(X,Y)=d(X,Y)-d(Y,\tau X)$。由三角有
\[
 \begin{split}
 d(TX,Y)&=d(X,Y)-t(X,Y),\\
 d(Y,TX)&=d(Y,X)+\sum_G h(G,X)h(G,Y)-t(X,\tau Y),\\
 \epsilon(TX,Y)&=\epsilon(X,Y)-\sum_G h(G,X)h(G,Y).                 \tag{3}
 \end{split}
\]
第一行因能沿 $q_X$ 分解恰为同时求值零。第二行因后接 $\delta_X$ 杀掉 $I$，再下一箭由 Serre 对偶秩为 $t(X,\tau Y)$。第三行消去相同项。$\epsilon(Y,\tau X)=-\epsilon(X,Y)$ 给另一变量。

每方向固定一个第 267 稿的横截齐次口反复评价，$d(T^nY,Z)$ 最终为零。前接 $q_Y^n$ 单入 $D(Y,Z)$，这些子空间递降。每一步在该口的矩阵是参数乘可逆阵，因为口处秩零、二阶截断处秩等于 $b_i(Y)$，后者由 (2) 给出。截断矩阵可用固定靶的完全内射分解取连续三项，源取横截族。相邻两支微分的秩之和在该点和一般点相等，故各自常秩，消元后模掉参数幂即为实际截断上的稳定 Hom。因而递降交集在每支参数上均无限阶消失，即一般秩全零。

预定另一批实际齐次口作为测试，选固定评价口避开它们和相邻移位。对 $X$ 先在测试口评价得 $X'$。取 $n$ 大使 $d(T^nY,\tau X)=d(T^nY,\tau X')=0$。由 (3)
\[
 d(X,T^nY)-d(X',T^nY)=\sum_{G\ {\rm 测试}} h(G,X)h(G,Y).
\]
故从 $X$ 到 $T^nY$ 在测试口同时指定任意矩阵均可实现。取满秩即可由 (2) 推出一般满秩。

由此 $\mathcal Q$ 半单。对 $f:X\to Y$ 去掉选管项，选各方向上 $f$ 达到一般秩的一口，插值得 $g:Y\to T^nX$ 在口上为 $f$ 的广义逆后接 $q=q_X^n$。在商中置 $u=q^{-1}g$。实际矩阵
\[
                          \begin{pmatrix}q&gf\\ f&0\end{pmatrix}
\]
在测试口秩为 $b_i(X)+\chi_i(f)$。在商中消元则为 $b_i(X)+\chi_i(fuf)$，故由 (2) $\chi_i(fuf)=\chi_i(f)$。于是 $fu$ 限制到 $\operatorname{im} f$ 是同构，给出收缩。可表之像的任一子对象均可在 Serre 商前提升为子对象，再取可表满到它，故都分裂。一切对象均为这种子对象，得证。

每个 $\chi_i$ 恰检出一种单因子。若两个单因子均被它检出，把两者写成箭的像，在同一口取一般秩，由插值将第一箭靶连到评价后的第二箭源，使复合在该口非零。商中得到两个单因子间非零箭。若同一单因子被两个方向检出，两函数成正比例，也已排除。某一方向一定检出一件对象，因其实际一般口有非零普通单商。

## 4　两理想之差恰由正交部分给出

置 $e(X,Y)=\dim(I/J)(X,Y)$。若 $q:Y\to Y'$ 是所选管评价，$e(X,Y')=e(X,Y)$。先在第一变量验算。$I(Y',X)\to I(Y,X)$ 满，因右边箭在全部口上为零，从而能沿 $q$ 分解，且提升仍一般为零。核经所选管。$J(Y',X)\to J(Y,X)$ 也满，因对偶为 $D(X,\mathbb S Y)\to D(X,\mathbb S Y')$ 单。对 $\mathcal V$ 两端取商即得，第二变量由 Serre 得到。

现证
\[
                          I=J+[\mathcal W].                         \tag{4}
\]
只需考虑 $f:X\to Y$ 两端在 $\mathcal V$。对每个方向指定 $e(X,Y)+1$ 个不同口作插值。取 $Y'=T^nY$ 使同时插值从 $Y$ 到 $Y'$ 成立。满足 $af\in J$ 的 $a:Y\to Y'$ 构成余维至多 $e(X,Y)$ 的子空间，每方向至少有一个口上的整个方阵空间可达，否则同时插值下的总余维已超过此数。取非空行列式开集的有限交，得一支 $a$ 在所有方向一般可逆。$J(X,Y)\to J(X,Y')$ 后接 $a$ 满，因其对偶在 $D$ 中单。故可从 $f$ 减一支 $J$ 箭，使之经 $a$ 的纤维分解。纤维在 $\mathcal U\oplus\mathcal W$ 内，故 (4) 成立。特别 $\mathcal W=0$ 时 $I=J$ 且 $I^2=0$。

## 5　完全检出时的遗传阿贝尔商

以下假设 $\mathcal W=0$。对选管的每个口 $U$，取从它出发的纯上升射线 $U_l$。在有限表示反变函子上作正合反变函子
\[
          \Phi_U(F)=\varinjlim_l\operatorname{Hom}(F,h_{U_l}).
\]
可表内射，故正合。记
\[
          \mathcal R=(\operatorname{mod}\mathcal T)/
                        \bigcap_U\ker\Phi_U,\qquad P X=[h_X].
\]
符号 $[h_X]$ 表对象。$P$ 把三角送到长正合列。

**箭核。** 对 $\operatorname{im}h_f$，$\Phi_U$ 取的是后接纯上升时从 $Y$ 到 $U_l$ 再前接 $f:X\to Y$ 的像的极限。先核对后接上升在 $D(-,U_l)$ 上单。所选管内用有限路径基，源在 $\mathcal V$ 时用 Serre 及无限根基沿上升可延拓，因 $H(\mathbb S^{-1}U_l,X)$ 全为无限根基。进入 $U_l$ 的 $I$ 箭只有选管内无限根基部分，后接足够长上升即零。确实与该积配对时，反向箭再前接这一长段在固定两端已入无限根基，内部两无限根基配对为零。最后，$D$ 中每支非零箭都可后接到某个选管对象仍非零。靶在选管内时直接取恒等，两端在 $\mathcal V$ 时取一个口的非零求值，再由 Serre 对偶后接到相应的 $\mathbb S$ 移位。故 $P$ 在箭上的核恰为 $I$。这也说明 $\chi_i$ 均降到 $\mathcal R$，给出再商 $\mathcal Q$。

**满性及封闭性。** 若 $Pa:P L\to P X$ 满，取三角
\[
                    K\xrightarrow i L\xrightarrow a X
                                         \xrightarrow\delta\Sigma K .
\]
则 $\delta\in I$，移位亦然，$Pi$ 是核。若 $g:L\to Y$ 使 $gi\in I$，可减去一支 $I(L,Y)$ 箭使 $gi=0$，因为 $I=J$ 且 $D(Y,\mathbb S K)\to D(Y,\mathbb S L)$ 单。故 $Pg$ 经 $Pa$ 分解且因子由实际箭给出。任一 $P X\to P Y$ 可用商前从 $h_X$ 的子对象到 $h_Y$ 的商对象的箭表示。取可表满到该子对象，再用投射性提升到 $h_Y$，得上述 $a,g$，因而 $P$ 满。像对满射核和单射余核封闭，后者用同样的长正合列。

对扩张 $0\to P Y\to M\to P X\to0$，取 $P L$ 满到 $M$，复合得到 $Pa$，取刚才的 $P K$。则此扩张为 $0\to P K\to P L\to P X\to0$ 沿 $P K\to P Y$ 的推出。提升这支箭到 $K\to Y$，其悬移后接 $\delta$ 仍在 $I$ 内，三角比较说明所得三角的像正是给定推出。故像对扩张封闭。

**本质满。** 记 $\mathcal L_0=\bigcap_i\ker\chi_i\subseteq\mathcal R$。每个对象是某支 $Pf$ 的像。若在 $\mathcal L_0$，由 $D$ 的表它嵌入某个 $P U'$，$U'\in\mathcal U$。准长 $m$ 的不可分解 $U'$ 有 $\sum_U\dim\Phi_U(P U')=m$，因为到充分高的各射线仅留有限路径，整层共有 $m$ 个最低位置。于是口对象简单，管内网格的连接箭在 $I$ 内，给出高层的全部因子为口对象。更详言之，口简单因上述和为一且联合检出，第二层由口处网格给出，随后每层为前两层扩张中项的直和项。故 $\mathcal L_0$ 由这些简单对象的扩张得到。像对直和项封闭，因为保留下来的不可分解对象的端环仍局部，有限和的端环有限维。于是 $\mathcal L_0$ 全在像中。

任意对象嵌入 $P X$。先取与 $X$ 的选管项的像的交，利用扩张封闭，归结为 $M\subseteq P X$ 且 $X\in\mathcal V$。此时 $P X$ 无非零 $\mathcal L_0$ 子对象，因为从口来的箭全为零。利用 $\mathcal R/\mathcal L_0=\mathcal Q$ 半单，为 $M$ 在商中的像选补，提升为 $P X$ 的子对象 $N$。$M\cap N=0$，$P X/(M\oplus N)\in\mathcal L_0$。故用满射核和直和项封闭得 $M$ 在像中。

**遗传性。** 推出构造给
\[
        \operatorname{Ext}^1_{\mathcal R}(P X,P Y)
                      \simeq I(X,\Sigma Y)
                      \simeq D(Y,\tau X)^* .
\]
连接类到短列类的映射与拉回、推出相容，因三角比较成立，直和及对角箭给可加性。若短列分裂，截面提升为实际 $s$，$as-1\in I$。由 $I^2=0$ 得 $\delta=\delta as=0$，故也单。右式来自 $I=J$。第二变量对满射满，所以二次 Yoneda 扩张全零。这里 $*$ 为域对偶。

## 6　两层标号形成满例外序列

普通单模或另一端实际非投射单模的原像 $\mathcal Z$ 是稳定正交砖族，由 $\nu$ 置换。$h(\mathcal Z,L)$ 有界就使 $h(G,L)$ 对任意固定 $G$ 有界，因在相应一端前者为底长，控制约化代表的内射包，也使 $h(L,L)$ 有界。$h(L,\mathcal Z)$ 同理用投射盖。两向均检出非零对象。普通加性稳定等价给这些性质见[第 248 稿第 1 节](248-polynomial-review.md)。定义
\[
              \mathcal E(X,Y)=D(Y,\tau X)^*=J(X,\Sigma Y).
\]
标号间的 $D$ 为单位矩阵。$H(Z,\Omega Z')=H(\nu^{-1}Z',Z)^*$ 至多一维，非零时由几乎消失箭张成，其 $D$ 像为零。$D(Z',\mathbb S Z)$ 同理。故在 $\mathcal R$ 中从第二层 $P\Sigma\mathcal Z$ 到第一层 $P\mathcal Z$ 的 Hom 与一次扩张皆零。

还须排除同层 $\mathcal E$ 圈。每条选管都有至少一个口 $U$ 使 $E(U,Z)>0$ 对某个标号成立，否则整层到标号顶长有界，而稳定自箭至少有 $nr_C$ 维。每个同管标号 $Y$ 的整个口区间都不能含此口，因为 $E(Y,Z)=0$，由正交性及对角有限路径已占一维，再用第 1 节的非负相加。故从该空口断开排成线性区间，$Y=[a(Y),d(Y)]$ 由底到顶编号，$\tau$ 向左移一步。若 $\mathcal L(Q,\tau Y)\ne0$，则
\[
                 a(Q)\le a(Y)-1\le d(Q)\le d(Y)-1.
\]
这由先降后升的路径给出，无圈。选管外的 $\mathcal E$ 不能指向选管，故剩下只需排除 $\mathcal V$ 内的圈。

若有圈，沿圈逆向重复取 $A_1,A_2,\ldots$ 及非零 $\eta_j\in J(A_{j+1},\Sigma A_j)$。从 $L_1=A_1,v_1=1$ 开始，取三角
\[
          L_{j-1}\longrightarrow L_j\xrightarrow{v_j}A_j
                   \xrightarrow{\delta_{j-1}}\Sigma L_{j-1},
\quad
 \delta_{j-1}\in J,\qquad (\Sigma v_{j-1})\delta_{j-1}=\eta_{j-1}.
\]
可以逐次提升，因为 $Pv_{j-1}$ 满，故 $D(A_{j-1},\tau A_j)\to D(L_{j-1},\tau A_j)$ 单。$b(L_j)$ 逐次相加，各 $\delta$ 及其移位在选管口上为零，故整口 Hom 也相加，由 (2) 了解 $L_j$ 始终无选管项。$h(\mathcal Z,L_j)=1$ 始终成立。确实新添标号的一维恒等被非零连接箭送到非零，另一边界 $\Omega\delta$ 作用于几乎消失箭为零，因 $\Omega\delta\in I$ 不可能分裂单。另一方面某个固定方向 $b_i(L_j)$ 无界，故相应实际齐次口 $G$ 有 $h(G,L_j)$ 无界，矛盾。

将标号按无圈次序排列，两层 $P\mathcal Z,P\Sigma\mathcal Z$ 因而在 $D^b(\mathcal R)$ 构成例外序列。若 $P Y$ 在其共同右正交中，则 $D(Z,Y)=D(Y,\mathbb S Z)=0$，第二项由对第二层的一次扩张得到。由 $I=J$ 有 $h(Z,Y)=0$，故 $Y=0$。遗传性使有界复形分解成上同调的导出移位之和，故共同右正交为零。逆序按全部导出次数取基评价并取锥，最终得到零，故两层类生成 $K_0$。Euler 矩阵单位上三角，类亦独立。这给所述等数。这里 $\Sigma$ 为原稳定悬移，与导出移位严格区分。
