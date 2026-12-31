# 所有箭的双向增长与一个有限整格

2026 年 12 月 28 日。第 155、157 稿给出全部对象上的有理可加列 $m^\pm(X)$ 和 $b(X)$，行标是第 142 稿的有限清单 $\mathscr H$。其长度记为 $q$，合痕作用的置换阵记作 $P$，即 $P e_y=e_{\sigma y}$。写 $H=\mathcal T(-,-)$，$h=\dim_k H$。对稳定箭 $g$ 记 $r_g(X)=\operatorname{rk} H(X,g)$，$\chi(g)$ 是它在各一般族上的一般值列。本文给出的有限整格能同时使用**未作合痕平均的全部箭**。不预设 $\Omega$ 在所有对象上有有限阶。

## 1　两条箭的秩不等式

给两个三角
\[
   U\xrightarrow i M\xrightarrow j V\xrightarrow f\Sigma U,
       \qquad K\xrightarrow a C\xrightarrow g D\to\Sigma K .
\]
置 $s_f(B)=\operatorname{rk}[H(U,B)\to H(\Omega V,B)]$，箭由 $\Omega f$ 给出。则
\[
 \boxed{\quad -s_f(K)\le r_g(U)+r_g(V)-r_g(M)
             \le s_f(C)+\operatorname{rk}[H(\Sigma U,D)\to H(V,D)].\quad}       \tag{1}
\]
证明。考察 $H(M,D)$ 中的 $W=\operatorname{im}H(M,g)$。沿 $i$ 限制到 $U$，所得像维数在 $r_g(U)-s_f(C)$ 与 $r_g(U)$ 之间。其核含从 $\operatorname{im}H(V,g)$ 沿 $j$ 来的像，这个像的核损失至多为右端第二项。给出右侧。

对左侧，若 $g u\in W$ 且 $g u i=0$，则 $ui$ 经 $a$ 分解。设
\[
       D_0=\{u:M\to C:\ gui=0\}.
\]
在 $D_0$ 中，若 $ui$ 属于 $a\operatorname{im}(H(M,K)\to H(U,K))$，则扣去适当的 $a v$ 后 $u$ 经 $j$ 分解，故 $gu$ 来自 $\operatorname{im} H(V,g)$。满足这个条件的子空间在 $D_0$ 中余维至多为 $s_f(K)$，给出左侧。不曾要求长正合列在任何位置截断正合。

将第一三角同时平移 $\tau^{\epsilon n}$，$\epsilon=\pm$。由 Serre 对偶和移位，
\[
 s_{\tau^{\epsilon n} f}(B)= r_f(\tau^{-\epsilon n}\mathbb S^{-1}\Sigma B),
 \qquad
 \operatorname{rk}[H(\Sigma\tau^{\epsilon n} U,D)\to H(\tau^{\epsilon n} V,D)]
                         =r_f(\tau^{-\epsilon n}\mathbb S^{-1} D).
\]
若 $\chi(f)=0$，则这些项对每个固定 $B,D$ 都是 $O(1)$，用第 155 稿。再对每个方向取第 146 稿的单位箭 $g_y$，除以 $n$ 得
\[
             m^\epsilon(U)+m^\epsilon(V)=m^\epsilon(M)
                               \qquad\text{若 }\chi(f)=0 .             \tag{2}
\]
这给出真正的未平均可加性。只看 $h$ 时直接可用长正合列，这里还要控制 (1) 的左端损失。

## 2　虚关系也能通过同一张表

令 $L$ 为稳定不可分解对象上的自由阿贝尔群，$R$ 为第 10 稿的复合秩函数整群。该稿有良定义的
\[
                  \beta:R\longrightarrow L,\qquad
            r_f\longmapsto[U]+[V]-[M] .
\]
各 $\chi_y$ 在 $R$ 上也良定义，因为有限个测试可同时取一般点。由第 146 稿，$\chi:R\to\mathbb Z^q$ 满。

**引理。** $\ker\chi$ 由满足 $\chi(f)=0$ 的实际 $r_f$ 整生成。

证明。有限表示反变函子的 Grothendieck 群满到 $R$，映射取逐个对象的维数。每个有限表示函子都是某支箭的像函子，由给出表示的箭取锥即可。第 146 稿的共同零 Serre 子范畴的商为长度范畴，单对象正好由 $\chi$ 各行计数。其 Grothendieck 群是 $\mathbb Z^q$，对商映射的核由被商去的实际函子类生成。后一事实也可直接用组成列证明。商中子对象从原对象的子对象得到，商中同构的原像在模去零类后相等，因为同构的代表从源的子对象映到靶的商，缺失的两段及该代表的核、余核全是零类。因此在原范畴模零类后，类已由各单因子重数决定。再投到 $R$ 得证。

由 (2) 和引理，两方向各有唯一有理矩阵 $L^\epsilon$ 使
\[
 \boxed{\qquad m^\epsilon(\beta r)=L^\epsilon \chi(r)
                                    \quad(r\in R).\qquad}             \tag{3}
\]
$L^\epsilon$ 的第 $y$ 列可用 $g_y$ 及其锥三项计算。由于 $\Omega$ 和平移交换，$m^\epsilon(\Omega X)=P m^\epsilon(X)$，而 $\chi(\Omega f)=P\chi(f)$，所以 $L^\epsilon P=P L^\epsilon$。对恒等箭及一般 $f$ 分别有
\[
 (1+P)m^\epsilon(X)=L^\epsilon b(X),\qquad
                 b(\beta r)=(1+P)\chi(r).                           \tag{4}
\]
后一式直接来自三角。本文没有假定 $L^\epsilon$ 各项非负。

## 3　给出整数坐标和统一分母

在实际普通端，写 $S_i$ 为各普通非投射单模，$d$ 为组成列，$C$ 为投射组成矩阵，$T=(b_y(S_i))$，$N$ 的第 $y$ 列为 $d(G_y)$。记
\[
  \Delta_y(X)=T_y^t d(X)-\dim_k\operatorname{Hom}_A(G_y,X)
                         = p_A(\Omega G_y,X),
      \qquad M^\epsilon=(m^\epsilon(S_i))_i ,
\]
这里 $T_y$ 指 $T$ 的第 $y$ 行转成列，取一般值，$X$ 暂许含投射项。则
\[
 \boxed{\begin{aligned}
     m^\epsilon(X)&=M^\epsilon d(X)-L^\epsilon\Delta(X),\\
     M^\epsilon C^t&=L^\epsilon P^{-1}N^t .
 \end{aligned}}                                                     \tag{5}
\]
证明。沿一支普通短正合列 $0\to U\to M\to V\to0$ 应用普通 $\operatorname{Hom}(G_y,-)$，连接映射的秩为 $\chi_y(f)$，因其靶为一次扩张且普通过投射箭都可提升。因此
\[
              \Delta(M)=\Delta(U)+\Delta(V)+\chi(f).
\]
(3) 使 $m^\epsilon+L^\epsilon\Delta$ 在这些列上可加。$\Delta(S_i)=0$，得第一式。取普通内射包 $I_i$，组成列为 $C^t e_i$，且 $\dim\operatorname{Hom}(G_y,I_i)=N_{iy}$。用 $C T_y=N_y+N_{\sigma y}$ 得第二式。

尤其**所有对象的所有复合秩增长率共用一个分母**。取两张 $M^\epsilon$ 及两张 $L^\epsilon$ 的分母公倍数，(5) 给出所有 $m^\epsilon$ 的共同分母，再用 $m^\epsilon(X)^t\chi(g)$ 即可。第 157 稿仅在 $g$ 为恒等箭时给出了这一点。

## 4　仅以稳定数据给出的有限整格

置 $L_\chi=L/\beta(\ker\chi)$。由第 10 稿的 $\operatorname{im}\beta=\ker(L\to K_0(\mathcal T))$，有正合列
\[
 0\to\mathbb Z^q/\chi(\ker\beta)\xrightarrow{\bar\beta}L_\chi
                              \to K_0(\mathcal T)\to0.              \tag{6}
\]
结合第 10 稿 §1 即有下列完整呈示
\[
 L_\chi\simeq
   (\mathbb Z^{s(A)}\oplus\mathbb Z^q)/
       \{(C^t u,-P^{-1}N^t u):u\in\mathbb Z^{s(A)}\},\qquad
            [X]\longmapsto(d(X),-\Delta(X)).                        \tag{7}
\]
核对。$[S_i]$ 与 $\bar\beta(e_y)$ 生成。把任意普通短列看成三角时，先在两端都保留普通投射，再在 $L$ 中置投射为零，所得关系正是 (3) 的普适版本。逐项沿组成列即得 $[X]=\sum_i d_i(X)[S_i]-\bar\beta(\Delta(X))$。特别给出 (7) 中全部投射关系。若另有关系，先投到稳定 $K_0$ 消去第一块。剩余第二块必在 $\chi(\ker\beta)$。第 10 稿 (1) 说明该群等于 $N^t\ker C^t$，因为此时普通虚模只由内射组成。它等于 $P^{-1}N^t\ker C^t$，由 $TC^t=N^t+P^{-1}N^t$ 得出。故无别的关系。

(6) 还说明 (4) 无法直接相除的部分只在合痕的负一特征空间。其相对于 $K_0$ 的增量为
\[
        \operatorname{rk}L_\chi-\operatorname{rk}K_0(\mathcal T)
             =q-\dim_{\mathbb Q}N^t\ker_{\mathbb Q} C^t .
\]
这个增量与标号数不同，仍须控制各套系统如何用同一格表示简单对象。

## 5　避免合痕反号损失的双缺额恒等式

还有一个比 (1) 的估计更强的精确式。对任意两支实际箭，乃至 $r,s\in R$，有
\[
                 \boxed{\quad s(\beta r)=r(\tau^{-1}\beta s).\quad} \tag{8}
\]
取 $r=r_f,s=r_g$。把两支三角分别用普通短列实现，允许加投射项。各短列的首、末项取正号，中项取负。计算三乘三表的普通 Hom 维数双重带符号和。先对第二列短列求和得 $r_g$ 在每个源上的取值，再对源求和得左侧。先对第一列短列求和得到 $s_f(B)=r_f(\tau^{-1}B)$，这是 §1 的 Serre 对偶，等式 $\mathbb S^{-1}\Sigma=\tau^{-1}$ 给出所有移位的方向。再对靶求和即得右侧。因秩函数在投射对象取零，所有补项已消去。这里只在普通自入射范畴中证明了公式，两侧本身完全由加性稳定数据给出。

现在把 $r$ 替换成 $\tau^n r$，两边除以 $n$ 取正向极限。用 $\beta(\tau^n r)=\tau^n\beta r$ 得
\[
       \chi(s)^t L^+\chi(r)=\chi(r)^t L^-\chi(s),\qquad
                        \boxed{L^-=(L^+)^t .}                       \tag{9}
\]
特别即使 $-1$ 是 $P$ 的特征值也成立。从 (8) 和第 155 稿可直接重证 (3)，不需 §2 引理。因 $\chi(r)=0$ 时 (8) 右侧在平移后有界，左侧测试全部 $s$ 即得 (3) 的因子化。保留 §1、2 的论证以分开说明秩亏损来源和实际零类对虚关系的控制。

进一步对任一支 $g:C\to D$，令 $K=\Omega\operatorname{Cone}(g)$。由 (3) 和非负性有逐行上界
\[
                 L^\epsilon\chi(g)
                           \le m^\epsilon(C)+P m^\epsilon(D).
\]
若能在稳定范畴中使 $K$ 平移周期，右侧取等。这不能当作每个单位方向都有这种箭的证明。
