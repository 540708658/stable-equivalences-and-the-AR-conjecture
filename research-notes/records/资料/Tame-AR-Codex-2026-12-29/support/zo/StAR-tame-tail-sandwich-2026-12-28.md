# 两个平移尾上的根基切分理想夹在选管理想之间

项目 2，2026 年 12 月 28 日。研究证明，待独立核查。代数闭域上的基本连通表示无限 tame 自入射 $A$，普通模取右模。把全部 (B) 管取作 $\mathcal U$，$\mathcal W$ 是其双向稳定正交，$\mathcal N$ 取无任何平移周期直和项的对象。若无非周期对象，下文对 $\mathcal N$ 无内容。采用[选管稿](StAR-tame-orthogonal-tubes-2026-12-28.md)的 $I,J,D=H/I,\epsilon(X,Y)=d(X,Y)-d(Y,\tau X)$。$\mathbb S=\Sigma\tau=\Omega\nu$，$H$ 为稳定 Hom。$\chi_i$ 是不同选管方向的箭秩，$b_i(X)=\chi_i(1_X)$，$\sigma$ 由 $b_{\sigma i}(\Sigma X)=b_i(X)$ 约定，$\mathbb S$ 的方向作用同 $\Sigma$。

## 1　结论与依赖

令 $S$ 为一套实际单模的和，也可以是由普通加性稳定等价送来的那一套。写 $S_j$ 为各项，$P=\Omega S$，定义
\[
 \mathcal C_S(U,V)=
  \sum_j \{\,a: \Omega S_j\to V:\ H(a,S)=0\,\}\ H(U,\Omega S_j).
\]
这正是 tame [第 131 稿 §1](../../tame/131-cut-ideal.md) 的根基切分理想。对普通单模，后箭条件即其像在普通根基中。这个表述也能按加性等价转移。以下可在 $A$ 的稳定范畴内选矩阵，不要求原等价传递标量。

**定理。** 对任意固定 $X,Y\in\mathcal N$，有
\[
 \boxed{\quad
 J(\tau^nX,\tau^nY)\ \subseteq\
       \mathcal C_S(\tau^n X,\tau^n Y)\
                 \subseteq\ I(\tau^n X,\tau^nY)
              \qquad (|n|\gg0).\quad}                                \tag{1}
\]
允许 $X,Y$ 不属于任何系统。特别若 $I(X,Y)=J(X,Y)$，则两尾都给精确的同一理想。对一般 $X,Y$ 中间项模 $J$ 只能落在经 $\mathcal W$ 分解的余项内，见[核平方稿](StAR-tame-invisible-factor-2026-12-28.md)。没有假定 $\mathcal W=0$。

用到 tame [第 182 稿 §§1–3](../../tame/182-signed-motion.md)、[第 185 稿](../../tame/185-periodic-euler-positivity.md) 的有号平移及严格正性。具体只需对固定 $U,V\in\mathcal N$ 有
\[
         d(U,\tau^n V)=0\quad(n\gg0),\qquad
    e(U,\tau^n V)=h(U,\tau^n V)-d(U,\tau^n V)-d(\tau^n V,\mathbb S U)=O(1).
                                                                    \tag{2}
\]
第一项由各方向单独消失且方向有限。第二项用该稿第 182 篇 (3)，平移的一固定正幂在给定对象上是各方向一般评价变换的幂的乘积，$e$ 在各次评价下不变，见选管稿 (4)。只需逐对象取有限个剩余类。所用较长平移结论仍是外部项目研究稿的依赖，以下证明不以其余项已经为零为前提。

## 2　两个有限选择

**插值。** 对 $U,V\in\mathcal N$ 和任意固定有限批不同的实际齐次选管口 $G\in\Gamma$，对充分大 $n$ 有满射
\[
 H(U,\tau^{-n}V)\longrightarrow
     \bigoplus_{G\in\Gamma}\operatorname{Hom}_k
                         (H(G,U),H(G,\tau^{-n}V)).                   \tag{3}
\]
用这批口对 $U$ 作全基评价，得 $U'$。$U'$ 仍无周期项。选管项由选管稿 (5) 排除，其余周期项由全基余评价逆变换排除，因 $\mathcal W$ 项对这批口双向正交。也可直接在三角上分出该直和项，它会裂入 $U$。用 (2) 得 $d(\tau^{-n}V,\tau U)=d(\tau^{-n}V,\tau U')=0$，再用选管稿 (6) 的两式相减即得 (3)。因 $\tau G\simeq G$，也可把 $n$ 移到源端为 $+n$。

**选择顶。** 给定方向 $i$，取 $j$ 使
\[
 b_i(\Omega S_j)>0,\qquad
        \chi_{\sigma i}(b)=0
             \quad\text{对所有 } b:S_l\to\tau S_j .                \tag{4}
\]
这样的 $j$ 存在。$b_i(\Omega S_l)=b_{\sigma i}(S_l)$，正值集合非空，因为系统检测普通顶，非零实际一般口必须有到某件标号的非零箭。正值点之间按 $d(S_l,\tau S_j)>0$ 画 $j\to l$，由选管稿 §6 的排圈论证可取无出边的点，正值集合外则自动给零。特别从 $\operatorname{add}\Sigma S$ 到 $\Omega S_j$ 的所有箭在方向 $i$ 上取零。对此应用 $\mathbb S$，由 $\mathbb S\Sigma S=\nu S$ 及 $\mathbb S\Omega S_j=\tau S_j$ 得到。这一步只需要 $\nu$ 置换整套标号，选顶可以随方向改变。

## 3　正尾

显然两尾都有右包含。正尾时 $\Omega S_j\to\tau^n Y$ 在全部方向上一般为零，负尾时 $\tau^n X\to\Omega S_j$ 如此。对非周期 $S_j$ 用 (2)，对周期 $S_j$ 用一般值为零。

用 Serre 配对，左包含等价于
\[
       \mathcal C_S(V,\mathbb S U)^\perp\subseteq I(U,V)
                 \quad (U=\tau^n X,V=\tau^n Y).
\]
左边的 $g:U\to V$ 必满足每支 $a:V\to\Omega S_j$ 都有 $ag$ 经 $\operatorname{add}\Sigma S$ 分解。事实上这等价于 $\mathbb S(ag)$ 经 $\mathbb S U$ 到 $\operatorname{add} S$ 的左逼近分解，是稳定 Hom 中普通线性正交补的计算，亦见第 131 稿 (3)。

若 $\chi_i(g)>0$，取 (4) 的 $j$，再用 (3) 在方向 $i$ 取 $a$ 使 $\chi_i(ag)>0$。这里可先选定有限多口，在 $H(X,Y)$ 上联合检出方向 $i$，由有限维和一般秩定义即可。共同平移仍由同一批口检出，该批中至少一口上可使复合非零，由选管稿 (3) 得一般非零。因 (4) 排除经 $\Sigma S$ 分解，矛盾。正尾证毕。

## 4　负尾的顶条件

写 $U=\tau^{-n}X,\ V=\tau^{-n}Y$，$n\to+\infty$。给定 $g:U\to V$ 不在 $I$，记 $Z=\mathbb S U$，选 $i$ 使 $\chi_i(\mathbb Sg)>0$，按 (4) 选 $j$。将取
\[
        u:\Omega S_j\longrightarrow Z,\qquad
             H(u,S)=0,\qquad \chi_i((\mathbb Sg)u)>0.              \tag{5}
\]
由 Serre 非退化性，可再取 $v:V\to\Omega S_j$ 使 $uv$ 与 $g$ 配对非零，这证明左包含。

**只保留一个方向。** 先固定 $b:L\to\mathbb S X$，$L\in\mathcal N$，在方向 $i$ 一般满，在其余方向一般为零。这是第 182 稿 (4) 的取像构造。[逼近稿 §1](StAR-tame-escape-2026-12-28.md) 也给出证明，取一般商中第 $i$ 个等型部分，提升到可表子函子再取可表满射，源的周期部分可去除。令 $b_n=\tau^{-n} b$。只在
\[
                    u=b_n a,\quad a:\Omega S_j\to\tau^{-n}L
\]
中选箭。于是所有 $u$ 在 $i$ 以外的方向一般为零。

**大部分条件自动成立。** 给定 $t\in J(Z,S_l)$，则 $tu=0$。对 $S_l\in\mathcal N$，取任意 $v':S_l\to\tau S_j$，有
\[
                  (\mathbb S u)v'\in I(S_l,\mathbb S Z)
\]
因为 $\mathbb S u$ 只在 $\sigma i$ 可能有一般秩，而 $v'$ 在该处一般为零。与 $t$ 配对即证明 $tu=0$。若 $S_l$ 在 $\mathcal W$ 中，$J(Z,S_l)=0$；若 $S_l$ 在 $\mathcal U$ 中也有 $J(Z,S_l)=I(Z,S_l)=0$，因源在 $\mathcal V$。

对非周期 $S_l$，$H(Z,S_l)/J(Z,S_l)$ 的维数是 $d(Z,S_l)+e(Z,S_l)$，前者最终为零，后者由 (2) 有界。对周期 $S_l$，$h(Z,S_l)$ 直接按 $S_l$ 的有限平移轨有界。因此要求 $H(u,S)=0$ 只给 $a$ 加上统一有界余维的条件，设余维至多 $c$，可用各余维上界乘 $h(\Omega S_j,S_l)$ 后求和。此条件不依赖 $g$。

**同时达到非零。** 在方向 $i$ 预选 $c+1$ 批两两无交的实际齐次口，每一批都能在 $H(L,\mathbb S Y)$ 上联合检出该方向。取 $n$ 大使 (3) 对这批口的并成立。由于 $(\mathbb Sg)b_n$ 一般秩正，在每一批至少一处非零。若所有满足顶条件的 $a$ 都使 $(\mathbb Sg)b_n a$ 一般为零，则由选管稿 (3)，在这 $c+1$ 批的每一批上都必须复合为零。因 $b_i(\Omega S_j)>0$，在每批对应的矩阵空间上这是一个真线性限制。联合满射迫使余维至少 $c+1$，矛盾。因而可实现 (5)。全部方向有限，所选界可以统一。证毕 (1)。

## 5　切分余项的直接后果

记 $i_S=\dim\mathcal C_S$。对 $U=\tau^n X,V=\tau^n Y$，$X,Y\in\mathcal N$，由 (1) 和平方零性得
\[
 \boxed{
 0\le h(U,V)-i_S(U,V)-i_S(V,\mathbb S U)\le e(X,Y)
                   \qquad(|n|\gg0).}                                \tag{6}
\]
特别任一非周期稳定砖 $X$ 都有
\[
                  i_S(\tau^n X,\mathbb S\tau^n X)=1
                              \qquad(|n|\gg0).                       \tag{7}
\]
因 $d(X,X)=1=h(X,X)$，故对偶几乎消失箭已在 $J$。更一般地，只要 $H(X,Y)=D(X,Y)$，则正负两尾同时有 $i_S(U,V)=0$、$i_S(V,\mathbb S U)=h(X,Y)$，不要求两者属于同一套标号。

对 tame [第 132 稿 (4)](../../tame/132-periodic-remainder.md) 中的系统，两个对角余项在每个非周期标号上都为零。这个对角结论与 [第 133 稿 §§1、3](../../tame/133-zero-remainder.md) 重合，那里已用有限清单证明。本稿的新增内容是 (1) 对任意非周期对象之间的整批箭及 (6) 的控制。反之在切分系统 $S$ **自己**的平移周期标号 $S_j$ 上，取其周期倍数，则 $\mathcal C_S(S_j,\mathbb S S_j)=0$，因为目标在 $\operatorname{add}\Omega S$ 中，来自 $\Omega S_l$ 的箭若非零就是同构，不能被到 $S$ 的所有箭杀掉。故它自己的对角余项为一。不将此推给另一套系统的周期标号。

对一次扩张亦有
\[
 i_S(\tau^n\Omega X,\tau^n Y)\ \ge\ d(Y,\tau X).
\]
两者之差至多是 $e(\Omega X,Y)$。这不是把普通切分直接定义为一般投影，差只剩经 $\mathcal W$ 分解的部分。尚未证明该差在所有扩张上为零，也未由 (6) 得到数值群的反向秩界。
