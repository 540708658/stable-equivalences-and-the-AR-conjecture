# 将全部零增长标号计入同一个上界

2026 年 12 月 28 日。本稿用稳定单模型系统的变异和一组相对商，去掉[第 83 稿 §5](83-growth-dynkin.md)的可见性限制。不要求有普通代数实现，也不要求零增长对象周期。证明可直接在已知 tame 端作。

## 1. 数值结论

仍在非零、连通、剔除稳定孤立点的稳定部分工作。取[第 81 稿](81-positive-growth.md)的一个不恒零的量 $a$，$E=e(U)$，也可取该稿的向量版本，逐分量计算后乘权相加。简记 $a_i^2$ 为加权平方和，$E$ 为相应加权和。$\mathcal X$ 是任意稳定单模型系统，$I$ 为正值标号集合，$Z$ 为零值标号集合，$p=|I|,\ z=|Z|$。设 $h$ 为正值标号中最短的 $\nu$ 轨道长度。取每个正值的共同下界 $g>0$，写 $b=4E/g^2$。

**定理。** 总有
\[
       \boxed{\qquad
       \sum_{i\in I} a_i^2+g^2\frac{hz}{z+2h}\le4E,\qquad
                     p+\frac{hz}{z+2h}\le b .\qquad}                \tag{1}
\]
不掌握轨长时可以总取 $h=1$。在 (1) 中一个更精确的形式是，存在按 $\nu$ 轨道取常数的非负整数 $t_i$，满足
\[
             \sum_{i\in I}t_i\ge z,\qquad
             \boxed{\quad
             \sum_{i\in I}\frac{2(t_i+1)}{t_i+2}a_i^2\le4E.\quad}    \tag{2}
\]
这里 $t_i$ 将由一套变异后的标号的实际相对长度给出。每个标号的增长值和轨长均不变。

例如用第 81 稿 §3 的 $r$，只要 $\delta=b-r-1<1$，便有
\[
             p=r+1,\qquad
        0\le z\le \left\lfloor\frac{2\delta}{1-\delta}\right\rfloor.
                                                                    \tag{3}
\]
更一般，取已知下界 $h$，对每个候选 $p$ 满足 $0\le b-p<h$ 时，
\[
                 z\le\left\lfloor
                     \frac{2h(b-p)}{h-(b-p)}\right\rfloor .          \tag{4}
\]
若两端项数已知模 $q$ 相同，$\delta<q/(q+2)$ 就由 (3) 直接推出等数。这里 $q$ 必须另有依据。特别有八整除时允许 $\delta<4/5$，比单边排除的 $1/3$ 放宽。

## 2. 相对工具及支撑

记 $H(Y,V)$ 为稳定 Hom 空间，$\Omega$ 为合痕。用[第 24 稿 §2](24-nakayama-positivity.md)的相对组成向量 $d$、相对 Cartan 阵 $C$、标号置换矩阵 $P$。即
\[
 \begin{gathered}
  C e_i=e_i+d(\Omega X_i),\qquad C^t=CP,\qquad
  d(Y)+d(\Omega Y)=C\,\operatorname{top}(Y),\\
       \operatorname{top}(Y)_i=\dim H(Y,X_i),\quad
       \operatorname{soc}(Y)_i=\dim H(X_i,Y).
 \end{gathered}
\]
相对满射按到所有标号的预合成单射定义，相对单射按从所有标号的后合成单射定义。两者分别对复合封闭，三角首箭相对单等价于次箭相对满，称该三角相对正合，此时 $d$ 相加。每一非零对象均有非零顶和底。从标号发出的非零箭相对单，射向标号的非零箭相对满。这些性质均由前引核公式及标号正交给出。

若 $J$ 是一组标号，记 $\mathcal F(J)$ 为其扩张和直和项闭包。它恰是 $d$ 支撑在 $J$ 中的对象。一个方向用 $d$ 的次可加性，另一方向沿相对组成列抽层。因此支撑不交的对象两向稳定 Hom 均为零。若对集合 $J$ 取极小左 $\mathcal F(J)$ 逼近 $Y\to B$，且 $J$ 受 $\nu$ 保持，则它为相对满射。事实上对 $j\in J$ 有 $H(B,X_j)\simeq H(Y,X_j)$，由 [Dugas，Lemma 4.6(a)](https://arxiv.org/pdf/1207.7338#page=7)，其余 $H(B,X_k)=0$。故每个相对满射 $Y\to B'$ 到 $\mathcal F(J)$ 的对象都经 $B$ 分解，且 $B\to B'$ 仍相对满，给
\[
                             d(B')\le d(B).                         \tag{5}
\]

## 3. 变异使每个零值标号出现在正值投射列中

称 $j\in Z$ 已出现，若某个 $i\in I$ 有 $C_{ji}>0$。记尚未出现的集合为 $J$。这是 $\nu$ 稳定的，因为 $C$ 与 $P$ 交换且 $a$ 在 $\nu$ 下不变。设 $J$ 非空。若有一次箭从 $J$ 外到 $J$ 内，作以下变异。若只有相反方向的箭，就在相反范畴作同样步骤再翻回。一次图连通由[第 78 稿 §3](78-saturated-growth.md)，故必有其一。相反范畴的组成列不变，对象移位反向，Cartan 阵为 $C^t=CP$，故是否已出现不变。

按 [Dugas，Definition 4.1 和 Theorem 4.2](https://arxiv.org/pdf/1207.7338#page=7) 作正变异。$j\in J$ 时 $X'_j=X_j$，$k\notin J$ 时取三角
\[
              X'_k\xrightarrow{u_k}\Omega X_k
                       \longrightarrow B_k\longrightarrow\Sigma X'_k,
                 \qquad B_k\in\mathcal F(J),                         \tag{6}
\]
其中中间箭是上述极小左逼近。该文的 Serre 函子再复合悬移就是这里的 $\nu$。故满足变异的稳定性条件，新族仍是稳定单模型系统，轨道置换不变。每个 $B_k$ 的 $a$ 为零，故由第 81 稿 (3) 得 $a(X'_k)=a(X_k)$。正值、零值集合完全不变。

令 $B$ 为列 $d(B_k)$ 拼成的矩阵，在 $J$ 上补零列。若 $i\in I$，由 $J$ 的定义 $d(\Omega X_i)$ 在 $J$ 上全零，故 $B_i=0,\ X'_i=\Omega X_i$。以下证明新相对 Cartan 的正值列为
\[
                          C'e_i=(I_{\rm mat}+B)C e_i.              \tag{7}
\]
为避免混淆，用 $I_{\rm mat}$ 表示单位矩阵。

首先，在 $\mathcal F(J)$ 上 $d'=d$。取旧的相对组成列，任一步中其余新标号到由 $J$ 扩张的对象都无箭，$J$ 中的测试仍为原测试，所以仍相对正合。又 (6) 在旧系统相对正合，故 $u_k$ 非零，因为 $X'_k$ 非零。在新系统中从标号出发的 $u_k$ 也相对单，得
\[
                  d'(\Omega X_k)=e_k+d(B_k) \quad(k\notin J).
\]
更一般，若 $d(Y)$ 的支撑在 $J$ 外，有
\[
                        d'(\Omega Y)=(I_{\rm mat}+B)d(Y).           \tag{8}
\]
事实上对 $j\in J$，$H(X_j,\Omega Y)$ 由 Serre 对偶同维于 $H(Y,\nu X_j)$，故为零。对 $k\notin J$，预合成 $u_k$ 给
\[
          H(X_k,Y)\simeq H(\Omega X_k,\Omega Y)
                                      \simeq H(X'_k,\Omega Y).
\]
后一步由 $H(B_k,\Omega Y)=H(\Omega B_k,\Omega Y)=0$，第一空间的消失还用了 $H(Y,\nu B_k)=0$。这些同构对 $Y$ 自然，故组成列在施行 $\Omega$ 后对新系统仍相对正合，逐层即得 (8)。在 $Y=\Omega X_i$ 用之，加回 $e_i$，即是 (7)。

于是已出现的行均保留。若有箭 $k\to j$，$k\notin J,\ j\in J$，则 $H(\Omega X_k,X_j)\ne0$，故 $B_{jk}>0$。$k$ 若是正值点就直接与 $B_k=0$ 矛盾，故 $k$ 是已出现的零值点。选 $C_{ki}>0$ 的正值列，(7) 给 $C'_{ji}>0$。因此每次至少多出现一个零值点。有限次后所有零值点均出现。这个步骤没有假设变异前已经有一张看得到全部零值点的普通箭图。

## 4. 同一批相对商覆盖全部零值点

以下重用 $X,C,d$ 表示最后的系统。对每个 $i\in I$ 取极小左 $\mathcal F(Z)$ 逼近
\[
                           \Omega X_i\longrightarrow R_i ,
                 \qquad t_i=\ell_X(R_i).
\]
它相对满。由唯一性 $t_i$ 在 $\nu$ 轨道上为常数。断言每个 $j\in Z$ 在某个 $d(R_i)$ 中有正系数。

给定 $C_{ji}>0$，$d(\Omega X_i)$ 含 $j$。在 $\Omega X_i$ 的仍含 $j$ 的所有相对商中取长度最短的 $Y$。它的相对底只有一个 $X_j$，因为可任取非零的标号入箭除掉一个底，若还能保留 $j$ 就违背最短性。若 $Y$ 在 $\mathcal F(Z)$ 内，用 (5) 即得。

否则在 $Y$ 的含某个正值标号的全部相对子对象中取长度最短的 $V$。取任意标号顶商，核必已不含正值标号，故 $V$ 有恰一个正值组成因子 $X_k$，在顶上。顶中无零值标号，因除掉它会保留正值。顶重数也只能为一，见相对顶不超过组成列。$V$ 相对单入 $Y$，非零底必为 $X_j$。取
\[
                    R\longrightarrow V\longrightarrow X_k
                                    \longrightarrow\Sigma R .
\]
则 $R\in\mathcal F(Z)$ 且 $d_j(R)>0$。因 $H(V,X_l)=0$ 对所有 $l\in Z$ 成立，长正合列给 $\Omega X_k\to R$ 是相对满射。再用 (5) 证得断言。于是 $\sum t_i\ge z$，全程只用同一批 $R_i$。

## 5. 每条相对组成列的代价

沿 $R_i$ 的相对组成列取长度 $0,1,\ldots,t_i$ 的各个相对商 $R_{iu}$，复合仍给相对满射 $\Omega X_i\to R_{iu}$。取三角
\[
                  \Omega X_i\longrightarrow R_{iu}
                      \longrightarrow V_{iu}\longrightarrow X_i .
\]
由第一箭的相对满性，$V_{iu}$ 的顶至多是 $X_i$，而 $a(V_{iu})=a_i>0$ 保证顶非空。于是末箭相对满，
\[
       \operatorname{top} V_{iu}=e_i,\qquad
              d(V_{iu})=e_i+d(R_{iu}),\qquad \ell_X(V_{iu})=1+u .
\]
从 $V_{iu}$ 到 $\mathcal F(Z)$ 全无非零箭，由顶检测及滤过即得。故
\[
 \dim H(V_{iu},V_{jv})\le [i=j].
\]
若 $i=j$ 且有非零箭，它到目标顶的复合必非零，故是相对满射，必有 $u\ge v$。因此每组 $t_i+1$ 项的和的稳定端环维数至多 $(t_i+1)(t_i+2)/2$，不同组双向正交。按第 81 稿 (2) 对每组取独立权得 (2)。具体取权 $2a_i/(t_i+2)$，实数用有理逼近。

最后把 (2) 左边写为 $\sum a_i^2+\sum a_i^2t_i/(t_i+2)$。令 $T=\sum t_i$。因等轨取常数且最短轨长为 $h$，逐项有 $t_i\le T/h$，故
\[
                \sum_i\frac{t_i}{t_i+2}\ge\frac{h T}{T+2h}
                                              \ge\frac{h z}{z+2h}.
\]
得 (1) 和全部数值推论。

## 6. 范围与缺口

本稿适用于正增长量非零、具有已验证的正值下界的情形。不交错正增长量不必来自双可加型。若换成满足同样三角、直和、移位及端环不等式的其他非负量，证明仍成立。若 $b-p\ge h$，(1) 中的修正随 $z$ 增大趋于 $h$，自身已不能给 $z$ 上界。全周期部分还需要不同的量。
