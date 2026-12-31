# 从连接态射的秩恢复挠配对及单模数下界

2026 年 12 月 27 日。以下推导接续[序列配对的障碍](07-sequence-obstruction.md)。本文不作首创性断言。$k$ 为代数闭域，各代数为有限维自入射 $k$ 代数，使用有限维右模。先基本化并删半单块，孤立部分按[审计稿 §1–2](01-audit.md)另计。下文假设稳定 AR 箭图无孤立点。等价只要求加性。

**主要进展。** 在 12 点例 $AA$ 与 10 点例 $BB$ 上，原序列值 Euler 配对给出相同结果。若改为同时保留每一支连接箭在不同测试对象上的秩，就能从普通加性稳定范畴恢复 Cartan 格的挠配对。$AA$ 的挠配对交替，$BB$ 的挠配对不交替。故两例在任意特征均不加性稳定等价。更强的是
\[
 \underline{\mathrm{mod}}\,AA\simeq\underline{\mathrm{mod}}\,B
 \quad\Longrightarrow\quad s(B)\ge 12
\]
对任意有限维自入射 $B$ 成立。抽象稳定 $K_0$ 给出的下界为 $10$。若 $B$ 还有连通三角剖分描述或合适的导出模型，则上界 $12$ 由四周期 Euler 形给出。对任意 $B$ 尚未得到这个上界。

## 1. 从稳定态射直接定义

令 $D$ 为一端代数，$\mathcal T=\underline{\mathrm{mod}}\,D$，$\Sigma=\Omega^{-1}$。记 $L=K_0^{\mathrm{split}}(\mathcal T)$ 为不可分解稳定对象同构类上的自由阿贝尔群，以 $\langle Z\rangle$ 记稳定对象 $Z$ 的分裂类。令 $K=K_0(\mathcal T)$，$K_{\rm tor}$ 为其挠部，$[Z]$ 为 $Z$ 在 $K$ 中的类。任意 $K$ 类均可由对象表示，因为 $[\Sigma X]=-[X]$。

对一支箭 $f:W\to\Sigma U$，取其锥对象，令 $V=\Omega\operatorname{Cone}(f)$。定义
\[
 b_f=\langle U\rangle+\langle W\rangle-\langle V\rangle\in L,\qquad
 r_f(\langle X\rangle)=\operatorname{rk}_k\big(
 \mathcal T(X,W)\xrightarrow{f\circ -}\mathcal T(X,\Sigma U)\big)\in\mathbb Z .
\]
$r_f$ 在直和上可加，因而是 $L\to\mathbb Z$ 的同态。旋转三角可知全部 $b_f$ 生成 $\ker(L\to K)$。给定 $x=[X]$ 和 $y=[Y]$ 属于 $K_{\rm tor}$，选 $m\ge1$ 与有限个 $a_j\in\mathbb Z$、$f_j:W_j\to\Sigma U_j$ 满足
\[
 m\langle Y\rangle=\sum_j a_j b_{f_j}\quad\text{在 }L\text{ 中}.
\]
定义候选值
\[
 \boxed{\displaystyle
 \lambda_{\mathcal T}(x,y)=-\frac{1}{m}\sum_j a_j r_{f_j}(\langle X\rangle)
                  \pmod{\mathbb Z}\ \in\mathbb Q/\mathbb Z .}
\]
该公式要求对产生关系的同一组箭取秩，不能任意换成有相同周期或相同交错和的序列。

## 2. 良定义、非退化及加性不变性

令 $S_1,\ldots,S_s$ 为 $D$ 的单模，$s=s(D)$。写 $d(M)\in\mathbb Z^s$ 为普通模 $M$ 的组成重数列。令 $P_i,I_i$ 分别为 $S_i$ 的投射盖与内射包，$C$ 的第 $i$ 列为 $d(P_i)$。则 $d(I_i)=C^{\mathsf T}e_i$，因为
$\dim_k\operatorname{Hom}_D(P_j,I_i)=[P_j:S_i]=[I_i:S_j]$。自入射性给出 $C$ 与 $C^{\mathsf T}$ 的列格相同。普通短正合列给出
\[
 K=\mathbb Z^s/C\mathbb Z^s=\mathbb Z^s/C^{\mathsf T}\mathbb Z^s.
\]

**命题。** 上述 $\lambda_\mathcal T$ 是良定义的完美双线性配对。对任意满足 $C^{\mathsf T}z=d(Y)$ 的 $z\in\mathbb Q^s$，
\[
 \lambda_\mathcal T([X],[Y])=d(X)^{\mathsf T}z\bmod\mathbb Z .
\]
一般情形不预设对称性。若 $D$ 弱对称，则 $C=C^{\mathsf T}$，配对对称。

**证明。** 对 $U,W$ 取无投射项代表。$\mathcal T(W,\Sigma U)\simeq\operatorname{Ext}^1_D(W,U)$，故 $f$ 可由某个短正合列
\[
 0\to U\to V\oplus I(p_f)\to W\to0,\qquad
 I(p_f)=\bigoplus_i I_i^{(p_f)_i}
\]
表示，其中 $V$ 取无投射项代表，$p_f\in\mathbb N^s$。由该列的稳定三角，$V\simeq\Omega\operatorname{Cone}(f)$ 在稳定范畴成立。记 $d:L\to\mathbb Z^s$ 为取无投射项代表后的组成向量，$H_X:L\to\mathbb Z$ 为同样取代表后 $\dim_k\operatorname{Hom}_D(X,-)$ 的线性延拓。于是
\[
 d(b_f)=C^{\mathsf T}p_f,\qquad
 r_f(\langle X\rangle)=H_X(b_f)-d(X)^{\mathsf T}p_f .
\]
第二式由普通 Hom 长正合列得到。普通连接映射经过稳定 Hom，商映射满射，故它的秩就是 $r_f(\langle X\rangle)$。最后用 $\dim\operatorname{Hom}_D(X,I_i)=d_i(X)$。

令 $p=\sum_j a_jp_{f_j}$。对两式按 $a_j$ 求和得
\[
 C^{\mathsf T}p=m d(Y),\qquad
 -\frac1m\sum_j a_jr_{f_j}(\langle X\rangle)
 =d(X)^{\mathsf T}(p/m)-\dim_k\operatorname{Hom}_D(X,Y).
\]
由于 $x$ 为挠类，$d(X)\in C\mathbb Q^s$，所以 $d(X)^{\mathsf T}$ 在 $\ker C^{\mathsf T}$ 上为零，可将 $p/m$ 换成任意解 $z$。若 $d(X)$ 增加 $Ca$，其中 $a\in\mathbb Z^s$，右端配对值增加 $a^{\mathsf T}d(Y)\in\mathbb Z$。若 $d(Y)$ 增加 $C^{\mathsf T}a$，则 $z$ 可增加 $a$，配对值仍只改变整数。故所有选择都无关，并得到双线性。

为核查完美性，写 $C=U_0\Delta V_0$，$U_0,V_0$ 为幺模整数矩阵，$\Delta=\operatorname{diag}(d_1,\ldots,d_r,0,\dots,0)$ 为 Smith 形，$d_i>0$。对挠元代表写 $d(X)=U_0 a$、$d(Y)=V_0^{\mathsf T}b$，则 $a,b$ 在 $r$ 以后的分量为零。配对变为 $\sum_{i=1}^r a_ib_i/d_i\bmod\mathbb Z$，两侧第 $i$ 个分量分别模 $d_i$ 取值，故左右非退化。两端用的坐标变换可以不同，这一步不意味着对称格的等距型仅由 Smith 形决定。

**加性不变性。** 对任意加性等价 $F:\mathcal T\to\mathcal T'$，在 $F\Sigma U\simeq\Sigma FU$ 中任选同构 $a_U$，取 $f'=a_U F(f)$。由[审计稿 §1–2](01-audit.md) 的极小分解及锥对象论证，$F$ 在 $L$ 上把 $b_f$ 送到 $b_{f'}$。稳定 Hom 像的维数由不可分解测试对象端环上的长度恢复，故
$r_{f'}(\langle FX\rangle)=r_f(\langle X\rangle)$。把同一组 $a_j$ 及 $m$ 用于像关系，得到
\[
 \lambda_{\mathcal T'}([FX],[FY])=\lambda_{\mathcal T}([X],[Y]).
\]
没有使用 $F$ 保持特定三角的三支箭，也没有使用 $F$ 与移位的自然交换。

## 3. 在 12、10 点例及参数族上的实际值

在[参数族稿 §四](02-families.md) 的无权例中，$C=N^{\mathsf T}N$，$N\mathbb Z^s=D_d=\{u\in\mathbb Z^d:\sum u_i\equiv0\bmod2\}$，$d$ 为 $g$ 轨道数。因此把 $\mathbb Z^s$ 按 $\ker N$ 分出零块后，非退化部分为格 $D_d$ 的 Gram 矩阵。第 2 节的挠配对即
\[
 (D_d^*/D_d)^2\to\mathbb Q/\mathbb Z,\qquad
 (\bar u,\bar v)\mapsto u^{\mathsf T}v\bmod\mathbb Z .
\]
这里 $D_d^*$ 是对于标准点积的对偶格。当 $d$ 偶时，取 $a=e_1$ 和 $w=\tfrac12(1,\dots,1)$ 的类作为 $(\mathbb Z/2)^2$ 的基，矩阵为
\[
 \begin{pmatrix}
 0&1/2\\
 1/2&d/4
 \end{pmatrix}\pmod{\mathbb Z}.
\]
$AA$ 有 $d=4$，所有自配对都为零。$BB$ 有 $d=2$，$w$ 的自配对为 $1/2$。此区分与基域特征无关，也不需要把双模稳定中心视为不变量。

若 $d$ 为奇数，群为 $\mathbb Z/4$，生成元 $w$ 的自配对等于 $d/4\bmod\mathbb Z$。替换为另一个生成元不改变该值。因此在这族中可以恢复 $d\bmod4$。固定长度 $m$ 的 $A,B$ 替换字满足 $d=2+m-b$，所以比较这族的两个模型时可以恢复 $b\bmod4$。但 $A^4$ 与 $B^4$ 有 $d=6,2$，$s=18,14$，有相同的 $(K_0,\chi,\lambda)$ 与未标记的平移箭图。故即便添加挠配对，这些无标记的不变量仍不能完全计数。

## 4. tame 弱对称情形的正性

**引理。** 若 $D$ 是 tame 弱对称代数，则其实 Cartan 形半正定。

**证明。** 取有界投射复形的同伦范畴 $\mathcal P=K^b(\operatorname{proj}D)$。以投射基标记 $K_0(\mathcal P)=\mathbb Z^s$。由逐项计算 Hom 复形的 Euler 特征，可知
\[
 [U]^{\mathsf T} C[V]=\sum_{n\in\mathbb Z}(-1)^n\dim_k\mathcal P(U,V[n]).
\]
对不可分解投射的基对，此处 $C_{ij}=[P_j:S_i]$。弱对称使 $C=C^{\mathsf T}$。由 [August–Dugas，Proposition 3.6](https://doi.org/10.1007/s10468-021-10090-6)，每个两项 silting 复形都是 tilting 复形。对它的任意直和项 $U_i,U_j$ 及任意 $n\ne0$ 都有 $\mathcal P(U_i,U_j[n])=0$。所以 $[U_i]^{\mathsf T}C[U_j]=\dim_k\mathcal P(U_i,U_j)\ge0$。在每个由这样的 $[U_i]$ 生成的非负实锥内，二次型非负。由 [Plamondon–Yurikusa，Theorems 1.1、3.2](https://arxiv.org/pdf/2007.04215#page=2)，tame 代数的这些锥的并在 $\mathbb R^s$ 稠密。二次型连续，故处处非负。

若 $A$ tame 且 $\nu_A$ 固定每个稳定对象的同构类，例如 $A$ 对称，则加性稳定等价迫使 $B$ tame 且弱对称。前者可用[审计稿 §5](01-audit.md) 中的顶长度与逐维齐次性，后者由 $\nu=\Sigma\mathbb S$ 的对象恢复及非投射单模无投射直和项得到。因此引理适用于这样的任意 $B$。仅假设 $A$ 弱对称时，不在这里推断另一端弱对称。

## 5. 从完美挠配对得到下界

对有限群 $T$ 上的对称非退化配对 $\lambda:T^2\to\mathbb Q/\mathbb Z$，设 $r_+(T,\lambda)$ 为所有具有该判别双线性配对的正定整格的最小秩，空集时取无穷。对第 4 节情形，该集合非空。令 $t=\operatorname{rk}_{\mathbb Z}K$。因 $\ker_{\mathbb Z}C_B$ 是饱和子格，取其基并扩充为 $\mathbb Z^{s(B)}$ 的基后，Cartan 矩阵整合同余于一个正定整块与一个 $t$ 阶零块之和。第 2 节识别其判别配对，故有
\[
 \boxed{\ s(B)\ \ge\ t+r_+(K_{\rm tor},\lambda_{\mathcal T})\ } .
\]
这个界不依赖四周期。它至少为普通 $K_0$ 最小生成元数，因为秩 $r$ 的格的判别群至多需要 $r$ 个生成元。

**判别群阶四时的精确计算。** 对第 3 节 $D_d$ 的配对，$r_+$ 恰为 $d\bmod4$ 在 $\{1,2,3,4\}$ 中的代表 $d_0$。上界取 $D_{d_0}$，其中 $D_1=2\mathbb Z$。为证下界，只须讨论秩 $r\le3$ 的正定整格 $L_0$。若其判别群及配对如第 3 节，必有一个阶二、自配对为零的类（$d=1$ 时也有）。取其在 $L_0^*$ 中的代表 $u$，则 $U=L_0+\mathbb Z u$ 是整格，$[U:L_0]=2$，行列式 $4/2^2=1$。

秩至多三的正定幺模整格必等距于 $\mathbb Z^r$。确实，它在欧氏空间中的基本域体积为一。半径略小于 $\sqrt{2}$ 的球在维数 $1,2,3$ 中体积都大于 $2^r$。把半径缩小一半后体积大于一，按基本域平移分割必有两不同点同余，差为平方长度小于二的非零格向量。其范数必为一。沿该向量正交分裂一个 $\mathbb Z$ 后，正交补仍整且幺模，归纳即可。

$L_0$ 是 $\mathbb Z^r$ 内的指数二子格，故由某个非空坐标子集的坐标和为偶数定义。重排后 $L_0=D_j\oplus\mathbb Z^{r-j}$，其中 $1\le j\le r$。第 3 节的配对判别强制 $j\equiv d\bmod4$。因此 $r\ge d_0$，下界得证。

| 挠部与配对 | $r_+$ | 比仅用生成元数多出的下界 |
|---|---:|---:|
| $\mathbb Z/4$，生成元自配对 $1/4$ | 1 | 0 |
| $(\mathbb Z/2)^2$，非交替 | 2 | 0 |
| $\mathbb Z/4$，生成元自配对 $3/4$ | 3 | 2 |
| $(\mathbb Z/2)^2$，交替 | 4 | 2 |

对于 $AA$，$t=8$、$r_+=4$，所以 $s(B)\ge12$。若另一端有第 1 稿计数公式所要求的连通三角剖分描述，$\rho=6$ 给 $s(B)+b_B=12$，故 $b_B=0$ 且 $s(B)=12$。这个推论对任意特征成立。对同一无权族还得到一般限制 $s(B)\ge n-d+d_0$，其中 $n=s(A)$，$d$ 为 $A$ 的 $g$ 轨道数；若两端模型均适用，则 $b_B-b_A\le d-d_0$。

**未解决的部分。** 正定格加上一个范数一的正交直和项不改变判别配对。单独的格论下界因而没有给出任意另一端的上界。这里也没有证明这种格的任意扩充都可由某个自入射代数实现。
