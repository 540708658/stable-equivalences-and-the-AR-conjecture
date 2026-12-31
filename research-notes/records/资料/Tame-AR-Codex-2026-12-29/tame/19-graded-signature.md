# 单端奇数底次数给出的等数定理

2026 年 12 月 27 日。承接[折叠签名](18-signature.md)。本稿给出一类不要求周期的等数结论。分次只放在已知端。另一端没有预先的分次，也不把普通加性等价提升为分次等价。

## 主定理

$k$ 代数闭。设 $A$ 为基本 tame 自入射代数，$B$ 为任意基本自入射代数，$F:\mathcal T_A\to\mathcal T_B$ 为普通加性等价。半单块及稳定孤立块先单列处理。假设 $A$ 有整数分次，原始幂等元取零次，全部不可分解投射模以顶在零次的方式分次，且其单底都在**同一个奇数次** $d$。允许有负次。

1. 两端的单模 Nakayama 轨道数相等。
2. 若两端单模轨长均为同一个 $q$，则 $s(A)=s(B)$。例如当 $A$ 对称时无须再检验 $B$，可以取 $q=1$。
3. 对任意有限维代数 $D$，若其平凡扩张 $A=D\ltimes D_kD$ 为 tame，则稳定 Auslander–Reiten 计数结论对 $A$ 与任意上述 $B$ 成立。基本化可先取 $D$ 的基本角。特别包括 tubular 代数的平凡扩张，tame 性见 [Skowroński 讲义，约第 46 页](https://webusers.imj-prg.fr/~bernhard.keller/ictp2006/lecturenotes/skowronski.pdf#page=46)。

第三条因平凡扩张有对称迹 $(x,\varphi)\mapsto\varphi(1)$，取 $D$ 为零次、$D_kD$ 为一次，单底必在一次。事实上非零的零次元素右乘适当的一次元素非零。取基本角 $e$ 时 $e(D_kD)e\simeq D_k(eDe)$，满幂等元仍满。

## 1. 在已知端分次化所有单模原像

取右模。令 $S_a,T_i$ 为两端单模，$P_a$ 为 $S_a$ 的投射盖，$X_i$ 是 $F^{-1}T_i$ 的无投射项代表。$n=s(A),m=s(B)$。内移 $M\langle l\rangle$ 将原零次移到 $l$ 次。

对 $c\in k^\times$，在 $A_r$ 上乘 $c^r$ 得到自同构。其扭转固定 $\operatorname{ind}\operatorname{Fac}J_A$ 的每一项。理由是这个集合有限，见 [Chen–Chen–Wen–Xia，Proposition 5.2、Remark 5.3](https://arxiv.org/pdf/2611.41684#page=24)，且 $k^\times$ 可除，不能有非平凡的有限群像。根基及各根基幂也齐次，因为它们在全部缩放下不变，有限个不同整数次的特征在无限域上线性独立。

由[第 18 稿 §4 的开集论证](18-signature.md)，每个 $X_i$ 在所有这些扭转下固定。为使这一点可单独核查，写 $W=\Omega\operatorname{top} X_i,\ R=\operatorname{rad}X_i$。对非单 $X_i$，根基切分给出 $W\to R$，在 $F$ 后由普通单射代表，余核 $T_i$。使 $\mathcal T_A(X_j,W)\to\mathcal T_A(X_j,R)$ 对全部 $j$ 单射的箭构成非空开集，其中一切箭的锥均为 $X_i$，因为在 $B$ 中单底检测单射，余核组成向量为 $e_i$。对任一扭转 $G$，$W,R$ 都被固定。把 $X_j$ 换成 $G^{-1}X_j$ 得另一非空开集。两者相交，而 $G$ 保持锥对象，故 $GX_i\simeq X_i$。匹配单模由幂等元固定直接得出。

**分次化的初等证明。** 设 $M$ 被全部缩放扭转固定。令 $L=\max\{|r|:A_r\ne0\}$。取 $c\in k^\times$ 使其阶大于 $(1+\dim M)L$，可取足够大的异特征素数阶。取可逆 $u$ 使 $u(xa)=c^r u(x)a$ 对 $a\in A_r$ 成立。$u$ 的广义特征空间 $M_\lambda$ 满足 $M_\lambda A_r\subset M_{c^r\lambda}$。以这些非零空间为顶点，非零作用给有向边，边权为 $r$。允许反走并取负权。每个简单闭路的权和是 $c$ 的阶的倍数，绝对值又小于该阶，故为零。沿生成树赋整数度，再检验其余边即得到分次。此证明也适用于代数闭的有限域代数扩张。

对同一个不可分解模的两个分次提升，忘次同构分解为有限个齐次分量，至少一个分量是同构。否则与逆同构复合后相加会使恒等落入局部端环根基。因此两种提升只差内移。

## 2. 一张 Laurent 多项式矩阵

令 $Z=(P_1,\ldots,P_n,X_1,\ldots,X_m)$，各 $X_i$ 任取上节的一种分次提升。对分次模 $M,N$，写
\[
  [M,N]_p(t)=\sum_{l\in\mathbb Z}
       \dim_k\mathcal P_{\rm gr}(M\langle l\rangle,N)\,t^l ,
\]
$\mathcal P_{\rm gr}$ 指保次数的经分次投射分解箭。普通经投射分解空间按次数直和分解成这些部分。确实可把中介投射选成自由模，将两支箭分成齐次分量，保留给定总次数的各项即可。特别在 $t=1$ 时得到普通 $p_A$。

令 $\Lambda=\mathbb Z[t,t^{-1}]$，
\[
        \Phi(N)=([Z_j,N]_p(t))_j,\qquad
         M(t)=([Z_i,Z_j]_p(t))_{i,j=1}^{n+m} .
\]
则 $\Phi(N\langle l\rangle)=t^l\Phi(N)$，且
\[
                           M(t)\in\operatorname{GL}_{n+m}(\Lambda). \tag{1}
\]

**证明。** 先证对任一有限维分次模 $N$，$\Phi(N)$ 在 $M(t)$ 的列模内。分次投射模块可直接处理。普通投射直和项在分次范畴也能分出相应的内移投射项。可取普通分裂嵌入的齐次分量，与回缩的互补次数分量配合，某个复合在局部端环为单位。剥离之后归纳。因此以下只看约化 $N$。

对 $FN$ 的普通长度归纳。若 $N\ne0$，存在非零稳定箭 $X_i\to N$，由 $B$ 端单底可知。至少一个齐次分量在稳定范畴非零，给出保次 $u:X_i\langle l\rangle\to N$。用分次内射包补成单射，去掉余核的投射项，得普通及分次均正合的
\[
             0\to X_i\langle l\rangle\to N\oplus Q\to N'\to0
\]
其中 $Q$ 分次投射，$N'$ 约化。忘掉分次后 $Fu$ 是从单模出发的非零箭，实际单射，故 $FN'$ 是其普通余核的约化部分。事实上余核若有投射项会使 $FN$ 含投射项。因此 $\ell_B(FN')=\ell_B(FN)-1$。

因 $\mathcal T_A(X_j,X_i)=k^{\delta_{ij}}$，从各 $X_j$ 出发对该单射的稳定核全部为零。用[第 17 稿 §1](17-before-cartan.md)的投射分解核公式，在每个次数分别计算，得到
\[
                 \Phi(N)=t^l\Phi(X_i)+\Phi(N')-\Phi(Q) .
\]
投射行是普通维数相加。由归纳即证列模断言。上面只在 $A$ 端分解次数，$F$ 不必识别某个次数。

取各个 $S_a$ 在零次，$\Phi(S_a)=(e_a,0)$。再取分次内射包列 $0\to X_i\to I_i\to\Sigma X_i\to0$，同一核公式给出
\[
                    \Phi(I_i)-\Phi(X_i)-\Phi(\Sigma X_i)=(0,e_i).
\]
其中唯一稳定核来自自身的零次恒等。故全部标准列都在列模内。方阵在交换环上右可逆即幺模，得 (1)。

## 3. 分次 Nakayama 及连续签名

记 $\nu_{\rm gr}$ 为分次 Nakayama 函子，$\pi$ 为 $\nu$ 在 $Z$ 各标号上的置换。因 $A$ 端单底次数恒为 $d$，
\[
                    \nu_{\rm gr}P_a\simeq P_{\pi a}\langle-d\rangle .
\]
这里分次对偶取反次数，内射包的底在零次。亦即 $\nu_{\rm gr}S_a=S_{\pi a}\langle-d\rangle$。对任一分次模，应用 $\nu_{\rm gr}$ 后总次数分布就平移 $-d$，由齐次组成列可见。

由[加性恢复](01-audit.md)，$\nu X_i\simeq X_{\pi i}$。以第 1 节的唯一性，$\nu_{\rm gr}X_i$ 是 $X_{\pi i}$ 的某个内移。沿每个长 $r$ 轨道，内移总和是 $-rd$，因为总次数分布要平移 $-rd$，而非零有限支撑列无非零平移周期。因此各 $X_i$ 可重新内移，使
\[
                \nu_{\rm gr}Z_j\simeq Z_{\pi j}\langle-d\rangle
                \quad\text{对所有 }j.
\]
令 $\Pi$ 为 $\pi$ 的置换矩阵。第 18 稿 (3) 中的投射分解对偶可逐次进行，用分次投射盖、分次内射包和保次 Hom 即可。故
\[
 [Z_i,Z_j]_p(t)=t^d[Z_j,Z_{\pi i}]_p(t^{-1}),
 \qquad M(t^{-1})^{\mathsf T}=t^{-d}M(t)\Pi .                        \tag{2}
\]
另外 $\Pi$ 与 $M(t)$ 交换。取复数单位圆只求整数 Laurent 多项式的值，和底域特征无关。在 $\Pi$ 的固定复空间上定义
\[
               H(\theta)=e^{-id\theta/2}M(e^{i\theta})|_{\ker(1-\Pi)} .
\]
由 (2) 它是 Hermitian 矩阵，使用正交归一的整轨和基。由 (1) 它在整条路径上非退化。连续的非退化 Hermitian 形签名恒定。$d$ 为奇数时 $H(2\pi)=-H(0)$，所以
\[
                            \operatorname{sign}H(0)=0.               \tag{3}
\]

## 4. 处理不同轨长

记 $\widehat C_A,\widehat C_B,\widehat D,\widehat E,\widehat U,\widehat V$ 为[第 18 稿 (2)](18-signature.md)中各矩阵在**归一化轨道和基**下的限制。此处在实数域上计算，不要求限制矩阵为整数。即使轨长不同，转置仍与这种限制交换。由 $\operatorname{Hom}_A(X_i,P_a)$ 的维数等于 $X_i$ 中 $\operatorname{soc}P_a$ 的重数，限制后 $M(1)$ 的左下块正是 $\widehat D^{\mathsf T}$。第 18 稿 (2) 的全部消元在这里仍成立：
\[
 H(0)=\begin{pmatrix}\widehat C_A&\widehat D\\
                 \widehat D^{\mathsf T}&\widehat U\end{pmatrix},
 \qquad
 H(0)^{-1}=\begin{pmatrix}-\widehat V&\widehat E^{\mathsf T}\\
                 \widehat E&-\widehat C_B\end{pmatrix}.
\]
$B$ 仍 tame，见[第 1 稿 §5](01-audit.md)。由[第 9 稿 §1](09-tame-index.md)，$\widehat C_A,\widehat C_B$ 均半正定。因此 $H(0)$ 的正、负惯性指数恰为两端各自的单模轨道数，理由同第 18 稿 §2。由 (3) 得轨道数相同。若轨长一致，乘以共同轨长即得等数。$A$ 对称时，$\nu$ 在整个稳定范畴逐对象固定，故 $B$ 的单模轨长也都是一。

## 5. 检验范围

也可用一个等价的充分条件。若某整数分次的各投射底次数为 $d_a$，设各 $\nu$ 圈上的平均值都是同一个有理数 $l$，且 $l$ 的既约分子为奇数。把全部次数乘以 $l$ 的正分母，再作顶点内移。具体地把 $e_i A e_j$ 的次数再加 $z_j-z_i$，则 $P_i$ 的底次数变为原放大值加 $z_{\pi^{-1}i}-z_i$。每圈差的总和为零，故能递推解出整数 $z_i$ 使所有底次数等于那个奇数。若 $A$ 连通，共同平均值条件自动成立。对 $\nu_{\rm gr}$ 取置换阶次幂，各单模回到自身的某个内移，有 Ext 箭相连的两个内移必相同，因为有限非空的分次 Ext 支撑不可能在非零平移下固定。

本稿没有把模二分次提升为整数分次。就 $AA$ 而言，若要求原箭齐次、底次数为 $d$，则每个三角面和每个 $g$ 圈的箭度之和都等于 $d$。分别求和得到 $8d=4d$，所以 $d=0$。对 $BB$，按[第 11 稿表](11-covers.md)有六个三角面、两个固定环。每个环度为 $d/3$，有两个 $g$ 圈，因此 $6d+2d/3=2d$ 同样迫使 $d=0$。这只排除该齐次箭选择，不排除改变箭基或另取代数模型的可能。对于底次数为非零偶数的情形，(1)、(2) 仍成立，当前连续签名证明不直接给等数。
