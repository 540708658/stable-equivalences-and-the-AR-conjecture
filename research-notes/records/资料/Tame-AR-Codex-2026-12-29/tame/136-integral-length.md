# 全部增长复合秩的最小分母与一个有限长度商

2026 年 12 月 28 日。这里使用[第 126](126-uniform-convexity.md)、[127](127-two-tails.md)稿。一般的整秩函数与阿贝尔函子范畴上的长度函数之间的联系见 [Conde–Gorsky–Marks–Zvonareva](https://arxiv.org/abs/2209.00898)。本文直接给出所需的有限长度商，不调用大模范畴或不可分解 endofinite 对象的分类。单个未平均函数未必在合痕下不变，不能径直把它当成移位不变的三角秩函数。

## 1　每个固定箭的整数分段线性公式

记 $r_f(M)=\operatorname{rk}\mathcal T(M,f)$。对任意稳定箭 $f:U\to V$ 固定普通代表，取 $P_V\to V$ 的投射盖，令 $K_f$ 为 $U\oplus P_V\to V$ 的核。则
\[
 r_f(M)=\dim\operatorname{Hom}_A(M,U)-\dim\operatorname{Hom}_A(M,K_f)
                                  +\dim\operatorname{Hom}_A(M,\Omega V).
                                                                    \tag{1}
\]
事实上普通复合像加上全部过投射箭恰为到 $U\oplus P_V$ 的普通 Hom 的像，扣去过投射秩即得。

对第 126 稿 §2 的开轨道模 $M$ 及固定普通模 $Y$，普通 Hom 的维数也是 $x_M=(t_M,u_M)$ 的连续、正齐次、有限分段整线性函数。取 $W_M=P_MJ,\ R_M=MJ$，表示箭 $f_M:W_M\to R_M$。普通 Hom 是
\[
   \operatorname{Hom}(P_M,Y)\oplus\operatorname{Hom}(R_M,Y)
       \to\operatorname{Hom}(W_M,Y),\quad(a,b)\mapsto a|_{W_M}-b f_M
\]
的核。先消去第一项，核维数是 $\dim\operatorname{Hom}(\operatorname{top} M,Y)$ 加上
\[
    \dim\ker\big[\operatorname{Hom}(R_M,Y)
                       \longrightarrow\operatorname{Ext}^1_A(\operatorname{top}M,Y)\big].
\]
后一支为固定类型的矩阵模板，每一位置的选择独立。用第 126 稿 §2 的任意重数开轨道和 §3 的关联集维数公式即可。没有要求 $Y$ 约化。以 (1) 组合，得到 $r_f(M)=R_f(x_M)$，$R_f$ 有同样的分段整线性性质，未要求凸性。

## 2　最小分母

对任一标号 $X$，取方向 $\epsilon=\pm1$。记
\[
        v_X^\epsilon=x_{\tau^{\epsilon(n+l)}X}-x_{\tau^{\epsilon n}X}
                       \quad(n\gg0),\qquad
        \mu_X^\epsilon(f)=\lim_{n\to\infty}\frac{r_f(\tau^{\epsilon n}X)}n.
\]
第 127 稿的 $l$ 可任取正倍数。则 $\mu_X^\epsilon(f)=R_f(v_X^\epsilon)/l$，所以固定代数上，**全部候选标号给出的整张箭秩函数只有有限多种**，不限测试箭。若 $X$ 非周期，记 $g_X^\epsilon$ 为 $v_X^\epsilon$ 各坐标的最大公因数，有
\[
 \boxed{\quad \sum_{f\in\mathcal T}\mathbb Z\mu_X^\epsilon(f)=
                     \frac{g_X^\epsilon}{l}\mathbb Z .\quad}          \tag{2}
\]
左边取所有箭值生成的加法群。包含于右边是 §1 的整线性分段。反向用[第 125 稿 §1](125-rank-jumps.md)在反代数上的有限测试。对偶后的测试秩是原代数中 $\mathcal T(f',M)$ 的秩，通过 Serre 对偶即为某个 $r_f(M)$。因此 $x_M$ 全部坐标均为有限多个这种秩的固定整数线性组合。取斜率得证。

故全部值的最小公分母为 $l/\gcd(l,g_X^\epsilon)$，最小正格距为 $g_X^\epsilon/l$。两者一般不是彼此倒数。若把 $l$ 另乘正整数，分子中的 $g_X^\epsilon$ 也相应放大，式 (2) 不变。若 $X$ 周期，则全体取值为零。

## 3　把有限多个方向放在同一个商上

取有限表示反变加性函子的阿贝尔范畴 $\mathcal A=\operatorname{mod}\mathcal T$，$h_U=\mathcal T(-,U)$。存在弱核由三角给出，每个有限表示函子同构于某个 $F_f=\operatorname{im}h_f$，后者用其表示箭的锥即可。对非周期标号及两个方向，
\[
                   L_X^\epsilon(F_f)=l\mu_X^\epsilon(f)
\]
是在短正合列上可加的非负整数函数，因为它是点值维数除以 $n$ 后的极限再乘 $l$。只取不同函数各一次，记总和为 $L$。令 $\mathcal N=\{F:L(F)=0\}$，这是 Serre 子范畴。在 $\mathcal Q=\mathcal A/\mathcal N$ 上，$L$ 是严格正的整长度函数，故每个对象长度有限。若所有标号周期，取零商。

商中只有有限多个单对象同构类 $D_1,\ldots,D_r$。任一普通模的组成列经稳定三角及可表函子给出，$h_U$ 的商像的全部单因子均出现在某个 $h_{S_i}$ 的商像中。具体地，三角 $V\to U\to W\to\Sigma V$ 给 $h_V\to h_U\to h_W$ 在中间正合，足以作此归纳。全部有限表示函子都是某个可表函子的商。并且对任一系统 $\mathcal Z$，同一论证用相对抽层给出**每个** $D_s$ 都出现在某个 $h_{Z_i}$ 的商像中。

写 $b_s(U)$ 为这些单因子的重数，$b(U)$ 为整列。$\Omega,\nu,\tau$ 诱导商上的置换，因为函数全体对共同移位、Nakayama 作用封闭。$\tau$ 保持每一个 $L_X^\epsilon$，但不据此认定逐个固定单因子。设 $m_{X,s}^\epsilon=L_X^\epsilon(D_s)$。则
\[
 \begin{aligned}
   l\lim_{n\to\infty}\frac{h(\tau^{\epsilon n}X,Y)}n
                           &=\sum_s m_{X,s}^\epsilon b_s(Y),\\
                  \gcd_s m_{X,s}^\epsilon&=g_X^\epsilon
                                      \quad(X\text{ 非周期}).          \tag{3}
 \end{aligned}
\]
后一式因每个商中单对象都可由某个 $F_f$ 表示，结合 (2)。取 $X$ 周期时 $m_X^\epsilon$ 按零列处理。

对任意稳定对象 $Y$，$b(Y)=0$ 当且仅当 $Y$ 平移周期。周期时逐个 $h(\tau^n X,Y)$ 有界。若不周期，由第 127 稿，$h(\tau^n\Omega^{-1}Y,S)/n$ 正极限，通过 Serre 对偶且 $\nu S=S$，等于 $h(\tau^{-n}S,Y)/n$ 的正极限。这里 $S$ 是普通单模和。故有单因子。该商检测所有非周期对象，但没有把 $b$ 断言为三角上可加的向量。

## 4　一个可直接检验的加强

记 $w=\sum_i m_{S_i}^-$，对列 $b$ 的合痕置换写作 $P_\Omega$，即 $b(\Omega Y)=P_\Omega b(Y)$。则第 81 稿的数量为
\[
             a_S(Y)=\frac1{2l}\,w^t(I+P_\Omega)b(Y).                  \tag{4}
\]
因为 $h(\tau^{-n}S,Y)=h(\tau^n\Omega^{-1}Y,S)$ 且 $S$ 在 $\nu$ 下固定。对称于两种合痕奇偶即得。记
\[
      \theta_s=\frac1{2l}\big(w^t(I+P_\Omega)\big)_s,\qquad
      \theta_*=\min_{\theta_s>0}\theta_s .
\]
若有非周期对象，则 $\theta_*$ 存在。对任一系统，设非周期数为 $p$、周期数为 $z$，非周期标号最短 $\nu$ 轨长为 $h$。按第 85 稿式 (1)，
\[
               \sum_i(\theta^t b(Z_i))^2
                  +g^2\frac{hz}{z+2h}\le4s(A),\qquad
   g=\max\left\{\theta_*,\,\min_{S_i\text{ 非周期}}\frac{g_{S_i}^-}{l}\right\}.
                                                                    \tag{5}
\]
此处在一个连通非孤立部分上用式 (5)。后一种下界因每个非周期 $Y$ 的 $w^t b(Y)$ 和 $w^t b(\Omega Y)$ 分别正，每项正贡献都至少为相应的 $g_{S_i}^-$。还可同时要求 $\sum_i b_s(Z_i)\ge1$，所有 $s$ 都要满足，含 $\theta_s=0$ 的行。特别有
\[
     p\,g^2+\sum_{\theta_s>g}\theta_s(\theta_s-g)
                  +g^2\frac{hz}{z+2h}\le 4s(A).                      \tag{6}
\]
确实对任一非周期标号写 $a=\theta^t b\ge g$。若某些出现的 $\theta_s>g$，则 $a(a-g)\ge\sum_{\theta_s>g}b_s\theta_s(\theta_s-g)$，且 $a^2\ge g^2+a(a-g)$。再按各行的必出现性相加。没有把不同 $D_s$ 强配给不同标号。

这里 $r$ 是函子范畴的有限长度商中的单对象数，与要求的 $s(A)$ 并无已证等式。式 (5)–(6) 是必要条件，在 $r$ 小或不存在昂贵的单因子时可能仍然很弱。

