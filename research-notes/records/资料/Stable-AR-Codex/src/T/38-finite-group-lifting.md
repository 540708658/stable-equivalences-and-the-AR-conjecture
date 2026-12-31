# 从根基切分提升到任意有限群分次

2026 年 12 月 28 日。下面证明一个提升准则。群可以非交换，底域特征可以整除群阶。证明先同时提升一个标号的若干份，再利用切分的整数主元消去重数。后一步很重要，矩阵代数的群分次一般确实可能只提升多份。

## 1. 定理

设 $A$ 为代数闭域 $k$ 上有限维基本自入射代数，没有半单块。取有限群 $G$ 分次，顶点幂等元在单位次，根基齐次。设 $X_1,\ldots,X_m$ 是稳定单模型系统，即稳定 Hom 维数 $h(X_i,X_j)=\delta_{ij}$，且扩张生成整个稳定范畴。使用无投射项代表。

**提升定理。** 假定每个 $\operatorname{rad} X_i$ 的每个普通不可分解直和项都能赋予 $G$ 分次。则每个 $X_i$ 都能赋予 $G$ 分次。对任意给定的一组提升，在有限覆盖代数上取全部左移，得到恰 $|G|m$ 项的稳定单模型系统。

可以用与 $X_i$ 无关的充分条件，即 $\operatorname{ind}\operatorname{Fac}J_A$ 的全部对象都有提升。实际上投射根基本来就有提升，而且不会出现在约化模的根基分解中。普通加性稳定等价的单模原像满足系统假设。在非孤立部分用[第 1 稿](01-audit.md)的锥对象恢复，孤立部分则直接包含所有孤立单模。本文的 $\nu$ 都在已知端内部使用，不跨代数比较孤立部分的置换。定理本身无需 tame，也不要求原等价可提升。

用右分次模，$M_s A_t\subset M_{st}$，$gM$ 把次数 $s$ 移为 $gs$，用 $U$ 表示忘次。普通 Hom 及经投射分解的 Hom 都按从左移的源到原靶的保次分量直和分解，故稳定 Hom 也如此。具体证明见[第 20 稿 §2](20-heisenberg.md)。分次投射忘次后投射，普通投射直和项可在分次范畴中分出。后一事实可将其分裂嵌入与回缩分成齐次块，一对互补块的复合在局部端环中可逆。

下文用[第 24 稿 §2](24-nakayama-positivity.md)的相对组成向量 $d_X$。该节在正性证明之前的整变换不需 tame。特别 $d_X(X_i)=e_i$，$d_X$ 对直和可加，任一相对单射的三角 $K\to M\to N\to$ 上有 $d_X(M)=d_X(K)+d_X(N)$。这里相对单射指各 $\mathcal T(X_j,-)$ 检测为单射，$\mathcal T=\underline{\rm mod}\, A$。相对长度 $\ell_X$ 是向量的坐标和，每个非零稳定对象都能由标号逐个抽层，见[第 26 稿 §3](26-open-labels.md)。故 $\ell_X(M)=0$ 意味着 $M=0$，并且 $h(X_j,M)\le d_{X,j}(M)$。

## 2. 根基切分有开轨道，其任意倍数仍有开轨道

固定一个非单标号 $X=X_i$。取投射盖 $P\to X$，令 $W=\operatorname{rad}P$，$R=\operatorname{rad}X$，$a:W\to R$ 为限制满射。在三角
\[
                     W\xrightarrow a R\longrightarrow X
                                \longrightarrow\operatorname{top}X
\]
中，对每个 $j$ 有
\[
        \mathcal T(X_j,a)\text{ 为同构},\qquad
                       d_X(R)-d_X(W)=e_i .                            \tag{1}
\]
满性因为 $X\to\operatorname{top}X$ 稳定非零，故在所有 $\mathcal T(X_j,-)$ 上单。单性可用 Serre 对偶。前一箭在 $\mathcal T(X_j,-)$ 上的作用对偶于从 $\operatorname{top}X$ 到 $\nu X_j$ 的箭与 $X\to\operatorname{top}X$ 预合成。该复合总为零，因为 $\nu$ 置换标号，而经半单模的箭在非单不可分解 $X$ 上不可能稳定可逆。故 (1) 成立。这也给出不使用实际对端时的真切分证明。

在 $\operatorname{Hom}_A(W,R)$ 中，同时要求 $b$ 满射和 $\mathcal T(X_j,b)$ 全为同构，得到含 $a$ 的非空开集。由 (1)，这时锥的相对向量为 $e_i$，故锥是 $X_i$。普通推出给出锥的代表 $P/\ker b$。它没有投射项，理由如下。任一 $\operatorname{rad}P_v\to R$ 必杀掉底，否则在不可分解投射的单底上非零使该箭单，延拓到投射可见它的包含在 $X_i$ 中分裂。具体地，延拓 $X_i\to P_v$ 的像在 $\operatorname{rad}P_v$ 内，给出回缩。这与不可分解性及 $R\subsetneq X_i$ 矛盾。故 $\ker b$ 含 $P$ 的底。

因此 $P/\ker b\simeq X_i$。比较两个投射盖并限制到根基，$b$ 与 $a$ 在 $\operatorname{Aut}_A(P)\times\operatorname{Aut}_A(R)$ 的作用下同轨。于是 $a$ 有开轨道。其稳定子是
\[
    \{(s,t)\in\operatorname{End}_A P\oplus\operatorname{End}_A R:
                      ta=a(s|_W)\}
\]
的可逆元开集。用维数相减可知 $(s,t)\mapsto ta-a(s|_W)$ 满射，无正特征中的可分性问题。对任意 $l$，把 $a$ 换为 $a^{\oplus l}$，同一映射逐个矩阵块满。稳定子维数计算反过来说明 $a^{\oplus l}$ 在 $\operatorname{Hom}_A(W^l,R^l)$ 中也有稠密开轨道。

**推论。** 若 $b:W^l\to R^l$ 使所有 $\mathcal T(X_j,b)$ 同构，则
\[
                         \operatorname{Cone}(b)\simeq X_i^l .         \tag{2}
\]
事实上 $d_X(\operatorname{Cone}(b))=l e_i$。由长正合列，对任意 $b$，$h(X_i,\operatorname{Cone}(b))$ 是 $\mathcal T(X_i,b)$ 的余核与 $\mathcal T(X_i,\Sigma b)$ 的核维数之和，故上半连续。稠密轨道上的值为 $l$，所以处处至少为 $l$。取这 $l$ 支独立箭给 $X_i^l\to\operatorname{Cone}(b)$，这是相对单射，余下锥长度为零，得到 (2)。此步也处理有自扩张的标号，单靠相对组成重数不能认出这个直和。

## 3. 用矩阵空间同时安排各层的箭

选 $W,R$ 的分次提升。令 $L=\operatorname{Hom}_A(W,R)$，取齐次基 $b_\alpha$，记其次数为 $g_\alpha$，即 $b_\alpha:g_\alpha W\to R$ 保次。固定 $j$，设
\[
       V=\mathcal T(X_j,W),\quad V'=\mathcal T(X_j,R),\quad
                   B_\alpha=\mathcal T(X_j,b_\alpha).
\]
此处只把 $b_\alpha$ 忘次后作用于普通稳定 Hom，不需要 $X_j$ 已经分次。由 (1)，$V,V'$ 等维且 $B_\alpha$ 的张成含可逆箭。

在 $\bigoplus_{s\in G}V\to\bigoplus_{t\in G}V'$ 上，取矩阵空间 $\mathscr L$，由以下单块箭张成。每个 $t,\alpha$ 在行 $t$、列 $tg_\alpha$ 放 $B_\alpha$，其余为零。这正是从 $\bigoplus_s sW$ 到 $\bigoplus_t tR$ 的保次箭忘次后在此测试上的像。

**无收缩子空间。** 对任意子空间 $Y$，记 $\mathscr L Y$ 为全部像的和。把 $Y$ 扩大成各坐标投影的直和不会改变 $\mathscr L Y$。所以只需对 $Y=\bigoplus_s Y_s$ 考察
\[
            \delta(Y)=\sum_s\dim Y_s-\sum_t\dim
                                  \Big(\sum_\alpha B_\alpha Y_{tg_\alpha}\Big).
\]
该量在逐坐标格上满足 $\delta(Y)+\delta(Z)\le\delta(Y+Z)+\delta(Y\cap Z)$，因为像保持和，交的像含于像的交。取到最大值的子空间族对和封闭。把一个极大值点的全部左移相加，仍取该值且各坐标为同一子空间 $Y_0$。在这样的点，$\sum B_\alpha Y_0$ 含某个可逆线性组合的像，维数至少 $\dim Y_0$。所以最大值为零。

由 [Ivanyos–Qiao–Subrahmanyam，§1.3，Theorems 2、3 及紧接的推论](https://drops.dagstuhl.de/storage/00lipics/lipics-vol067-itcs2017/LIPIcs.ITCS.2017.55/LIPIcs.ITCS.2017.55.pdf#page=5)，在代数闭域上，方阵空间无收缩子空间意味着某个有限矩阵放大 $\mathscr L\otimes\operatorname{Mat}_d(k)$ 含可逆箭。这里只使用存在性。零维测试不需处理。对所有 $j$ 取放大倍数的公倍数，各个可逆条件成为同一保次 Hom 仿射空间中的非空开集。有限相交后得到一支保次箭
\[
                 \bigoplus_{s\in G}(sW)^d\longrightarrow
                 \bigoplus_{t\in G}(tR)^d
\]
使所有测试同构。由 (2)，其锥忘次后稳定同构于 $X_i^{d|G|}$。分去投射项，便得到这个普通直和的分次提升。

## 4. 消去多份提升的重数

从刚得到的提升中取一个非零不可分解分次直和项 $Z$，写 $UZ=X_i^r$，$r\ge1$。令 $H=\{g\in G:gZ\simeq Z\}$。先证
\[
              |H|=r^2,\qquad \operatorname{char} k\nmid |H|
                       \quad\text{在正特征时}.                       \tag{3}
\]

普通稳定端环 $\operatorname{Mat}_r(k)$ 按 $\mathcal T_{\rm gr}(gZ,Z)$ 分成齐次块。在每块中取非同构箭，形成线性子空间，因为源靶不可分解。它们的直和是双边理想，因齐次复合只涉及平移后的不可分解对象，非同构不可能复合为同构。此理想不含恒等，而矩阵环单，故它为零。于是只有 $g\in H$ 的块非零，各为一维且每个非零元可逆。这就给出第一式，也说明该矩阵环是 $H$ 的扭群代数（若使用相反的乘法约定则将群取反群）。

若特征 $p>0$ 且 $p\mid |H|$，取阶 $p$ 的循环子群 $C$。其一支齐次生成单位可乘标量使 $p$ 次幂为一，故对应子代数是 $kC$。矩阵环在两边作为 $kC$ 模都自由，由陪集分解可见。将 $kC$ 的平凡模诱导到矩阵环再限制回来，必为投射，因为矩阵环半单。但 $kC$ 对应的陪集块及其余群元素的张成是双侧 $kC$ 子双模的直和分解，故限制含平凡模直和项。平凡模在 $kC\simeq k[t]/t^p$ 上不是投射，矛盾。这证明 (3)。

若某分次模 $L$ 忘次后普通不可分解，则没有非单位的 $g\in H$ 能固定 $L$。否则有非单位次数的普通自同构 $u$。设 $g$ 阶 $b$，由 (3) 可取本原 $b$ 次单位根。在次数集合上沿 $g$ 的左移轨道依次乘该单位根的连续幂，可把 $u$ 线性共轭为该根乘 $u$。而普通不可分解模的任何自同构只有一个非零特征值，矛盾。

因 $Z$ 被 $H$ 固定，$\operatorname{rad}Z$ 和 $\Omega\operatorname{top}Z$ 也被固定。它们忘次后各个不可分解项都能提升，这是定理假设和投射根基的自然分次。故其分次直和分解也只含这些提升的左移，理由是把普通直和项的分裂嵌入与回缩取互补齐次分量，有一对复合可逆，再归纳。上段说明在这些分次项上 $H$ 自由作用。于是忘次后每种普通项的重数都被 $|H|$ 整除。特别
\[
     |H|\ \mid\ r\big(\langle R\rangle-\langle W\rangle\big)
                  \quad\text{在普通分裂群中逐坐标成立}.
\]
施行整数同态 $d_X$，由 (1) 得 $|H|\mid r$。结合 $|H|=r^2$，必 $r=1$。这一步只用切分的整主元，没有从有理秩推出整分裂。

## 5. 在覆盖上计数

普通单模本来就有提升。现在对每个 $X_i$ 选一份提升，取全部左移。普通稳定 Hom 分解为齐次直和，所以所有这些对象两两稳定正交，且稳定端环均为 $k$。特别同一标号的不同左移也互不同构。对覆盖中任一稳定非零模，忘次后有从某个 $X_i$ 来的非零稳定箭。取一支非零齐次分量，用它在覆盖上抽层，忘次后的相对长度恰降一。归纳即得扩张生成。

因此若覆盖代数每个稳定单模型系统的基数等于其非投射单模数，则底代数的给定族满足 $|G|m=|G|s(A)$。覆盖上的计数可直接应用[第 25 稿](25-mixed-orbits.md)和[第 26 稿](26-open-labels.md)的非零底次数判据。这里并不需要另一端 $B$ 也构造出覆盖。

