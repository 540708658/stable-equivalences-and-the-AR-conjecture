# 第一次需要某个投射内射补项时的结构与真切分的严格下降

项目 2，2026 年 12 月 27 日。假设 1、2，用[相对缺额稿](StAR-relative-defect-2026-12-27.md)、[补项稿](StAR-relative-corrections-2026-12-27.md)、[抽层稿](StAR-relative-cuts-2026-12-27.md)的记号。$\ell(M)=\sum_i d_i(M)$，只记约化部分的最短长度。普通根基为 $J$。$D$ 表示没有匹配的普通顶点集。全篇均为普通模论证，未作稳定范畴的旋转。

## 1　第一次使用一个固定补项

对 $v\in T$ 记
\[
       b_v=\min\{\ell(M): M\text{ 约化},\ \beta_v(M)>0\}.
\]
空集取 $+\infty$。则 $b_v$ 有限恰当 $v\in D$，此时
\[
             2\le b_v\le
        \min\{\ell(S_w): (R_*)_{vw}>0\}.                             \tag{1}
\]
对任一达到最小值的 $M$，有以下结论。

* $M$ 不可分解。存在唯一的标号 $i,j$，使
\[
   \dim H(M,X_l)=\delta_{il},\qquad \dim H(X_l,M)=\delta_{jl}
                  \quad(\text{所有 }l).
\]
* 取非零相对类的代表 $g:M\to X_i$ 及 $f:X_j\to M$。则
\[
\begin{split}
 \beta_v(M)&=\dim\ker[\operatorname{Hom}(X_i,S_v)
                                      \xrightarrow{g^*}\operatorname{Hom}(M,S_v)]\\
           &=\dim\ker[\operatorname{Hom}(S_{\pi v},X_j)
                                  \xrightarrow{f_*}\operatorname{Hom}(S_{\pi v},M)]
             \le\min(t_{vi},s_{\pi v,j}).                            \tag{2}
\end{split}
\]
其中 $i,j$ 均非单，$g$ 不满，$f$ 不单。抽层稿 (5) 在这两核间的配对非退化。
* 以上关于 $v$ 的全部结论同时适用于每个满足 $b_w=b_v$ 且 $\beta_w(M)>0$ 的 $w$。$\beta_w(M)>0$ 时必有 $b_w\le b_v$。

**证明。** 对未匹配 $v$，取顶含 $S_v$ 的非单 $X_i$，再取它的单底 $S_w$。用抽层稿 (3) 于 $S_w$，复合到底后取顶为零，故 $(R_*)_{vw}\ge t_{vi}s_{wi}>0$。对已匹配的 $v$，任何 $X_i$ 到 $S_v$ 的非零箭只能是标号 $S_v$ 自身的标量自箭。故在任意约化 $M$ 同时抽全部相对顶时，抽层稿的 $A_v(M)=0$，迭代至零得 $\beta_v(M)=0$。$\ell=1$ 时为某个 $X_i$，也无需补项。由此得 (1)。

取极小 $M$。直和可加性迫使 $M$ 不可分解。对任意非零相对箭 $g:M\to X_i$ 单独抽层，核的约化长度减一，故不再需要 $P_v$，于是该箭单独的顶关系空间维数等于 $\beta_v(M)>0$。若存在第二支独立的箭，可以是另一标号，或同标号上的第二支基向量，则同时抽两支的关系空间包含各自关系空间的外直和，维数至少 $2\beta_v(M)$。但同时抽层的公式使该维数至多为 $\beta_v(M)$，矛盾。双向检测和底的对偶论证给出两支唯一箭及 (2)。顶核非零强制 $g$ 不满，底核非零强制 $f$ 不单，又由 (2) 所涉及的顶底均未匹配，两标号都非单。抽层稿 (6) 中剩余核心长度又降低，故
\[
        \beta_v(M)=2\beta_v(M)-\lambda_v(M),\qquad
                         \lambda_v(M)=\beta_v(M).
\]
证毕。

## 2　不用另一端代数的高度

对非单标号的任一非零真子模 $U\subsetneq X_i$，记 $c=(i,U)$，$W=X_i/U$，$a:U\hookrightarrow X_i$。定义
\[
 h(c)=\min\{\ell(M):M\text{ 约化},\
             \exists\, u:M\to U,\quad\underline{a u}\ne0\}.          \tag{3}
\]
相对商用下划线表示。取 $M=U$ 可知高度有限，因为包含在底非零。若 $\ell(M)=1$，相对非零会使某个 $X_j\to X_i$ 可逆，迫使 $a$ 满，矛盾。故 $2\le h(c)\le \ell(U)$。增大 $U$ 只会降低或保持高度。则
\[
             b_v=\min_{i,\ X_i\twoheadrightarrow S_v}
                       h(i,\ker(X_i\to S_v))\qquad(v\in D).         \tag{4}
\]
事实上若 $au$ 复合到 $S_v$ 为零，单独抽这一箭就有至少一份顶亏损。反向用 §1 的 $M$、$g$ 和 (2) 中的任一非零核向量。对偶地 $b_v$ 也等于从 $X_j/S_{\pi v}$ 出发，向任意约化 $M$ 作箭并要求前接商投影后相对非零时，所有这类商和 $M$ 的最小长度。

**最小见证的两点性质。** 对达到 (3) 的 $(M,u)$，$au$ 是 $M$ 的唯一相对顶基向量，且 $H(X_l,u)$ 对所有 $l$ 单。若还有独立顶箭 $g':M\to X_j$，沿它抽层得 $K\to M\oplus Q\to X_j$。$au$ 补零后限制到 $K$ 的相对类非零，否则将经 $\mathcal P$ 的分解沿包含延拓，余箭经 $g'$ 分解，与独立性矛盾。于是得到更短见证。若 $H(X_l,u)$ 不单，取非零被杀的相对箭，补投射内射项使它成为单射。将 $u$ 补零后，沿该单射延拓并扣去经 $\mathcal P$ 的分量，得从删一层后的余核到 $U$ 的见证，也矛盾。

## 3　扩张非零必严格下降

对另一切分 $c'=(j,U')$，$W'=X_j/U'$，有
\[
  \operatorname{im}\big(\operatorname{Ext}^1_A(W,U')
            \to\operatorname{Ext}^1_A(X_i,X_j)\big)\ne0
                     \quad\Longrightarrow\quad h(c')<h(c).         \tag{5}
\]
第一变量沿 $X_i\to W$ 拉回，第二变量沿 $a':U'\to X_j$ 推出。这个现象在[合作稿 §1](../joint/StAR-Cartan-sync-2026-12-20.md)由实际逆向等价给出。这里用的是另一种高度，不需实现定理。

**证明。** 取达到 (3) 的 $(M,u)$，对 $au$ 抽层得
\[
  0\to K\to M\oplus Q\xrightarrow{(au,b)}X_i\to0,\qquad
                          \ell(K)=h(c)-1,\quad Q\in\mathcal P .
\]
用 $W$ 的投射内射覆盖 $P\to W$ 和向 $X_i$ 的提升 $p:P\to X_i$ 写出真切分的列
\[
               0\to\Omega W\to U\oplus P
                             \xrightarrow{(a,p)}X_i\to0 .
\]
该列是覆盖列沿 $X_i\to W$ 的拉回，核的标定允许相差符号。用 $u$ 及 $b$ 沿 $(a,p)$ 的提升得到上下两列间末项为恒等的交换图，核间箭记为 $d:K\to\Omega W$。任一所述扩张可用 $z:\Omega W\to U'$ 推出覆盖列表示。它在 $\operatorname{Ext}^1_A(X_i,X_j)$ 的像就是用 $a'zd$ 推出第一条列。若 $\underline{a'zd}=0$，将分解沿 $K\hookrightarrow M\oplus Q$ 延拓，推出列分裂，矛盾。于是 $zd$ 在 $c'$ 给出长度至多 $h(c)-1$ 的见证。证毕。

同一标号的不同切分作为不同顶点时，(5) 仍同时有效。尤其 $b_v$ 是这些扩张下降中、按一个普通单商最小化后的高度。不能把 (5) 直接当作普通点之间的无圈性，因为一个普通点上的不同满射可有不同高度。

## 4　同一对标号可同时达到任意多个最低高度

固定 $d\ge2$ 和 $a\ge2$。取 $d$ 个点，每对有序点之间有 $a$ 支箭，允许环。以 $x_{uv}^l:u\to v$ 记箭，以 $z_u$ 记点 $u$ 的二次底元，规定
\[
 x_{vw}^b x_{uv}^l=\delta_{wu}\delta_{bl}z_u,\qquad
                    Jz_u=z_uJ=0 .
\]
与本原幂等元的乘法按路径定义。取在每个 $z_u$ 等于一、其余基元为零的迹，所得配对对称非退化，故 $A$ 自入射，$P_u=I_u$。记 $D$ 为各元都等于 $a$ 的箭数矩阵，这一节不用 $D$ 表示顶点集。

令 $X_i=\Omega^2 S_i$。由自入射情形的合痕自等价满足条件 1。这里对任一短列，先用两端的极小投射覆盖作马蹄，再对所得核列作同样的马蹄。于是中项的二次合痕补若干投射项后是两端二次合痕的扩张。对 $\Omega^{-2}M$ 的普通组成列迭代，得到条件 2。条件 3 在这里为等号。

固定一支从 $i$ 到 $j$ 的箭，取它给出的非分裂长二模 $0\to S_j\to W\to S_i\to0$。则 $\Omega W$ 是 $JP_i$ 中将一次层减少一个 $S_j$ 得到的子模，仍以 $\operatorname{soc}P_i$ 为根基，因为剩下非零的一次元可配到 $z_i$。第一遍马蹄给出
\[
                 0\to\Omega S_j\to\Omega W\oplus P_j
                                         \to\Omega S_i\to0 .
\]
第二遍所用投射模重数为 $D e_i+D e_j$，而 $\Omega W\oplus P_j$ 的极小覆盖重数为 $D e_i-e_j+e_j=D e_i$。于是
\[
             0\to X_j\to\Omega^2 W\oplus P(D e_j)\to X_i\to0 .
\]
模 $\Omega^2 W$ 约化且相对不同构于零或任一 $X_l$，因为 $W$ 约化且非单。因此这就是最短滤过，
\[
          \ell(\Omega^2 W)=2,\qquad
          \beta_v(\Omega^2 W)=a,\qquad b_v=2\quad(1\le v\le d).
\]
唯一的相对顶、底标号分别是 $i,j$，可由稳定等价或 §1 得到。因此即使限制到真实稳定自等价，全部 $d$ 个顶点也能共用同一个模、同一对标号，且 (2) 的配对秩可以同时任意大。这个例子排除由每个点任选一个最小见证直接得到单射，未排除从所有见证中另作匹配。它满足原命题的结论。

