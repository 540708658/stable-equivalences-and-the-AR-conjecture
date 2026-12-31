# 未被根基清单捕获的限制项必须占用有限可表配对

项目 2，2026 年 12 月 28 日。独立研究稿，待复核。沿用[顶零稿](StAR-tame-W-top-2026-12-28.md)的假设，$\mathcal W\ne0$。以下给出定量限制，适用于非 (B) 管。$H$ 是稳定 Hom，$\mathbb S$ 是 Serre 函子。实际端用右模，$S=\bigoplus_i S_i$ 是全套普通非投射单模，$\mathcal D=\operatorname{ind}\operatorname{Fac}(\operatorname{rad}\Lambda)$，$D=\bigoplus_{L\in\mathcal D}L$。使用根基清单有限性，原 tame 端可用 [Chen–Chen–Wen–Xia，Prop. 5.2、Remark 5.3](https://arxiv.org/pdf/2611.41684#page=24)。第 1 节的分解本身不需有限性。$\mathcal U,\mathcal W$ 的选取及实际端的传递见[补回稿 §2](StAR-tame-fill-2026-12-28.md)。

## 1　双边箭理想的夹逼

在 $\mathcal W$ 内写 $J_G=\{f:H(f,G)=0\}$，$[T]$ 允许分解的中项在 $\operatorname{add} T$，无须属于 $\mathcal W$。有
\[
     J_S\subseteq [D],\qquad J_{\mathbb S D}\subseteq [S],
          \qquad J_{\mathbb S D}^{\,2}=0.                          \tag{1}
\]
第一式因为顶零的普通代表落在靶根基，靶根基是其投射盖根基的商。第二式可取 Serre 正交补。具体说 $f:U\to V$ 满足 $H(f,\mathbb S D)=0$ 当且仅当 $H(D,f)=0$，于是 $f$ 与 $[D](\mathbb S^{-1}V,U)$ 正交，使用的是 $H(\mathbb S^{-1}V,U)\times H(U,V)$ 的 Serre 配对。$J_S(\mathbb S^{-1}V,U)$ 的正交补正是 $[S](U,V)$，因对所有 $U\to S_i$ 后接的共同核取正交补，所获箭由 $U\to S_i\to V$ 张成。此处必须让 $f$ 作配对的第二变量。又 $S\in\operatorname{add}D$，所以两支 $J_{\mathbb S D}$ 箭相乘为零。此处的平方零结论与 tame [第 29 稿 §1](../../tame/29-relative-hereditary.md)重合，后者在全稳定范畴给出更精确的半单商。

## 2　不经过重数商先计算有限可表箭

令 $\mathcal A$ 为限制函子 $M_X$ 及其直和项的范畴，$\Phi$ 为其中经过有限可表函子分解的理想，$B=\mathcal A/\Phi$。对混合对象限制的直和项 $L$ 置
\[
     a_i(L)=\dim\Phi(M_{S_i},L).
\]
这些数有限。$L=M_X$ 时，分别按 $S_i$ 所在部分为
\[
 a_i(M_X)=
 \begin{cases}
 0&S_i\in\mathcal U,\\
 h(S_i,X)&S_i\in\mathcal W,\\
 e(S_i,X)=h(S_i,X)-d(S_i,X)-d(X,\mathbb S S_i)&\text{其余}.
 \end{cases}                                                       \tag{2}
\]
使用[限制稿 §1](StAR-tame-W-restriction-2026-12-28.md)，以及只对混合 $X$ 写此表。$\mathcal W$ 行为普通单底重数，混合行为普通单底去掉两个一般方向的余项。

设有限 $G$ 满足 $M_{\mathbb S D}\in\operatorname{add} M_G$，在 $\mathcal A$ 内要求。可以给清单补上有限可表项，不改变它在 $B$ 中的像。任一 $L$ 有
\[
       L J_G\ \subseteq\ \sum_i \Phi(M_{S_i},L) M_{S_i}.            \tag{3}
\]
确实给 $U\xrightarrow f V$ 属于 $J_G$、$b\in L(V)$，用 (1) 将 $f$ 写成经有限份 $S_i$ 分解的和。对每项 $U\to S_i\to V$，后箭给 $M_{S_i}\to P_V$，再接 $b:P_V\to L$ 即为所需 $\Phi$ 箭。这里中项 $V\in\mathcal W$ 至关重要。

## 3　缺额界

用 $C_G=B/[M_G]$。对混合限制的任意两件直和项 $L,N$，有
\[
 \boxed{\quad
 \dim C_G(L,N)\le
 \dim\operatorname{Hom}_{\operatorname{End}_{\mathcal A}(M_S)}
                  \big(\Phi(M_S,L),\Phi(M_S,N)\big)
      \le \sum_i a_i(L)a_i(N).
 \quad}                                                             \tag{4}
\]
证明。任一 $\alpha:L\to N$ 在 $\Phi(M_S,-)$ 上作用为零，由 (3) 杀掉 $LJ_G$，故在 $C_G$ 中为零，见顶零稿 (1)–(3)。所以 $C_G(L,N)$ 是该作用的像的**商空间**，并不主张把 $C_G$ 直接作用到 $\Phi$ 上。前接 $\operatorname{End}_{\mathcal A}(M_S)$ 给右模结构，按各 $S_i$ 的投影取角即得第二界。

设混合对象 $X$ 的限制中各类型 $P$ 的重数为 $m_P(X)$。$P$ 在数值中用其实际提升，写 $P\nmid G$ 表示它在 $B$ 中不属于 $\operatorname{add}M_G$。则
\[
   \sum_{P\nmid G}m_P(X)^2\le \dim C_G(X,X)\le\sum_i a_i(M_X)^2,
      \qquad
   \sum_{P\nmid G} m_P(X)\le\sum_i a_i(M_X).                        \tag{5}
\]
左侧第一步取未出现类型上的半单商。第二个不等式对每个遗漏类型单独用 (4)，再按直和相加。更精确地，若 $P$ 在 $G$ 中未出现，则对每套满足 $M_{\mathbb S D}\in\operatorname{add}M_G$ 的实际系统都必须有某个 $S_i$ 使 $\Phi(M_{S_i},P)\ne0$。此结论可同时用于若干套实际系统或其有限次共同移位，只要把相应 $\mathbb S D$ 一起放入 $G$。对偶的上界用 $\mathcal E=\operatorname{ind}\operatorname{Sub}(\Lambda/\operatorname{soc}\Lambda)$，在 $G$ 中另放入适当测试，改用 $\dim\Phi(L,M_{S_i})$。具体地，在反范畴 $\mathbb S$ 变为 $\mathbb S^{-1}$，限制函子按逐点对偶和 Serre 恢复，故应放入 $\mathbb S^{-1}\mathcal E$。

对任意一套实际标号形成的混合和 $X$，(4) 的右侧只用另一端单模与它的有限可表误差，不用随拟长增长的全部稳定 Hom。特别当这个误差逐点为零，它的每个限制项都在相应有限清单中。一般尚无独立上界将该清单及其外部缺额共同压到 $2s(A)$。

## 4　两套实际单模时的双向夹逼

令 $X$ 是另一套实际端的混合单模之和，或这些项的有限直和，$L=M_X$。令 $\rho$ 为 $\operatorname{End}_{\mathcal A} L$ 在 $\Phi(M_S,L)$ 上的作用。正交性给出 $\Phi(L,L)=0$，所以 $\operatorname{End}_{\mathcal A} L=B(L,L)$。取 $G=\mathbb S D$，则
\[
       [M_S](L,L)\subseteq\ker\rho\subseteq[M_G](L,L)
                       \quad\text{于 }B(L,L).                      \tag{6}
\]
第二步由 §3。对第一步，$\Phi(M_S,M_S)$ 只在 $S$ 自己的 $\mathcal W$ 标号上非零，且这些限制是有限可表的。因此若取 $\alpha:L\to M_S,\ \beta:M_S\to L$，则 $\alpha\Phi(M_S,L)$ 落在可表标号分量上。把 $\beta$ 只保留这些分量后接到 $\alpha$ 上，所得自箭属于 $\Phi(L,L)=0$。故 $\rho(\beta\alpha)=0$。还用到商内 $[M_S]$ 的箭均能这样提升。于是 $C_S(L,L)$ 满到 $\operatorname{im}\rho$，再满到 $C_G(L,L)$。当 $\Phi(L,L)\ne0$，直接将这个作用定义在 $B$ 上就缺少良定义性。

这里的比较实际可反向使用同一论证。由 $J_S\subseteq [D]$，在 §2–3 中把控制理想的 $G$ 换成 $S$、把右边的 $S$ 换成 $D$，仍得到 (3)–(5)。这次 $G$ 的混合清单只用一套实际单模，但右侧须用整个 $D$ 的有限可表误差。
