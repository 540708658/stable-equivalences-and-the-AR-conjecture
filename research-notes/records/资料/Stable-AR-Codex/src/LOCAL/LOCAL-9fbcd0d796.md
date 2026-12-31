# 单列主理想下的稳定 Hom 与唯一的共同转折次数

2026-12-16。独立推导，供复核。接 [独立的单列支路](LOCAL-18f919ca01.md)。本篇允许单列主理想并非由生成元自己的正次幂张成。例如 $k[x,y]/(x^2,y^m)$ 中的 $(x)$ 就满足条件。结论是一个必要条件，尚不排除全部多项系统。

## 1. 结论

取代数闭域 $k$ 上有限维交换局部 Frobenius 代数 $A$，根基为 $J$，$I=\operatorname{soc}A$，唯一单模为 $S$。假设有 $x\in J\setminus J^2$，使 $(x)$ 单列，记
\[
        H=\operatorname{ann}(x),\qquad Q=A/(x),\qquad
        C=A/H\cong (x),\qquad m=\dim_k C .
\]
于是 $C\cong k[y]/(y^m)$。确实，$C$ 作为自身的正则模单列，故其根基由一个元素生成。也用 $y\in J$ 表示这个元素的提升。取 $m\ge2$，嵌入维数 $r=\dim J/J^2\ge2$。其余情况直接由 [一次生成元的结论](LOCAL-1a58f38ca5.md) 或截断多项式情形处理。写 $\mathcal T=\underline{\operatorname{mod}}A$，采用左模。

设 $\{U_i\}$ 是有限 weak SMS，即有限的稳定正交砖族，且每个非零稳定对象到其中某项有非零稳定映射。若某个 $U_i$ 的整数次合痕为单模，由局部性整个系统只有这一项。以下假设这种情况没有出现。取无投射项的代表
\[
      X_{q,i}=\Omega^q U_i,\quad t_{q,i}=\dim\operatorname{top}X_{q,i},
      \quad s_{q,i}=\dim\operatorname{soc}X_{q,i}=t_{q-1,i},\quad
      \Delta_{q,i}=t_{q,i}-t_{q-1,i}.
\]
对整数 $a$ 写 $a_+=\max(a,0)$。则对一切 $q,i$ 有
\[
 \boxed{\ \dim\mathcal T(Q,X_{q,i})
        =(\Delta_{q,i})_++(-\Delta_{q+1,i})_+.\ }                     \tag{1}
\]
固定 $q$，两项即使分别取不同标号也不能同时非零。右边对所有 $i$ 不全为零。

**定理。** 存在唯一的 $c\in\mathbb Z$，使 $\Delta_{c,i}$ 中同时有正数和负数。对 $q<c$，所有 $\Delta_{q,i}\le0$ 且至少一个严格小于零。对 $q>c$，所有 $\Delta_{q,i}\ge0$ 且至少一个严格大于零。也就是说，每个成员的顶维数最小值都可以在 $c-1,c$ 两次之一取到，但不能统一选取一次。在该次 $c$，
\[
 \begin{aligned}
 \dim\mathcal T(Q,X_{c,i})=\dim\mathcal T(X_{c,i},C)&=(\Delta_{c,i})_+,\\
 \dim\mathcal T(C,X_{c,i})&=(-\Delta_{c,i})_+ .
 \end{aligned}                                                        \tag{2}
\]
所有 $C\to X_{c,i}$ 及 $X_{c,i}\to C$ 的稳定态射均可经若干个 $S$ 的直和分解。特别地，单项有限 weak SMS 必为单模的某次合痕。

以下还证明
\[
  (\Delta_{q+2,i})_+\ge(r-1)(\Delta_{q,i})_+,\qquad
  (-\Delta_{q-2,i})_+\ge(r-1)(-\Delta_{q,i})_+.                       \tag{3}
\]
故若 $r\ge3$，一个没有单模合痕的系统在正向与负向都必须出现至少指数增长的成员。

## 2. 顶与底的两个缺陷

固定 $X=X_{q,i}$，令 $t=t_{q,i}$，$s=s_{q,i}$，$K=\Omega X$。选极小投射盖 $p:P=A^t\to X$。$I$ 杀掉一切无投射项的模，故 $\operatorname{soc}P\subseteq K\subseteq JP$，这也给出 $s_{q+1,i}=t$。

有
\[
       \dim xX/xJX=\dim(xX\cap\operatorname{soc}X)=\min(t,s).        \tag{4}
\]
前一等号因 $xX$ 是截断多项式环 $C$ 上的模，顶和底的维数都等于 Jordan 块数。若最后的数严格小于 $t,s$，就有顶向量的提升 $v$ 满足 $xv=0$，还有 $w\in\operatorname{soc}X\setminus xX$。取顶上的线性泛函 $\ell$，使 $\ell(\bar v)=1$。只把 $x$ 的作用改为 $x+a w\ell$，固定 $J$ 中含 $J^2$ 的线性补上的作用。因 $X$ 非单不可分解，$\operatorname{soc}X\subseteq JX$，所有二次乘积不变，仍得到无投射项的模。这里 $I\subseteq J^2$。对 $a\ne0$，新像等于 $xX+kw$，违反 [开轨道论证 §2](LOCAL-1a58f38ca5.md)。于是 (4) 成立。由此
\[
 \begin{aligned}
        \dim\operatorname{im}(\ker x_X\to\operatorname{top} X)
                                     &=(t-s)_+,\\
        \dim\operatorname{soc}X/(xX\cap\operatorname{soc}X)
                                     &=(s-t)_+ .                    \tag{5}
 \end{aligned}
\]

## 3. 截断多项式环上的计算

在 $xP\cong C^t$ 中取
\[
                  R=K\cap xP,\qquad V=xK,\qquad
                  L=\operatorname{soc}P=y^{m-1} C^t .
\]
这里的坐标是将 $x e_j$ 作为 $C^t$ 的标准基。则 $L\subseteq R$，$V\subseteq R\cap y C^t$。有自然同构
\[
        \mathcal T(Q,X)\cong (\ker x_X)/HX
                    \cong R/V\cong\operatorname{Tor}_1^A(Q,X).       \tag{6}
\]
第一式从 $1$ 的像读出，经投射分解恰对应 $HX$。第二式将 $p(u)$ 送到 $xu$ 的类，因 $\ker(x:P\to P)=HP$，核恰为 $HX$。第三式对投射盖取模 $(x)$ 即得。

关键是
\[
                       R\cap yC^t=V+L .                              \tag{7}
\]
因为 $y$ 是中心元，$y_X$ 是稳定砖上的幂零自态射，故在稳定范畴为零。把它经投射模的分解提升到投射盖，有 $f:X\to P$ 使 $p f=y_X$。置 $h=y_P-fp$，则 $h(P)\subseteq K$，$h|_K=y$。限制在 $xP$ 上得到 $C$-线性算子 $h_C$，满足
\[
                h_C(C^t)\subseteq V,\qquad h_C|_R=y .
\]
取 Smith 基 $e_j$，使 $R=\bigoplus_j y^{a_j}C e_j$，$0\le a_j\le m-1$，上界由 $L\subseteq R$ 给出。这样的基也可直接由选取非零元中最低的 $y$ 阶数、消元和归纳得到。对于每个 $j$，
\[
                  h_C e_j-y e_j\in y^{m-a_j} C^t .
\]
若 $2\le a_j\le m-2$，第 $j$ 分量的阶为一，违反 $h_C e_j\in R$。若 $a_j=0$，得 $y e_j\in V$。若 $a_j=1$，得 $y e_j\in V+L$。当 $a_j=m-1$ 时该项已在 $L$ 中。这证明了 (7)。附带得到，$xX\cong C^t/R$ 的非零块长度只能为 $1$ 或 $m-1$。

将 $R/V$ 向 $C^t/yC^t$ 投影，像就是 (5) 的第一项，核由 (7) 为 $L/(L\cap xK)$，对 $K$ 用 (5) 的第二项即得 (1)。注意该核是用 $K$ 的底来计算的，未将它当成 $X$ 的底模掉 $HX$。

## 4. 不同标号的次序

记 $P(q)$ 为存在 $i$ 使 $\Delta_{q,i}>0$，$N(q)$ 为存在 $j$ 使 $\Delta_{q,j}<0$。由弱生成和 (1)，$P(q),N(q+1)$ 至少一个成立。

取极小完全分辨率，记 $d_{q,i}:P_{q,i}\to P_{q-1,i}$，像为 $X_{q,i}$，$P_{q,i}$ 的顶为 $T_{q,i}$，投射盖为同一映射缩小余域。假设 $P(q)$，取见证标号 $i$。按 (5) 可取 $w\in P_{q,i}$ 顶非零，$x d_{q,i} w=0$。有
\[
                      d_{q+1,i} w'=xw .                              \tag{8}
\]
$x\notin J^2$，故右边不在 $J^2P_{q,i}$，于是 $w'$ 的顶非零。换言之，$X_{q+1,i}$ 有一个被 $H$ 消去的顶向量提升。将它任意送入 $X_{q+1,j}$ 的底得到从顶到底的映射。此映射总经投射分解，因为不同成员稳定正交，同一非单成员上它为幂零。经投射分解时，所取向量在自由模中的像必在 $(0:_A H)=(x)$ 的各份直和中，这里用 Frobenius 双零化子。因此
\[
                   \operatorname{soc}X_{q+1,j}\subseteq xX_{q+1,j}
                             \quad\text{对所有 }j .
\]
由 (5)，$N(q+1)$ 不成立。所以 $P(q)$ 与 $N(q+1)$ 恰有一个成立。

还能排除 $N(q+2)$。若某 $Y=X_{q+2,j}$ 的底不含于 $xY$，取 $Y$ 的底上一个非零泛函，它在 $xY\cap\operatorname{soc}Y$ 上为零。把它延拓为 $Y$ 上消去 $xY$ 的线性泛函。用 Frobenius 对偶，这给出 $g:Y\to A$，满足 $xg=0$ 且在底上非零。将 $g$ 延拓为 $P_{q+1,j}\to A$ 的一行 $\lambda$，其常数行非零。于是 $x\lambda d_{q+2,j}=0$，故 $x\lambda$ 可经 $d_{q+1,j}$ 分解，再由内射性延拓，得到
\[
                    \lambda' d_{q+1,j}=x\lambda .                    \tag{9}
\]
这里 $\lambda':P_{q,j}\to A$ 的常数行非零，因为右边的一次项非零。于是 $w\lambda':P_{q,j}\to P_{q,i}$ 诱导 $X_{q,j}\to X_{q,i}$，理由是 $d_{q,i}w\lambda'd_{q+1,j}=0$。它在顶上的秩为一，故不经投射分解。若 $j\ne i$ 违反正交性，若 $j=i$ 则 $t_{q,i}>t_{q-1,i}\ge1$，顶秩一也不可能是非零标量。矛盾。

综上，$P(q)$ 推出 $P(q+1)$，因为 $N(q+2)$ 已排除。若从来没有 $P(q)$，则每一步总顶维数严格下降。若每次都有 $P(q)$，则向负方向总顶维数严格下降。两者均违反正整数性。因此有首个 $P(c)$。由 $N(q+1)$ 与 $P(q)$ 恰有一个成立，最后一个 $N$ 正好是 $N(c)$。这证明了定理的次序断言。

## 5. 转折处与增长

由 $\Omega Q=C$，$\dim\mathcal T(C,X_{q,i})=\dim\mathcal T(Q,X_{q-1,i})$。在 $q=c$ 使用 (1) 得 (2) 中的第二行。另一方面
\[
              \mathcal T(C,X)\cong (0:_X H)/xX .
\]
从 $\operatorname{soc}X$ 来的子空间已有 $(-\Delta_{c,i})_+$ 维，故占满整个空间，稳定映射都可经 $S$ 的直和分解。

$A$ 交换 Frobenius，$D=\operatorname{Hom}_k(-,k)$ 交换顶和底，且 $DC\cong C$。对 $D X_{c,i}$ 及其相邻合痕可用同样计算。虽然一般不能直接把单侧弱生成性对偶为另一侧，但 (1) 的证明只需要各次合痕是稳定砖且满足 (4)。两者都在对偶下保持，后者也可由任意形变的开轨道性质对偶得到。确切地说，若一个非单模的对偶不满足 (4)，则对该对偶作 §2 的变形，再取对偶即违反原模的开轨道性质。对偶完全分辨率中，取 $D X_{q,i}$ 对应下标 $-q$，其顶底之差为 $-\Delta_{q,i}$。故转折次数为 $-c$，得到 (2) 的第一行以及 $X_{c,i}\to C$ 的分解。也可用对称代数的 Serre 对偶求其维数。

为证 (3)，在 (8) 中同时取 $a=(\Delta_{q,i})_+$ 个顶类独立的 $w_b$，相应的 $w'_b$ 在顶上也独立，由 $xw_b$ 的一次项立得。取 $h_1,\ldots,h_{r-1}\in H$，其一次项构成 $(H+J^2)/J^2$ 的基。该维数为 $r-1$，因为 $C$ 的嵌入维数是一。于是
\[
               h_l x w_b=0,\qquad
               h_l w'_b\in X_{q+2,i}\subseteq JP_{q+1,i}.
\]
这些向量全部被 $x$ 消去，且在 $JP_{q+1,i}/J^2P_{q+1,i}$ 上线性无关，故在 $X_{q+2,i}$ 的顶上也线性无关。再用 (5) 得第一式，第二式由对偶得到。

**边界。** $r=2$ 时 (3) 给出隔次不减，不能称为指数增长。若 $x^2=0$，(8) 本身就给出 $(\Delta_{q+1,i})_+\ge(\Delta_{q,i})_+$，对偶同理。$x^2\ne0$ 时不能以此代替隔次比较。以上没有用项目之间的等数传递，也没有预设 weak SMS 来自等价。

## 6. 转折次数上必有的一次扩张

仍取 $q=c$。取 $X=X_{c,i}$，$Y=X_{c,j}$，满足 $a=\Delta_{c,i}>0$ 和 $b=-\Delta_{c,j}>0$。有自然的满射
\[
       \operatorname{Ext}^1_A(X,Y)\longrightarrow
             \operatorname{Hom}_k(\mathcal T(Q,X),\mathcal T(C,Y)),
         \qquad f\longmapsto (u\mapsto f\circ\Omega u),               \tag{10}
\]
其中 $f$ 写成 $\Omega X\to Y$ 的稳定映射。因此 $\dim\operatorname{Ext}^1_A(X,Y)\ge ab$。

由 (1)、(5)–(7)，在上述次数，$\mathcal T(Q,X)$ 同构于 $X$ 的顶中由被 $x$ 消去的代表给出的子空间 $U$，$\mathcal T(C,Y)$ 同构于 $W=\operatorname{soc}Y/(xY\cap\operatorname{soc}Y)$。任给 $U\to W$，选一线性提升并延拓为 $l:\operatorname{top}X\to\operatorname{soc}Y$。取 $J$ 上杀掉 $J^2$ 的线性泛函 $\xi$，令 $\xi(x)=1$。在 $P=A\otimes\operatorname{top}X$ 中把
\[
                 JP\longrightarrow Y,\qquad z\otimes v\longmapsto
                                               \xi(z)l(v)
\]
限制到 $\Omega X$，得到 $f$。对 $u:Q\to X$，在 $P$ 中提升 $u(1)$ 为 $w$，则 $\Omega u:C=(x)\to\Omega X$ 可取 $x\mapsto xw$。故 $f\Omega u$ 恰将 $x$ 送到 $l(\overline{u(1)})$，证明了 (10)。这里没有把非零普通映射直接当成非零稳定映射。

若给定到另一自入射代数 $B$ 的 $k$-线性三角稳定等价，且 $X_{c,i}$ 对应于一组普通单模 $S_i^B$，取 $Q$ 在对端的无投射项代表 $Z$，则
\[
         [\operatorname{top} Z:S_i^B]=(\Delta_{c,i})_+,\qquad
         [\operatorname{top}\Omega Z:S_i^B]=(-\Delta_{c,i})_+ .
\]
这里假设是全部非投射单模，$B$ 取基本且无半单块。极小投射表示 $P_1\to P_0\to Z$ 的两项无共同不可分解直和项。更强的是，**每一对顶点间从 $P_1$ 到 $P_0$ 的全部矩阵条目模二次根基后线性无关**。确实，给定 $P_0$ 中的一份 $P_i$，相应顶商的合痕给出 $\Omega Z\to\operatorname{rad}P_i$，就是微分在该行的分量。将每个分量后接任一 $\operatorname{rad}P_i\to S_j^B$ 即是 (10) 的计算。能同时取任意个矩阵系数，等价于对应的 $ab$ 个一次项线性无关。这个表述需要三角等价。前面的 (10) 则只在 $A$ 上计算。

## 7. 固定一个下降成员的变异

本节另假设给定的是完整 SMS。记 $\mathcal S=\{X_{c,i}\}$，固定一个下降成员 $Y$，仍令 $b=-\Delta_{c,j}>0$。按 [Dugas, Definition 4.1 和 Theorem 4.2](https://arxiv.org/pdf/1207.7338)，保持 $Y$ 不动，对其余 $X\in\mathcal S$ 取三角
\[
                    X'\longrightarrow\Omega X
                      \xrightarrow{p} E\longrightarrow \Sigma X',     \tag{11}
\]
其中 $\Sigma=\Omega^{-1}$，$p$ 是到 $Y$ 的扩张闭包的极小左逼近。所得各 $X'$ 连同 $Y$ 仍为完整 SMS。这里采用原文固定所选子集的左变异约定。因 $A$ 对称，Serre 函子复合 $\Sigma$ 为恒等，故两个不变性条件都满足。

事实上 $\mathcal T(Q,Y)=0$，故 $\mathcal T(Q,E)=0$。映射
\[
                 \mathcal T(C,\Omega X)=\mathcal T(Q,X)
                                      \longrightarrow\mathcal T(C,E)
\]
是单射。若源非零，则 $X$ 是上升成员，由 (10)，每个非零元都被某个 $\Omega X\to Y$ 检测，而这些映射都经 $p$ 分解。对 (11) 施 $\mathcal T(C,-)$，使用 $\mathcal T(C,\Omega E)=0$，得 $\mathcal T(C,X')=0$。若 $X$ 是上升成员，$a=\Delta_{c,i}$，还有 $\mathcal T(C,X)=0$，故
\[
 \begin{aligned}
     \dim\mathcal T(\Omega C,X')&=\dim\mathcal T(C,E)-a,\\
     \mathcal T(Q,X')&\twoheadrightarrow\mathcal T(Q,\Omega X).
 \end{aligned}                                                        \tag{12}
\]
第一行使用 $\mathcal T(C,\Sigma X')=\mathcal T(\Omega C,X')$。第二行直接对 (11) 施 $\mathcal T(Q,-)$，使用 $\mathcal T(Q,E)=0$。

以下以 $\mathcal S$ 为第零次。若 $x^2=0$，§5 说明 $\Delta_{1,i}\ge a$。故 $\Omega X$ 有 $\Delta_{1,i}$ 个顶上独立的向量可由被 $x$ 消去的元素提升。由 (12) 将对应的 $Q\to\Omega X$ 提升到 $X'$。经投射分解的映射到无投射项模在顶上的作用为零，故这些提升在 $X'$ 的顶上仍然独立。因此 $X'$ 的顶维数减去底维数至少为 $\Delta_{1,i}$。变异是可逆的，且标号数保持，故新系统不含任何单模的移位。$Y$ 仍为下降成员，$X'$ 仍上升，因而转折次数仍为零。结合 $\mathcal T(C,X')=0$ 对所有其余标号均成立，知**变异后只有 $Y$ 一个下降成员**。这里不要求 $Y$ 刚性。同一论证只要原来至少有一个上升成员还满足 $\Delta_{1,i}>0$，就能保证本次变异把转折保留在零。

当 $\operatorname{Ext}^1_A(Y,Y)=0$ 时，$E\cong Y^d$，$d=\dim\operatorname{Ext}^1_A(X,Y)$。这是因为扩张闭包就是加法闭包，且 $\mathcal T(Y,Y)=k$。对原来的上升成员，由 (10)、(12) 得
\[
          \dim\mathcal T(\Omega C,X')=bd-a\ge (b^2-1)a .              \tag{13}
\]
若变异后转折次数仍为零，这正是 $X'$ 在**负一次**合痕的底维数减去顶维数，由 (1) 在 $q=-2$ 处得出。并非第零次的正差。

**尚缺的步骤。** 变异可以在上述条件下只留下一个下降标号，不能据此排除该标号。即使不作变异，(10) 的箭也只从上升集合指向下降集合，不能直接得到有向圈。
