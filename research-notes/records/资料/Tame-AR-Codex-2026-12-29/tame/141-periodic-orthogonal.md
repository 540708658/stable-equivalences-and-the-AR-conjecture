# 两尾平均增长的共同正交空间

2026 年 12 月 28 日。用[第 131 稿](131-cut-ideal.md)的整双线性型 $B$，定义在含投射坐标的格
$\mathbb Z^{s(A)}\oplus\mathbb Z^{\mathcal D}$ 上，第一组为顶，第二组为根基直和项。$P(t)$ 的状态记为 $\mathbf p(t)=(t,\langle\operatorname{rad}P(t)\rangle)$，其根基部分只占 $\mathcal W=\{\Omega S_i\}$。仍在已知 tame 端。

## 1　两个严格的消去式

令 $g_M=x_M+x_{\Omega M}-\mathbf p(t_M)$，$e$ 为第 131 稿的切分扩张像。由该稿 §3，
\[
 \begin{aligned}
 B(x_Y,g_M)&=h(Y,M)-e(Y,M)-e(Y,\Omega M),\\
 B(g_M,x_Y)&=h(\Omega M,Y)-e(M,Y)-e(\Omega M,Y).                      \tag{1}
 \end{aligned}
\]
特别 $g_M$ 的组成列为零。若 $M=\tau^n X,Y=\tau^m Z$，对固定 $X,Z$，(1) 的绝对值均为 $O(1+|n-m|)$，用第 34 稿逐步差界。若 $Z$ 平移周期，则不依赖 $m,n$ 而有界。$Y$ 为投射时两个值都是零。

设
\[
 L_{\rm per}=\operatorname{span}_\mathbb R
       \{\mathbf p(e_i),x_Y:\ Y \text{ 平移周期}\},\qquad
 L^\circ=\{z:B(z,L)=B(L,z)=0\}.
\]
即使周期模有无穷多个，该空间也只有有限维数。给任何已证周期的有限清单，可以先用这个子空间的较大正交空间作必要检验。

## 2　平均增长的顶和组成列独立于子列

对任意非周期不可分解 $X$ 置 $U$ 为其 $\nu$ 轨道的平均，按形式直和除以轨长理解。固定一个方向 $\epsilon=\pm1$，记
\[
 a=\lim_{n\to\infty}t_{\tau^{\epsilon n} U}/n,\qquad
 b=\lim_{n\to\infty}t_{\tau^{\epsilon n}\Omega U}/n .
\]
二者无条件存在且有理，用第 127 稿任意模对单模的逐项结论。因为
\[
 d_A(\tau M)-d_A(M)=C_A(t_{\Omega M}-t_M)
\]
对 $\nu$ 固定的 $M$ 成立，且 $d_A(\tau^nU)=O(1+|n|)$，必有 $C_A a=C_A b$。否则逐步累加有非零二次项。这对负向也成立。

取任一第 138 稿的共同子列，记
\[
  v=\lim_n x_{\tau^{\epsilon n}(U+\Omega U)}/n,\qquad
  w=v-\mathbf p(a).
\]
则
\[
   t(v)=a+b,\quad d_A(v)=C_A a,\qquad
   t(w)=b,\quad d_A(w)=0,\quad w|_{\mathcal W}=-a .                  \tag{2}
\]
第二组 $\mathcal W$ 坐标用 $\Omega S_i$ 按 $i$ 编号，因为约化模根基中不含 $\mathcal W$。周期项只给零列。

## 3　与全部周期状态以及不同尾部的正交

对所有对象、任意符号和任意子列得到的 $w$，有
\[
        \boxed{\quad w\in L_{\rm per}^\circ,\qquad
                          B(w,w')=0 .\quad}                         \tag{3}
\]
第一式是 (1) 除以 $n$ 对每个固定的周期模使用。第二式将 (1) 同时用于 $\tau^{\epsilon n}U$ 和 $\tau^{\delta m}U'$ 以及后一对象的合痕，减去投射项后除以 $nm$。误差至多常数乘 $(1+m+n)/(mn)$，故无需同速，也不用共同子列。

若 $X$ 为标号，还可进一步得到
\[
                          w\in L_{\rm per}\cap L_{\rm per}^\circ .   \tag{4}
\]
因为第 137 稿给出每个实际增长方向都是有限维平移齐次模状态的有理倍。对 $\Omega X$ 和各个 $\nu$ 移位分别使用。这给出一个仅用周期状态及普通投射就能排除某些增长向量的约束，不依赖交错配对是否为零。

## 4　排除子列歧义的矩阵判据

取已证周期的有限清单 $\mathcal P$，$L$ 为其状态与全部投射状态的实张成。置
\[
     N_L=L^\circ\ \cap\ \{(0,u):\ u|_{\mathcal W}=0\}
                                      \cap\operatorname{Fix}(\nu).
\]
则不同子列对同一对象、同一方向给出的 $v$ 之差在 $N_L$，而全部这种差张成 $B$ 的一个全迷向空间。$N_L$ 的每列自动满足 $d_A(u)=0$。在此空间上
\[
                 B((0,u),(0,u'))=u^t H_{\mathcal D_0}u'
\]
其中 $H_{\mathcal D_0}$ 是普通 Hom 表。因而若 $\operatorname{sym}H_{\mathcal D_0}$ 在 $N_L$ 上定号且非退化，特别 $N_L=0$ 时，所有第 139 稿所需的平均极限均为通常极限。若 $N_L=0$，还由 (2) 和双向正交的有理线性方程组直接得到有理数，再用第 139 稿 §3 得全体共同分母。一般时差空间的维数至多该限制的零度加上正负惯性指数的较小者。

即使不能消去所有差，对标号仍有 (4)，可以把 $L_{\rm per}\cap L_{\rm per}^\circ$ 中按顶和 $\mathcal W$ 分量分开的解施加于第 136 稿的有限长度商。上述结论约束的是增长向量，尚未把它们变成标号的一一对应。

