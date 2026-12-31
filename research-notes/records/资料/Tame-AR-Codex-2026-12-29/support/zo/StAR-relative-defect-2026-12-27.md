# 普通滤过的相对重数、双向缺额与部分配对

项目 2 · 2026 年 12 月 27 日重启后的独立研究稿。只用普通模和短正合列，不使用三角商或另一端代数的实现定理。

## 1　设定与结论

固定代数闭域 $k$，令 $A$ 为连通基本非半单有限维 $k$ 代数，用有限生成左模。$J=\operatorname{rad} A$，$S_v$ 为普通单模，$P_v=Ae_v$ 为投射覆盖，$I_v=D(e_vA)$ 为内射包。令 $\mathcal P$ 是全体投射内射模，$p(U,V)=\dim_k[\mathcal P](U,V)$，$H(U,V)=\operatorname{Hom}_A(U,V)/[\mathcal P](U,V)$。约化模指无非零 $\mathcal P$ 直和项。记 $n=n(A)$，$r=r(A)$，$q=n-r$。连通非半单保证无单模属于 $\mathcal P$。

按[实现与局部归约稿 §4](../earlier/稳定AR-实现定理与局部归约-2026-12-16.md)，$\mathcal V$ 要求存在 $X_1,\ldots,X_m$ 同时满足

1. $\dim_k H(X_i,X_j)=\delta_{ij}$。
2. 每个普通单模 $S_v$ 可补某个 $Q_v\in\mathcal P$，使 $S_v\oplus Q_v$ 有普通有限滤过，各层商属于 $\{X_i\}$。
3. $m\le r$。

除计数应用外，以下推导只用 1、2。删去各 $X_i$ 的 $\mathcal P$ 直和项不影响 1、2。对一个含这种项的层商，先用投射性提升该直和项，再将该层到它的投影沿包含用内射性延拓，取总投影的核与各层相交。于是可设 $X_i$ 均约化。由 1 可知它们不可分解且两两不同构。对一个约化不可分解模，模掉 $[\mathcal P]$ 后可逆的自箭本来就可逆，因为局部端环的这个理想不含恒等。

记
\[
 T=\{v:P_v\in\mathcal P\},\qquad R=\{w:I_w\in\mathcal P\},
 \qquad I_{\pi v}=P_v\quad(v\in T).
\]
$\pi:T\to R$ 是两个 $r$ 元子集间的双射。称 $X_i\simeq S_v$ 时 $v$ 已匹配。记
\[
 E=\{i:I(X_i)\in\mathcal P\},\qquad F=\{j:P(X_j)\in\mathcal P\}.
\]
$I(M),P(M)$ 分别为内射包的靶模、投射覆盖的源模。将证明下列结果。

* 每个非单标号在 $E\cap F$，且 $|E|=|F|=m-q$。
* 每个模有唯一逐项最小的补 $\mathcal P$ 后滤过重数 $d(M)$，并有普通短列缺额、秩公式和压缩引理。
* 存在双射 $\rho:E\to F$，使对全部普通模 $Z$ 都有
\[
                         p(X_i,Z)=p(Z,X_{\rho i}).                   \tag{1}
\]
* $v$ 与 $\pi v$ 总是同时匹配或同时未匹配。未匹配点全在 $\pi$ 的整圈内。不能据此认定所有圈都已匹配。

## 2　在给定的滤过中抽出任意一支非零箭

每个模 $M$ 都能补 $\mathcal P$ 后有普通 $X$ 滤过。对组成列归纳，在 $0\to U\to M\to W\to0$ 的中项同时补入两端分别所需的直和项即可。

**双向检测。** 若 $H(X_i,M)=0$ 对所有 $i$ 成立，则 $M\in\mathcal P$。对每个普通 $X$ 滤过模 $D$ 按长度归纳可得 $H(D,M)=0$。事实上将 $D\to M$ 在子层的限制经 $\mathcal P$ 分解后，用内射性延拓并扣掉，剩余映射经末商分解。取 $D=M\oplus Q$ 即得。对偶地 $H(M,X_i)$ 全零也迫使 $M\in\mathcal P$。

**抽层引理。** 给 $0\ne\underline f\in H(X_i,M)$，固定 $M\oplus Q$ 的任一普通 $X$ 滤过。则有单射 $g:X_i\to M\oplus Q$，其向 $M$ 的分量代表 $\underline f$，且取商后原滤过只删去一层 $X_i$。

取任一代表并补零。从最高层开始，若复合到当前层商的箭经 $\mathcal P$ 分解，则由投射性把分解的后一支提升到当前层，扣去整个提升的复合。新代表落入前一层。不能一直退到零，否则 $\underline f=0$。第一次在商层相对非零时，该层商必为 $X_i$，复合在普通模中也是同构，故所取代表在该层分裂单。取商即证。对偶地，任何非零 $\underline h\in H(M,X_i)$ 可在给定滤过中改成一个满射，核的滤过只删去一层。

这一步同时解决逼近未必为单满的问题。若 $X_i$ 非单，取普通单商 $X_i\twoheadrightarrow S_v$。它不经 $\mathcal P$，否则从某个投射内射模到 $S_v$ 的分量满，$X_i$ 到其不可分解投射覆盖的分量在顶上非零，产生投射内射直和项。由抽层引理有嵌入 $X_i\hookrightarrow S_v\oplus Q$。若底上有某个 $S_w$ 的内射包不在 $\mathcal P$，则它不可能嵌入 $Q$，而非单不可分解模的底在根基内，任意到 $S_v$ 的箭都杀掉它，矛盾。因此 $I(X_i)\in\mathcal P$。对偶可得 $P(X_i)\in\mathcal P$。

所有普通单模都作为某个 $X_i$ 的顶出现，也都作为某个 $X_j$ 的底出现，由双向检测即可。故 $v\notin T$ 或 $v\notin R$ 都强制 $S_v$ 已匹配。若 $v$ 已匹配，其余 $X_i$ 的顶、底均避开 $v$，因为到单模及从单模的箭在约化模上没有非零的 $\mathcal P$ 分解。这就给出
\[
 E^c=\{i:X_i=S_w,\ w\notin R\},\qquad
 F^c=\{i:X_i=S_v,\ v\notin T\}.                                    \tag{2}
\]
其中同构对象用相同符号表示。

## 3　最短重数的存在、唯一性和可加性

以下只比较普通短列。称两个模若各补某些 $\mathcal P$ 后同构，则相对同构，等价于约化部分同构。给定非零 $\underline f\in H(X_i,M)$，考虑代表它的任一单射
\[
                  g:X_i\longrightarrow M\oplus Q,\quad Q\in\mathcal P.
\]
其余核的相对同构类只依赖于 $\underline f$。为证这一点，先给两个目标补齐投射内射项使之相同。两支箭 $g_1,g_2$ 的差可写成 $ba$，其中 $a:X_i\to Q'$，$Q'\in\mathcal P$。分别补上分量 $a$ 后，两支箭相差一个目标剪切自同构。又 $a$ 可沿各单射延拓，所以补上 $a$ 只使余核多一个 $Q'$。记所得约化余核为 $M_f$。

令 $\ell(M)$ 是 $M$ 补 $\mathcal P$ 后的最短普通滤过长度。对于有 $\mathcal P$ 直和项的 $M$，定义时**先去掉这些项**。于是 $\ell$ 只依赖约化部分。由抽层引理，$\ell(M_f)\le \ell(M)-1$。反过来，将 $g$ 的余核中的投射内射直和项沿商映射分裂下来，在中项删去该项，得
\[
             0\to X_i\to M^{\rm red}\oplus Q''\to M_f\to0 .
\]
把 $M_f$ 所需的最小滤过补项同时加到后两项，得到反向不等式。因此 $\ell(M_f)=\ell(M)-1$。

对 $\ell(M)$ 归纳。若 $\ell(M)=0$，则 $M\in\mathcal P$，最短重数为零。否则由检测固定一支相对非零的 $\underline f:X_i\to M^{\rm red}$。任何最短滤过都可以抽去这一层，余下的就是 $M_f$ 的最短滤过，故原重数唯一，记为 $d(M)$。同一个归纳说明任何普通 $M\oplus Q$ 的 $X$ 滤过重数都逐项不小于 $d(M)$。并且对任一非零首箭
\[
                           d(M)=\mathbf e_i+d(M_f).                 \tag{3}
\]
上述构造对偶也适用，因为两边的最短长度和最短滤过指的是同一批普通滤过。固定第二个直和项，先在第一个直和项内反复用 (3)，得到
\[
 d(M\oplus N)=d(M)+d(N),\quad d(M)=0\iff M\in\mathcal P,\quad
                 d(M)=\mathbf e_i\iff M^{\rm red}\simeq X_i .        \tag{4}
\]

## 4　双向缺额逐列比较

给普通短列 $\delta:0\to U\xrightarrow a V\xrightarrow b W\to0$，记
\[
 \begin{split}
   k_i(\delta)&=\dim\ker[H(X_i,U)\longrightarrow H(X_i,V)],\\
   l_j(\delta)&=\dim\ker[H(W,X_j)\longrightarrow H(V,X_j)].
 \end{split}
\]
分别有
\[
 \begin{split}
 k_i(\delta)&=p(X_i,V)-p(X_i,U)-p(X_i,W),\\
 l_j(\delta)&=p(V,X_j)-p(U,X_j)-p(W,X_j).                           \tag{5}
 \end{split}
\]
因为经 $\mathcal P$ 到 $W$ 的箭可沿 $b$ 提升成同类箭，投到 $W$ 为零的部分恰给出复合 $a$ 后相对为零的箭。第二行用内射性延拓。由 (2)，$i\notin E$ 时 $\operatorname{Hom}(X_i,\mathcal P)=0$，$j\notin F$ 时 $\operatorname{Hom}(\mathcal P,X_j)=0$，故下文把 $k,l$ 分别只写在 $E,F$ 上。

对 $i\in E$、$j\in F$ 取
\[
 \epsilon_i:\ 0\to X_i\to I(X_i)\to D_i\to0,\qquad
 \eta_j:\ 0\to L_j\to P(X_j)\to X_j\to0 .
\]
$D_i,L_j$ 仅在这些位置使用。由正交性，$k(\epsilon_i)=\mathbf e_i,\ l(\eta_j)=\mathbf e_j$。设非负整矩阵 $C^+,C^-$ 的列分别为 $\mathbf e_i+d(D_i)$ 和 $\mathbf e_j+d(L_j)$，列值空间为 $\mathbb Z^m$。

**重数缺额公式。** 对每个 $\delta$ 有
\[
                   d(U)+d(W)-d(V)=C^+ k(\delta)=C^-l(\delta).        \tag{6}
\]

证明第一个等号，对 $\ell(U)$ 归纳。$U\in\mathcal P$ 时分裂。否则取非零 $\underline f:X_i\to U$，用 §3 补出单射 $g:X_i\to U\oplus Q$。再取单射 $(a\oplus1)g:X_i\to V\oplus Q$。分别取余核 $U',V'$，得短列 $\delta':0\to U'\to V'\to W\to0$。称两支单射的短列分别为上、下行。对任意直和可加函数，其在 $\delta$ 的缺额等于在 $\delta'$ 的缺额加下行缺额减上行缺额，直接将六项代入即可。

上行的 $k$ 为零，因为首箭相对非零，正交性使它在从每个 $X_j$ 出发的 $H$ 上单。由 (3)，上行重数缺额也为零。若 $\underline{af}\ne0$，下行同理。若 $\underline{af}=0$，下行单射经 $\mathcal P$，故 $X_i$ 能嵌入投射内射模，$i\in E$。这支单射可经 $I(X_i)$ 延拓，延拓仍为单射，因为 $X_i$ 在其中本质。于是下行是 $\epsilon_i$ 加一个分裂列，其 $k$ 为 $\mathbf e_i$，重数缺额为 $C^+\mathbf e_i$。由 (5) 同步比较 $k$，再用 $\ell(U')=\ell(U)-1$ 和归纳即得。反向对 $\ell(W)$ 归纳，取满射和核，得到第二个等号。

**双向逐坐标配对。** 以 $l(\epsilon_i)$ 作列得矩阵 $B$，以 $k(\eta_j)$ 作列得矩阵 $B'$。则
\[
                  l(\delta)=B k(\delta),\qquad k(\delta)=B'l(\delta).
                                                                        \tag{7}
\]
这里没有约掉 $C^\pm$。事实上 (6) 及各列非负非零说明 $k=0$ 等价于 $l=0$。重复前一段对 $\ell(U)$ 的归纳。上行 $l=0$，下行 $l$ 在两种情形下分别为零或 $l(\epsilon_i)$。由 (5)，$l$ 同样满足上下行差公式，得到 (7) 第一式。对偶给另一式。

代入 $\epsilon_i,\eta_j$，得 $B'B=1,\ BB'=1$。互逆的非负整矩阵必为置换矩阵，例如它们把非负整数幺半群的不可分解元素互相双射。因此得到 $\rho:E\to F$，满足
\[
                   l_{\rho i}(\delta)=k_i(\delta),\qquad
                  C^+_{\cdot i}=C^-_{\cdot,\rho i}.                  \tag{8}
\]
由 (5)，$p(X_i,-)-p(-,X_{\rho i})$ 沿所有普通短列可加。在普通单模上两项都为零，故得 (1)。

## 5　秩公式与压缩

令 $K$ 的第 $v$ 列为 $d(S_v)$，$p^+(M)=(p(X_i,M))_{i\in E}$，$p^-(M)=(p(M,X_j))_{j\in F}$。由 (5)(6) 和普通组成列，
\[
               d(M)=K[M]-C^+p^+(M)=K[M]-C^-p^-(M).                 \tag{9}
\]
若非零约化模 $Z$ 满足 $[Z]\le[X_i]$ 且 $p^+(Z)\ge p^+(X_i)$，由 (9) 有 $0\ne d(Z)\le\mathbf e_i$，所以 $Z\simeq X_i$。对偶也成立。

若 $X^a=\bigoplus_i X_i^{a_i}$，约化模 $Z$ 满足 $[Z]=[X^a]$ 及 $p^+(Z)\ge p^+(X^a)$，则 $d(Z)\le a$。取 $Z$ 的最短滤过补项 $Q$。由 $[Z]+[Q]=\sum_i d_i(Z)[X_i]\le[X^a]$，知 $Q=0$，$d(Z)=a$，进而 $p^+(Z)=p^+(X^a)$。因此 $Z$ 有所给重数的普通滤过。

## 6　投射内射链与单模计数

固定 $v\in T$，$w=\pi v$。若 $X_i=S_w$，则 $i\in E$，$p(S_w,M)$ 恰为 $P_v$ 在 $M$ 中的直和项重数。确实，从 $S_w$ 到 $\mathcal P$ 的箭只能取值于 $P_v$ 的底，$P_v\to M$ 若不杀单底则分裂单。按 Krull–Schmidt 分解逐项计算即得。

由 (1)，$p(M,X_{\rho i})$ 也在全部约化模上为零。若 $X_{\rho i}$ 非单，取其投射内射覆盖 $Q'\to X_{\rho i}$，限制到 $JQ'$ 得非零箭，且显然经 $\mathcal P$。但 $JQ'$ 无投射内射直和项，否则它嵌入 $Q'$ 分裂，与其在根基中矛盾。故 $X_{\rho i}$ 单。再在 $M=P_v$ 上取值，得 $X_{\rho i}=S_v$。反过来从 $S_v$ 匹配出发对偶地得到 $S_w$ 匹配。

令 $D_0$ 为未匹配点集，$d_0=|D_0|$，$h$ 为非单标号数，$c$ 为所有完整 $\pi$ 圈的顶点数。于是
\[
 D_0\subseteq T\cap R,\qquad \pi D_0=D_0,\qquad
 m=n-d_0+h\ge n-c+h.                                                \tag{10}
\]
因此非自入射时，若 $d_0=0$，已有 $m=n>r$。若还要求条件 3 且 $q>0$，必有
\[
                         1\le h\le d_0-q,\qquad c\ge q+1.            \tag{11}
\]
特别，若完整圈的总顶点数至多为 $q$，则非自入射代数不在 $\mathcal V$。这个界没有预设 $m=n$。一般情况下缺的是排除 $d_0-h\ge q$。

## 7　从数值配对到实际箭

先说明任意对象的情形。设 $\alpha:U\to I'$ 是左 $\mathcal P$ 逼近，$\beta:P'\to V$ 是右 $\mathcal P$ 逼近。于是 $[\mathcal P](U,V)$ 为 $h\mapsto\beta h\alpha$ 在 $\operatorname{Hom}(I',P')$ 上的像。不需单满，且有
\[
\begin{split}
 \dim\ker(h\mapsto\beta h\alpha)
  &=\dim\operatorname{Hom}(\operatorname{coker}\alpha,P')
       +\dim\operatorname{Hom}(\operatorname{im}\alpha,\ker\beta),\\
 p(U,V)&=\dim\operatorname{Hom}(\operatorname{im}\alpha,P')
          -\dim\operatorname{Hom}(\operatorname{im}\alpha,\ker\beta).
\end{split}
\]
因为 $P'$ 内射，所有从 $\operatorname{im}\alpha$ 到 $P'$ 的箭可以延拓。对偶地 $p(U,V)=\dim\operatorname{Hom}(I',\operatorname{im}\beta)-\dim\operatorname{Hom}(\operatorname{coker}\alpha,\operatorname{im}\beta)$，这里用 $I'$ 投射。$\ker\alpha$ 是 $U$ 中支撑在 $R^c$ 上的最大子模，$\operatorname{coker}\beta$ 是 $V$ 中支撑在 $T^c$ 上的最大商模。前者从 $\operatorname{Hom}(U,I_w)\cong D(e_wU)$ 逐点得到，后者从 $P_v$ 的取值逐点得到。

令 $f_i:P(X_i)\to I(X_i)$ 为覆盖接包络。记 $\nu=D\operatorname{Hom}_A(-,A)$，只在投射到内射的等价上使用它。对 $i\in E$ 和 $j=\rho i\in F$，有**普通箭的同构**
\[
                              \nu f_i\simeq f_j.                    \tag{12}
\]
特别，作为关于 $Z$ 的逆变函子，
\[
                        D[\mathcal P](X_i,Z)\simeq
                                     [\mathcal P](Z,X_j).           \tag{13}
\]
同构的选择不要求唯一。

证明。因 $I(X_i)$ 投射内射，从 $X_i$ 到 $Z$ 的 $\mathcal P$ 分解均可沿包络延拓。故 $p(X_i,Z)=\operatorname{rank}\operatorname{Hom}(f_i,Z)$。对偶后得到 $\operatorname{rank}\operatorname{Hom}(Z,\nu f_i)$。因 $P(X_j)$ 投射内射，$p(Z,X_j)=\operatorname{rank}\operatorname{Hom}(Z,f_j)$。由 (1) 对全部 $Z$ 取等。于是
\[
 \dim\operatorname{Hom}(Z,\nu P(X_i)\oplus\ker f_j)
            =\dim\operatorname{Hom}(Z,P(X_j)\oplus\ker\nu f_i).
\]
这两个第二变量同构。具体地，对其中任一不可分解项 $L$，向两边全部不可分解项的代表取根基箭的基，合并成 $g:L\to B$。对于任一边 $W$，$L$ 的直和项重数为
\[
 \dim\operatorname{Hom}(L,W)-\dim\operatorname{Hom}(B,W)
                +\dim\operatorname{Hom}(\operatorname{coker}g,W).
\]
这是因为预合成 $g$ 的像恰是 $\operatorname{rad}(L,W)$。

两个核均无内射直和项。否则在源中分裂，与 $f_j,\nu f_i$ 的右极小性矛盾。后者由 $f_i$ 的右极小性和投射到内射的等价得到。故两个内射源同构，两核分别同构。同一个模到同构的内射模的两支单射在目标自同构下等价，分离内射包直和项即可。因而两支箭到其像同构。两靶都是相应像的内射包，因 $f_j$ 左极小，$f_i$ 的左极小性也由上述等价带到 $\nu f_i$。故 (12) 成立。对 Hom 映射的像取向量空间对偶即得 (13)。整个论证没有假定 $\nu$ 是 $A$ 模范畴的自等价，亦未将 $\nu(\operatorname{im} f_i)$ 与 $\operatorname{im}\nu f_i$ 混同。

