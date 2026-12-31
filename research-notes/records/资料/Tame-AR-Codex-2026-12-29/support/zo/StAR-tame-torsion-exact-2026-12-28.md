# 将有界周期管直接列入遗传正合范畴

项目 2，2026 年 12 月 28 日。新研究证明，待独立复核。使用[联合像正合稿](StAR-tame-visible-exact-2026-12-28.md)的记号，取其中全部方向。底域代数闭，$A$ 是基本有限维 tame 自入射代数，稳定范畴为 $\mathcal T$，$\mathbb S=\Sigma\tau$。略去独立的表示有限块。$\mathcal B$ 为满足有界性 (B) 的所有周期管的加性闭包，$\mathcal V$ 为不带 $\mathcal B$ 直和项的对象，允许含其他周期项。写 $F(U,V)=H(U,V)/\operatorname{rad}^\infty(U,V)$ 为有限路径商，本稿用字母 $F$ 表示向量空间。以下用到的有界管配对、路径延拓见 tame [第 169 稿](../../tame/169-compress-tubes.md) §2 及[第 170 稿](../../tame/170-all-periodic-slots.md) §1。

## 1　将有界管当作扭对象

下表用行表示源、列表示靶。定义 $\mathcal T$ 的商 $\mathcal A$，其箭空间为
\[
 \begin{array}{c|cc}
        D(-,-)&\mathcal V&\mathcal B\\ \hline
        \mathcal V & \bar H & H\\
        \mathcal B & 0 & F
 \end{array} .
                                                                    \tag{1}
\]
在 $\mathcal V$ 上，$\bar H$ 为全部方向的联合一般像。记商核为 $I$。未满足 (B) 的周期对象在此商中是零。商的目的在于，进入有界管的箭真实保留，而有界管之间取有限路径，允许用核余核对解释部分评价。

核查 $I$ 是双边理想。对于 $Z\in\mathcal V$，到 $U\in\mathcal B$ 的箭前接 $\mathcal V$ 内的联合零箭所得为零，因为 $H(Z,U)$ 与 $H(\mathbb S^{-1}U,Z)$ 配对。$U\to U'$ 的无限根基箭前接 $Z\to U$ 也为零，配对后由 $U'\to\mathbb S Z$ 与 $\mathbb S Z\to\mathbb S U$ 的无限根基复合在有界管间仍为无限根基，和第一支无限根基箭配对为零。等价地，任意 $Z\to U\to U'$ 再后接 $U'\to\mathbb S Z$，在 $H(U,U')$ 的对侧得到无限根基箭。另有 $U\to Z\to U'$ 本身在无限根基内，以及 $\mathcal V$ 中经 $U$ 的复合在所有一般方向为零。连同其余显然的块即得。该理想为 $\Omega,\tau,\mathbb S$ 保持。

设
\[
                 J(X,Y)=I(Y,\mathbb S X)^\perp\subseteq H(X,Y).
\]
由 Serre 自然性，$J$ 为双边理想，$IJ=JI=0$。任一变量在 $\mathcal B$ 时有 $I=J$，由 (1) 和两边无限根基彼此为正交补。在 $\mathcal V$ 内 $J=[\mathcal B]$。所以 $J\subset I$。记
\[
     \mathcal E(X,Y)=J(X,\Sigma Y)\simeq D(Y,\tau X)^* .
                                                                    \tag{2}
\]
其两变量均通过 $\mathcal A$，而 $X,Y\in\mathcal V$ 时回到联合像正合稿的 $\mathcal E$。一个特别有用的等式是
\[
           \mathcal E(V,U)=0,\qquad
           \mathcal E(U,V)=H(U,\Sigma V)
                        \quad(U\in\mathcal B,\ V\in\mathcal V).      \tag{3}
\]
这里的 $\mathcal E(V,U)=0$ 用 $D(U,\tau V)=0$，不能据此把 $H(V,\Sigma U)$ 设为零。

## 2　上升射线的两个检验

取不可分解 $U\in\mathcal B$。沿其所在管的纯上升射线固定复合 $j_n:U\to U_n$，准长增加 $n$。

* 对任意 $Z$，后接 $j_n$ 在 $D(Z,U)$ 上单。若 $Z\in\mathcal B$，用有限路径在纯上升后仍非零，各层首项独立。若 $Z\in\mathcal V$，对偶为前接 $j_n$ 的 $H(U_n,\mathbb S Z)\to H(U,\mathbb S Z)$，无限根基箭都能沿上升延拓。这里可逐步用左几乎分裂箭，下降分量上的无限根基箭在低层按归纳沿上升延拓，再用网格交换回去。不同管的周期项也满足该论证。
* 对固定 $Z$ 及 $g\in I(Z,U)$，充分大 $n$ 有 $j_n g=0$ 于 $\mathcal T$。只需 $Z\in\mathcal B$，此时 $g$ 在无限根基。对每支 $l:U_n\to\mathbb S Z$，$l j_n$ 在 $\operatorname{rad}^n(U,\mathbb S Z)$ 内。源靶固定且 Hom 有限维，故充分大时全在无限根基，和 $g$ 的 Serre 配对为零。

再者，所有 $D(-,U)$ 在 $\mathcal A$ 中联合忠实。靶在有界管时直接取恒等。若 $g:X\to Y$ 在 $\mathcal V$ 中且 $\bar g\ne0$，则某一般口 $G$ 上 $H(G,g)\ne0$，取配对非零的 $Y\to\mathbb S G$ 即得。

## 3　容许三角确有单满性

任取
\[
          Y\xrightarrow u M\xrightarrow v X
                 \xrightarrow\delta\Sigma Y,\quad
                             \delta\in J(X,\Sigma Y).                \tag{4}
\]
在 $\mathcal A$ 中 $u$ 单、$v$ 满。若 $ug\in I$，对任意 $a:Y\to U$，$a\,\Omega\delta$ 属于 $I$，故某个 $j_n a$ 能延拓为 $M\to U_n$。于是 $j_n a g\in I$，由 §2 得 $a g\in I$，再由联合忠实得 $g\in I$。若 $g v\in I$，任取 $a$ 从 $g$ 的靶到 $U$。充分大时 $j_n a g v=0$，故 $j_n a g$ 经 $\delta$ 分解，属于 $J\subset I$。同理得 $g\in I$。

## 4　两侧的核提升

对 (4)，有
\[
         I(Z,M)\twoheadrightarrow I(Z,X),\qquad
         I(M,Z)\twoheadrightarrow I(Y,Z).
                                                                    \tag{5}
\]
若 $Z\in\mathcal B$，两侧所需均为 $J$ 的提升，直接对偶用 §3 的单满性即可。例如第一支对偶于 $D(X,\mathbb S Z)\to D(M,\mathbb S Z)$，由 $v$ 满得单。第二支对偶于 $D(Z,\mathbb S Y)\to D(Z,\mathbb S M)$，$\mathbb S$ 保持理想，故 $\mathbb S u$ 单。

以下取 $Z\in\mathcal V$。第一支给定 $g\in I(Z,X)$，其到 $X$ 的有界管部分分量为零。把 (4) 拉回至 $X_0\in\mathcal V$ 这一部分。按 (3)，拉回连接类到 $Y$ 的有界管部分为零，故所得三角是 $\mathcal V$ 内一列及有界管部分上的分裂列之和。这里中项在 $\mathcal V$ 内由联合像正合稿 §2 保证。对 $g:Z\to X_0$ 使用该稿 (3) 提升后，沿三角间的箭映回 $M$，仍在 $I$ 中。

第二支取 $g\in I(Y,Z)$。用联合像正合稿 §2 的反向全基余评价 $q':Z''\to Z$，其余箭为 $Z\to L$，$L$ 是一批一般齐次口的 Serre 像之和。选择这批口时，避开 $Y$ 的有限批有界管项及其相邻移位。于是 $g$ 后接 $Z\to L$ 为零，因在 $\mathcal V$ 部分用一般口检验，在有界管部分用所作避开。故 $g=q'g'$。取足够多口使 $D(Y,Z'')=D(M,Z'')=0$，这在 $Y,M$ 的有界管部分自动成立，余部由全基余评价保证。因 $g'\in I$，$\Sigma g'\,\delta=0$，故 $g'$ 延拓到 $M$，任何这样的延拓在 $I$ 内。后接 $q'$ 即得。

## 5　结论及核对范围

由 §3、§4 和 (2)，联合像正合稿 §§3–4 的六项正合及八面体证明逐项适用。故 (4) 的像给 $\mathcal A$ 一个遗传正合结构，
\[
      \operatorname{Ext}^1_{\mathcal A}(X,Y)=J(X,\Sigma Y)
             \simeq D(Y,\tau X)^*,\qquad
      \epsilon(X,Y)=\dim D(X,Y)-\dim D(Y,\tau X)
                                                                    \tag{6}
\]
对所有这些容许短列两侧可加。$\mathcal B$ 内是各管的有限路径商，$\mathcal V$ 内是此前的联合像商。部分评价 $U\to X\to Y\to\Sigma U$ 取旋转后在商中给 $0\to X\to Y\to\Sigma U\to0$，因为 $\Sigma U\to\Sigma X$ 属 (3)。尤其对满足 (B) 的管口，$\Sigma U$ 在此正合结构下实现了评价时实际增加的类。此前[管位置稿](StAR-tame-tube-index-2026-12-28.md) (3) 的有号变化与此一致。

(6) 尚未断言 $\mathcal A$ 是阿贝尔范畴。没有将其他周期管也当作 $\mathcal B$，因为那时 §1 两边无限根基不再正交，§2 消失性也没有证明。对全周期端本构造不提供正方向。

