# 加性稳定等价、Euler 序列群与非周期边界

独立复核及一般化，2026-12-27。第 1、2 节审计交接稿，第 3 至 7 节给出独立结果。未推出一般 tame 代数的单模数相等。

设 $k$ 代数闭，$A$ 是有限维自入射 $k$ 代数，取有限维右模。删去半单直积因子并换成基本代数。记 $\mathcal T=\underline{\mathrm{mod}}\,A$，$\Sigma=\Omega^{-1}$，$h(X,Y)=\dim_k\mathcal T(X,Y)$，$h_n(X,Y)=h(\Omega^n X,Y)$，$n\in\mathbb Z$。以无投射项模代表稳定对象。稳定范畴的三角可由普通短正合列给出，见 [Linckelmann 关于稳定范畴的说明](https://arxiv.org/abs/2008.03199)。下文的加性等价只要求保持加法。

## 1. 恢复对象和锥

**通过。** 对不可分解 $X$，右 $\operatorname{End}_{\mathcal T}(X)$ 模 $\mathcal T(X,Y)$ 的长度是 $h(X,Y)$。有限维局部端环的剩余除环是 $k$，其简单右模的维数为一。对任意 $f:U\to V$，同一论证适用于 $\mathcal T(X,f)$ 的像。分解 $X$ 后求和可恢复一般测试对象的秩。对 $\mathcal T(f,Y)$ 的像用左端环模。因而秩也由普通加性范畴决定。

记 $\nu=D\operatorname{Hom}_A(-,A)$，$D=\operatorname{Hom}_k(-,k)$。由 AR 对偶，$\tau\simeq\Omega^2\nu$，Serre 函子 $\mathbb S\simeq\Sigma\tau\simeq\Omega\nu$，参见 [Skowroński 讲义](https://webusers.imj-prg.fr/~bernhard.keller/ictp2006/lecturenotes/skowronski.pdf)。对不可分解 $X$，协变可表函子 $\mathcal T(X,-)\simeq D\mathcal T(-,\mathbb S X)$ 的简单底由 $\mathbb S X$ 支撑。严谨地说，支撑是限制到不可分解对象后的支撑。加性子函子在每个对象上对标量自同态封闭，故是 $k$ 子空间。对有限维值函子逐点取对偶，把简单顶换成简单底。于是即使等价不 $k$ 线性，也能从阿贝尔群值加性函子范畴恢复 $\mathbb S X$ 的同构类。

取 AR 三角 $\tau X\xrightarrow a E\xrightarrow b X\xrightarrow c\Sigma\tau X$，假设 $E\ne0$。设 $H_U=\mathcal T(-,U)$，$L_X=H_X/\operatorname{rad}(-,X)$。以下是极小投射分解的一段
\[
 H_{\Omega E}\longrightarrow H_{\Omega X}\longrightarrow H_{\tau X}
 \longrightarrow H_E\longrightarrow H_X\longrightarrow L_X\longrightarrow0 .
\]
右几乎分裂性给出 $\operatorname{im}H_b=\operatorname{rad}(-,X)$，其余正合性来自长正合列。$a,b,\Omega b$ 属于范畴根基。因 $E\ne0$，$c$ 不是同构，故不可分解对象间的 $\Omega c$ 属于根基。各投射到其像的满射的核遂分别包含在可表函子的根基中。有限直和可表函子的根基是小子对象，原因是给定子函子在模根基后生成全函子时可提升恒等自然变换模根基的像，所得端态射可逆。故每一步都是投射盖。此证法直接恢复序号 $2,3$ 的 $\tau X,\Omega X$。也可用 $\Omega=\tau\mathbb S^{-1}$。

**边界。** 不能删除 $E\ne0$ 后照搬极小性。取两个定向二圈的根平方零路径代数的直积，与一个定向四圈的根平方零路径代数比较。两者均自入射，稳定范畴均为四个两两正交且端环为 $k$ 的简单对象所生成的半单加性范畴，$\Omega$ 的循环类型分别为 $(2,2)$ 与 $(4)$，相应三角 $K_0$ 分别为 $\mathbb Z^2$ 与 $\mathbb Z$。每个环上的单模总数在这里直接由稳定对象数给出。

**锥通过。** 把 $u:X\to Y$ 分解为 $(u',0):X'\oplus X_0\to Y$，其中 $u'$ 右极小。取三角 $X'\xrightarrow{u'}Y\xrightarrow{v}Z'\xrightarrow{w}\Sigma X'$。逆变长正合列说明 $v$ 是弱余核。若 $p:Z'\twoheadrightarrow W$ 是非零直和项投影且 $pv=0$，则 $p=hw$。设 $j:W\to Z'$ 是截面，则 $hwj=1_W$，$wj$ 分裂单，$(\Sigma u')wj=0$，矛盾。Fitting 分解说明 $v$ 左极小。两个左极小弱余核由相互分解给出靶的同构。$u$ 的锥对象是 $Z'\oplus\Sigma X_0$。所以在已恢复 $\Sigma$ 对象的条件下，等价保持锥对象，因而保持三角的对象关系及 $K_0(\mathcal T)$。这里未主张给定的三支箭被同时送到三角。

## 2. 四周期与整数矩阵

**通过。** 设 $A$ 对称且所有稳定对象满足 $\Omega^4X\simeq X$，无孤立顶点。若 $B$ 自入射且与 $A$ 加性稳定等价，则第 1 节把周期及数值关系 $h_i(X,Y)=h_{3-i}(Y,X)$ 一并传到 $B$。后一关系在 $A$ 端由 $\mathbb S\simeq\Omega$ 和四周期给出，不需要证明 $B$ 对称。

固定三角 $U\to V\to W\xrightarrow{f}\Sigma U$，记 $c_n=\operatorname{rank}\mathcal T(\Omega^n X,f)$。逐项正合给出
\[
 h_n(X,U)+h_n(X,W)-h_n(X,V)=c_{n-1}+c_n.
\]
左边以四为周期。乘 $(-1)^n$ 后从 $n=0$ 求和至 $4m-1$，右边为 $c_{-1}-c_{4m-1}$，其绝对值有界于 $\max_{0\le i<4}h_i(X,W)$。除以 $m$ 得四项和的可加性。这里 $c_n$ 自身也因使用 $\Omega^n X$ 测试固定 $f$ 而四周期。第一变量由反对称性处理。单模稳定 Hom 矩阵为单位阵，次数 $3$ 同样为单位阵，次数 $1,2$ 矩阵为 $Q,Q^{\mathsf T}$。因此四项和的矩阵是 $Q^{\mathsf T}-Q$。

令 $L_D=Q_D^{\mathsf T}-Q_D$，$D=A,B$。等价像和拟逆像的组成列分别给出整矩阵 $P,R$，满足 $L_A=P^{\mathsf T}L_B P$、$L_B=R^{\mathsf T}L_A R$。每个阶数的子式理想由 Cauchy–Binet 双向包含，超出矩阵大小时取零理想。非零 Smith 因子一致。没有从整合同余推断两个矩阵大小相同。

## 3. 无增长假设的序列值 Euler 配对

**命题。** 对所有自入射 $A$ 定义整数双边序列群 $G\subseteq\mathbb Z^{\mathbb Z}$，取以下两类序列的整线性张成，测试对象 $X,Y$ 与态射 $f$ 均任意
\[
 n\longmapsto\operatorname{rank}\mathcal T(\Omega^n X,f),
 \qquad n\longmapsto\operatorname{rank}\mathcal T(f,\Sigma^n Y).
\]
定义平移 $T:G\to G$，$(Tg)_n=g_{n+1}$。在已恢复 $\Omega$ 对象的条件下，群 $G$ 及下列配对由普通加性范畴确定
\[
 E:K_0(\mathcal T)\times K_0(\mathcal T)\longrightarrow G/(1+T)G,\qquad
 ([X],[Y])\longmapsto [(h_n(X,Y))_{n\in\mathbb Z}].
\]

**证明。** 第 1 节给出两类秩的可恢复性。替换测试对象为 $\Omega^{\pm1}X,\Sigma^{\pm1}Y$ 表明 $G$ 对 $T^{\pm1}$ 封闭。恒等箭给出 $h_n$。对第二变量用第 2 节正合等式，缺额序列正是 $(1+T)T^{-1}c$。对第一变量应用 $\mathcal T(-,\Sigma^nY)$，令 $b_n=\operatorname{rank}\mathcal T(f,\Sigma^n Y)$，则
\[
 h_n(U,Y)+h_n(W,Y)-h_n(V,Y)=b_n+b_{n+1}.
\]
两种缺额都属于 $(1+T)G$，故配对双可加。证毕。

若所有稳定对象逐对象具有共同偶周期 $2r$，则 $G$ 中每条序列均以 $2r$ 为周期，$[g]\mapsto\sum_{i=0}^{2r-1}(-1)^i g_i$ 是到 $\mathbb Z$ 的群同态。$r=2$ 时复原四项配对。若把 $G$ 扩成所有整数序列群，递推 $u_{n+1}=g_n-u_n$ 总有整数解，商群恒为零，故不能作这种扩充。

**严格限制。** 任何在两个变量上对所有三角可加的配对都经 $K_0(\mathcal T)$ 双线性分解。若 $K_0(\mathcal T)$ 有限，取值于无挠群的这类配对必为零。该障碍同时适用于截断、平均及任何经边界修正后的实值定义。序列值配对能保留挠值，见第 6 节。

## 4. 适用于全部 tame 自入射代数的有界部分

设 $A$ tame。令 $\mathcal U$ 是所有满足 $\tau^r X\simeq X$（存在正整数 $r$）的对象构成的满子范畴。对每个 $X$ 令 $\beta_n(X)=\sum_j h_n(X,S_j)$，$S_j$ 跑遍非投射单模。由于无投射项模到简单模的经投射分解映射为零，$\beta_n$ 是 $\Omega^n X$ 的顶长度。故正向 $\beta_n$ 有界与正向 $\dim\Omega^n X$ 有界等价。

**命题。** $\mathcal U$ 正是正向 $\beta_n$ 有界的对象所成的厚子范畴。对 $X\in\mathcal U$ 和任意 $Y\in\mathcal T$，下式存在，且给出三角双可加的有理配对
\[
 E_b:K_0(\mathcal U)\times K_0(\mathcal T)\to\mathbb Q,\qquad
 E_b(X,Y)=\lim_{N\to\infty}\frac1N\sum_{n=0}^{N-1}(-1)^n h_n(X,Y).
\]

**证明。** $\tau^r X\simeq X$ 蕴涵 $\Omega^{2r}X\simeq\nu^{-r}X$，而 $\nu$ 是置换单模的正合自等价，保持组成长度。反向只须看不可分解 $X$。若 $\tau X\not\simeq X$，则所有 $\Omega^n X$ 非齐次。按 Crawley–Boevey 的齐次性定理，每个给定维数只有有限个非齐次不可分解模，见 [Chen–Chen–Wen–Xia 第 2 页所引的第 7 条文献 Theorem D](https://arxiv.org/pdf/2611.41684#page=2)。有界性迫使某两个正向移位同构，故 $X$ 为 $\Omega$ 周期。为推得 $\tau$ 周期，可直接注意 $\tau^m X\simeq\nu^m\Omega^{2m}X$ 的长度也有界且全部非齐次，因而重复。长正合列给出 $\beta_n(V)\le\beta_n(U)+\beta_n(W)$，结合移位与直和项封闭性得到厚性。

令 $e$ 是 $\nu$ 在单模上的置换阶，取 $l=\operatorname{lcm}(r,e)$。由 $\Omega^{2l}X\simeq\nu^{-l}X$ 得 $h_{n+2l}(X,S_j)=h_n(X,S_j)$。故简单第二变量的极限存在。对任意三角，第 2 节公式给出 $N$ 项和的误差 $c_{-1}-c_{N-1}$，其绝对值有界，因为 $\dim\Omega^n X$ 有界。沿 $Y$ 的组成列递推得到极限和可加性。第一变量在 $\mathcal U$ 内按第 3 节逆变公式同理。证毕。

记 $t_j(Z),u_j(Z)$ 分别为简单 $S_j$ 在 $Z$ 的顶、底中的重数。Serre 对偶给出可直接计算的公式
\[
 2l E_b(X,S_j)=\sum_{m=0}^{l-1}
 \left(t_j(\tau^m\nu^{-m}X)-u_j(\tau^{m+1}\nu^{-m}X)\right).
\]
偶数项是 $h(\Omega^{2m}X,S_j)$，奇数项是 $h(S_j,\Omega^{2m+2}\nu X)$。若 $\tau X\simeq X$，右边是顶、底差沿 $\nu$ 轨道的和。若全范畴四周期，$4E_b$ 即交接稿的整数配对。一般情形不能把 $\mathcal U$ 的厚闭包擅自扩大到全范畴。

**关于另一端。** [Krause 的保表示型定理](https://ems.press/journals/cmh/articles/193)可作为参考。无孤立顶点时也可直接利用 [Chen–Chen–Wen–Xia, Theorem 1.1](https://arxiv.org/pdf/2611.41684#page=2)。固定 $B$ 端模的维数 $d$，其像模在 $A$ 端的顶长度为对有限个固定测试对象的稳定 Hom 维数之和，至多为 $d$ 乘一个常数。像模维数也有界。$\tau$ 对象已恢复，故 $A$ 端非齐次有限性传回 $B$，定理推出 $B$ tame。

## 5. 截断、平均、Abel 求和的反例

令 $A=k[x,y]/(x^2,y^2)$，$S=A/(x,y)$。取 $xy$ 的系数为迹便得非退化对称结合形式。每个无投射项模被 $xy$ 消去，因为若 $mxy\ne0$，映射 $A\to M,\ a\mapsto ma$ 在本质单底上单射，故为可分裂单射。于是模由顶到底的两个线性映射给出。用 [Kronecker 标准形](https://indico.ictp.it/event/a09132/session/67/contribution/35/material/0/0.pdf#page=38) 得知 $A$ tame。其稳定 $K_0$ 是 $\mathbb Z/4$。

把 $k[x]/(x^2)$、$k[y]/(y^2)$ 上简单模的一阶周期自由分解在 $k$ 上张量并取总复形。Künneth 公式给出 $S$ 的自由分解，微分各项均落在根基，故为极小分解。第 $n\ge0$ 项为 $A^{n+1}$，因而 $h_n(S,S)=n+1$。对 $n<0$，对称性给出 $h_n(S,S)=h_{-1-n}(S,S)=-n$。

令 $H_N(X,Y)=\sum_{n=0}^{N-1}(-1)^nh_n(X,Y)$。则
\[
 H_{2m}(S,S)=-m,\qquad H_{2m}(S,\Omega S)=1-m.
\]
对三角 $\Omega S\to0\to S\xrightarrow{1}S$，边界秩正是 $c_{-1}=1,\ c_{2m-1}=2m$，平均缺额为 $(1-2m)/(2m)\to-1$。不限制偶数截断也无极限，因为 $H_{2m+1}(S,S)/(2m+1)=(m+1)/(2m+1)$。

对称双边截断从 $-2m$ 到 $2m$，除最后一项外可按 $n\leftrightarrow-1-n$ 配对，和为 $2m+1$，除以 $4m+1$ 后趋于 $1/2$。单边 Abel 值 $\lim_{t\uparrow1}\sum_{n\ge0}(-t)^n h_n(S,S)=1/4$。二者都不能定义实值三角双可加配对，因为 $4[S]=0$。

## 6. 同一反例中序列值配对有四阶值

加设 $\operatorname{char} k=2$。此时 $E([S],[S])$ 在 $G/(1+T)G$ 中的阶恰为 $4$。这是非周期 tame 自入射情形的实际非零值。

**第一步，确定测试对象。** 非投射不可分解模对应的 Kronecker 数据除单模外为顶与根基维数对 $(m+1,m)$、$(m,m+1)$ 或 $(m,m)$，$m\ge1$。简单的正向移位满足 $\dim\Omega^n S=2n+1$，由 $\dim\Omega^{n+1} S=4(n+1)-\dim\Omega^n S$ 归纳可得，顶长度为 $n+1$。负向移位为正向移位的 $k$ 对偶。Kronecker 标准形给出两种不等维类型的唯一性，所以这两类均已穷尽。

对等维类型，必要时交换 $x,y$，可把两箭写为 $(1,J)$，$J$ 为 Jordan 块。自由盖 $A^m$ 的核由 $y v-xJv$ 与 $xyw$ 张成，$v,w\in k^m$。乘 $x,y$ 得 $xyv,-xyJv$，故核的两箭为 $(1,-J)=(1,J)$。等维类型均为 $\Omega$ 固定对象。

**第二步，普通 Hom 在两端最终仿射。** 对任意固定模 $Y$ 设 $W=\{v\in Y:vxy=0\}$。从 $\Omega^n S$ 到 $Y$ 的映射由顶生成元的像确定。$n>0$ 时用 Kronecker 标准形，像构成列 $v_0,\ldots,v_n\in W$，约束为
\[
 v_0 x=0,\qquad v_i y=v_{i+1}x\ (0\le i<n),\qquad v_n y=0.
\]
从 $\Omega^{-n}S$ 到 $Y$ 时用列 $v_0,\ldots,v_{n-1}\in W$，只保留相邻约束。称未施加右端约束、以 $v_i$ 为末项的列空间为 $B_i$，末项的可取值空间为 $L_i\subseteq W$。于是
\[
 L_{i+1}=\{v\in W:vx\in L_i y\}.
\]
正向 $L_0=\ker(x|_W)$ 给递增链，负向 $L_0=W$ 给递减链。有限维性保证两种链都稳定。设 $D=\{u\in W:uy\in Wx\}$。遗忘最后一项的映射 $B_{i+1}\to B_i$ 的像由 $v_i\in D$ 给出，核同构于 $\ker(x|_W)$。故
\[
 \dim B_{i+1}-\dim B_i=
 \dim\ker(x|_W)-\dim L_i+\dim(L_i\cap D).
\]
稳定后右边恒定。正向最后施加 $v_n y=0$ 只减去稳定的 $\dim(L_n y)$。这就证明 $\dim\operatorname{Hom}_A(\Omega^n S,Y)$ 在正、负两端分别最终是整数仿射函数。

**第三步，秩序列。** 把任意稳定态射 $f$ 补为三角的连接箭，选给出该三角的短正合列 $0\to U\to V\to W'\to0$。对任意无投射项模 $M$，
\[
 \operatorname{rank}\mathcal T(M,f)
 =\dim\operatorname{Hom}_A(M,U)-\dim\operatorname{Hom}_A(M,V)
   +\dim\operatorname{Hom}_A(M,W').
\]
原因是普通长正合列的连接映射以 $\operatorname{Ext}^1_A(M,U)\cong\mathcal T(M,\Sigma U)$ 为靶，其像正是稳定连接映射的像。另一方向 $\operatorname{rank}\mathcal T(f,\Sigma^n Y)$ 由 Serre 对偶写为 $\operatorname{rank}\mathcal T(\Sigma^nY,\mathbb S f)$。第一、二步于是证明 $G$ 的每条序列 $g$ 在 $n\gg0$ 时等于 $an+b$，$a,b\in\mathbb Z$。

**第四步，取挠值。** 映射 $g\mapsto2b-a\bmod4$ 消去 $(1+T)G$，因为 $(1+T)g$ 的斜率与截距分别是 $2a,2b+a$。对 $h_n(S,S)=n+1$ 得 $1\bmod4$，而 $4[S]=0$。因而 $E([S],[S])$ 的阶恰为 $4$。

## 7. 序列与 Cartan 挠配对的关系

固定 $X$，令 $G_X$ 只取第 3 节第一类测试序列中该 $X$ 的整张成。$G_X$ 对平移封闭，因为 $\mathcal T(\Omega^{n+1}X,f)$ 与 $\mathcal T(\Omega^nX,\Sigma f)$ 的秩相等。记 $d(M)$ 为组成重数列向量，$C$ 的第 $i$ 列为 $S_i$ 的投射盖的组成重数。第 $i$ 个不可分解内射包 $I_i$ 的组成向量是 $C^{\mathsf T}$ 的第 $i$ 列。自入射性给出 $C,C^{\mathsf T}$ 列格相等。

**命题。** 设 $[Y]\in K_0(\mathcal T)$ 为挠类，取 $C^{\mathsf T}z=d(Y)$ 的有理解。记 $M_n=\Omega^n X$ 的无投射项代表，则
\[
 g_n=\dim\operatorname{Hom}_A(M_n,Y)-d(M_n)^{\mathsf T}z
 \quad\text{属于序列空间 } G_X\otimes\mathbb Q,\qquad
 g_n+g_{n+1}=h_{n+1}(X,Y).
\]

**证明。** 普通模的分裂 Grothendieck 群中，$[Y]-\sum_j z_j[I_j]$ 的组成向量为零，清分母后是短正合列关系的整线性组合。第 6 节第三步的秩公式适用于任意自入射代数。利用 $\dim\operatorname{Hom}_A(M_n,I_j)=d_j(M_n)$ 便得 $g\in G_X\otimes\mathbb Q$。对 $0\to M_{n+1}\to P_n\to M_n\to0$ 应用 $\operatorname{Hom}_A(-,Y)$。若 $p_n$ 为 $P_n$ 的投射重数列，则
\[
 \dim\operatorname{Hom}_A(P_n,Y)=p_n^{\mathsf T}d(Y)
 =(Cp_n)^{\mathsf T}z=(d(M_n)+d(M_{n+1}))^{\mathsf T}z .
\]
长正合列给出所述等式。证毕。

若 $G_X$ 不含非零交错序列 $n\mapsto a(-1)^n$，则 $g$ 是 $G_X\otimes\mathbb Q$ 内唯一解，$g_0\bmod\mathbb Z=-d(X)^{\mathsf T}z\bmod\mathbb Z$ 由普通加性稳定范畴恢复。此时 $[X]$ 也必为挠类。事实上任意 $w\in\ker C^{\mathsf T}\cap\mathbb Z^s$ 都给出 $G_X$ 中的交错序列 $d(M_n)^{\mathsf T}w$，因而 $d(X)$ 垂直于 $\ker C^{\mathsf T}$，即 $d(X)\in\operatorname{im}_{\mathbb Q}C$。

若 $G_X$ 含交错序列，则有理解的初值可相差任意有理数，不能直接使用该取值法。例如不可分解 $X$ 的最小 $\Omega$ 周期为偶数时，取终止于 $X$ 的 AR 三角连接箭，所得秩在 $\Omega^n X\simeq X$ 时为一，其余为零。对这条序列的平移作交错求和便得到非零交错序列。第 3 节的序列商定义本身仍然成立。


