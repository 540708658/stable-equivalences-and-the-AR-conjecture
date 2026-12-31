# 部分评价的双侧提升与正交砖族的矩阵上界

项目 2，2026 年 12 月 28 日。新研究稿，待独立复核。沿用[平移正性](StAR-tame-positive-motion-2026-12-28.md)和[严格 Euler 差](StAR-tame-strict-euler-2026-12-28.md)的设定。$A$ 为代数闭域上有限维基本 tame 自入射代数，使用稳定范畴的箭 $H$，$\mathbb S=\Sigma\tau$。$\mathcal N$ 去掉一切平移周期直和项。$d,K,\epsilon$ 均取全部有界检测方向的**联合**求值，$b_i(X)$ 是第 $i$ 方向的维数，$\mu_i>0$ 是平移率。方向和单位箭的理论输入见 tame 第 145、174 稿，增长公式见平移正性稿 (2)。

## 1　目标不等式

任意 $X\in\mathcal N$ 满足
\[
 \boxed{\quad
     \sum_i\mu_i b_i(X)^2
            \le 2\big(h(X,X)-d(X,\tau X)\big).
 \quad}                                                           \tag{1}
\]
特别任取**无需生成**的稳定正交砖族，保留非周期成员 $X_1,\ldots,X_p$，记
\[
   B_{ij}=b_i(X_j),\qquad
   M_{jl}=d(X_l,\tau X_j),\qquad Q=2I-M-M^t,\quad
   D_\mu=\operatorname{diag}(\mu_i).
\]
则
\[
           \boxed{\ B^tD_\mu B\ \preceq\ Q\ },\qquad
       D_\mu^{1/2} B Q^{-1}B^tD_\mu^{1/2}\preceq I.                 \tag{2}
\]
这里是实对称矩阵的半正定序。第一个式子从第 34 稿的逐步界中额外扣掉全部被方向检出的平移箭。不能逐项将第 34 稿中的稳定 Hom 擅自改成一般求值像。本稿用同一族部分评价一方面压低 $d(Y,Y)$，另一方面保证 $d(Y,\mathbb S Y)$ 不增。后者须处理两侧同时提升的障碍。

## 2　固定一批实际管口，双侧同时改变子空间

以下只需有限批互不同构的有界齐次口。允许同一口在两侧同时出现，也允许它同构于其悬移。部分评价的锥无周期项，见平移正性稿 §2。固定源对象 $M_0,N_0\in\mathcal N$，对每个所选管口，分别固定所取子空间的维数。在 Grassmann 簇乘积上改变子空间，作两套部分评价锥 $Y,Y'$。两批所选口可不同。

**引理。** $d(Y,Y')$ 在该参数空间上为上半连续函数。特别可以把第二批子空间取成第一批在 $\mathbb S$ 下的像，此时 $d(Y,\mathbb S Y)$ 仍为上半连续。

证明。在源侧给子空间取局部正则基，写
\[
          L\xrightarrow{\alpha}M_0\xrightarrow q Y\longrightarrow\Sigma L .
\]
在靶侧先作**全**评价 $L_0\to N_0\to T\xrightarrow{\partial}\Sigma L_0$，$T$ 固定。部分评价用了 $L_0$ 的直和项，商记为 $L'$，在仿射片上固定其基，商箭 $L_0\to L'$ 随参数正则改变。由八面体有三角
\[
           L'\xrightarrow{a}Y'\xrightarrow{q'}T
                                      \xrightarrow{\delta}\Sigma L',
\]
$\delta$ 即 $\partial$ 后接悬移商箭，忽略可统一选取的符号。$a$ 在各个所用同构类的各份分量线性独立。事实上它由未选基向量经 $N_0\to Y'$ 的像给出，核正好是已选子空间。这里仅用[平移正性稿](StAR-tame-positive-motion-2026-12-28.md) (4)。固定两侧各项的普通代表，在稳定 Hom 上选线性截面，$\alpha,\delta$ 的普通代表局部正则。$\mathbb S$ 为线性自等价，故联动子空间也给正则参数。

两支箭 $q,q'$ 在一般方向上都可逆。故 $d(Y,Y')$ 是在固定空间 $H(M_0,T)/K(M_0,T)$ 内所有能写成 $q' u q$ 的像维数。先证明在 $H(M_0,T)$ 本身中，能这样写的箭空间由有限个系数正则的齐次线性方程给出，并且包含整个固定的 $K(M_0,T)$。

取 $g:M_0\to T$。首先要求
\[
                        \delta g=0,\qquad g\alpha=0                 \tag{3}
\]
于稳定范畴。第一式可取提升 $\tilde g:M_0\to Y'$，第二式说明 $\tilde g\alpha$ 通过 $a$ 分解。不同提升之差为 $a h$，$h:M_0\to L'$。$h\alpha$ 是管口间根基箭，因为 $M_0$ 无周期直和项。两有界齐次管口间的根基箭都是几乎消失箭或零，被后接到无周期项对象的箭杀掉。故 $\tilde g\alpha$ 与提升选择无关。写 $\tilde g\alpha=a w$，则
\[
            \tilde g\alpha=0
       \quad\Longleftrightarrow\quad
            w\in\operatorname{rad}(L,L').                          \tag{4}
\]
这是因为 $a$ 的同构块上各分量独立。满足 (4) 后 $\tilde g$ 经 $q$，正好完成同时提升。

为了保证 (4) 是正则线性条件，在固定模上取 $j:L\hookrightarrow I$ 为内射包，$0\to L'\to P\xrightarrow{\pi}\Sigma L'\to0$ 为实现悬移的短列。$I,P$ 均投射内射。实现 $Y'$ 为 $\delta$ 与 $\pi$ 的普通拉回，可差投射直和项。由 (3)，可取普通箭
\[
    p:M_0\to P,\quad t:I\to T,\qquad
    \pi p=\delta g,\quad t j=g\alpha .
\]
对两个固定的线性映射在像上各选一次线性截面，并延拓成全空间上的线性算子。再提升 $\delta t:I\to\Sigma L'$ 得 $p':I\to P$，亦用固定线性截面。于是
\[
                         w=p\alpha-p'j:L\to L'                     \tag{5}
\]
的值确落在 $\ker\pi=L'$，且 $\tilde g=(g,p)$ 与 $(t,p')j$ 相减即给 (4) 所需的 $a w$。由此 $w$ 模根基的坐标是关于 $g$ 线性、关于参数正则的条件。可先将提取 $\ker\pi$ 坐标的线性算子延到整个 Hom 空间。此处不能只写 (3)，尤其两侧有相同管口时，(5) 是额外条件。

尚需 $K(M_0,T)$ 全部可提升。任取 $g\in K$，各实际有界管口上求值为零，故 $g\alpha=0$。$\delta g=0$ 由 $\Sigma U=\mathbb S U$ 对齐次口 $U$ 成立及 Serre 配对得到。任选提升 $\tilde g$，因 $q'$ 一般可逆仍属 $K(M_0,Y')$，故 $\tilde g\alpha=0$。这里用到[管口评价稿](StAR-tame-tube-evaluation-2026-12-28.md) (1) 的无周期项条件。结论是线性方程核维数减一个常数，得引理。$\square$


## 3　压低真实稳定端环的二次项

对固定 $X$ 和每个正整数 $s$，将要构造 $Y_s\in\mathcal N$，满足
\[
   b(Y_s)=s b(X),\qquad
   h(Y_s,Y_s)\le s^2\big(h(X,X)-d(X,\tau X)\big)+O_X(s).            \tag{6}
\]
若 $X=0$ 显然。取一套充分多的一般齐次口，使对 $H(X,\tau X)$ 的联合线性秩达到 $d(X,\tau X)$。可令每条合痕轨内各方向的口数相同，使整套全评价在一般位置就是[管口评价稿](StAR-tame-tube-evaluation-2026-12-28.md)的整轨变换乘积 $\Theta$。取 $s$ 套互不重复的此种一般选择，在 $M_0=X^{\oplus s}$ 上，对每个口 $G$ 选择 $r_G=b_{i(G)}(X)$ 维子空间，作部分评价得到 $Y$。置
\[
          c=\sum_{G\text{ 在一套内}} b_{i(G)}(X)^2.
\]
参数乘积维数为 $s(s-1)c$。在特殊选择中，第 $j$ 套只用第 $j$ 份 $X$ 的所有基。因此 $Y\simeq(\Theta X)^{\oplus s}$，而 $\Theta$ 与 $\mathbb S$ 交换并同步保 $d$。由 §2，在非空开集上
\[
                  d(Y,\mathbb S Y)\le s^2d(X,\mathbb S X).          \tag{7}
\]
同样在这个特殊选择上，$H(M_0,\tau M_0)\to H(L,\tau M_0)$ 秩达 $s^2d(X,\tau X)$，因每列在其指定的那套口上饱和，且全核包含 $K$。该条件亦为开。由平移正性稿 (5)，在两个开集的交上
\[
                  d(M_0,Y)=s^2(c+\epsilon(X,X)).
\]
对固定 $s$，所有锥无周期项且维数有界，只有有限种同构类。其一 $Y_s$ 出现在稠密的参数集上。依[严格 Euler 稿](StAR-tame-strict-euler-2026-12-28.md) §2 的纤维估计，箭 $q:M_0\to Y_s$ 的一般像可恢复所有所取子空间，因在所选各口的核就是它们。对同一选择，$Y_s$ 的自同构后接提供维数 $d(Y_s,Y_s)$ 的纤维，因 $q$ 在一般方向可逆。故
\[
  s(s-1)c+d(Y_s,Y_s)\le s^2(c+\epsilon(X,X)).
\]
即 $d(Y_s,Y_s)\le s^2\epsilon(X,X)+sc$。

最后核查残项 $e(U,V)=h(U,V)-d(U,V)-d(V,\mathbb S U)$。它在任一侧单独施行本节部分评价时都不变。确实在第一侧预合成 $q$ 将 $K(Y,V)$ 满到 $K(M_0,V)$，因为 $K$ 杀掉评价首箭；核经 $\Sigma L$ 分解。在模掉经全部有界管的分解理想时仍是同构，因为理想可用与所选口及其移位正交的另一批一般口实现，其分解亦可全部提升。由管口评价稿 (1)–(3) 得维数为 $e$。在第二侧用 $e(U,V)=e(V,\mathbb S U)$，且 $\mathbb S$ 将所选部分评价变成另一批部分评价。因此 $e(Y_s,Y_s)=s^2 e(X,X)$。与 (7) 和上式相加给 (6)。这一论证允许原有端环中的投射以外残项非零。

## 4　斜率和矩阵

为明示输入，重复 tame [第 34 稿](../../tame/34-tame-rank-growth.md) §2 所需的单侧估计。对 $Z$ 固定，用 $U=(\tau^n Z)^{\oplus l}$，$V=Z^{\oplus l}$。以普通扩张 $\Omega V\to N\to U$ 参数化 $H(U,V)$。固定 $n$ 时中项同构类由有限批至多 $O_{n,Z}(l)$ 维的族覆盖，由 tame 逐维参数化并取直和。固定中项和第一支稳定箭后连接类在稳定自同构群 $\operatorname{Aut}(U)$ 一个轨道内。由长正合列
\[
       h(\Omega V,N)\le h(V,V)+h(\Omega V,U).
\]
三角和稳定箭的条件由普通扩张与投射分解的线性方程分层给出，故
\[
       h(U,V)\le O_{n,Z}(l)+h(U,U)+h(V,V)+h(\Omega V,U).
\]
除以 $l^2$ 并先让 $l$ 趋于无穷，利用 Serre 对偶得
\[
          h(\tau^n Z,Z)-h(\tau^{n-1}Z,Z)\le 2h(Z,Z).
\]
沿 $n$ 累加，除以步数并取极限，平移正性稿 (2) 给
\[
                   \sum_i\mu_i b_i(Z)^2\le 2h(Z,Z).
\]
取 $Z=Y_s$，用 (6) 除以 $s^2$ 后趋于极限即 (1)。三次极限按上述次序，未交换依赖对象及步数的误差。

对稳定正交砖族，取重数为任意非负整数列，(1) 给 $Q-B^tD_\mu B$ 在非负锥上半正定。它的非对角元非正，任一向量逐项取绝对值只能降低二次型，故在全空间半正定。严格 Euler 稿已给 $Q$ 正定。左右用 $Q^{-1/2}$ 相乘，交换矩阵与转置的次序，得 (2)。

## 5　对总数的直接限制

$\mathcal T$ 表示矩阵 $M$ 给出的森林的树分量集，$B_T,Q_T$ 为相应列及主块。对每个方向 $i$，
\[
     \boxed{\ \mu_i\sum_{T\in\mathcal T}
            (B_T)_{i,*}Q_T^{-1}(B_T)_{i,*}^{\,t}\le1.\ }           \tag{8}
\]
若 $a_T$ 在树上为全一列，则 $a_T^t Q_T a_T=2$。记 $w_{iT}=\sum_{j\in T}b_i(X_j)$，Cauchy 不等式给
\[
          \sum_T w_{iT}^2\le 2/\mu_i,\qquad
          \sum_j b_i(X_j)\le 2/\mu_i .                             \tag{9}
\]
常数在**全部树上共用一次**。同样可将每棵树的全一向量换成任一正根，按 (8) 保留二次项。在树上同一位置不能重复的结论仍须对该方向的子图分量使用，不将全图分量与子图分量混同。

对任一系统，其非周期标号均命中至少一个方向。令 $p$ 为其数，则
\[
          p\le\sum_i 2/\mu_i
               -\sum_{i,T} w_{iT}(w_{iT}-1)
               -\sum_j\big(\sum_i b_i(X_j)-1\big).                 \tag{10}
\]
若能整除或用 (8) 改强，按方向向下取整。普通加性稳定等价下，$d$ 是联合核商的长度，故可按箭复合恢复；也可只在 tame 一端对搬来的两套标号分别用 (1)–(10)。孤立块另计。本式没有自动给出与另一套标号的差。周期项的数量仍须用管位置，全部对象周期时 (10) 为空。

