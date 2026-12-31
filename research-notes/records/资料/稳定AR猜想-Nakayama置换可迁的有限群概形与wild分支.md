# Nakayama 置换可迁的有限群概形及一族 wild 代数的可用分支

2026 年 12 月 15 日。项目内推导。设 \(k\) 为特征 \(p>0\) 的代数闭域，取有限维右模。记 \(\mathcal T_A=\underline{\mathrm{mod}}\,A\)，\(h_A(V,W)=\dim_k\mathcal T_A(V,W)\)。模在稳定范畴中出现时，通常取其无投射直和项代表。有限 weak SMS 指有限正交系统 \(\mathcal S\)，使每个非零稳定对象到某个成员有非零态射。SMS 要求在稳定范畴中有限扩张生成。

**结论一。** 设 \(A=kG\) 为非半单有限群概形的群代数，且 Nakayama 置换在单模上可迁。记 \(X\) 为全部一维模的群。则所有有限 weak SMS 恰为
\[
                  \{U\otimes\chi\mid\chi\in X\},                           \tag{1}
\]
其中 \(U\) 是任一不可分解 endotrivial 模，即 \(U\otimes U^\vee\) 稳定同构于平凡模 \(k\)。每个这样的系统都是 SMS，各项互不同构，势等于单模个数。因此从 \(A\) 出发的普通加性稳定等价保持非投射单模个数。

**结论二。** 取非平凡有限 \(p\)-群 \(H\)，\(m\ge1\)，\(\gcd(m,p-1)=1\)。令 \(Q_m\) 为定向 \(m\) 圈，\(J\) 为箭理想。则
\[
                A=kH\otimes k[y]/(y^p)\otimes kQ_m/J^p                    \tag{2}
\]
为 wild 自入射代数，有 \(m\) 个单模 \(S_i\)，\(i\in\mathbb Z/m\)。全部有限 weak SMS 恰为
\[
                  \{\Omega^n S_i\mid i\in\mathbb Z/m\},\qquad n\in\mathbb Z. \tag{3}
\]
含有某个这样的系统成员的稳定 AR 分支恰有 \(2m\) 条，均为 \(\mathbb ZA_\infty\)，允许的顶点恰为这些分支的全部准单模。每一组 (3) 在其中 \(m\) 条分支上各取一个准单模，且合冲次数 \(n\) 必须一致。已在 \(H=C_p\) 的情形就有无穷多条同形的分支完全不能出现成员。

这两个结论的关键条件分别是张量作用及分次。对于一般 wild 自入射代数，单凭平移箭图的形状不能套用以下计数。

## 1. 张量积与检测模的线性下界

有限群概形的群代数是有限维余交换 Hopf 代数。张量积均在 \(k\) 上取，用对角作用。对偶由对极定义。对称刚性给出张量与对偶的伴随，故与固定模张量保持投射模，伴随同构也降到稳定范畴。左右模之间可用对极转换。

对投射模 \(P\) 及任意模 \(V,W\)，有自然同构
\[
 \operatorname{Hom}_A(W,\nu(P\otimes V))
 \cong D\operatorname{Hom}_A(P,W\otimes V^\vee)
 \cong\operatorname{Hom}_A(W,\nu P\otimes V).
\]
用投射呈示延拓到任意 \(P\)，再取 \(P=k\)，得到 \(\nu V\cong\delta\otimes V\)，其中 \(\delta=\nu k\)。因 \(\nu\) 是等价，\(\delta\) 有张量逆，故为一维模。Nakayama 置换可迁时，全部单模都是 \(\delta\) 的幂，\(X=\langle\delta\rangle\) 是有限循环群。平凡模不能投射，否则与任意模张量会使该模投射。故这里的单模都非投射。

先暂时去掉可迁性，设 \(T\) 是有限维检测模，即 \(h_A(V,T)>0\) 对每个非投射 \(V\) 成立。用 [Friedlander–Pevtsova, *\(\Pi\)-supports for modules for finite group schemes*, Propositions 3.2、3.4 和 Theorems 3.6、5.3、6.3](https://dornsife.usc.edu/ericmfriedlander/wp-content/uploads/sites/233/2023/06/30.pdf)。所需事实为有限维模的支撑实现所有闭集，张量积对应交集，空支撑刻画投射模，支撑分类稳定范畴的厚张量理想。

于是 \(T^\vee\) 有全支撑。否则支撑的补集含有闭点（支撑空间同胚于有限生成上同调环的 \(\operatorname{Proj}\)），取支撑恰为该点的有限维模 \(V\)。此时 \(V\) 非投射而 \(V\otimes T^\vee\) 投射，故
\[
              h_A(V,T)=h_A(V\otimes T^\vee,k)=0,
\]
矛盾。因此 \(k\) 属于 \(T^\vee\) 生成的厚张量理想。

令 \(w(M)\) 表示 \(M\) 的无投射部分的维数。对某个只依赖 \(T\) 和 \(A\) 的常数 \(c_T\) 有
\[
                    w(V)\le c_T w(V\otimes T^\vee)                         \tag{4}
\]
对一切 \(V\) 成立。事实上，满足
\[
     w(V\otimes Y)\le c_Y w(V\otimes T^\vee)\quad\text{对所有 }V
\]
的 \(Y\) 构成厚张量理想。直和、直和项以及与固定模张量的封闭性直接来自 \(w\) 的定义。三角中间项的 \(w\) 不超过两端之和，因为可取无投射部分作短正合列两端。移位的 \(w\) 至多放大 \(\dim A\) 倍，分别用投射盖和内射包估计。故也对旋转三角封闭。此理想含 \(T^\vee\)，故含 \(k\)，得到 (4)。

现在设所有单模均为一维模，且 \(\chi\otimes T\simeq T\) 在稳定范畴中对所有 \(\chi\in X\) 成立。令 \(D\) 为不可分解投射模的最大维数。去掉投射项后到单模的 Hom 等于稳定 Hom，因为若到单模的非零态射经投射模分解，便可经对应投射盖分解，且到盖的态射必满，从而有投射直和项。由顶的重数得
\[
 \begin{aligned}
 w(V\otimes T^\vee)
    &\le D\sum_{\chi\in X}h_A(V\otimes T^\vee,\chi)\\
    &=D\sum_{\chi\in X}h_A(V,T\otimes\chi)=D|X|h_A(V,T).
 \end{aligned}                                                             \tag{5}
\]
若 \(T\) 是有限 weak SMS 的直和且 Nakayama 置换可迁，所需不变性由 [Jin，Theorem 5.3，取 \(d=1\)](https://arxiv.org/pdf/1812.03737) 给出。结合 (4)、(5) 和项目 12 月 15 日稿 Theorem 3.4（finite-weak-sms-biserial-261215.tex，包外引用），得到 \(\mathcal S\) 是 SMS。在代数闭域上，直和的下界除以项数就给出稿中所需的某一项的下界。

更一般地，若不假设单模一维，(4) 仍与顶的估计一起给出
\[
             w(V)\le c_T D\sum_{L\ {\rm simple}}h_A(V,T\otimes L).
\]
此处每个单模同构类取一次。将右端各项压到 \(h_A(V,T)\) 是另外的问题。

## 2. 轨道与稳定子

回到结论一的假设。由于 \(\mathcal S\) 对 \(X\) 的作用稳定，可按 \(X\)-轨道分组。不同轨道中的 \(U,W\) 满足
\[
          h_A(\chi,U^\vee\otimes W)=h_A(\chi\otimes U,W)=0
                        \quad(\chi\in X).
\]
检测底的论证与 (5) 检测顶对偶，故 \(U^\vee\otimes W\) 投射。张量积在稳定范畴中与移位交换，因此 \(\mathcal T_A(U,\Sigma^n W)=0\) 对所有整数 \(n\) 成立。交换 \(U,W\) 亦然。

每个轨道生成的厚子范畴都是张量理想。它对与单模张量封闭，再用组成列即可。这些子范畴在一切移位下相互正交，因此它们的直和是厚子范畴，包含 \(\mathcal S\)，从而等于整个稳定范畴。不可分解的张量单位 \(k\) 属于其中一个，该理想便是全范畴。所以恰有一个轨道。

取 \(U\in\mathcal S\)，记 \(d=\dim_k U\)。则 \(p\nmid d\)。事实上，每个投射模 \(P\) 的维数都被 \(p\) 整除，否则由余评价和评价的复合，\(k\) 是投射模 \(P\otimes P^\vee\) 的直和项，矛盾。因此模维数模 \(p\) 在稳定三角上可加。由第 1 节的扩张生成性，\(k\) 由 \(\mathcal S\) 有限次扩张得到，且每个成员维数均为 \(d\)。若 \(p\mid d\)，就会得到 \(1=0\) 于 \(\mathbb F_p\)。这里用的是有限扩张生成，仅有厚生成时不能忽略取直和项的影响。

记 \(L=\{\chi\in X:\chi\otimes U\simeq U\}\)，\(E=U\otimes U^\vee=\operatorname{End}_k(U)\)，其乘法是映射复合。由正交性，
\[
                 h_A(\chi,E)=h_A(\chi\otimes U,U)=[\chi\in L].              \tag{6}
\]
因 \(d\) 在 \(k\) 中可逆，\(k\) 是 \(E\) 的直和项。对 \(\chi\in L\)，无投射部分的稳定同构给出普通同构 \(\chi\otimes U\cong U\)，故 \(\chi\otimes E\cong E\)。从而所有 \(\chi\in L\) 都是 \(E\) 的直和项。用 (6) 检测剩余直和项的底，得到
\[
                       E\cong\bigoplus_{\chi\in L}\chi\oplus P,
                          \qquad P\text{ 投射}.                             \tag{7}
\]

**排除非平凡稳定子。** 若 \(L\ne1\)，取其生成元 \(\chi\) 和一个同构 \(f:\chi\otimes U\to U\)。令 \(a:\chi\to E\) 为伴随态射。固定 \(\chi\) 的一个基向量，其像为可逆矩阵 \(M\)。设 \(s=|L|\)，将 \(a\) 相乘得到 \(a_j:\chi^j\to E\)，\(0\le j<s\)，对应矩阵 \(M^j\)，\(a_0\) 为单位。每个 \(a_j\) 在稳定范畴中非零，因为其伴随态射由 \(f\) 张量并复合得到，是非投射模间的同构。由 (6)、(7)，\(\bigoplus_j a_j\) 在稳定范畴中是同构。

考虑 \(A\)-线性态射 \(\lambda,\rho:\chi\otimes E\to E\)，在所取基下分别为 \(B\mapsto MB\) 和 \(B\mapsto BM\)。右乘使用张量对称性。将两者预合成 \(1_\chi\otimes a_j\) 后相等，故在稳定范畴中 \(\lambda=\rho\)。

把 \(E\) 写成 \(U\otimes U^\vee\)，对最后的 \(U^\vee\) 取部分迹。这个操作由张量、交换、余评价和评价组成，所以保持模投射分解的等式。左乘的部分迹是 \(d f\)，右乘的部分迹是
\[
         \chi\otimes U \xrightarrow{(\operatorname{tr}\circ a)\otimes 1}
                               k\otimes U\cong U .
\]
直接在基下，前者为 \(dM\)，后者为 \((\operatorname{tr}M)1_U\)。普通迹 \(E\to k\) 是 \(A\)-线性的，且 \(\chi\ne k\)，故后者为零。这与 \(d\in k^\times\) 和 \(f\) 为稳定同构矛盾。这里用到了 \(L\) 循环，不能对一般稳定子任取一个元素就断言其幂能给出 (7) 的全部非投射直和项。

故 \(L=1\)，(7) 表明 \(U\) 是 endotrivial，且 \(|\mathcal S|=|X|\)。反之，任一 endotrivial 模给出三角自等价 \(-\otimes U\)，逆为 \(-\otimes U^\vee\)。它将单模系送到 (1)，证明了结论一。

若另一有限维代数 \(A'\) 的稳定模范畴与 \(\mathcal T_A\) 加性等价，将 \(A'\) 的非投射单模搬来即可。非投射单模在稳定范畴中仍正交，端环为除环；任一非零无投射项的模有到某个非投射单模的非零稳定态射，只须取顶的一个单因子。该族于是给出有限 weak SMS。留在 \(\mathcal T_A\) 中的有限维除环必为 \(k\)，即使给定等价没有指定 \(k\)-线性。计数得到 \(A'\) 的非投射单模个数等于 \(|X|\)。这一步没有要求等价保持三角。

## 3. 具体代数与全部系统

设 \(A\) 如 (2)，\(e_i\) 为圈顶点，\(x\) 为圈上所有箭之和，按从左到右乘路径。因此 \(e_i x=x e_{i+1}\)，\(x^p=0\)。在圈因子上取
\[
 \Delta e_i=\sum_{a+b=i}e_a\otimes e_b,\quad
 \Delta x=x\otimes1+1\otimes x,\quad
 \varepsilon(e_i)=[i=0],\quad\varepsilon(x)=0,\quad
 S(e_i)=e_{-i},\quad S(x)=-x .
\]
第一式与第二式的乘积为 \(\Delta x\Delta e_{i+1}\)，\(p\) 次关系由特征保证。对极、余单位及余结合等式可在这些生成元上直接验证。取 \(y\) 为本原元，\(kH\) 取群代数结构。于是 \(A\) 是余交换 Hopf 代数。对偶是有限维交换 Hopf 代数，故 \(A\) 的确是某个有限群概形的群代数。这里不要求 \(p\nmid m\)。

\(S_i\) 为顶点 \(i\) 的单模。不可分解投射右模 \(e_i A\) 的底是 \(S_{i+p-1}\)，故 \(\nu S_i=S_{i-(p-1)}\)，正好是可迁置换。张量一维模就是平移顶点。特别地，\(\nu\) 忘掉顶点编号后不改底层模。

**表示型。** 取满同态 \(H\to C_p\)。相应商代数再模掉根基平方，每个顶点有两个环和一支指向 \(i+1\) 的箭。这里 \(m=1\) 时共有三个环。给定有限维空间 \(V\) 上两个任意算子 \(L,R\)，每个顶点取 \(V\oplus V\)，箭一律从第一层映到第二层并杀掉第二层。每个顶点的第一个环以及 \(0\to1,\ldots,m-2\to m-1\) 的箭均取恒等矩阵。在其余 \(m+1\) 支箭中固定两支，分别放 \(L,R\)，余者为零。第二层正是根基，任一模态射诱导的顶和根基映射由恒等矩阵强制为同一个映射，它须与二元组交换。反之任一这样的映射按对角放置即可。对角部分为零的态射组成平方零理想。因此此正合构造保持不可分解性并反映同构，且由在自由代数 \(k\langle s,t\rangle\) 一侧有限自由的双模给出。这证明 \(A\) 为 wild。

**忘掉分次。** 写
\[
       B=kH\otimes k[y]/(y^p)\otimes k[x]/(x^p)
         \cong kP,\qquad P=H\times C_p\times C_p
\]
为普通代数同构。令 \(x\) 次数为一，另外两个因子次数为零。\(A\)-模就是 \(\mathbb Z/m\)-分次 \(B\)-模，记忘分次为 \(D\)，分次平移为 \(\langle a\rangle\)（将第 \(i\) 层移到第 \(i+a\) 层）。这里 \(D\) 只在第 3 节及以后使用作忘分次函子。它把每个不可分解投射模送到 \(B\)，给出
\[
      \underline{\operatorname{Hom}}_B(DM,DN)
         \cong\bigoplus_{a\in\mathbb Z/m}
                        \underline{\operatorname{Hom}}_A(M,N\langle a\rangle).
                                                                            \tag{8}
\]
普通映射按次数差分解即可。若映射经有限个 \(B\) 分解，把两支都按次数差分解，每个复合经适当平移的分次正则模分解，所以 (8) 在稳定范畴中仍成立。无投射项的 \(M\) 忘掉分次后仍无投射项。事实上，若有 \(B\) 直和项，把嵌入和收缩分解成齐次分量。由 \(\operatorname{End}_B(B)\) 局部，某对分量复合可逆，故某个分次平移的 \(B\) 是 \(M\) 的直和项。齐次同构的逆为反次数齐次。这个论证在 \(B\) 换成任意有分次提升的不可分解直和项时也成立。

取结论一中的 \(U\)。由 (8) 及 \(X\) 的自由作用，\(h_B(DU,DU)=1\)，且 \(DU\) 不可分解。将 \(B\) 重新按普通群代数 \(kP\) 作张量，\(p\nmid\dim_k DU\) 保证 \(k\) 是 \(DU\otimes(DU)^\vee\) 的直和项。因为 \(B\) 局部，稳定伴随及 \(h_B(DU,DU)=1\) 说明其余项投射。所以 \(DU\) 是 \(P\) 的 endotrivial 模。这一步没有把两个不同 Hopf 结构下的张量积混用。

\(P\) 的中心含有秩三的初等交换 \(p\)-子群，每个极大初等交换子群均包含它。由 [Carlson–Thévenaz，Corollary 12.7](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n2-p05.pdf)，\(T(P)\cong\mathbb Z\) 由 \(\Omega_B k\) 生成。因此 \(DU\cong\Omega_B^n k\) 对唯一的整数 \(n\) 成立。两边均取无投射项代表，故这里是普通同构。忘分次是正合函子并保持投射及无投射项，故 \(D\Omega_A^n S_i\cong\Omega_B^n k\)，也适用于负数。对同一个不可分解 \(B\)-模的两个分次提升，把普通同构及其逆分成齐次分量，局部性给出一对复合可逆的分量。因两边同维，这给出一个齐次同构。所以 \(U\cong\Omega_A^n S_i\) 对某个 \(i\) 成立。取全体平移即得到 (3)。反之 (3) 由三角自等价给出。

这里 (8) 及分次平移轨道的想法与[原研究记录第 27 节](../稳定AR猜想-研究记录-2026-11-21.md)有关。该节的局部 Hopf 论证从 SMS 的扩张生成性出发。这里第 1 节先处理有限 weak SMS，第 2 节的循环稳定子证明不假定代数来自整数分次覆盖。

## 4. 从 endotrivial 模到分支的精确判据

以下先用结论一的一般假设，另设 \(\dim\Pi(G)\ge2\)。[Farnsteiner，*Jordan types for indecomposable modules of finite group schemes*，Theorem 7.2(3)、(4)](https://ems.press/content/serial-article-files/31965) 证明，含 endotrivial 模的分支为 \(\mathbb ZA_\infty\)，其中 endotrivial 模恰是准单模，构成单个 \(\tau\)-轨道。该定理的假设用的是射影化支撑的维数。由结论一，一条分支能容纳有限 weak SMS 的某项，当且仅当它含有 endotrivial 模。判定一个不可分解模是否为 endotrivial 可以直接分解 \(U\otimes U^\vee\)。

记 \(T(G)\) 为 endotrivial 模稳定同构类所成的群，记 \(\omega=[\Omega k]\)。张量保持投射，故 \(\Omega V\simeq\Omega k\otimes V\) 在稳定范畴中成立。由 \(\tau=\Omega^2\nu\)，可得两个不同的分类集合
\[
 \begin{aligned}
  \{\text{全部有限 weak SMS}\}&\ \longleftrightarrow\ T(G)/X,\\
  \{\text{可含系统成员的稳定分支}\}&\ \longleftrightarrow\
                            T(G)/\langle\omega^2[\delta]\rangle.              \tag{9}
 \end{aligned}
\]
第一行按整个 \(X\)-轨道计，第二行按整个 \(\tau\)-轨道计。第二行分母是无限循环群，因为 \(\mathbb ZA_\infty\) 上没有 \(\tau\)-周期点。它与有限群 \(X\) 相交仅为单位元。因此每个系统的 \(|X|\) 项分布在 \(|X|\) 条不同分支上。并且只要指定其中一个顶点，就唯一决定整个系统。这里没有断言任意选取不同分支的准单模就能组成系统。

在 (2) 中，确有 \(\dim\Pi(G)\ge2\)。给出直接核对。在 \(kH\) 上，平凡模的极小投射分辨率每一项非零，且代数局部，故每一度的自扩张空间均非零。\(k[y]/(y^p)\) 也有此性质。在 \(kQ_m/J^p\) 上，\(\Omega^2 S_i\cong S_{i+p}\)，故 \(S_0\) 在 \(2m\) 的所有非负倍数次有非零自扩张。将三个投射分辨率张量并取总复形，由域上的 Künneth 公式，
\[
 \dim_k\operatorname{Ext}^{2n}_A(k,k)\ \ge\
            \#\{(a,b,c)\in\mathbb N_0^3:a+b+mc=n\}.
\]
右端按 \(n^2\) 增长。有限群概形的偶次上同调环有限生成，由 Hilbert 级数得其 Krull 维数至少三。再用 Friedlander–Pevtsova 的 Theorem 3.6 即得所需下界。在 \(p=2\) 取偶次子环不改变射影谱的维数。

由第 3 节及结论一，
\[
                         T(G)\cong\mathbb Z\times X,\qquad
                         \omega\longleftrightarrow(1,1_X).
\]
这里还要核对任意 endotrivial 模确实在第 3 节的分类中。它与全部单模张量给出一个系统，其中包含它自身，故已包括在内。由 \(\nu S_i\cong S_{i-(p-1)}\)，在 \(\mathbb Z\times\mathbb Z/m\) 的加法记号下，
\[
         \tau:(n,i)\longmapsto(n+2,i-(p-1)).
\]
故分支数等于 \((2,-(p-1))\) 生成的子群的指数，即 \(2m\)。可取 \(S_i,\Omega S_i\) 所在的分支为代表。具体地，\(\Omega^{2a+\varepsilon}S_i\) 在 \(\Omega^\varepsilon S_{i+a(p-1)}\) 所在的分支上，其中 \(\varepsilon=0,1\)。同一个系统的各项在同一奇偶性的 \(m\) 条分支上同时前进 \(a\) 个 \(\tau\) 步。

## 5. 支撑和形状都相同的禁用分支

取 \(H=C_p\)，令 \(z=g-1\)，其中 \(g\) 是生成元。此时 \(z^p=y^p=0\)。对任意 \(\lambda\in k^\times\)，定义三维右模 \(V_\lambda\)。在顶点 \(0\) 取 \(a,b\)，在顶点 \(1\bmod m\) 取 \(c\)，作用为
\[
                  az=b,\qquad ay=\lambda b,\qquad ax=c,
\]
且 \(b,c\) 被根基消去。若 \(m=1\)，三个基向量均在同一顶点。顶为单模，故 \(V_\lambda\) 不可分解。它的 \(\pi\)-支撑是整个 \(\Pi(G)\)。事实上 \(\pi\)-点把截断多项式的生成元送到幂零元，后者在扩域后仍属于根基，因为半单商是域的直积。根基平方杀掉 \(V_\lambda\)。当 \(p>2\) 时，这使限制模不可能自由；当 \(p=2\) 时，维数三已排除自由性。

由 [Farnsteiner，*Support spaces and Auslander–Reiten components*，Theorem 3.3(4)](https://www.math.uni-kiel.de/algebra/de/farnsteiner/material/SuppAR.pdf)，维数至少二的射影支撑使所在分支为 \(\mathbb ZA_\infty\)。这里也可用该文 Theorem 2.5 将有限维模的支撑与射影上同调支撑比较。又由 [Farnsteiner，*Jordan types*，Lemma 2.2、Theorem 3.1.1 及 Corollary 3.2.1 的证明](https://ems.press/content/serial-article-files/31965)，这样的分支是 locally split，给定两个 \(\pi\)-点，其在一个模上给出相同 Jordan 型的性质沿整个分支保持。

取 \(\alpha_s:k[t]/(t^p)\to A,\ t\mapsto z+s y\)。它经交换幺幂群概形 \(C_p\times\alpha_p\) 分解，在 \(z,y\) 两变量中作线性换元即知平坦，故是 \(\pi\)-点。直接计算得
\[
 \operatorname{Jt}(V_\lambda,\alpha_s)
  =\begin{cases}
       3[1],&1+s\lambda=0,\\
       [2]\oplus[1],&1+s\lambda\ne0.
    \end{cases}
\]
比较 \(\alpha_0\) 与 \(\alpha_{-1/\lambda}\)。在 \(V_\lambda\) 上二型不同，在 \(V_\mu\) 上若 \(\mu\ne\lambda\) 则相同。因此这些模两两处于不同分支。每个分支上都没有常 Jordan 型的模，特别没有 endotrivial 模，因而不能含任何有限 weak SMS 的成员。这个例子对 \(p=2\) 和 \(m=1\) 也适用，且不用域不可数。

因此这族代数同时给出了两种方向的例子。系统在不同可用分支上的位置受到共同合冲次数的限制。另一方面，即使把分支形状和全部 \(\pi\)-支撑都指定下来，仍可能有无穷多条分支完全不能参与计数。这里使用的分支不变量本身来自 Farnsteiner，结合有限 weak SMS 分类才得到关于系统的结论。

## 6. 同维数的两个 wild 例子，一个只有两条可用分支，另一个有无穷多条

设 \(p\) 是奇素数。比较
\[
               P_1=(C_p)^3,\qquad
               P_2=\left\{\begin{pmatrix}1&a&c\\0&1&b\\0&0&1\end{pmatrix}
                                :a,b,c\in\mathbb F_p\right\}.
\]
两者群代数维数均为 \(p^3\)，均局部对称，且均为 wild。后一断言可直接从它们的商 \(k[C_p\times C_p]\) 验证。再商掉根基立方，得到 \(k[x,y]/(x,y)^3\)。在三层 \(V,\ V\oplus V,\ V\) 上，第一层的 \(x,y\) 分别取两个自然嵌入，第二层到第三层的 \(x,y\) 分别取 \((1,L)\) 和 \((L,R)\)，最后一层被杀掉。这里 \(L,R\) 为任意两个算子。两个变量交换，且根基层正好是所写三层。态射在相邻商上的作用被迫是 \(f,\ f\oplus f,\ f\)，其中 \(f\) 与二元组交换。其余部分组成幂零理想。和第 3 节同样，这给出表示嵌入。

对两者，第 1、2 节都说明有限 weak SMS 恰为不可分解 endotrivial 模组成的单项系统。平凡模限制到任一 \(C_p\times C_p\) 子群后仍为平凡模，而在此子群上极小投射分辨率的各次秩为 \(n+1\)，故不周期。群代数的限制保持投射，于是原群的平凡模也不周期。每个 endotrivial 模均由三角自等价从平凡模得到，因此也不周期。

由 [Erdmann 的 wild 块分支定理](https://doi.org/10.1016/0022-4049(94)00133-7)，相关分支全为 \(\mathbb ZA_\infty\)。在这个论证中不需要第 4 节所用的 \(\dim\Pi(G)\ge2\)。由[前篇第 10 节](稳定AR猜想-稳定管与ZA无穷分支上的有限weak-SMS.md)，单项系统一定在口部，而同一分支的口部正好是同一条 \(\tau=\Omega^2\) 轨道。于是对 \(i=1,2\)
\[
       \{\text{可用分支}\}\ \longleftrightarrow\
                   T(P_i)/\langle[\Omega^2 k]\rangle.                       \tag{10}
\]

对 \(P_1\)，由 [Carlson–Thévenaz，Corollary 12.7](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n2-p05.pdf)，\(T(P_1)\cong\mathbb Z\)，生成元为 \([\Omega k]\)。故恰有两条可用分支。

对 \(P_2\)，中心 \(Z\) 是 \(a=b=0\) 的子群，商为二维 \(\mathbb F_p\)-空间，交换子给出非退化交替形式。因 \(p\) 为奇数，群的指数为 \(p\)。极大初等交换子群恰为 \(P_2/Z\) 中各条直线的原像。这 \(p+1\) 个子群皆正规、秩皆为二，所以有 \(p+1\) 个共轭类。由 [Carlson–Mazza–Nakano，Theorem 3.1](https://eprints.lancs.ac.uk/id/eprint/20807/1/cmn.pdf)，\(T(P_2)\) 的无挠秩为 \(p+1\)。模掉一个循环子群后仍有正秩。因而有无穷多条可用分支。

这说明即使限定代数维数、表示型、单模数及含成员分支的平移箭图形状，全体可用分支的数目仍可从二变为无穷。另一方面，两者的任一系统都只能在一条分支上选一个点。这个区别直接关系到用分支计数时应研究的量。
