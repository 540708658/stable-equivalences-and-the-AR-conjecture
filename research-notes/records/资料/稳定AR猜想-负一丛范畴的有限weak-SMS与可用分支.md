# 遗传代数的 \((-1)\)-cluster category 中的有限 weak SMS 与可用分支

2026 年 12 月 15 日。取代数闭域 \(k\)，有限无圈箭图 \(Q\)，\(H=kQ\)，\(\mathcal D=D^b(\mathrm{mod}\,H)\)。令 \(\mathbb S=\tau[1]\) 为导出范畴的 Serre 函子，取
\[
             G=\mathbb S[1]=\tau[2],\qquad
             \mathcal C=\mathcal D/\langle G\rangle,\qquad
             \pi:\mathcal D\longrightarrow\mathcal C.
\]
这里是 \((-1)\)-cluster category。有限 weak SMS 的定义只用零次 Hom，即有限正交砖集 \(\mathcal S\)，每个非零对象到某一项有非零映射。SMS 另要求有限扩张生成。

**结论。**

1. 每个有限 weak SMS 都是 SMS，项数为 \(|Q_0|\)。这对 Dynkin、Euclidean 及 wild 箭图同时成立。
2. 顶点 \(\pi X\) 能属于某个 SMS，当且仅当 \(X\) 在 \(\mathcal D\) 中 exceptional，即 \(\operatorname{End}(X)=k\) 且与自身一切非零移位的 Hom 为零。对不可分解 \(H\)-模 \(X\) 只须检查
   \[
             \dim_k\operatorname{End}_H(X)=1,\qquad
             \sum_i d_i^2-\sum_{\alpha:i\to j}d_i d_j=1,\quad d=\dim X.      \tag{1}
   \]
   这是针对**某一项能否出现**的充要条件。若同时指定多项，还需要相容性。
3. 在 \(\mathcal C\) 中，所有 transjective 顶点均可用。在来自 Euclidean 箭图的秩 \(r\) 的正则管上，准长度恰可取 \(1,\ldots,r-1\)。在来自 wild 箭图的正则 \(\mathbb ZA_\infty\) 上，整条分支可用当且仅当其一个准单模 exceptional。每个具体顶点仍可由 (1) 判断。第 5 节给出同一个 wild 代数上两种 \(\mathbb ZA_\infty\) 的例子。
4. 通过分次覆盖，可对根基立方为零的自入射代数证明有限 weak SMS 均为 SMS。下降到原代数时，单个 exceptional 条件一般还要加上整个系统的轨道相容性，见第 6 节。

[Coelho Simões–Pauksztello–Ploog，Theorem 4.1](https://arxiv.org/pdf/2004.00604) 给出基本域内的 simple-minded collections 与 \(w\)-SMS 的双射，本文使用 \(w=1\)。[Asai，Theorems 4.3、4.10](https://arxiv.org/pdf/2604.04505) 证明在代数闭域上遗传代数的 bicompact torsion class 必为函子有限。第 2 节使用其中表示空间不可约与整数分离的思路，直接给出长度心。项目[12 月 13 日的 Euclidean 与 tubular 记录](稳定AR猜想-Euclidean型与tubular型的有限weak-SMS.md) 第 1 至 7 节对任意分段遗传重复轨道代数已给出有限 weak SMS 的计数及生成性证明，覆盖这里的遗传轨道代数。下面另用长度心证明这个部分，重点是逐点补全、分支判别及系统的参数。项目[主记录第 14、19、20 节](../稳定AR猜想-研究记录-2026-11-21.md) 已讨论真正 SMS 的计数及分次覆盖。下文不将那个计数结果当作有限 weak SMS 的生成性证明。

## 1. 弱生成给出一个 torsion pair

取基本域为所有不可分解 \(H\)-模及 \(P[-1]\)，其中 \(P\) 遍历非投射不可分解 \(H\)-模。这里 \(P\) **非投射**。它们在 \(\mathbb S\) 下分别对应内射模或非内射模的 \([1]\) 移位，以及非内射模。因此经 \(\mathbb S\) 后就是上述文献第 1.2 节在 \(w=1\) 的基本域。也可以直接用 \(G\) 看出，\(G\) 把非投射模向上平移两层并作用 \(\tau\)，把投射模送到内射模的 \([1]\) 移位，故每条轨道在所取范围恰出现一次。

将有限 weak SMS 写作
\[
           \pi\bigl(\mathcal U\cup\mathcal P[-1]\bigr),
\]
其中 \(\mathcal U,\mathcal P\) 分别为 \(H\)-模的有限 semibrick。记直和为 \(U,P\)，允许一侧为空。对任一 \(H\)-模 \(L\)，轨道 Hom 公式给出
\[
 \begin{aligned}
    \operatorname{Hom}_{\mathcal C}(\pi L,\pi U)
           &\cong \operatorname{Hom}_H(L,U),\\
    \operatorname{Hom}_{\mathcal C}(\pi L,\pi(P[-1]))
           &\cong D\operatorname{Hom}_H(P,L).                              \tag{2}
 \end{aligned}
\]
第一行中 \(G U\) 只可能在投射项时有 \([1]\) 层，且此时该层为内射模，不贡献一次扩张。第二行唯一可能的项为 \(G(P[-1])=\mathbb S P\)。其余移位均因遗传性消失。特别地，正交性和弱生成给出
\[
    \operatorname{Hom}_H(P,U)=0,\quad \operatorname{Ext}^1_H(P,U)=0,\quad
    \operatorname{Hom}_H(P,L)=\operatorname{Hom}_H(L,U)=0\ \Longrightarrow\ L=0.
                                                                            \tag{3}
\]
第一式在 (2) 取 \(L=U\)，第二式取从 \(P[-1]\) 到 \(U\) 的零次轨道分量。

在 \(\mathrm{mod}\,H\) 中令
\[
       \mathcal T=\{X:\operatorname{Hom}_H(X,U)=0\},\qquad
       \mathcal F=\{Y:\operatorname{Hom}_H(P,Y)=0\}.
\]
则
\[
       \mathcal T=\operatorname{Filt}(\operatorname{Fac}P),\qquad
       \mathcal F=\operatorname{Filt}(\operatorname{Sub}U).                  \tag{4}
\]
事实上对 \(0\ne X\in\mathcal T\)，由 (3) 有从 \(\mathcal P\) 某一项到 \(X\) 的非零映射。除去其像，商仍在 \(\mathcal T\)，归纳即得第一式。对 \(\mathcal F\) 反向取到 \(\mathcal U\) 成员的非零映射及其核。反向包含由正交性给出。这也说明 \(\operatorname{Hom}(\mathcal T,\mathcal F)=0\)。取任一模的极大 \(\mathcal T\)-子模，商必在 \(\mathcal F\)，否则可以再增加一个非零的 \(\mathcal T\)-子商。故得到 torsion pair。注意实际所得的滤过每层都是**单个**成员的商或子模。

## 2. 不可约表示空间给出有界有限长度心

不存在 \(0\ne X\in\mathcal T\) 和 \(0\ne Y\in\mathcal F\) 具有相同的维数向量 \(d\)。否则在
\[
                  \operatorname{rep}(Q,d)
                    =\prod_{\alpha:i\to j}\operatorname{Mat}_{d_j\times d_i}(k)
\]
中，\(\operatorname{Hom}(-,U)=0\) 和 \(\operatorname{Hom}(P,-)=0\) 分别给出非空开集。因为 Hom 是一组线性方程的解空间。该仿射空间不可约，两开集相交，违反 (3)。

取 \(\mathcal P\) 中单个成员的所有非零商的维数向量，以及 \(\mathcal U\) 中单个成员的所有非零子模的维数向量的负数。它们构成有限集合。不存在非零非负整系数关系，否则两侧取直和即得上一段排除的同维数向量。也就不存在非零非负实系数关系，因为归一成系数和一后，非空有理多面体必含有理点。因此可将这些向量的凸包与零严格分离。将分离泛函取有理近似再清分母，得到整数线性函数 \(\theta\)，由 (4) 有
\[
       \theta(\dim X)>0\ (0\ne X\in\mathcal T),\qquad
       \theta(\dim Y)<0\ (0\ne Y\in\mathcal F).
\]
取该 torsion pair 的 HRS 倾斜心
\[
       \mathcal A=\{Z:H^{-1}Z\in\mathcal F,\ H^0Z\in\mathcal T,\
                              H^aZ=0\ (a\ne-1,0)\}.
\]
这是有界 \(t\)-结构的心。其上 \(\theta(\dim H^0Z-\dim H^{-1}Z)\) 在短正合列上可加，在每个非零对象上取正整数，故 \(\mathcal A\) 为长度范畴。

心中的单对象恰为 \(\mathcal P\cup\mathcal U[1]\)。若 \(0\ne Y\hookrightarrow P_i\in\mathcal P\) 是心中子对象，普通上同调长正合列给出 \(Y\in\mathcal T\)。由 (3) 有非零 \(P_j\to Y\)，其复合到 \(P_i\) 非零，只能为同构。故 \(Y=P_i\)。对 \(U_i[1]\) 的非零商取对偶论证。反过来，心中每项在 \(H^{-1}[1]\) 与 \(H^0\) 之间有短正合列，故每个单对象在 \(\mathcal T\) 或 \(\mathcal F[1]\) 中。再用 (3) 即得上述列表。

因心有界且为长度范畴，其单对象给出 simple-minded collection。平移 \([-1]\) 得 \(\mathcal U\cup\mathcal P[-1]\)。再作 \(\mathbb S\) 即落在 [Coelho Simões–Pauksztello–Ploog，Theorem 4.1](https://arxiv.org/pdf/2004.00604) 采用的基本域，故投影为 SMS。又 \(\pi\mathbb S\cong\pi[-1]\)，所以原系统本身是 SMS。由心的 Grothendieck 群有
\[
                         |\mathcal U|+|\mathcal P|=|Q_0|.                   \tag{5}
\]
故检验有限正交系统时，(2) 中**只在模这一层**检验非零性已经足够，另一层不必额外逐个检验。

## 3. 成员必须 exceptional，反向可由一个真诚的 semibrick 构造

### 必要性

在上一节的心中，每个单对象都有投射盖，因为有界有限长度心等价于某个有限维代数的模范畴，见 [Koenig–Yang，Corollary 6.2](https://arxiv.org/pdf/1203.5657)。所以具有给定单顶的对象的长度有统一上界。

\(\mathcal U\) 内的 \(\operatorname{Ext}^1_H\) 箭图没有有向圈，\(\mathcal P\) 内亦同。否则沿圈取任意长的有向路 \(E_1\to E_2\to\cdots\to E_n\)，其中一支箭表示相应的一次扩张非零。由后往前作扩张。若已经得到以 \(E_{i+1}\) 为单顶的滤过对象 \(Y\)，则可以沿 \(Y\to E_{i+1}\) 提升一条非零扩张
\[
        \operatorname{Ext}^1_H(E_i,Y)\twoheadrightarrow
                           \operatorname{Ext}^1_H(E_i,E_{i+1}),
\]
因为 \(H\) 遗传。这些扩张均在同一层计算，\(\mathcal U\) 的情形把整个短正合列平移一。所得三角在心中给出短正合列。新对象的单顶为 \(E_i\) 或 \(E_i[1]\)，因为旧对象到其单顶的映射在连结映射下非零。如此得到单顶固定而长度任意大的对象，矛盾。特别地无自圈，故每个成员的提升都是 exceptional。条件 (1) 随即由遗传代数的 Euler 公式得到。

### 一个充分条件

设 \(X\) 属于一个有限 semibrick \(\mathcal U\)，满足下列条件。

* 它的直和 \(U\) 是真诚模，即每个顶点都在其支撑中。
* 成员间的 \(\operatorname{Ext}^1_H\) 箭图无有向圈，包括无自圈。

则 \(\pi X\) 能出现。事实上，排序后 \(\mathcal U\) 成为 exceptional 序列。令
\[
 \mathcal L=\{L\in\mathrm{mod}\,H:
                   \operatorname{Hom}_H(L,U)=\operatorname{Ext}^1_H(L,U)=0\}.
\]
在导出范畴中左正交于 \(\mathcal U\) 的所有移位的子范畴记为 \(\mathcal D_0\)。由遗传性，每个有界复形同构于其上同调的移位之和，故 \(\mathcal D_0\) 正好由 \(\mathcal L\) 的移位及直和组成。特别地 \(\mathcal L\) 对核、余核和扩张封闭，这也可由在 \(\mathcal D_0\) 内取锥看出。

这里说明 \(\mathcal L\) 只有有限多个单对象。按上述排序从后往前逐个对 \(E\in\mathcal U\) 作
\[
       Z'\longrightarrow Z\longrightarrow
                   \bigoplus_j D\operatorname{Hom}_{\mathcal D}(Z,E[j])
                                        \otimes_k E[j]\longrightarrow Z'[1].
\]
由于 \(E\) exceptional，\(Z'\) 左正交于 \(E\) 的所有移位。排序时取后项到前项的所有移位 Hom 为零，故每一步都保持已经得到的正交性。最后给出 \(Z_0\to Z\)，其中 \(Z_0\in\mathcal D_0\)，锥在 \(\operatorname{thick}(\mathcal U)\) 中。它给出包含 \(\mathcal D_0\to\mathcal D\) 的右伴随，因为任意 \(Y\in\mathcal D_0\) 到该锥的所有移位的映射为零。伴随为三角函子，故 \(\mathcal D_0\) 由有限个普通投射生成元的像厚生成。取这些像的各个上同调在 \(\mathcal L\) 中的组成因子，合起来只有有限多项。它们已包含 \(\mathcal L\) 的全部单对象，因为由这些组成因子构成的 Serre 子范畴对取锥后各次上同调及直和项封闭。

记这些单对象为 \(\mathcal P\)。由真诚性，\(\mathcal L\) 不含非零的 \(H\)-投射模。由上面的正交性及厚生成，\(\mathcal U\cup\mathcal P[-1]\) 是 simple-minded collection。具体地，从 \(\mathcal P\) 到 \(\mathcal U\) 的所有次数 Hom 均为零，反向移位后所需的零次及负次 Hom 自动消失。每个 \(\mathcal L\) 的对象都由其单对象扩张得到，而每个 \(Z\) 都有上段的三角。由第 2 节末的基本域变换及投影定理，所得 SMS 包含 \(\pi X\)。

## 4. 任意 exceptional 对象都能出现

允许对单个候选先作导出平移或 \(\tau\) 的整数次幂。作完后若有包含它的 SMS，把整个系统移回来即可。只须对一个连通 \(Q\) 处理不可分解模 \(X\)。记 \(I=\operatorname{supp}X\)。

若在 \(Q\) 中将 \(I\) 收为一点并删去 \(I\) 的内部箭后仍无有向圈，则对 \(X\) 添加所有支撑外的普通单模，就满足第 3 节的两个条件。它们 Hom 双向正交，支撑全。由 Euler 公式，从 \(X\) 到外部单模的一次扩张恰由支撑到该点的箭贡献，反向同理。这一观察涵盖下列情形。

* \(I\) 为全体顶点。
* 底图为树，因 \(I\) 连通。若 \(Q\) 只有源和汇而没有长二路，同样成立，因为圈若经过外部顶点，就给出通过该点的长二路。
* \(X\) 为不可分解投射模，它的支撑对后继封闭。对 transjective 对象，先平移并取 \(\tau\) 的幂即可达到这种情形。

若 \(Q\) 为 wild，任一正则分支中除有限多个对象外都是真诚模。见 [Jaworska–Malicki–Skowroński，Proposition 3.4](https://repozytorium.umk.pl/server/api/core/bitstreams/f6a299f1-73a1-4ae0-9f21-1bb2d059faa5/content)，其中取 wild hereditary 代数本身作为 wild concealed 代数，即取正则投射生成元作倾斜模。正则分支为 \(\mathbb ZA_\infty\)，所以可取 \(X\) 的某个 \(\tau\)-平移为真诚模。这处理了所有 wild 情形。

余下只须看 Euclidean 型中底图为单圈的情形。两点 Kronecker 的情况已由没有长二路包含。设圈上至少有三个点，选一个环绕方向，将沿此方向的箭称为正向，其余箭称为反向。两类都非空。\(I\) 若为真子集，则为一个区间。该区间上 \(X\) 各点一维、内部各箭非零，因为限制在型 \(A\) 的路径上。若收缩后出现有向圈，反转所选环绕方向后可设这个圈全部正向。

沿环绕方向，按所有正向箭将顶点划分为 \(p\) 段 \(D_1,\ldots,D_p\)，一段从一支正向箭的靶开始，到下一支正向箭的源结束，段内全为反向箭。用 \(d_j\) 表示第 \(j\) 段的示性向量。因区间两头的边界箭均正向，\(X\) 的维数向量为连续 \(l\) 段的和，\(1\le l<p\)。设 \(\Phi\) 为导出平移 \(\tau\) 在 Grothendieck 群上的作用。则
\[
                           \Phi d_j=d_{j+1}.
\]
事实上若 \(a\to a+1\) 为从第 \(j\) 段到下一段的正向箭，对任意 \(z\) 有
\[
            \langle d_j,z\rangle=z_a-z_{a+1}
                                      =-\langle z,d_{j+1}\rangle ,
\]
由 Serre 对偶和 Euler 型非退化性即得。各次正向平移仍是模，因为所得向量始终非零且非负，投射模的导出 \(\tau\) 像却是内射模的负一次移位。现在选平移，使被省略的 \(p-l\) 段中包含有反向箭的一段。这样的段存在，因为 \(Q\) 无有向圈。此时收缩支撑后，剩余圈同时有两种方向，故无有向圈。由开头的构造即得结论。

因此 (1) 给出所求的逐点充要条件。这一步使用了整个系统可随平移一起移动，不要求原 \(X\) 所在的特定一层已经有真诚的补全。

## 5. 在分支上如何使用 (1)

正则分支可以直接在 \(\mathrm{mod}\,H\) 中计算。正则模在 \(\tau^{\pm1}\) 下仍是模，\(G\) 在这些分支之间每次平移两层，故单个正则分支投影后保留其平移箭图。概括地说，投影保持 AR 三角。可把到终项的映射按轨道次数分解，非收缩的每个分量均非收缩，故逐项经中项分解。连接态射在轨道 Hom 的原分量上仍非零。独立于此，exceptional 性在导出自等价下不变，因此可任取提升来算。

**Euclidean 情形。** 正则部分是标准管的直和。秩 \(r\) 的管中，长为 \(l\) 的不可分解单列对象由相邻的 \(l\) 个准单模组成。若 \(l<r\)，端环为 \(k\)，到自身 \(\tau\) 像的 Hom 为零。若 \(l\ge r\)，则到 \(\tau\) 像有非零映射，可取长 \(l-r+1\) 的商映到底部相应的子模。由 AR 对偶，后者有自扩张。故某一个成员能达到的准长度恰为 \(1,\ldots,r-1\)。这里是单点的可达范围，同时取多项还须满足[两管合计的界](稳定AR猜想-稳定管与ZA无穷分支上的有限weak-SMS.md)。关于 Euclidean 型的正则范畴和 exceptional 模，参见[Proof of the tree module property for exceptional representations of tame quivers，第 1 节](https://arxiv.org/pdf/2001.00016)。

**Wild 情形。** 取一个正则分支 \(\mathbb ZA_\infty\)，写 \(P_i=\tau^{-i}P_0\) 为准单模，沿用 \(X[i,j]\) 的坐标。令
\[
          c_a=\dim_k\operatorname{Hom}_H(P_0,\tau^aP_0)-[a=0]\qquad(a\in\mathbb Z).
\]
这些数非负。则有逐分支判据
\[
     \boxed{\quad \pi X[i,i+l-1]\text{ 可出现}
                     \quad\Longleftrightarrow\quad
                  c_a=0\quad(1-l\le a\le l).\quad}                         \tag{6}
\]
特别地，只要一个准长度不可用，所有更长的也不可用。分支可用当且仅当 \(c_0=c_1=0\)。

事实上在遗传模范畴的正则网格中，固定第二变量 \(Y\)，始于 \(X\) 的网格在普通 Hom 上只有 \([X=Y]\) 一个缺项。将[稳定网格公式第 1 节](稳定AR猜想-稳定管与ZA无穷分支上的有限weak-SMS.md) 的两个方向求和应用于普通 Hom，便有
\[
 \dim_k\operatorname{Hom}_H(X[i,j],X[u,v])
          =[i\le u\le j\le v]+\sum_{p=i}^{j}\sum_{q=u}^v c_{p-q}.
\]
这里没有把一般 wild 分支当成标准分支。令第二个模分别为第一个模及其 \(\tau\) 像，第一项分别为一和零。上式以及导出 Serre 对偶表明端环一维并且自扩张消失，恰好要求 (6) 所给的整个区间为零。

**准长度的统一界。** 连通 wild 的情形，置 \(n=|Q_0|\)，可用准长度至多 \(n-2\)。这是正则 partial tilting 模的已知界，可参看 [On the Perpendicular Category of a Partial Tilting Module](https://doi.org/10.1016/0021-8693(91)90126-S)。这里从 (6) 给一个直接验证。因此每条分支的判定只需有限多个口部 Hom。

设 \(n\ge3\)，并假设准长度 \(n-1\) 可用。记 \(p_i=\dim P_i\)，取 \(0\le i<n\)。由 (6) 有 \(c_a=0\) 对 \(2-n\le a\le n-1\) 成立。在矩阵 \((\langle p_i,p_j\rangle)_{i,j}\) 中，除了右上角外，所有条目均为
\[
                          [i=j]-[j=i-1],
\]
因为 \(\operatorname{Ext}^1(P_i,P_j)\cong D\operatorname{Hom}(P_j,P_{i-1})\)。特别地 \(\operatorname{Ext}^1(P_{n-1},P_0)=0\)。

这还迫使 \(\operatorname{Hom}(P_0,P_{n-1})=0\)。先回忆一个初等事实。若 \(X,Y\) 不可分解且 \(\operatorname{Ext}^1(Y,X)=0\)，则从 \(X\) 到 \(Y\) 的非零映射必为单射或满射。记其核为 \(K\)，像为 \(L\)。由遗传性，扩张 \(0\to K\to X\to L\to0\) 可沿 \(L\hookrightarrow Y\) 提升为 \(0\to K\to E\to Y\to0\)。于是 \(0\to X\to E\oplus L\to Y\to0\) 分裂。由 Krull–Schmidt，非零的 \(L\) 与 \(X,Y\) 之一同构，结论成立。若 \(P_0\to P_{n-1}\) 为单射，反复作用左正合的 \(\tau^{n-1}\)，得到一个无穷严格下降的子模链。若为满射，反复作用右正合的 \(\tau^{1-n}\)，得到维数无穷严格下降的商链。这里在正则模上用 \(\tau=D\operatorname{Ext}^1_H(-,H)\) 及其逆，且同一 \(\tau\)-轨道无重复。两者都不可能。

故该矩阵右上角为 \(-a\)，其中 \(a\ge0\)，行列式为 \(1-a\)。另一方面它是维数向量列矩阵的行列式的平方，因为路径代数的 Euler 矩阵行列式为一。若 \(a=1\)，这个矩阵的核由全一向量生成，所以 \(p_0,\ldots,p_{n-1}\) 的线性相关迫使 \(\sum_i p_i=0\)，矛盾。若 \(a=0\)，这些向量是一组基，Euler 二次型就是正定的 \(A_n\) 型，与 wild 矛盾。

若 \(n=2\)，则有 \(r\ge3\) 支平行箭。假定有正则 exceptional 模，维数向量为 \((u_0,u_1)\)。定义 \(u_{i+2}=r u_{i+1}-u_i\)。由 Coxeter 变换，\((u_{2j},u_{2j+1})\) 给出其 \(\tau^{-j}\) 平移的维数向量（箭从第一点出发），故整个数列为正整数，因为有零坐标的不可分解模只能为单模，在此非正则。取最小的 \(u_i\)，得 \(1\le u_{i+1}/u_i\le r-1\)。于是沿递推不变的二次型 \(u_i^2+u_{i+1}^2-r u_i u_{i+1}\) 为负，违反 (1)。

**同一 wild 例子中有可用与不可用的 \(\mathbb ZA_\infty\)。** 取
\[
                           1\rightrightarrows 2\rightrightarrows 3 .
\]
这是 wild 遗传箭图。中间的单模 \(S_2\) 是正则 exceptional 模。为直接验证正则性，取列向量及
\[
                 \Phi=\begin{pmatrix}3&6&-4\\2&3&-2\\0&2&-1\end{pmatrix}.
\]
这是 \(-E^{-1}E^{\mathsf t}\)，其中 \(E\) 为 Euler 矩阵。它将 \((0,1,0)^{\mathsf t}\) 送到 \((6,3,2)^{\mathsf t}\)。若 \(x\ge y\ge z>0\)，则 \(\Phi(x,y,z)^{\mathsf t}\) 仍有这一性质。逆矩阵由交换第一、三坐标共轭得到，故两向的平移均留在模层。这就排除了到达投射或内射模的可能。由上面的界，其中间单模所在分支只有准单模可用。

另一方面取 \(V_\lambda\) 的维数向量为 \((1,1,0)\)，第一对箭为 \((1,\lambda)\)。它们是两两不同构的砖，Euler 型为零，所以有自扩张且不是 transjective。它们又是准单模。若准长度至少二，因模维数在正则网格上可加，必由两个一维正则模的维数向量相加得到。但一维正则模只有 \(S_2\)。这些准单模处在不同的分支，因为同一分支的口部只有一个 \(\tau\)-轨道，而 \((1,1,0)^{\mathsf t}\) 不被 \(\Phi\) 的非零次幂固定。事实上特征值为 \(-1,3\pm2\sqrt2\)，此向量不在 \(-1\) 的特征空间中。因此这里有无穷多条同形却完全不可用的分支。

## 6. 从平凡扩张到根基立方为零的自入射代数

**平凡扩张。** 记 \(T(H)=H\ltimes DH\)，\(H\) 在次数零，\(DH\) 在次数一。由 [Keller，Sections 4、9.7](https://webusers.imj-prg.fr/~bernhard.keller/publ/triaorbit.pdf)，有
\[
            \underline{\mathrm{mod}}\,T(H)\simeq \mathcal D/\langle G\rangle .
\]
这里 \(H\) 遗传，\(G=\tau[2]\) 满足三角轨道范畴的条件。第 9.7 节还给出每个普通 \(T(H)\)-模可分次，及 \(\mathcal D\) 与整数分次稳定范畴的等价。\(H\)-模对应于集中在零次的模，复形平移 \([-1]\) 对应合冲。因此第 1 至 5 节同时适用于 \(T(H)\)。特别是第 5 节的三点例子给出真正的有限维自入射代数上的 wild 分支对照，wild 性也由其遗传商 \(H\) 得到。

**全部系统的参数。** 有限 weak SMS 与第 3 节所用的真诚、一次扩张箭图无圈的有限 semibrick \(\mathcal U\) 双射。给定这样的 \(\mathcal U\)，取左正交范畴 \(\mathcal L\) 的单对象 \(\mathcal P\)，所得系统为
\[
                         \mathcal U\ \cup\ \Omega_{T(H)}\mathcal P .         \tag{7}
\]
须说明它已给出全部系统。由 (2) 对普通投射模检测，因 \(P\) 非投射且 \(H\) 遗传，到投射模的映射必为零，故 \(U\) 真诚。第 3 节给出无圈性。由 (3) 有 \(\mathcal P\subseteq\mathcal L\)，每个非零 \(L\in\mathcal L\) 都有从 \(\mathcal P\) 某一项来的非零映射。若 \(\mathcal P\) 的一项有非零的 \(\mathcal L\)-子对象，对这个子对象用上述检测，复合到该项后由正交性必为同构。因此各项都是 \(\mathcal L\) 的单对象。再对任一单对象检测，得没有遗漏。

**扭平凡扩张。** 设 \(\theta\) 是 \(H\) 的自同构，\(\Gamma=H\ltimes(DH)_\theta\)，右下标表示扭右作用。则全部有限 weak SMS 恰由上述参数中还满足 \(\theta\mathcal U=\mathcal U\) 的部分给出，公式改为
\[
                             \mathcal U\ \cup\ \Omega_\Gamma\mathcal P.      \tag{8}
\]
它们仍是 SMS，仍有 \(|Q_0|\) 项。这里 \(\theta\) 对模的作用是扭曲，改变为逆扭曲不影响集合稳定的条件。

具体理由如下。到 \(T(H)\) 的扩张 \(\widetilde\theta\) 定义为 \(h\mapsto\theta h,\ f\mapsto f\circ\theta^{-1}\)。在分次代数和分次右模上分别取
\[
              a*b=a\,\widetilde\theta^{\,|a|}(b),\qquad
              m*b=m\,\widetilde\theta^{\,|m|}(b).
\]
所得正是上述 \(\Gamma\) 和从 \(T(H)\) 到 \(\Gamma\) 的分次正合等价 \(E\)。其逆用反扭曲。等价保持每一层的向量空间，保持分次投射模，并与分次合冲交换。它在集中于零次的 \(H\)-模上不改作用。它与内分次平移的交换差一次 \(\widetilde\theta\) 扭曲，直接将 \(|m|\) 加一即得。

设先给出 \(\Gamma\) 的有限 weak SMS。每项可作整数分次提升，理由是[开轨道论证](稳定AR猜想-有限weak-SMS与socle变形.md) 使它在全部次数缩放下保持同构，取单位根和广义特征空间即可。这些提升的全部整数平移在分次稳定范畴中构成正交砖集并弱生成。事实上普通稳定 Hom 为各个次数差上的分次稳定 Hom 的直和，且分次对象忘分次后投射则本来分次投射。经 \(E^{-1}\) 得到 \(T(H)\) 上的分次正交砖集 \(\mathcal O\)，仍弱生成。由 [Jin，Definition 5.1 和 Theorem 5.3](https://arxiv.org/pdf/1812.03737)，\(\mathcal O\) 被分次 Serre 函子复合悬移保持。这里允许无穷集合。因 \(T(H)\) 的对称化迹集中在次数一，这个复合就是内分次的一步平移或其逆。因此 \(\mathcal O\) 对全部平移封闭，再同原来在 \(\Gamma\) 上的平移比较，它也被 \(\widetilde\theta\) 保持。

在 \(\mathcal O\) 中每条内分次轨道取最低非零次数为零的代表。代表数与原系统项数相同，因为 \(E\) 保持支撑。同一普通不可分解模的任意两个分次提升只差一个内分次平移，这由同构与其逆的齐次分量及端环局部性给出。这里还用到整数分次不可分解模忘分次后仍不可分解。其零次端环局部，所有非零次数分量与零次端环的根基之和为幂零理想。事实上齐次自态射的非零次分量各自幂零，长的齐次乘积如在某一齐次向量上非零，所经次数在固定有限集合内，必反复回到同一次数，连续两次返回间的乘积属于零次端环的根基。取足够多次返回即为零。由此可知普通端环局部。

忘掉分次后，由 Hom 的分解及全部普通 \(T(H)\)-模可分次，所得为有限 weak SMS，因而由前文是 (7) 的形式。其 \(\widetilde\theta\)-稳定性给出 \(\theta\mathcal U=\mathcal U\)，也保持 \(\mathcal P\)。将 (7) 的分次提升及其全部平移经 \(E\) 送回，就是 (8) 的全部平移。反过来，由满足扭曲稳定的 (7) 出发，分次提升的全部平移仍扩张生成分次稳定范畴。可按[截断多项式扩张记录第 6 节](稳定AR猜想-截断多项式扩张的有限weak-SMS与分支.md) 对齐次基作极小逼近并用忘分次后的终止性。经 \(E\) 后，因扭曲稳定而得到 (8) 的全部平移。它们在分次范畴扩张生成，故忘分次后至少生成全部普通单模，进而生成稳定范畴。由 Hom 的分解同时得到正交性。这个证明不要求普通的 \(\Gamma\)-模都可分次。

**根基立方为零的情形。** 设 \(A\) 连通基本自入射，\(J^3=0\ne J^2\)。每个不可分解投射均为三层，否则一个二层投射的根基就是单 socle，沿 Nakayama 轨道传播，给出只有一支出箭和一支入箭的孤立圈，与连通性及 \(J^2\ne0\) 矛盾。故 \(\operatorname{soc}A=J^2\)。取由顶点幂等元张成的半单截面，及 \(J^2\) 在 \(J\) 中的双模补空间，得 \(A=A_0\oplus A_1\oplus A_2\)。在每个不可分解投射的单 socle 上取非零值、在低次上取零，得到齐次 Frobenius 泛函。

取模二的分次覆盖 \(\Gamma\)，顶点写成 \(i^+,i^-\)，奇次箭改变正负标记。记 \(\sigma\) 为交换两层的平移。只保留 \(i^+\to j^-\) 的箭得分离箭图 \(Q\)，它的路径代数 \(H\) 与反向跨层的箭和全部 socle 所成的双模 \(I\) 给出
\[
               \Gamma=H\oplus I,\qquad I^2=0,\qquad
               I\cong(DH)_\theta .
\]
这里的反向跨层指从负层到正层。两对角上的次数二部分用上述泛函之和 \(\lambda\)。它使 \(H,I\) 完美配对。由 \(\lambda(ab)=\lambda(b\mu(a))\) 定义 \(\mu\)，则 \(\mu\) 保持层和 \(H\)，且 \(i\mapsto(h\mapsto\lambda(hi))\) 给出所需同构，\(\theta=\mu^{-1}|_H\)。这复述了[主记录第 20 节](../稳定AR猜想-研究记录-2026-11-21.md) 的双覆盖。

每个不可分解非投射 \(A\)-模 \(M\) 都被 \(J^2\) 消去。取各顶点的顶层补空间为正层、根基为负层，得到提升 \(\widehat M\)。另一个提升为 \(\sigma\widehat M\)。反之，\(\Gamma\) 上每个无投射项的不可分解模都来自这两种提升。事实上根平方为零的模按正、负层的顶及各自生成的根基分为两份，故不可分解时顶只能在一层。忘掉分次后的分解也能按顶和根基恢复为分次分解。两种提升的顶所在层不同，所以互不同构。普通单模的两个提升就是 \(S_i^+,S_i^-\)。

对模二分次，稳定 Hom 仍按次数差分解。故 \(A\) 上的有限 weak SMS 与 \(\sigma\)-稳定的 \(\Gamma\) 上的有限 weak SMS 双射。向上取全部提升，向下每对取一次并忘掉分次。弱生成在两方向成立是因为每个不可分解非投射模都有提升，且检测可以用两种分次平移。由 (8) 知上层系统是 SMS。把滤过忘分次便得下层也为 SMS。上层项数为 \(|Q_0|=2\ell(A)\)，所以原系统恰有 \(\ell(A)\) 项。若 \(J^2=0\)，不可分解非投射模只有单模，结论直接成立。半单块没有稳定对象，多块分开处理。

**实际使用。** 在分离箭图上选择第 3 节的真诚 semibrick，检查 \(\theta\mathcal U=\mathcal U\)。由 (8) 求得系统，再检查 \(\sigma\) 是否保持整个系统。两项检查都通过才可投影到 \(A\)。例如对于一个给定的非单不可分解 \(A\)-模 \(M\)，其正层提升 \(\widehat M\) 作为 \(H\)-模必须通过 (1)。进一步，\(M\) 能出现当且仅当 \(\widehat M\) 能作为某个通过上述两项检查的 \(\mathcal U\) 的成员。因为集中在扭平凡扩张的零次的 \(H\)-模，在基本域中恰是 (8) 的第一部分。这里没有从单个 exceptional 模的可补全性直接推出补全可以等变。
