# 一般求值的核平方恰为经正交部分分解的理想

项目 2，2026 年 12 月 28 日。研究证明，待独立复核。沿用[选管稿 §§1–3](StAR-tame-orthogonal-tubes-2026-12-28.md) 的假设和记号。$\mathcal U$ 是一组补全了的移位封闭周期管，只要求内部配对余项为零。$\mathcal V$ 不含 $\mathcal U$ 直和项，$\mathcal W=\mathcal U^\perp={}^\perp\mathcal U$，$\mathcal W\subset\mathcal V$。$I$ 是表 (2) 的核，$J(X,Y)=I(Y,\mathbb S X)^\perp$，$D=H/I$。不假定 $\mathcal W=0$。对一类对象 $\mathcal C$ 记 $[\mathcal C]$ 为经其有限直和分解的箭。

## 1　带有界余维限制的同时插值

固定 $Y\in\mathcal V$。对任意整数 $c\ge0$，可先取一批实际齐次口作全基评价，得到 $q:Y\to Y'$ 如选管稿 (5)，使 $H(Y,Y')$ 中**任意余维不超过 $c$ 的线性子空间**都含一支在所有方向一般可逆的箭。

证明。在各方向各预选 $c+1$ 个不同齐次口，合称 $\Gamma$。选管稿 (7) 的证明同样给到
\[
 \bigoplus_{G\in\Gamma}\operatorname{Hom}_k(H(G,Y),H(G,Y'))
\]
的满射，因为 (6) 逐口相加。选择 $q$ 时避开这批口及其相邻移位。每一块都是方阵空间，$H(G,q)$ 是同构。指定的线性子空间在输出中的余维仍至多 $c$。在同一方向的 $c+1$ 块中，至少有一块的投影为全空间，否则仅此方向的总余维就至少 $c+1$。故每个方向都能在某一块达到可逆。逐方向取这几个非空行列式开集的交即可。零次方阵自动满足。由选管稿 (3)，所取箭在全部方向一般可逆。

这样的箭 $a:Y\to Y'$ 的锥在 $\mathcal U\oplus\mathcal W$ 内。这里用 $a$ 及其移位一般可逆，按一般口的长正合列取 $b$ 即得。$a$ 本身的锥未必只在 $\mathcal U$ 内，尽管 $q$ 的锥确实如此。

## 2　核理想分解定理

有
\[
 \boxed{\quad I=J+[\mathcal W],\qquad
       I^2=[\mathcal W]=I^l\ (l\ge2),\qquad
       I/J\simeq[\mathcal W]/(J\cap[\mathcal W]).\quad}            \tag{1}
\]
特别对 $X,Y\in\mathcal V$，
\[
 \{g:X\to Y:\chi_i(g)=0\text{ 对所有 }i\}
          =[\mathcal U](X,Y)+[\mathcal W](X,Y).
 \tag{2}
\]
这不是直和。

证明。只需处理 $X,Y\in\mathcal V$，因有一端在 $\mathcal U$ 时 $I=J$，且经 $\mathcal W$ 的复合为零。反向包含因为 $\mathcal W$ 中恒等在 $I$ 内。给定 $g\in I(X,Y)$，置 $c=\dim I(X,Y)/J(X,Y)$。取 §1 的 $q:Y\to Y'$。由选管稿 (4)，$\dim I(X,Y')/J(X,Y')=c$。因此
\[
        \{a:Y\to Y': ag\in J(X,Y')\}
\]
余维至多 $c$。取其中一支一般可逆的 $a$。$J(X,Y)\to J(X,Y')$ 后接 $a$ 满，因为其对偶是 $D(Y',\mathbb S X)\to D(Y,\mathbb S X)$ 的单射，此处一般可逆已足够。故有 $g_0\in J(X,Y)$ 使 $a(g-g_0)=0$。由原三角 $g-g_0$ 经 $\Omega\operatorname{Cone}(a)$ 分解，故属于 $[\mathcal U]+[\mathcal W]$。这给 (2)，并在整个范畴上给 (1) 第一式。因 $IJ=JI=0$，且 $[\mathcal W]$ 是幂等理想，平方及更高次式成立。

附带地，对 $X,Y\in\mathcal V$，一支箭被 $\mathcal U$ 及 $\mathcal W$ 两组源测试同时杀掉，等价于它经 $\mathcal U$ 分解。确实这两组测试共同的核在 Serre 配对下为 $([\mathcal U]+[\mathcal W])(Y,\mathbb S X)^\perp=J(X,Y)$。没有把一般零秩误作所有实际对象上的零秩。

## 3　两理想交集在标号上的精确贡献

给定 $\nu$ 稳定的正交稳定砖族 $\mathcal Z$。对 $X\in\mathcal Z$，$H(X,\mathbb S X)$ 为一维，取非零几乎消失箭 $\delta_X$。由对偶，
\[
 \delta_X\in[\mathcal W]\ \Longleftrightarrow\
              H(W,X)\ne0\text{ 对某个 }W\in\mathcal W .
\]
实际上用 $H(X,W)$ 也等价，因为 $\mathcal W$ 对 Serre 封闭。又 $\delta_X\in J$ 当且仅当 $X\notin\mathcal W$，由 $D(\mathbb S X,\mathbb S X)$ 的维数可知。由此令
\[
       \mathcal Z_{\rm mix}
       =\{X\in\mathcal Z:X\notin\mathcal W,\ H(\mathcal W,X)\ne0\}.
\]
则对 $Z=\bigoplus_{X\in\mathcal Z}X$ 有
\[
 \begin{aligned}
 \dim J(Z,\mathbb S Z)&=|\mathcal Z|-|\mathcal Z\cap\mathcal W|,\\
 \dim (I^2\cap J)(Z,\mathbb S Z)&=|\mathcal Z_{\rm mix}|,\\
 \dim I^2(Z,\mathbb S Z)&=|\mathcal Z_{\rm mix}|+|\mathcal Z\cap\mathcal W|.
 \end{aligned}
 \tag{3}
\]
所有交叉分量为零由 Serre 和正交得。尤其有接触但仍可见的标号时，两种分解真有交。把其中一个维数直接当被删标号数会多算。

## 4　与正交部分的有限批逼近

对于任一有限批 $W_j\in\mathcal W$ 和 $Y\in\mathcal V$，可在 §1 中同时使
\[
                 H(W_j,a)=0,\qquad H(a,W_j)=0 .
\]
对任意所需的有限批移位亦然。因为 $q$ 的锥在 $\mathcal U$ 内，源靶与各 $W_j$ 间的两向 Hom 维数相同，令上述矩阵为零的余维至多两向维数平方之和，与 $q$ 的批量无关。于是 $\Omega\operatorname{Cone}(a)$ 的 $\mathcal W$ 部分给 $Y$ 一支能接住所有这些源测试箭的右逼近；对偶地 $\operatorname{Cone}(a)$ 的 $\mathcal W$ 部分给 $Y'$ 对应的左逼近。$Y$ 和 $Y'$ 在 $\mathcal W$ 的两向测试上由 $q$ 识别。没有从有限批推出同一支箭对所有 $W$ 有效。

