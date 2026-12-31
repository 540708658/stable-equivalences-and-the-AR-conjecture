# 非周期标号的对角余量为零，且可同时比较整段远端

2026 年 12 月 28 日。解除[第 132 稿 §2](132-periodic-remainder.md)式 (4) 对角处的一位不定项。这里能识别余量所测的具体复合，也能把逐个固定差距的最终等式改成同一尾部上任意两点的等式。

## 1　切分理想的正交补

取 $\mathcal E=\operatorname{ind}\operatorname{Sub}(A/\operatorname{soc}A)$，$[\mathcal E]$ 表示经过其加性闭包分解的稳定箭理想。$\operatorname{add}(A/\operatorname{soc}A)=\operatorname{add}\Sigma S$。继续用[第 131 稿](131-cut-ideal.md)的 $\mathcal I,i,r$。有
\[
 \boxed{\begin{aligned}
     \mathcal I(V,\mathbb S U)^\perp&=[\mathcal E](U,V),\\
     \mathcal I(U,V)&=\{f:U\to V\mid f a=0
                              \text{ 对所有 }a:E\to U,\ E\in\mathcal E\},\\
     r(U,V)&=\dim_k [\mathcal E](U,V)/\mathcal I(U,V).
 \end{aligned}}                                                       \tag{1}
\]
前两行各自用稳定箭。此处不需清单有限。

证明。第 131 稿式 (3) 要求 $f$ 后接任意到 $\operatorname{add}\Omega S$ 的箭都经 $\operatorname{add}\Sigma S$ 分解。约化 $V$ 自然嵌入 $W_V'=\operatorname{rad} I(V)$，而 $W_V'\in\operatorname{add}\Omega S$。因此 $U\to V\hookrightarrow W_V'$ 在稳定意义下经 $\operatorname{add}\Sigma S$ 分解。这一复合在普通意义下亦如此。因为差项经过投射 $P$，而 $P\to W_V'$ 杀掉 $\operatorname{soc}P$，否则某个不可分解投射按单底检验分裂嵌入约化模。把差项也取作经 $P/\operatorname{soc}P$ 分解即可。现在取 $V$ 在该分解中间对象中的逆像，它在 $\operatorname{add}\mathcal E$，且 $f$ 经它分解。

反过来，任一 $E\in\mathcal E$ 嵌入若干 $\Sigma S$ 的和。从 $E$ 到投射根基的箭可先沿此嵌入延拓到相应投射，延拓像仍落在根基，因为源约化。于是经 $E$ 的箭满足第 131 稿式 (3)，得第一行。对 $\mathcal I(U,V)$ 取双正交补，测试所有经 $E\to U$ 分解的 $\mathbb S^{-1}V\to U$，再对 $\mathbb S^{-1}V\to E$ 用完美配对，得第二行。平方零给 $\mathcal I\subseteq[\mathcal E]$，故第三行成立。

例如对任意稳定砖 $U$，有精确判据
\[
                         r(U,U)=[U\in\mathcal E].                    \tag{2}
\]
确实恒等属于 $[\mathcal E]$ 恰当其本身在清单中，而恒等不属于平方零理想。

## 2　余量的有限秩公式

用第 131 稿式 (5) 的 $B$，普通顶、底列分别为 $t_U,s_U$。有
\[
 \boxed{\quad r(U,V)=B(x_{\Sigma U},x_V)+B(x_{\Sigma V},x_{\mathbb S U})
          +d_A(V)^t(t_U-P_A s_U)-d_A(\Omega U)^t s_V .\quad}           \tag{3}
\]
核对。由投射秩对偶及内射包列，
\[
 \dim\operatorname{Hom}_A(\Sigma U,V)=d_A(V)^tP_A s_U-p_A(U,V),\qquad
 \dim\operatorname{Hom}_A(\Sigma V,\mathbb S U)=d_A(\Omega U)^t s_V-p_A(\Omega U,V).
\]
两式相加用 $p_A(U,V)+p_A(\Omega U,V)=t_U^t d_A(V)-h(U,V)$。再把两个普通 Hom 维数各减去相应的 $B$ 就得到 $i(U,V)+i(V,\mathbb S U)$，即 (3)。

所以在 tame 端，$r$ 在**全部对象**上的表为有限秩。这里没有声称 $i$ 或 $[\mathcal E]$ 的维数表也有有限秩。

## 3　整个尾部的长方形

令 $U,V$ 为任意两个标号。对每个固定方向 $\sigma\in\{1,-1\}$ 存在 $a_0$，对任意 $a,b\ge a_0$ 同时有
\[
                      r(T^{\sigma a}U,T^{\sigma b}V)=r^\sigma(U,V).   \tag{4}
\]
事实上由于第 127 稿的仿射性，(3) 的每项在这样的长方形上均为次数至多各一的二元多项式。底列可由 $s_U=P_A^{-1}t_{\Sigma U}$ 计算。固定 $b-a=n$，第 132 稿给出沿这条直线的最终值为同一个 $r^\sigma(U,V)$。一个多项式在每条这样的整数直线上最终为同一常数，就在整个长方形上恒为该常数。

对同一系统 $\mathcal X=(X_i)$ 可同时选取 $a_0$。由 (2) 和 $\mathcal E$ 有限，
\[
 r(T^{\sigma a}X_i,T^{\sigma b}X_j)
      =\delta_{ij}\,[X_i\text{ 周期且 }X_i\in\mathcal E] .             \tag{5}
\]
周期标号由 $T$ 逐项固定。尤其只要两点中至少一项不周期，(5) 右边就为零，即
\[
                [\mathcal E](T^{\sigma a}X_i,T^{\sigma b}X_j)
                       =\mathcal I(T^{\sigma a}X_i,T^{\sigma b}X_j).
\]
这同时控制 $|a-b|$ 无界的情形，并非在每个差距上重新选阈值。对正交系统整体再施加一个固定移位仍成立。

## 4　有限端环中的零乘积

记 $E=\bigoplus_{L\in\mathcal E}L$，$\Lambda=\mathcal T(E,E)$。取 (5) 中所有**非周期**标号在指定尾部的点集 $\mathcal U$，令 $J_{\mathcal U}=[\mathcal U](E,E)$。则
\[
                \mathcal T(E,Y)J_{\mathcal U}=0\quad(Y\in\mathcal U),
                     \qquad J_{\mathcal U}^{\,2}=0.                  \tag{6}
\]
给定 $X,Y\in\mathcal U$，每个 $X\to E\to Y$ 都在 $\mathcal I$，故前接任一 $E\to X$ 后为零。即得第一式，再后接 $Y\to E$ 得第二式。允许 $Y$ 取同系统内的任一周期标号，第一式仍成立。

因此远端系统在一个固定有限代数上给出一批共享湮灭理想的模。还不能把不同整体移位所给的平方零理想任意相加，也不能用此式断定非周期标号数等于 $\Lambda/J_{\mathcal U}$ 的单模数。

