# 四周期稳定 Euler 配对与单模数

2026 年 12 月 27 日 · 研究稿

令 $k$ 为代数闭域，$A,B$ 为连通、非半单、有限维自入射 $k$ 代数。取有限维右模，令 $\mathcal T_A=\underline{\mathrm{mod}}\,A$，$\Sigma=\Omega^{-1}$。$s(A)$ 为非投射单模同构类数，此处即全部单模同构类数。记
\[
 Q_A=(q_{ij}),\qquad q_{ij}=\dim_k\operatorname{Ext}^1_A(S_i,S_j)
\]
为单模的 Ext 箭数矩阵。若使用相反的箭图约定，下面的整数矩阵整体变号，秩与 Smith 因子不变。

## 1　可直接用于稳定 AR 猜想的结论

**定理。** 设 $A$ 对称，$\Omega^4 X\simeq X$ 对每个稳定对象成立，稳定 AR 箭图没有孤立顶点。若 $\mathcal T_A$ 与 $\mathcal T_B$ 加性等价，则
\[
 Q_A^{\mathsf T}-Q_A \quad\text{与}\quad Q_B^{\mathsf T}-Q_B
\]
有相同的非零 Smith 因子，特别地两者模 2 的秩相等。这里不要求 $B$ 对称，不要求等价三角或 $k$ 线性。

**计数推论。** 如果两端的 Gabriel 箭图均来自连通的 2-正则三角剖分箭图，每支箭都在一个指定的 $f$ 三循环中，允许再删除环和整对反向箭，则
\[
 \boxed{\quad s(A)=s(B)=\frac32\bigl(\rho+2\bigr),\quad
 \rho=\operatorname{rank}_{\mathbb F_2}(Q_A+Q_A^{\mathsf T}).\quad}
\]
2-正则指每点恰有两支入箭和两支出箭，计重数。$f$ 是箭集上的置换，$s(f\alpha)=t(\alpha)$ 且 $f^3=1$。若允许 $f$ 的不动点，记其数为 $b$，则公式恢复的是 $s+b$。这里 $b$ 只数底层三角剖分的 $f$ 固定环，不能把一般的 Gabriel 自环一概计入。

这一推论也适用于两端分别导出等价于满足上述条件的自入射代数的情形。导出等价保持单模数，并在自入射情形诱导稳定等价。

## 2　怎样从加性稳定范畴取出所需的数

设 $\mathcal T$ 为上述一个稳定范畴，$h(X,Y)=\dim_k\mathcal T(X,Y)$，$\mathbb S$ 为 Serre 函子，$\tau$ 为 AR 平移。先说明任意加性等价在不可分解对象的同构类上保持 $h,\mathbb S,\tau$。

1. 对不可分解 $X$，$h(X,Y)$ 等于 $\mathcal T(X,Y)$ 作为右 $\operatorname{End}_{\mathcal T}(X)$ 模的组成长度。因为局部端环的剩余除环为 $k$，每个组成因子的 $k$ 维数为 1。加性等价保持这个长度。
2. 设 $D=\operatorname{Hom}_k(-,k)$。协变可表函子 $\mathcal T(X,-)\simeq D\mathcal T(-,\mathbb S X)$ 有简单底，其支撑恰为 $\mathbb S X$ 的同构类。这是因为 $\mathcal T(-,\mathbb S X)$ 的顶是支撑在 $\mathbb S X$ 的简单函子。等价保持底和支撑，故保持 $\mathbb S$ 的对象置换。
3. 取终止于 $X$ 的 AR 三角
   \[
       \tau X\xrightarrow{a}E\xrightarrow{b}X\xrightarrow{c}\Sigma\tau X .
   \]
   记 $H_U=\mathcal T(-,U)$，$L_X=H_X/\operatorname{rad}(-,X)$。在加性函子范畴中
   \[
       H_{\tau X}\xrightarrow{H_a}H_E\xrightarrow{H_b}H_X\longrightarrow L_X\to0
   \]
   是极小投射分解的前三项。正合性来自三角和右几乎分裂性。极小性来自 $a,b$ 属于根基以及 $\Sigma^{-1}c$ 也属于根基。最后一点用到了 $E\ne0$，此时连接箭不可能是同构。无孤立顶点保证 $E\ne0$，且该条件由加性等价保持。故 $\tau X$ 也从加性范畴恢复。

由 AR 三角中的 $\mathbb S X\simeq\Sigma\tau X$，可在对象同构类上恢复 $\Omega=\tau\mathbb S^{-1}$。在对称代数一端 $\mathbb S\simeq\Omega$。因此两端都满足
\[
 \mathbb S X\simeq\Omega X,\qquad \Sigma^4 X\simeq X
\]
对所有对象成立。这里没有把这些逐对象同构升级为另一端的函子自然同构。若两端一开始就均对称，可以直接用第 2 点恢复 $\Omega$，无需第 3 点。

## 3　Euler 配对的可加性不需要等价保三角

在各自的稳定范畴定义整数
\[
 \chi(X,Y)=\sum_{i=0}^3(-1)^i h(X,\Sigma^iY).
\]
第 2 节说明等价保持所有这些数。下面在每一端单独证明它对三角两变量可加。

固定 $X$ 与三角 $U\to V\to W\to\Sigma U$。令 $c_i$ 为长正合列中
$\mathcal T(X,\Sigma^iW)\to\mathcal T(X,\Sigma^{i+1}U)$ 的秩。则
\[
 d_i=h(X,\Sigma^i U)+h(X,\Sigma^i W)-h(X,\Sigma^i V)=c_{i-1}+c_i .
\]
逐对象四周期蕴涵 $d_{i+4}=d_i$，也使 $c_i$ 有统一上界。对任意正整数 $m$ 有
\[
 m(d_0-d_1+d_2-d_3)=\sum_{i=0}^{4m-1}(-1)^i d_i=c_{-1}-c_{4m-1}.
\]
右端有界，故括号内为零。对第一变量使用逆变长正合列，或利用下式中的反对称性。由 Serre 对偶和逐对象四周期，
\[
 h(X,\Sigma^i Y)=h(Y,\Sigma^{3-i}X).
\]
于是 $\chi(X,Y)=-\chi(Y,X)$。这一步避开了要求连接映射本身以 4 为周期的额外假设。

在单模上，次数 0 和 3 的贡献互相抵消，次数 1 和 2 的维数分别为 $q_{ij}$ 与 $q_{ji}$，因而
\[
 \chi(S_i,S_j)=q_{ji}-q_{ij}.
\]

设 $F:\mathcal T_A\to\mathcal T_B$ 是给定加性等价，取 $F(S_i)$ 的无投射项代表，以其普通组成重数作列组成整数矩阵 $P$。普通短正合列在 $\mathcal T_B$ 中给出三角。沿这些代表的组成列应用刚证的可加性，得到
\[
 L_A=P^{\mathsf T}L_B P,\qquad L_D=Q_D^{\mathsf T}-Q_D\quad(D=A,B).
\]
对拟逆同样得到 $L_B=R^{\mathsf T}L_A R$。由 Cauchy–Binet 公式，两边同阶子式生成的整数理想相同，故非零 Smith 因子相同。没有要求 $P,R$ 互逆，也没有假定 $F$ 诱导三角 Grothendieck 群的映射。

等价地，$\rho$ 是所有有限对象族 $(X_i),(Y_j)$ 的矩阵 $(\chi(X_i,Y_j)\bmod2)$ 的秩上确界。单模族达到这个上确界。模 2 是对整数维数取余，与基域特征无关。

## 4　为什么配对的模 2 秩能给出单模数

设底层三角剖分箭图有 $n$ 个顶点、$t$ 个 $f$ 三循环和 $b$ 个 $f$ 固定环。写 $a=t+b$，则
\[
 3t+b=2n,\qquad a=\frac{2(n+b)}3 .
\]
在 $\mathbb F_2$ 上定义 $a\times n$ 矩阵 $M$。行标为 $f$ 轨道，列标为箭图顶点，$M_{iv}$ 为第 $i$ 个轨道中以 $v$ 为源的箭数模 2。

对于不同顶点 $u,v$，三循环中连接它们的无向箭数恰为两个字母出现次数的乘积，即使三元组有重复字母也成立。每列未取模时总计两次，因此 $M^{\mathsf T}M$ 对角元为零。删除自环或成对反向箭不改变模 2 的无向箭数，故
\[
 Q+Q^{\mathsf T}=M^{\mathsf T}M\quad\text{在 }\mathbb F_2\text{ 上}.
\]

把 $f$ 轨道当作点，将原箭图顶点的两个出现位置连成一条边，允许同一点的环。所得图连通，且 $M$ 为其模 2 关联矩阵。沿路径相加得到所有 $e_i+e_j$，所以
\[
 \operatorname{im}M=\mathbf1^\perp,\qquad \ker M^{\mathsf T}=\langle\mathbf1\rangle.
\]
因 $a$ 为偶数，全 1 向量也在 $\operatorname{im}M$ 内。这一步必须再减去一维，得到
\[
 \rho=(a-1)-1=\frac{2(n+b)}3-2.
\]
因此两端都具有上述三角剖分描述时，$s(A)+b_A=s(B)+b_B$。尤其若 $b_A=b_B=0$，即得单模数相等。

## 5　当一端的 Cartan 矩阵模某个素数为零时

在第 1 节的定理假设下，加性等价还给出稳定 Grothendieck 群的同构。为避免把等价当成三角函子，这里给一个对象层面的证明。

在稳定范畴内，将态射 $u:X\to Y$ 依源的直和分解写成 $(u',0):X'\oplus X_0\to Y$，其中 $u'$ 右极小。这样的分解由 Krull–Schmidt 性及 Fitting 分解得到。取三角
\[
 X'\xrightarrow{u'}Y\xrightarrow{v}Z'\xrightarrow{w}\Sigma X'.
\]
则 $v$ 为 $u'$ 的左极小弱余核。弱余核性来自逆变 Hom 长正合列。若有非零直和项的投影 $p:Z'\to D$ 使 $pv=0$，则 $p=hw$。取截面 $i:D\to Z'$，有 $hwi=1_D$，所以 $wi$ 是 $\Sigma X'$ 中的分裂单射，而 $(\Sigma u')wi=0$，与右极小性矛盾。在此 Hom 有限的 Krull–Schmidt 范畴中，不存在这种投影就意味着左极小。

左极小弱余核的靶由加性范畴唯一确定到同构。$u$ 的锥对象为 $Z'\oplus\Sigma X_0$。第 2 节已在对象上恢复 $\Sigma$，故等价保持锥的同构类，从而保持三角关系及稳定 Grothendieck 群。此处没有断言给定三角的三支像箭合在一起仍为三角。

现在若两端有第 4 节的描述，$b_A=0$，且某个素数 $p$ 整除 $A$ 的全部 Cartan 项，则
\[
 s(A)=\dim_{\mathbb F_p}\bigl(K_0(\mathcal T_A)\otimes\mathbb F_p\bigr)
 =\dim_{\mathbb F_p}\bigl(K_0(\mathcal T_B)\otimes\mathbb F_p\bigr)
 \le s(B)=s(A)-b_B.
\]
所以 $b_B=0$ 且 $s(A)=s(B)$。这个推论无需预先假设第二端无固定环。配套构造的 $A_{r,0}$ 就满足假设，因为其 Cartan 的非零 Smith 因子为 $2,2$。对任意自入射另一端，即使不知道它的箭图结构，前半段仍给出 $s(B)\ge s(A)$。

## 6　覆盖范围和边界

* [Erdmann–Skowroński, Theorems 1.1–1.2 和 Proposition 2.3](https://arxiv.org/pdf/1703.02346) 给出大量符合假设的非多项式增长 tame 对称代数，特别是没有固定环和虚箭、且不属于奇异四面体例外的加权曲面代数。实际适用条件是四周期与第 4 节的箭图条件。
* 对更一般的加权曲面代数，虚箭为环或成对二圈，见 [Algebras of generalized quaternion type: biregular case, §3](https://arxiv.org/pdf/2603.15086#page=5)。因此只要四周期等条件成立，删除虚箭不影响上式。也可用[虚变异的导出等价](https://arxiv.org/pdf/2006.13075#page=5)和[广义三角剖分代数的导出等价](https://arxiv.org/pdf/2106.15218#page=4)，在对应的四周期模型上计算。
* 对[配套构造](StAR-tame-2026-12-27.md)的 $A_{r,j}$，有 $\rho=2+8r+4j$。因此单模数分别为 18 和 24 的两例虽然稳定 AR 平移箭图、抽象稳定 Grothendieck 群和双模稳定中心分别同构，其 $\rho$ 却为 10 和 14，**它们之间不存在加性稳定等价**。
* 若只有 $A$ 具有无固定环的三角剖分描述，另一端 $B$ 是任意自入射代数，仍有 $\operatorname{rank}_{\mathbb F_2}(Q_B+Q_B^{\mathsf T})=2s(A)/3-2$。目前没有依据从这一条等式推出 $s(B)=s(A)$。对非四周期的 tame 代数，长正合列的有界四周期论证也不再自动成立。该定理没有证明所有 tame 自入射代数的稳定 AR 猜想。

本稿的配对、计数与组合推导供独立审查，未作首创性断言。
