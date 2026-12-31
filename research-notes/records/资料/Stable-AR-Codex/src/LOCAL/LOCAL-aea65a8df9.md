# 一般自入射代数上同一 SMS 的短成员与组成支撑匹配

2026-12-16。这里复核并扩展《SMS方向研究记录》§1 对称代数上的论证。《稳定正交砖给出的长度和整数重数》§§4–5 中的链交换与 Nakayama 封闭性在下文以长度判据重新证明。与《任意自入射代数上Loewy长度至多二的有限weak-SMS》相比，这里不假设整个系统的项都短，使用的是 SMS 的有限扩张生成性。

设 $A$ 是代数闭域 $k$ 上有限维基本自入射代数，无半单块。采用左模，$P_i=Ae_i$，$\operatorname{soc}P_i=S_{\pi(i)}$，$\Pi e_i=e_{\pi(i)}$ 在重数列上表示这个置换。$J=\operatorname{rad}A$，$\mathcal T=\underline{\operatorname{mod}}A$，$\Sigma=\Omega^{-1}$。所有稳定对象取无投射项代表。

**定理。** 设 $\mathcal S$ 为 SMS，即有限的稳定正交砖族，有限直和、扩张与取直和项生成 $\mathcal T$。从中选取任意满足 $J^2U=0$ 的成员，按列写出它们的顶和根基重数矩阵 $T,R$。普通单模的根基列为零。则
\[
         T+zR\quad\text{在 }\mathbb Q(z)\text{ 上列满秩}.               \tag{1}
\]
更准确地，若 $0\ne z\in\mathbb C$ 且 $\bar z/z$ 不是 $\Pi$ 的特征值，则已经列满秩。例如可统一取 $z=1+2\sqrt{-1}$。复数只用于研究整数矩阵。特别地，这些成员可以各选一个普通组成因子，且选到的单模两两不同构。**允许系统其余成员有任意 Loewy 长度。**

## 1. 生成性与 Nakayama 函子

为明确依赖，先不使用短模条件。对一个稳定对象 $X$，考虑有限链
\[
    X=X_0,\qquad U_j\longrightarrow X_{j-1}\longrightarrow X_j
                              \longrightarrow\Sigma U_j,\qquad X_r=0,
\]
其中 $U_j\in\mathcal S$，每个三角的第一支箭非零。

如有这样的链，则每支非零箭 $V\to X$，$V\in\mathcal S$，都可作第一步，且所有链的长度相同。对一条给定链的长度归纳。若新箭与原第一支箭成比例，结论直接。否则 $V\to X\to X_1$ 非零，因为其为零时须经原首箭分解，与正交砖条件矛盾。交换两支箭也一样。对它们到 $X$ 的直和映射及两支直和嵌入用八面体公理，先取任一支的锥再取另一支诱导映射的锥，得到同一个对象。对 $X_1$ 用归纳假设，可先取这第二步。于是调换次序后仍有原长度的链。再对新第一步所得的锥用归纳假设，便得长度唯一。

有链的对象对直和项封闭。若 $X\oplus Y$ 有正长度的链，取第一支箭的一个非零分量，例如 $f:U\to X$。改以 $(f,0)$ 开始，锥为 $\operatorname{cone} f\oplus Y$。由归纳两项各有链，再接回 $f$ 即可。反向把两条链依次施于两个直和项。故长度对直和可加。

对任意三角 $L\xrightarrow f M\xrightarrow g N\to\Sigma L$，若 $L,N$ 有链，则 $M$ 也有链，且
\[
 \ell(M)\le\ell(L)+\ell(N),\quad
 \text{取等}\ \Longleftrightarrow\
       \mathcal T(U,f)\text{ 对全部 }U\in\mathcal S\text{ 单射}.         \tag{2}
\]
对 $\ell(L)$ 归纳。取首箭 $a:U\to L$，锥为 $L'$。八面体给出 $L'\to\operatorname{cone}(fa)\to N\to\Sigma L'$。若某支首箭有 $fa=0$，就选它，得到 $\operatorname{cone}(fa)=M\oplus\Sigma U$，由直和项封闭性及归纳假设得严格不等式。若所有测试单射，则 $fa\ne0$，并且 $L'\to\operatorname{cone}(fa)$ 仍通过全部单射测试。事实上在它处被杀的箭都经 $\Omega N\to L\to L'$ 分解，而到 $L$ 的复合已被 $f$ 杀掉。归纳给出等号。这证明 (2)，并由 SMS 生成性得到每个对象均有链。

反向用相反三角范畴得到另一个长度。沿任一方向的链用另一长度的次可加性，两长度彼此不超过，故相等。因此 (2) 的取等条件也等价于所有 $\mathcal T(g,U)$ 单射。

现在固定 $U\in\mathcal S$，取 $V=\nu U$。由 AR 对偶及 $\tau\cong\Omega^2\nu$，有
\[
                \mathcal T(\Sigma U,-)\cong D_k\mathcal T(-,V).
\]
见 [Adachi–Iyama–Reiten, §1.2 的 AR 对偶](https://arxiv.org/pdf/1210.1036) 和 [Kwiecień–Skowroński, Proposition 1.1](https://www.impan.pl/shop/en/publication/transaction/download/product/87879)。取非零 $\delta:\Sigma U\to V$，补成
\[
                     \Omega V\longrightarrow M\longrightarrow
                           \Sigma U\xrightarrow{\delta}V .
\]
第一项上的单射测试失败，因为 $\Omega\delta$ 非零。因此在对偶测试中必有某个 $W\in\mathcal S$ 以及 $h:V\to W$ 使 $h\delta\ne0$。由上面同构的自然性，存在 $g:W\to V$ 使 $gh\ne0$。$V$ 为稳定砖，故 $V$ 是 $W$ 的非零直和项，只能 $V\cong W$。由有限性得到 $\nu\mathcal S=\mathcal S$。整个推导没有使用 $\mathcal S$ 的项数公式。

## 2. 投射分解的配对

记 $p(X,Y)$ 为经投射分解的普通映射空间的维数。任意 $X,Y$ 有
\[
                              p(X,Y)=p(Y,\nu X).                       \tag{3}
\]
取投射盖 $P_X\to X$ 与内射包 $X\to I_X$。两者复合诱导
$\operatorname{Hom}_A(I_X,Y)\to\operatorname{Hom}_A(P_X,Y)$，其秩为 $p(X,Y)$，因为经投射分解的第一支箭可沿 $X\to I_X$ 延拓。对偶后得到 $\operatorname{Hom}_A(Y,\nu P_X)\to\operatorname{Hom}_A(Y,\nu I_X)$，其秩同理为 $p(Y,\nu X)$。

若 $X,Y$ 是所选的非单成员，记顶和根基的重数列为 $t_X,r_X$ 及 $t_Y,r_Y$。它们的根基分别等于底，因为不可分解非单。经投射分解的映射必把 $X$ 送到 $JY$，且杀掉 $JX$。反向，任意从顶到底的映射在稳定范畴中也为零。两项不同时用正交性，同一项时用这样的映射平方为零及稳定砖条件。故
\[
                   p(X,Y)=t_X^{\mathsf T}r_Y .
\]
$\nu$ 在单模上作用为 $\pi^{-1}$，保长度及顶、根基。由 §1 及 (3)，
\[
                t_X^{\mathsf T} r_Y
                  =t_Y^{\mathsf T}\Pi^{-1} r_X
                  =r_X^{\mathsf T}\Pi t_Y .                           \tag{4}
\]
即使 $\nu X$ 不属于本次选的子族，也属于完整 SMS，因而此处可用正交性。若 $S_i$ 自身被选取，则其他非单成员的顶和底均无此标号，因为对无投射项的模，到单模或从单模出发的普通 Hom 已是稳定 Hom。由 $\nu$ 封闭性，该标号的全部 $\pi$ 轨道也满足同样消失。因此包括普通单模在内有
\[
                           T^{\mathsf T}R=R^{\mathsf T}\Pi T.          \tag{5}
\]

## 3. 两层合并前的整数独立性

对非单成员取分离箭图表示 $D_X=(X/JX,JX)$，原箭作用从正层到负层。记这个遗传路径代数为 $H$。选取顶点空间的截面，得到从普通同态到分离表示同态的满射，核为全部顶到底的映射。由 §2，
\[
                  \dim_k\operatorname{Hom}_H(D_X,D_Y)=\delta_{XY}.
\]
以下复核这些表示的一次扩张箭图无圈的证明。

在 $\mathcal T$ 中，所有使 $\mathcal T(-,V)$ 在该箭上为零的态射取遍 $V\in\mathcal S$ 同时检验，所得理想幂零。为说明有统一指数，各普通单模均由有限个 $\mathcal S$ 成员扩张得到，取所需步数的最大值 $h$。每个模的根基滤过长至多 $\operatorname{LL}(A)$，每层半单，各直和项的扩张列以零层补齐同时进行。故每个对象至多由 $h\operatorname{LL}(A)$ 层 $\operatorname{add}\mathcal S$ 扩张得到。对三角 $L\to M\to V\to\Sigma L$，$V\in\operatorname{add}\mathcal S$，该理想中任意终于 $M$ 的箭都经 $L$ 分解。归纳即得幂零性。

若有圈，沿圈反向迭代，得单射 $D_1\subset D_2\subset\cdots$ 以及各步的末商 $D_{X_j}$。要求每个 $D_j$ 到任一所选非单成员的分离表示的箭均经该末商分解。从圈上一项开始。由 $\operatorname{Ext}^1_H(D_{X_{j+1}},D_{X_j})$ 中的非零类及遗传性，可沿 $D_j\twoheadrightarrow D_{X_j}$ 提升此类，取中项为 $D_{j+1}$。给定的末商映射在连接映射下非零，其他目标的 Hom 已为零，于是从 $D_{j+1}$ 到各目标的箭限制到 $D_j$ 均为零。新末商满足要求。

折回到 $A$ 得短模单射链 $M_j\hookrightarrow M_{j+1}$。负层由箭像生成，正层各出箭共同核为零，这两条性质在扩张下保持。各 $M_j$ 无投射项。确实若某个不可分解投射内射只有两层，其根基为单底，顶的出箭和底的入箭都唯一。沿 $\pi$ 置换即得孤立的根基平方零循环块，该块的非投射不可分解均为单模，不含本次所用非单成员。

固定一项非单 $Y$。沿短正合列 $0\to M_j\to M_{j+1}\to X_{j+1}\to0$，有
\[
               p(M_{j+1},Y)\ge p(M_j,Y)+p(X_{j+1},Y)
\]
因为投射因子也是内射，故第一项上的映射可延拓，且从末商出发的映射落在限制的核中。上界 $t_{M_{j+1}}^{\mathsf T}r_Y$ 沿这条列可加，所以归纳下它仍取等号。于是分离表示上的限制为零就给出稳定 Hom 上的限制为零。对系统其余项，$M_j$ 到它的稳定 Hom 本来就由正交性与滤过为零。故所有链中单射都属于上面的幂零理想。但任意有限复合在分离表示上仍为非零单射，不会经投射分解，矛盾。

按无圈顺序排列后，遗传 Euler 型在各 $D_X$ 的维数列上的矩阵为单位三角矩阵。因此这些列有整数左逆。所选普通单模可用正层单位列加入，因为它们的标号不出现在其他成员的顶和根基中。由此
\[
                             \binom{T}{R}
                  \quad\text{有整数左逆}.                            \tag{6}
\]

## 4. 一个参数足够

若 $(T+zR)x=0$，令 $y=Rx$，则 $Tx=-zy$。由 (5)，
\[
                   \bar z\|y\|^2=z\,y^*\Pi y .
\]
若 $y\ne0$，由 $\Pi$ 为酉矩阵，Cauchy–Schwarz 不等式取等号，故 $\Pi y=(\bar z/z)y$，违反参数选择。于是 $y=Tx=0$，由 (6) 得 $x=0$。取 $z=1+2\sqrt{-1}$ 时，比值的实部为 $-3/5$，它不是单位根，因为若是单位根，则其与逆之和 $-6/5$ 应为代数整数。故 (1) 成立。取一个满列阶的非零子式，在行列式展开中取一个非零项，就得到组成支撑的匹配。证毕。

**根基立方为零。** 此时每个无投射项模均被 $J^2$ 杀掉，因为 $J^2$ 在底内。任一 SMS 的全部成员都有上述匹配。特别地，对全部整数 $q$，$\Omega^q S_i$ 在普通组成支撑上有完美匹配。这里用了普通单模生成稳定范畴、共同合痕移位是三角自等价，且移位前后这两族本来就有相同的项数。对任意 SMS，以上论证直接给的是不超过单模数和组成支撑单射。全短的有限 weak SMS 的等数结论另见前述项目记录，它没有作为本文输入。

**尚未覆盖的情形。** 长成员之间可能存在经投射分解却不从顶到底的映射，因此 (4) 的维数公式不能原样使用。对长成员也不能把只看顶、底的列独立当作一般结论，见 [固定窗口的低秩例子](LOCAL-744ee5c899.md)。
