# 交换局部端迫使角间模的稳定自同态来自中心

2026-12-16。独立推导，供复核。沿用《稳定AR猜想-交换局部端的对端中心与两点情形》§4 的右模约定。该处明确指出，不能从投射分解空间的维数断定角间模是稳定砖。下面补入实际 Morita 型稳定等价在一次 Hochschild 上同调上的作用，给出一种在特定情形确能推出稳定砖的办法。另见 [只用角条件的反例](LOCAL-ec556964e3.md)。

## 1. 结论

令 $k$ 为代数闭域，$A$ 为交换局部非半单有限维自入射代数，$B$ 为与之有 Morita 型稳定等价的基本有限维对称代数。任取本原幂等元 $f$，令 $e=1-f$，假设 $e\ne0$ 且 $f$ 所在点无环箭。记
\[
           E=eBe,\qquad F=fBf,\qquad X=fBe,\qquad Y=eBf .
\]
把 $X$ 看成右 $E$-模。则
\[
   \boxed{\quad Z(E)\longrightarrow\underline{\operatorname{End}}_E X,
                    \qquad z\longmapsto [\,x\mapsto xz\,]
                    \quad\text{为满射}.\quad}                         \tag{1}
\]
因而该稳定端环交换。若 $B$ 连通、$Z(E)=e Z(B)$ 且 $X$ 非投射，则 $X$ 是稳定砖。特别在两点情形，若 $E=e Z(B)$，就适用后一条。若 $E$ 局部且 $X$ 无投射直和项并且非零，则 $X$ 至少不可分解。

实际还有精确描述
\[
 \underline{\operatorname{End}}_E X\cong
           Z(E)\big/\big(e Z(B)\cap\operatorname{rad} E\big)            \tag{2}
\]
在 $B$ 连通且 $X$ 非投射时成立。这里 $e Z(B)$ 指从全代数中心限制来的子代数。所有结论无特征限制。

证明先给出一个普遍的导子检测事实，再计算删去无环箭点时限制映射的核。不使用两点 Cartan 矩阵的整分解，也不假定一般稳定 AR 猜想。

## 2. 交换局部端检测全部外导子

**引理。** 若 $d$ 是 $B$ 的一个 $k$-导子且 $d(B)\subseteq [B,B]$，则 $d$ 是内导子。这里 $[B,B]$ 指交换子的线性张成空间。

证明用到的导子与双模上的联络、Hattori–Stallings 迹的相容性在《SMS方向研究记录》关于循环分次和导子的讨论中已有推导。为说明为什么它在此处能检测全部导子，以下给出本情形的证明。

取实现等价的双模 $\,{}_B N_A,{}_A M_B$，两边各自投射，有
\[
           M\otimes_B N\cong A\oplus P,\qquad
           N\otimes_A M\cong B\oplus Q ,
\]
其中 $P,Q$ 为相应的包络代数上的投射模。存在 $A$ 的导子 $\partial$ 和 $k$-线性算子 $H:N\to N$ 满足
\[
            H(bna)=d(b)na+bH(n)a+bn\partial(a).                        \tag{3}
\]
且若 $\partial$ 是内导子则 $d$ 是内导子。

具体地，左右分别张量给出同构
\[
  \operatorname{Ext}^1_{B^e}(B,B)
       \longrightarrow\operatorname{Ext}^1_{B\otimes A^{\mathrm{op}}}(N,N)
       \longleftarrow\operatorname{Ext}^1_{A^e}(A,A).                 \tag{4}
\]
只须在两侧分别投射的双模中工作。这类双模对扩张封闭，取到包络代数投射模的投射盖之核仍在其中，因为短列分别按两侧分裂。张量函子正合且保持包络代数投射模，复合为恒等添上包络代数投射项。后一事实可在外积自由双模上检验，例如 $Z\otimes_B(B\otimes_k B)=Z\otimes_k B$，而 $Z$ 的左侧投射。因而在这些双模的稳定 Hom 上给出互逆等价，并且与取投射盖的核相容到稳定同构。包络代数自入射，故用一次 Ext 的稳定 Hom 描述即得 (4)。

左边用导子 $d$ 给出的扩张，写在 $N\oplus N$ 上，左作用的非对角项是 $d(b)n$，右作用对角。右边可选导子 $\partial$，使右作用的非对角项为 $-n\partial(a)$，左作用对角，且扩张类与前一扩张相同。这里用一次 Hochschild 上同调是导子模内导子，也可把正则双模扩张按一侧分裂后直接读出。由从右边扩张到左边扩张的保端点同构取非对角项 $H$，即为 (3)。单性给出最后的断言。

$N_A$ 是自由模。取右 $A$-基，令 $\rho:B\to\operatorname{End}_A(N)$ 为左作用，$t_N(b)=\operatorname{Tr}_A\rho(b)$。由 (3)，$H$ 与逐坐标施 $\partial$ 的差是 $A$-线性的。对 $[H,\rho(b)]=\rho(d(b))$ 取迹，$A$ 交换，得到
\[
                       \partial(t_N(b))=t_N(d(b)).                   \tag{5}
\]
若 $d(B)\subseteq[B,B]$，右边为零。

还须说明 $t_N(B)$ 至少包含 $\mathfrak m=\operatorname{rad} A$。对 $a\in\mathfrak m$，在 $M_B$ 上取左乘 $a$，将其按一个投射补项零延拓到 $B^s$，记其对角条目之和为 $b$。张量 $N$ 后逐块取迹，得 $t_N(b)$ 正是 $a$ 在 $M\otimes_B N$ 上左乘的右 $A$-模迹。正则项贡献 $a$，投射双模项贡献零。确实 $A^e$ 是分裂局部代数，$P$ 是 $A\otimes_k A$ 的若干份，在每一份上该迹为 $a$ 在 $A$ 上左乘的普通迹，因幂零而为零。于是 $\partial$ 消去 $\mathfrak m$，又消去 $k$，所以 $\partial=0$。引理得证。

**直接推论。** 若 $B/BeB$ 为分裂半单代数，则
\[
                  HH^1(B)\longrightarrow HH^1(eBe)                  \tag{6}
\]
单射。此处 $e$ 可为任意幂等元。映射的定义是把导子减去内导子，使之消去选定的本原正交幂等元，再限制。确实，若幂等元组为 $e_i$，减去 $\big[\sum_i d(e_i)e_i,-\big]$ 即可。两个消去 $e$ 的代表之差若为内导子，限制仍为内导子。若限制为内导子，可进一步减去由 $eBe$ 的该元素给出的内导子，使限制为零，并保留对外部各幂等元的消失。商半单时 $B$ 模 $BeB$ 由外部幂等元张成。对 $b e c$ 模交换子空间有 $[b e c]=[e c b e]$。因此导子在 $B/[B,B]$ 上为零，由引理得证。

## 3. 角间模的自同态给出的导子

本节只要求 $B$ 为基本对称代数且 $f$ 为无环箭的点。用 $XY$ 表示全部乘积 $xy$ 的线性张成空间，$x\in X,y\in Y$。有
\[
                    \operatorname{rad} F=XY,\qquad F=k f\oplus XY .  \tag{7}
\]
事实上令 $J=\operatorname{rad}B$，无环箭给 $fJf=fJ^2f=XY+(fJf)^2$，而 $XY$ 是 $F$ 的理想，模掉它以后用幂零性即得。这也说明 $B/BeB\cong k$。

取 $B$ 的对称化迹 $\lambda$。它在每个对角块限制为对称化迹，在 $X,Y$ 间给出完美配对。特别
\[
       Y\xrightarrow{\sim}\operatorname{Hom}_E(X,E),\qquad
                  y\longmapsto(x\mapsto yx).                         \tag{8}
\]
同态后接 $\lambda|_E$ 即给到 $D_k X$ 的同构，因 $E$ 对称。由 (7)、(8)，$F$ 的根基在 $X$ 上的作用像正是 $\mathcal P_E(X,X)$，即经投射模分解的自同态空间。

给定 $\alpha\in\operatorname{End}_E X$，由 (8) 定义 $\beta:Y\to Y$，使
\[
                        \beta(y)x=-y\alpha(x).
\]
它是左 $E$-线性的。尝试在 $E,X,Y$ 上分别取 $0,\alpha,\beta$，并令
\[
        d_\alpha(f)=0,\qquad
        d_\alpha(xy)=\alpha(x)y+x\beta(y) .                           \tag{9}
\]
这些公式良定义。若 $\sum x_l y_l=0$，右边的和 $h$ 在 $X$ 上的作用为 $\alpha$ 与左乘 $\sum x_l y_l$ 的交换子，故 $hX=0$。又 $\lambda(h)=0$，因为将 $y_l,\beta(y_l)$ 循环移到左侧后两项抵消。由 (7)，$\lambda(hF)=0$，故 $h=0$。

这是导子。先有 $\alpha(c x)=d_\alpha(c)x+c\alpha(x)$ 对 $c\in F$ 成立，由 (9) 在 $X$ 上的作用即得。对 $\beta(yc)=\beta(y)c+y d_\alpha(c)$，两边继续乘任意 $x$，用 (8) 即得。再算 $c(xy)=(cx)y$，由这两式和 (9) 得到 $F$ 内的导子等式。另一方向的积 $yx$ 由 $\beta$ 的定义处理，其余由 $E$-线性及各块的位置得到。

事实上有向量空间同构
\[
       \ker\big(HH^1(B)\to HH^1(E)\big)
         \cong\underline{\operatorname{End}}_E X/
                          \operatorname{im} Z(E) .                    \tag{10}
\]
右边只作线性商。任一核中的类可取代表消去 $e,f$ 及 $E$，它在 $X$ 上是某个 $\alpha$，在 $Y$ 上由作用于 $yx$ 必为 $\beta$，而在 $F$ 上由 (7) 必为 (9)。反过来，若 $d_\alpha$ 是内导子，其实现元因与 $e,f,E$ 交换，形如 $z+c$，其中 $z\in Z(E),c\in F$。故 $\alpha(x)=cx-xz$。所有这种形式都给出内导子，由 (7)、(8) 知它们恰好是中心作用加投射分解的自同态。由此得 (10)。今用 §2 的单射 (6) 即证 (1)。

## 4. 中心作用的核

设 $B$ 连通且 $X$ 非投射。若 $z\in Z(E)$ 在 $X$ 上的作用经投射模分解，可取 $c\in\operatorname{rad}F$ 使 $xz=cx$ 对所有 $x$ 成立。由 (8) 得 $zy=yc$ 对全部 $y$ 成立。又 $c(xy)=(xz)y=x(zy)=(xy)c$，由 (7) 得 $c\in Z(F)$。因此 $z+c\in Z(B)$，且 $z+c$ 属于其根基，因为中心局部而 $c$ 非单位。反向，若 $z$ 来自全代数的中心且在 $\operatorname{rad}E$ 内，其中心提升必为非单位，故在 $F$ 上的分量属于 $\operatorname{rad}F$，在 $X$ 上的作用经投射分解。这就证明 (2)。$E$ 局部时，$Z(E)$ 也局部，故非零商没有非平凡幂等元。若 $X$ 没有投射项，则其任何非平凡直和分解都会给出非平凡稳定幂等元，得不可分解性。

若 $B$ 只有两个顶点，$X$ 无投射直和项这一点自动成立。事实上 $E$ 局部，$e\operatorname{soc}B$ 为 $E$ 的非零单底且消去 $X$。这部分无需对 $e$ 再要求无环箭。若 $B$ 连通且两点都无环箭，可交换两点再用一次定理。

**范围。** (10) 为一般对称代数上的角公式。(6) 和 (1) 另用了交换局部端和实际等价双模。仅有 Cartan 矩阵、中心比较或稳定正交砖族，并未取得上述联络。本文不把 (1) 直接用于任意普通稳定等价。
