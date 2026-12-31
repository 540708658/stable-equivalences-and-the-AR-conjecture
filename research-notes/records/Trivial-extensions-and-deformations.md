# 稳定 Auslander–Reiten 猜想研究记录（节选）

沿用源文件的章节编号。其他节号仍指原长稿。

## 14. 遗传代数的平凡扩张与多折平凡扩张

设 \(Q\) 是有限无圈箭图，\(H=kQ\)。若有限维代数 \(B\) 普通稳定等价于 \(T(H)=H\ltimes DH\)，则 \(s(B)=|Q_0|\)。事实上，\(\underline{\mathrm{mod}}\,T(H)\) 中每个 simple-minded system 都有 \(|Q_0|\) 项。在自入射代数的稳定范畴中，以下用 simple-minded system 表示通过扩张生成该范畴的一组两两正交稳定砖；Koenig–Liu 的 Theorem 3.2 和 Corollary 2.8 保证普通稳定等价下的非投射简单模像具有这个性质。[Koenig–Liu](https://arxiv.org/pdf/1009.1427)

写 \(\Sigma\) 为 \(D^b(H)\) 的悬移，\(\mathbb S\) 为其 Serre 函子。Keller 的 §9.7 将 \(D^b(H)/\langle\Sigma\mathbb S\rangle\) 的三角包给成 \(\underline{\mathrm{mod}}\,T(H)\)。这里轨道范畴本身就是三角的，因为 \(H\) 遗传，故得到负一次 cluster category \(\mathcal C_{-1}(H)\)。Coelho Simões–Pauksztello–Ploog 的 Theorem 4.1 适用于任意有限无圈 \(Q\) 及 \(w=1\)。它将这里的每个 simple-minded system 提升为 \(D^b(H)\) 中一组 simple-minded collection。后一组是一个有界有限长度心的全体简单对象，故其基数是 \(\operatorname{rank}K_0(D^b(H))=|Q_0|\)。不需要将原来的普通稳定等价认作三角等价。[Keller，§§4、9.7](https://webusers.imj-prg.fr/~bernhard.keller/publ/triaorbit.pdf)；[Coelho Simões–Pauksztello–Ploog，Theorem 4.1](https://doi.org/10.1112/S0010437X21007648)

设 \(Q\) 连通且至少有一支箭，\(T_m(H)=\widehat H/\langle\nu_{\widehat H}^m\rangle\)。若 \(B\) 普通稳定等价于 \(T_m(H)\)，则 \(s(B)=m|Q_0|\)。每个不可分解投射模的长度至少为三，故 \(T_m(H)\) 无 node。Xi–Zhang 的 Lemma 3.2 说明另一端也自入射，因为一端非投射内射模及例外 node 的集合均空。Corollary 3.6 对投射覆盖序列给出稳定等价在对象同构类上保持 \(\Omega\)。结合稳定 Serre 对偶可知，它在对象同构类上也保持 Nakayama 函子。因此简单模像组成的系统被层平移置换。[Xi–Zhang](https://www.wemath.cn/~ccxi/Papers/Articles/xz3online.pdf)

由 repetitive algebra 到这两个轨道代数的下推均稠密，且不可分解对象按覆盖群轨道对应。有限支撑保证非零层平移在无限覆盖上不能固定不可分解模，故阶 \(m\) 的层平移在 \(T_m(H)\) 的不可分解模上自由。从简单像的每条轨道取一个代表，下推到 \(T(H)\)。覆盖 Hom 分解也适用于稳定 Hom，因为投射模可提升，经投射分解的映射可按覆盖次数分解。于是下推的代表构成正交稳定砖组。每个下层简单模都有上层简单模提升，故下推上层的扩张生成式即知下层也被这组对象扩张生成。由 \(m=1\) 的结论，下层有 \(|Q_0|\) 项，上层则有 \(m|Q_0|\) 项。[Skowroński–Yamagata，Theorems 1.1–1.2](https://doi.org/10.4064/cm141-1-9)

## 15. 对称代数上的条件 \((*)\)

沿用项目手稿的路径约定。\((*)\) 指存在绑定箭图表示，使每支箭 \(a\) 至多有一支后继 \(b\) 满足 \(ab\notin\operatorname{soc}A\)，至多有一支前驱 \(d\) 满足 \(da\notin\operatorname{soc}A\)。不限制顶点的入度、出度。

若 \(\operatorname{char}k\ne2\) 且 \(A\) 对称，则满足 \((*)\) 的基本代数有 special multiserial 表示。先考虑连通且 \(J^2\ne0\) 的块，此时 \(S=\operatorname{soc}A\subseteq J^2\)；根平方零的对称块直接处理。取对称化迹 \(t\)。若 \(ab\notin S\)，则可将其延长成非零迹闭路 \(abq\)，其中 \(q\) 长度为正（先右乘一箭使乘积非零，再用迹配对）。该词的循环旋转也具有非零迹，故所有相邻的两箭乘积均在 \(S\) 外。由后继唯一性，箭的后继图由互不相交的有向环与孤立箭组成。对环上一箭 \(b\)，在本环全部非零迹词中取最长者并旋转至以 \(b\) 开始，删去 \(b\) 后正规化得反向路径 \(y_b\)。于是 \(y_b\in J^2,\ t(y_b d)=\delta_{bd}\) 对全部箭 \(d\) 成立，并且 \(y_bJ^2=J^2y_b=0\)。最后的消失来自最大长度：若更长乘积非零，可乘至非零迹词，该词仍只能沿原环。这也说明 \(Jy_b+y_bJ\subseteq S\)。

对箭 \(a\) 作替换 \(a'=a-\epsilon_a\sum_b t(ab)y_b\)，其中 \(b\) 遍历环上的箭，\(\epsilon_a=1/2\) 若 \(a\) 在环上，其余取 \(1\)。二次积模 \(S\) 不变；因 \(y_by_d=0\)，只要 \(a,d\) 至少一支在环上，便有 \(t(a'd')=0\)。因此这类原来落在 \(S\) 中的乘积现在严格为零，所用事实是 \(e_iSe_i\) 一维且 \(t\) 在其上非零，\(e_iSe_j=0\) 对 \(i\ne j\) 成立。孤立箭的配对非退化：相应核向量 \(v\) 与一切箭正交，且 \(vJ^2=0\)，故 \(t(vJ)=0\)，从而 \(v\in S\subseteq J^2\)，与其非零箭类矛盾。对相反端点的空间取对偶基，同顶点的环空间取正交基，即得每支箭至多有一个严格非零的前驱和后继。

由 Green–Schroll 的 Theorem 4.1，所得不可分解且 \(J^2\ne0\) 的块是 Brauer configuration algebra。任意特征下，每个这样的代数都具有零次半单的正分次：若特殊循环长 \(l_C\)、重数 \(\mu_C\)，取所有 \(l_C\mu_C\) 的公倍数 \(D\)，将该循环上的箭赋次数 \(D/(l_C\mu_C)\)。因此任意两个 Brauer configuration algebras 之间的 Morita 型稳定等价保持简单模数（去掉半单直因子）。特征不等于二时也适用于两端均对称且满足 \((*)\) 的情形。这个推论用到第 13 节的独立正分次判据。[Green–Schroll，§4](https://arxiv.org/pdf/1509.00215)

## 18. 典范代数的平凡扩张

设 \(C\) 是有限维代数，\(D^b(C)\simeq D^b(\operatorname{coh}\mathbb X)\)，其中 \(\mathbb X\) 是 Geigle–Lenzing 加权射影直线。若 \(B\) 普通稳定等价于 \(T(C)\)，则
\[
s(B)=s(T(C))=\operatorname{rank}K_0(C)=2+\sum_i(p_i-1).
\]
这里 \(p_i\) 是权重，允许 wild 权型。以下论证从任一 simple-minded system 出发。第 14 节所引 Coelho Simões–Pauksztello–Ploog 的 Theorem 4.1 原文讨论有限无圈箭图；下面另外论证加权射影直线情形。[Geigle–Lenzing](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/geiglenz.pdf)

记 \(\mathcal H=\operatorname{coh}\mathbb X,\ \mathcal D=D^b(\mathcal H)\)。\(\mathcal H\) 遗传，\(\tau\) 在 \(\mathcal H\) 上是正合自等价，\(\mathcal D\) 的 Serre 函子为 \(\tau[1]\)。置 \(F=\tau[2]\)。每个不可分解轨道有唯一的层数代表在 \(\mathcal H\cup\mathcal H[1]\)。Keller 的三角轨道判据适用：每个轨道在给定层最多出现一次，且两层代表已覆盖所有轨道。故 \(\mathcal D/\langle F\rangle\simeq\underline{\mathrm{mod}}\,T(C)\)。记投影为 \(\pi\)。[Keller，§§4、9.7](https://webusers.imj-prg.fr/~bernhard.keller/publ/triaorbit.pdf)

在这两层取给定系统的代表集 \(\mathcal R\)。其次数零的 End 及正交性来自轨道 Hom 直和。负次 Hom 唯一可能额外出现的是 \(U\to V[1][-1]=V\)，其中 \(U,V[1]\in\mathcal R\)。Serre 对偶将其对偶写作 \(\operatorname{Hom}_{\mathcal D}(V[1],FU)\)，后者是反向轨道 Hom 的一项，因轨道不同而为零。故 \(\mathcal R\) 为 pre-simple-minded collection。

所有 \(F^j\mathcal R\) 合成一个正交砖组 \(\mathcal O\)，并在 \(\mathcal D\) 中扩张生成。为此，对 \(\pi X\) 的系统滤过长度归纳。长度非零时取一个到系统中某项的非零映射，再从中取一个非零齐次分量 \(f:X\to F^jR\)。其在轨道范畴的像仍非零，故 \(\pi(\operatorname{cone}(f)[-1])\) 的滤过长度严格下降。长度零由轨道 Hom 分解可知 \(X=0\)。这给出归纳，而不要求预先选的整条滤过能提升。由正交砖组的逼近定理，\(\operatorname{Filt}(\mathcal R)\) 在 \(\mathcal D\) 函子有限；也可对每个待逼近对象取含 \(\mathcal R\) 及其有限滤过所有因子的有限子集，再应用该定理。[Dugas，Lemmas 2.6–2.7、Theorem 3.3](https://arxiv.org/pdf/1207.7338)；[Coelho Simões–Pauksztello–Ploog，Lemma 3.3](https://arxiv.org/pdf/2004.00604)

由有界性及遗传性，Jin 的 (R2) 对 \(\operatorname{Filt}(\mathcal R)\) 成立，因为其中所有对象的标准上同调都落在同样的两层；(R1) 来自函子有限性。Jin 的 Theorem 3.1 将 \(\mathcal D/\operatorname{thick}(\mathcal R)\) 给成
\[
\mathcal Z=\mathcal R[\ge0]^\perp\cap{}^\perp\mathcal R[\le0].
\]
若 \(0\ne M[d]\in\mathcal Z\) 不可分解，取 \(M\in\mathcal H\)。当 \(d\le0\) 时，第二个正交条件蕴含 \(\operatorname{Hom}_{\mathcal D}(M,\mathcal R)=0\)。从 \(M\) 到 \(F^j\mathcal R\) 的 Hom 只可能在 \(j=0\) 出现，故 \(\pi M\) 到系统的所有 Hom 为零。当 \(d\ge1\) 时，第一个正交条件蕴含 \(\operatorname{Hom}_{\mathcal D}(\mathcal R,M[1])=0\)。从 \(F^j\mathcal R\) 到 \(M[1]\) 的 Hom 同样只可能在 \(j=0\) 出现。两种情况均与系统的扩张生成性矛盾。于是 \(\mathcal Z=0\)，\(\mathcal R\) 是完整的 simple-minded collection。其有界有限长度心给出所需 \(K_0\) 秩。[Jin，Theorem 3.1](https://arxiv.org/pdf/1907.05114)

## 19. 用分次覆盖研究较高根基幂

设 \(A=\bigoplus_{i=0}^d A_i\) 是连通非半单的分裂基本对称代数，\(A_0\) 半单，\(d\) 为最高非零次数。所有不可分解投射模的 socle 在同一次数 \(d\)：第 13 节的 Ext 权比较可在 Nakayama 置换为恒等时取 \(h=1\)，而最高次分量必在 socle 中。将任一对称化迹取次数 \(-d\) 的齐次分量，所得迹在每个一维简单 socle 上仍非零，故仍非退化。

将次数模 \(d\)，得到 \(d\) 层覆盖 \(\Gamma\)。令 \(C=\nabla A\) 为 Beilinson 代数，即 \(d\times d\) 的上三角代数，对 \(0\le i\le j<d\)，第 \((i,j)\) 项为 \(A_{j-i}\)。则有普通代数同构 \(\Gamma\cong T(C)\)。事实上，覆盖矩阵中没有跨过层 \(d\) 的部分形成子代数 \(C\)；跨过一次的部分 \(I\) 在 \(j\le i\) 时为 \(A_{d+j-i}\)，包含对角上的 \(A_d\)。两次跨过的乘积必为零，因此 \(I^2=0\)。将上述齐次迹作用在相对矩阵项的乘积上给出 \(I\cong DC\) 的非退化双模配对。矩阵乘法于是正是平凡扩张的乘法。一般分次自入射代数及其 Beilinson 代数的关系见 [Chen](https://doi.org/10.1016/j.jalgebra.2009.05.034)。

如果 \(D^b(C)\) 等价于有限无圈箭图的导出范畴，或等价于某条加权射影直线的导出范畴，则 \(A\) 与任何普通稳定等价代数的非投射简单模数相同。事实上，\(\ell(C)=d\ell(A)\)，由第 14、18 节的证明，\(T(C)\) 的每个系统都恰有 \(d\ell(A)\) 项。第 16 节的有限覆盖计数给出结论。所用条件只在 \(A\) 一端核验。

特别地，连通对称块满足 \(J^3=0\ne J^2\) 时，取半单截面及 \(J^2\) 在 \(J\) 中的双模补空间，给 \(A\) 以 \(0,1,2\) 三层分次。此时 \(\nabla A\) 是两层间仅有 \(A_1\) 箭的遗传代数，故上述论证适用。根平方零的连通非半单对称基本代数是双数代数，可直接计数。对 \(d\ge3\)，\(\nabla A\) 可以有非平凡关系，遗传情形的证明不再自动适用。这给出了适用于较高幂的一项充分条件；从 \(J^n=0\) 本身尚推不出该条件。

## 20. 扭平凡扩张与一端根基立方为零的普通稳定等价

**扭平凡扩张的系统计数。** 设 \(C\) 是分裂基本有限维代数，\(\theta\) 是其任一自同构。记 \(E=C\ltimes(DC)_\theta\)，右下标表示只扭右作用。\(E\) 的每个 simple-minded system 都给出 \(T(C)\) 的一个同基数的 simple-minded system。这里没有对 \(\theta\) 的阶作假设，也没有断言两个无分次代数稳定等价。

为写扭乘公式暂用右模；对左模可取反代数。两种平凡扩张都让 \(C\) 在零次、对偶双模在一次。将 \(\theta\) 在 \(DC\) 上延拓为 \(f\mapsto f\circ\theta^{-1}\)，记所得自同构为 \(\widetilde\theta\)。在 \(T(C)\) 上令 \(u*v=u\widetilde\theta^{\,|u|}(v)\)，所得乘法正是 \(E\) 的乘法。对分次右模取 \(m*v=m\widetilde\theta^{\,|m|}(v)\)，给出两个分次模范畴的正合等价，逆向用 \(\widetilde\theta^{-1}\)。此等价保投射、保各层的向量空间维数，因而保无投射项的不可分解代表的最低支撑层。[Zhang](https://doi.org/10.1112/plms/s3-72.2.281)

由第 16 节，给定 \(E\) 的系统后可作整数分次提升。在分次稳定范畴中取其全部整数平移，得到一组正交砖 \(\mathcal O\)。它们扩张生成全部分次稳定范畴：对分次对象 \(X\)，在忘掉分次后取到某项的非零稳定映射，取任一非零齐次分量，再取其纤维。由 Dugas 的 Lemma 2.6，忘却后的滤过长度下降，且忘却后的稳定恒等态射为零蕴含原分次稳定恒等态射为零。归纳即可。这一步只在给定系统中的模上使用可分次性。[Dugas](https://arxiv.org/pdf/1207.7338)

将 \(\mathcal O\) 经上述等价搬到 \(T(C)\) 的分次稳定范畴，得 \(\mathcal O'\)。这是 Hom 有限、Krull–Schmidt 的三角范畴，Serre 函子为分次 Nakayama 函子复合 \(\Omega\)。因 \(T(C)\) 的标准对称化迹齐次且集中在一次，其分次 Nakayama 函子是一个单位内部平移。Jin 的 Definition 5.1 允许无限的对象集合；其 Theorem 5.3 在 \(d=1\) 时给出 \(\mathbb S[1]\mathcal O'=\mathcal O'\)。故 \(\mathcal O'\) 被通常的一步内部平移保持。这里正是需要 Jin 定理之处：上面的扭等价本身未必与内部平移交换。[Jin，Definition 5.1、Theorem 5.3](https://arxiv.org/pdf/1812.03737)

从 \(\mathcal O'\) 取最低非零层为零的全部代表并忘掉分次。以无投射项的代表计算，每条整数平移轨道恰有一个这样的对象。由于扭等价保支撑，选出的个数等于原系统项数。稳定 Hom 的次数分解说明所得对象为两两正交的稳定砖。每个 \(T(C)\) 的简单模都可集中在零次，从其分次提升的扩张生成式可见下层的系统生成全部简单模，进而扩张生成全部稳定范畴。故计数成立。

**自入射情形。** 若连通基本自入射代数 \(A\) 满足 \(J^3=0\ne J^2\)，则每个不可分解投射模的 Loewy 长度均为三。若某顶点的右投射模的 Loewy 长度为二，则其根基就是单 socle，唯一的出箭通向 Nakayama 置换所配的顶点。沿该置换的整个轨道均有同样的性质；由于这些投射也是相应简单模的内射包络，各该顶点也只有轨道内的一支入箭。连通性便会迫使全块根平方为零。因此本情形 \(\operatorname{soc}A=J^2\)。取上节的三层分次，得到集中于次数二的 Frobenius 泛函，使其在各个简单 socle 上非零。相应 Nakayama 自同构保持次数。

模二的双覆盖分解为 \(H\oplus I\)，其中 \(H\) 是两层间全部向前箭生成的遗传路径代数，\(I\) 为向后箭及全部 socle，\(I^2=0\)。这是 \(H\) 的一个扭平凡扩张。具体地，在两个对角的次数二分量上取上述泛函之和，得到覆盖的 Frobenius 泛函 \(\lambda\)；次数 \(0,1,2\) 的非退化配对及相反矩阵位置给出其非退化性。定义 \(\lambda(ab)=\lambda(b\nu(a))\)，则 \(\nu\) 逐层保持 \(H\)。映射 \(i\mapsto(h\mapsto\lambda(hi))\) 给出 \(I\cong(DH)_{\nu^{-1}|_H}\)，因为 \(\lambda(hi b)=\lambda(\nu^{-1}(b)hi)\)。由扭平凡扩张的计数、以及第 14 节的遗传代数结论，双覆盖上的每个系统有 \(\ell(H)=2\ell(A)\) 项。第 16 节于是给出 \(A\) 上的每个系统有 \(\ell(A)\) 项。连通且根平方为零的自入射基本代数为循环 Nakayama 代数，它的稳定范畴中不可分解对象恰为非投射简单模，且任一扩张生成的正交砖组必须包含全部对象（否则有未被检测的对象）。各块分别计数即可。Tang 的 Theorem 3.7 对一端为 Loewy 长度三的自入射代数且 separated quiver 有多于两个连通分支证明了普通稳定等价计数；这里的证明没有该分支条件。[Tang](https://doi.org/10.1080/00927879608825713)

**任意一端。** 设 \(A,B\) 是代数闭域上的有限维代数，\(\underline{\mathrm{mod}}\,A\simeq\underline{\mathrm{mod}}\,B\)。若 \(J(A)^3=0\)，则 \(s(A)=s(B)\)。事实上，对每个固定 \(n\)，要证明一端 \(J^n=0\) 的计数，只需解决自入射情形的一端 \(J^n=0\)。这个约化本身保留 \(n\)。

取基本代数并消去所有 nodes。写 \(I\) 为 nodes 在左正则模中的迹理想，\(K\) 为其左零化子。\(I\) 左半单且 \(I\subseteq J(A)\)：简单模在左正则模中的像若映入顶后非零，就会在一个不可分解投射项中生成该项，故该简单模为投射，与 node 定义矛盾。因此 \(J(A)I=I^2=0\)，\(A/K\) 半单。无 node 模型 \(A'\) 的根基及其幂由矩阵乘法给出
\[
A'=\begin{pmatrix}A/I&0\\ I&A/K\end{pmatrix},\qquad
J(A')^m=\begin{pmatrix}(J(A)/I)^m&0\\ I J(A)^{m-1}&0\end{pmatrix}\quad(m\ge1).
\]
当 \(J(A)^n=0\) 时，左下角包含于 \(J(A)^n=0\)，故 \(J(A')^n=0\)。取 Frobenius 部分所用的角代数也满足 \(J(eA'e)=eJ(A')e\)，所以同一上界仍成立。Xi–Zhang 的 Lemma 3.12 给出消去 nodes 时的稳定等价及非投射简单模数相等；对两侧无 node 模型去掉半单块，Lemma 5.1(2) 给出 Frobenius 部分的普通稳定等价，并将其非投射简单模数的相等传回两原代数。这正是 Mar90 的自入射约化在固定幂界下的用途。令 \(n=3\)，应用上段便得结论。[Martínez-Villa，Theorem 2.6](https://doi.org/10.1080/00927872.1990.12098256)；[Xi–Zhang，Lemmas 3.12、5.1](https://www.wemath.cn/~ccxi/Papers/Articles/xz3online.pdf)

**高次幂的具体障碍。** 对正分次自入射代数，只要有集中于最高次数 \(d\) 的 Frobenius 泛函，第 19 节的 \(d\) 层矩阵证明同样给出 \(\nabla A\) 的扭平凡扩张，扭由分次 Nakayama 自同构给出。若 \(\nabla A\) 属第 19 节的两类导出类型，上述计数适用于任一普通稳定等价伙伴。

但取三生成元外代数及其路径长度分次，就有 \(J^4=0\)，而 \(\nabla A\) 不属这两类。它的 Cartan 矩阵取一侧约定为三角矩阵，对角为 \(1\)，相邻层为 \(3\)，跨两层也为 \(3\)。故其对称化 Euler 型的矩阵及行列式为
\[
\begin{pmatrix}2&-3&6\\-3&2&-3\\6&-3&2\end{pmatrix},
\qquad \det=8.
\]
有三顶点的无圈箭图若三对顶点间分别有 \(a,b,c\) 支箭，则相应行列式为 \(8-2(a^2+b^2+c^2)-2abc\)，含箭时严格小于 \(8\)；无箭时型为正定，上述矩阵却不定。加权射影直线的对称化 Euler 型有非零根：普通点的简单挠层被 \(\tau\) 固定，且与结构层的 Euler 配对为一。行列式因而为零。导出等价保持整 Euler 型，故排除了两种导出类型。另一方面，这个外代数已由第 17 节的张量论证解决。这里失败的是将所有 \(J^4=0\) 的代数交给同一个遗传覆盖证明。

## 43. 普通组成向量和经投射分解的 Hom 给出一个整可逆矩阵

本节 \(A\) 只需是代数闭域上的基本有限维对称代数，略去半单块。设 \(P_1,\ldots,P_n\) 是不可分解投射模，\(d(X)\in\mathbb Z^n\) 是普通组成向量，\(C_A\) 的第 \(a\) 列为 \(d(P_a)\)。对固定的 SMS \(\mathcal U=\{U_1,\ldots,U_r\}\)，取无投射项代表，记 \(D\) 的第 \(j\) 列为 \(d(U_j)\)。写 \(\mathcal P(X,Y)\) 为经投射模分解的映射空间，\(K_{ij}=\dim_k\mathcal P(U_i,U_j)=\dim_k\operatorname{Hom}_A(U_i,U_j)-\delta_{ij}\)。则整数矩阵
\[
 H=\begin{pmatrix}C_A&D\\D^{\mathsf T}&K\end{pmatrix}
\]
是对称、整可逆的。其逆矩阵的右下块是 \(-C_{\mathcal U}\)，其中 \(C_{\mathcal U}\) 的第 \(j\) 列为 \(e_j+v(\Omega U_j)\)，\(v\) 为第 40 节的最短滤过重数。特别 \(C_{\mathcal U}\) 对称；当 \(C_A\) 非奇异时，有
\[
 C_{\mathcal U}^{-1}=D^{\mathsf T}C_A^{-1}D-K .
\]

为证明这些断言，记 \(p_i(X)=\dim_k\mathcal P(U_i,X)\)，\(w(X)=(d(X),p(X))\)。对称性给出 \(\dim_k\operatorname{Hom}(U_i,P_a)=d_a(U_i)\)，故 \(H\) 的列正是各 \(w(P_a)\) 和 \(w(U_j)\)。\(K\) 对称可由 Frobenius 范数看出：若 \((a_l,b_l)\) 是一对关于对称化迹的对偶基，则 \(\Theta_{XY}(f)=\sum_l a_l f b_l\) 在 \(\operatorname{Hom}_k(X,Y)\) 上的像为 \(\mathcal P(X,Y)\)。关于普通矩阵迹配对，\(\Theta_{XY}\) 的伴随是 \(\Theta_{YX}\)，因为 \(\sum_l a_l\otimes b_l=\sum_l b_l\otimes a_l\)。两者同秩。[You Qi，Theorem 3.5](https://arxiv.org/pdf/1801.07838)

对短正合列 \(0\to L\to M\to N\to0\)，有
\[
 w(M)-w(L)-w(N)=(0,\rho),\qquad
 \rho_i=\dim_k\ker\bigl(\underline{\operatorname{Hom}}(U_i,L)\longrightarrow\underline{\operatorname{Hom}}(U_i,M)\bigr).
\]
事实上，取内射包络 \(U_i\hookrightarrow I_i\)，则 \(p_i(X)=\dim\operatorname{Hom}(I_i,X)-\dim\operatorname{Hom}(I_i/U_i,X)\)。第一项正合，第二项的可加缺陷由长正合列给出，因 \(\operatorname{Ext}^1(I_i/U_i,L)\cong\underline{\operatorname{Hom}}(U_i,L)\) 而恰为所示核维数。

在最短滤过的底端取非零映射 \(U_j\to X\)，用短正合列 \(0\to U_j\to X\oplus I_j\to X'\oplus P\to0\) 表示其三角，其中 \(X'\) 是余锥的无投射项代表，\(P\) 投射。由于该映射非零且各 \(U_i\) 稳定正交，此列的全部 \(\rho_i\) 为零。归纳即得对每个 \(X\) 有
\[
 w(X)\equiv \sum_j v_j(X)w(U_j)\pmod{\sum_a\mathbb Z w(P_a)}.
\]
对投射覆盖序列 \(0\to\Omega U_j\to P\to U_j\to0\)，稳定 Serre 函子为 \(\Omega\)，故核维数为 \(\dim\underline{\operatorname{Hom}}(U_i,\Omega U_j)=\delta_{ij}\)。所以 \((0,e_j)=w(P)-w(\Omega U_j)-w(U_j)\) 属于 \(H\) 的列格；取 \(X\) 为普通简单模，便得到上半部分的全部标准基向量也在列格中。于是 \(H\) 整可逆。在这组列基中，\(w(X)\) 的后 \(r\) 个坐标正好为 \(v(X)\)，对上述 \((0,e_j)\) 取坐标即得右下块公式。最后对 \(H\) 取 Schur 补便得逆矩阵公式。

**不要求 \(A_0\) 半单的奇偶结论。** 若 \(A\) 有整数分次，对称化迹齐次且其次数 \(g\) 为奇数，则每个普通 SMS 都满足 \(r\equiv n\pmod 2\)。在分次基本代数上取零次本原幂等元。\(e_aAe_a\) 的第 \(b\) 次和第 \(g-b\) 次互为对偶，故 \(C_A\) 的对角元均偶。第 16 节给出每个 \(U_i\) 的分次提升。对齐次对偶基，\(\Theta_{U_iU_i}\) 将实际次数 \(b\) 的线性映射送到次数 \(b+g\)。迹配对将次数 \(b\) 与 \(-b\) 配对，故范数像中实际次数 \(d\) 与 \(g-d\) 的维数相同。因 \(g\) 为奇数，\(K_{ii}\) 也均偶。于是 \(H\bmod 2\) 给出非退化交替型，其维数 \(n+r\) 必为偶数。此论证不要求分次集中于非负次。

特别地，对任意基本有限维 \(k\)-代数 \(B\)，取平凡扩张 \(T(B)=B\ltimes DB\)，令 \(B\) 集中于零次，\(DB\) 集中于一次。迹 \((b,f)\mapsto f(1)\) 的次数为一，而 \(s(T(B))\) 等于 \(B\) 的全部简单模数。因此，在任意特征下，\(T(B)\) 的每个 SMS 的项数与 \(B\) 的简单模数同奇偶。此处 \(B\) 不需要遗传、自入射或有限整体维数。第 24 节的八维局部代数 \(A(3,3,3)\) 的通常分次有 \(g=3\)，故其每个 SMS 也有奇数项。对该例，若能证明至多有两项，就足以推出每个 SMS 均为单项。

还有一个不要求分次的版本。若 \(\operatorname{char}k=2\)，且存在对称化迹 \(\lambda\) 满足对所有 \(a\in A\) 有 \(\lambda(a^2)=0\)，则同样有 \(r\equiv n\pmod2\)。该迹在 \(e_aAe_a\) 上给出非退化交替型，故相应维数为偶。对 \(A\) 的交替配对取辛基，使 Frobenius 张量为 \(\sum_l(a_l\otimes b_l+b_l\otimes a_l)\)。作用在 \(\operatorname{End}_k(U_i)\) 上的范数给出双线性型 \((f,h)\mapsto\operatorname{Tr}(h\Theta(f))\)。令 \(h=f\)，每对迹因循环不变而相等，特征二使其和为零。此型的秩就是 \(K_{ii}\)，交替型的秩为偶，故再次可用 \(H\bmod 2\)。

## 93. 有限整体维数的等价命题及 ADR 代数

固定代数闭域，略去半单直和项。对称代数上的 Morita 型稳定 AR 猜想等价于有限整体维数的 gendo-symmetric 代数上的同一计数命题。为推出原猜想，可以进一步要求给定等价的一端是一个对称代数的 Auslander–Dlab–Ringel（ADR）代数。

具体地，若 \(P_i\) 是基本对称代数 \(A\) 的不可分解投射模，取 \(G\) 为所有 \(P_i/J^jP_i\) 的基本直和，其中 \(1\le j\le\ell_i\)，\(\ell_i\) 是 \(P_i\) 的 Loewy 长度。给定等价的正合张量函子 \(F:A\text{-mod}\to B\text{-mod}\)。Liu–Xi 的构造给出 \(E=\operatorname{End}_A(G)^{\mathrm{op}}\) 和 \(E'=\operatorname{End}_B(FG)^{\mathrm{op}}\) 之间的 Morita 型稳定等价。两端都可在生成元中删去重复项，且 \(FG\) 含有全部 \(B\)-投射模作为加性闭包中的对象：\(B\) 是正反函子作用于 \(B\) 所得模的直和项，而反向函子将 \(B\) 送入 \(\operatorname{add}A\)。有限整体维数由 \(E\) 的拟遗传性得到，然后通过两个保投射的正合函子及其复合中的恒等直和项传至 \(E'\)。若 \(r\) 为 \(G\) 的非投射不可分解直和项数，则 \(FG\) 有恰好 \(r\) 种非投射不可分解直和项，故
\[
     \ell(E)=\ell(A)+r,\qquad \ell(E')=\ell(B)+r .
\]
这两个端环均没有简单投射模。对一个非投射加项 \(U\)，其投射盖给出一个到 \(U\) 的非零根基态射。若 \(U\) 为不可分解投射模，则从其顶到其 socle 的同构给出非零的根基自同态。前述态射说明相应可表函子的根基均非零。反过来，gendo-symmetric 代数的 Frobenius 部分正是原来的对称底代数（到 Morita 等价）；应用第 10 节角外单模的双射和角内的等价即得反向蕴含。若底代数仍有半单因子，其生成元端环相应的直因子也半单，可先剥去。[Liu–Xi，Theorem 1.1](https://www.wemath.cn/~ccxi/Papers/Articles/mstable-iii-jlms.pdf) · [Conde，Theorem 4.2](https://arxiv.org/pdf/1506.07923) · [Hu–Xi，Proposition 5.2](https://arxiv.org/pdf/1412.7301) · [Pan–Xi，Corollary 2.9](https://arxiv.org/pdf/0906.1647)

若两端恰好分别是自入射代数 \(A,B\) 的 ADR 代数，则在这个附加假设下可以证明 \(\ell(A)=\ell(B)\)。两边均取无半单因子的基本代数。设 \(e\) 是 ADR 生成元中全部投射项的幂等元，则 \(H_A=E/EeE\) 是全部非投射截断项在稳定范畴中的端环之对侧。对 \(B\) 同样定义 \(H_B\)。任何上述两个 ADR 代数之间的 Morita 型稳定等价都诱导 \(H_A,H_B\) 的普通 Morita 等价。事实上，去掉等价双模的投射直和项后，第 10 节所引用的角外单模双射是模范畴中的双射。正合张量函子于是限制到由角外单模生成的 Serre 子范畴。正反两次复合中，投射修正函子在每个这样的单模上取零，由正合性在整个子范畴上取零。两次复合的自然分解即给出所需的普通等价。[Hu–Xi，Corollary 4.4 的证明](https://arxiv.org/pdf/1412.7301)

为从 \(H_A\) 恢复 \(\ell(A)\)，记 \(\underline G\) 为上述非投射截断项之和，考察 \(U=\underline{\operatorname{Hom}}_A(\underline G,\bigoplus_i S_i)\)。每个截断项有简单顶，且从无投射直和项的模到简单模的态射若经投射分解必为零，故 \(U\) 在 \(H_A\) 每个顶点的维数均为一。它是 \(\ell(A)\) 个不同的不可分解投射内射模之和。投射性来自所有简单模都属于 \(\operatorname{add}\underline G\)。记稳定 Serre 函子为 \(\mathbb S=\Omega\nu\)；每个 \(\mathbb S^{-1}S_i\) 是一个投射模模掉其简单 socle 再作 Nakayama 置换，所以也属于 \(\operatorname{add}\underline G\)，由 Serre 对偶知这些投射模均内射。若同一个基本代数上另有一个各顶点维数均为一的投射内射模 \(V\)，则按 \(U\) 的投射加项计算，\(\dim\operatorname{Hom}(U,V)\) 等于 \(U\) 的加项数；按 \(V\) 的内射加项计算，该维数也等于 \(V\) 的加项数。这证明 \(\ell(A)=\ell(B)\)，继而由角外双射得到两个 ADR 代数自身的计数。这个论证所缺的一般条件是：第一个构造中的 \(FG\) 未必是 \(B\) 的 ADR 生成元。

## 113. 分解映射的整系数核可以处理任意传递的 Galois 作用

设 \(R=k[[t_1,\ldots,t_h]]\)，\(K=\operatorname{Frac}R\)。两端特殊纤维均对称、基本且无半单直因子，给定一个 Morita 型稳定等价。假设源有一个 \(R\)-自由对称形变，几何一般纤维由 \(n\ge2\) 份同一代数 \(D_{\bar K}\) 组成。假设各份由同一组 \(\ell(D)=s\) 个顶点标记，分解映射为逐顶点求和，Galois 群传递地置换这 \(n\) 份，并保持每份的顶点标记。则目标特殊纤维也有 \(s\) 个单模。本准则不要求单个 Galois 元素在这 \(n\) 份上作一个长循环。

第 49 节的对子代数的逐阶修正适用于 \(R\)：从 \(\mathfrak m^j\) 提升至 \(\mathfrak m^{j+1}\) 的系数模是 \(P\otimes_k\mathfrak m^j/\mathfrak m^{j+1}\)，其二次 Hochschild 上同调为零。各个 \(R\)-自由和对称化迹配对的检验同样由特殊纤维与 Nakayama 引理给出。定义 \(d_X\) 的坐标为一般单模上原本原幂等元提升的秩。为验证它与两个张量函子交换，可在 \(K\) 上取吹起闭点的例外除子所给的离散赋值（\(h=1\) 时即原赋值），并延拓到有限的分裂扩域。在该赋值环上取格。其剩余域虽可能扩大，特殊纤维的本原投射、单模和分块均由 \(k\) 定义，且在任意扩域后仍分裂。第 53 节关于投射双模对核的作用、余核的同构和固定矩阵块的自对偶格论证遂原样成立。此操作只用于积分性和秩；置换作用始终取原域 \(K\) 上的 Galois 作用。特别，两个 \(d_X\) 都整满，核 \(L_A,L_B\) 是同构的整 \(G\)-格，其中 \(G\) 是作用在两组有限一般单模上的 Galois 群的共同有限商。

令 \(\Omega\) 为源上的传递 \(n\) 点集，则 \(L_A=I_\Omega^s\)，\(I_\Omega=\ker(\mathbb Z[\Omega]\to\mathbb Z)\) 为增广格。于是 \(L_A^G=0\)，且
\[
 H^1(G,L_A)\cong(\mathbb Z/n)^s .
\]
第二式来自增广序列：不动点群的增广像为 \(n\mathbb Z\)，而 \(H^1(G,\mathbb Z[\Omega])=H^1(G_\omega,\mathbb Z)=0\)。令目标一般单模轨道的大小为 \(m_1,\ldots,m_r\)。由于 \(d_B\) 在各轨道上为常值，整满性与 \(L_B^G=0\) 说明这些轨道代表的像恰为特殊 \(G_0(B)\) 的一组整数基：它们生成，且由有理不变量的维数得到数目等于 \(\ell(B)\)。故 \(L_B\) 为这些轨道各自的增广格的直和，并有
\[
 \bigoplus_{j=1}^r\mathbb Z/m_j\cong(\mathbb Z/n)^s,\qquad
 \sum_j(m_j-1)=s(n-1).
\]
由第一式得 \(m_j\mid n\) 且 \(\prod_j m_j=n^s\)。函数 \((x-1)/\log x\) 在 \(x>1\) 上严格递增，所以将 \(\sum\log m_j=s\log n\) 与第二式比较，迫使 \(m_j\in\{1,n\}\)。

一个大小为一的轨道不可能来自非半单块，因为源的非半单块均无全群固定的块，而稳定中心在 Galois 作用下对应。若它来自矩阵块，则该一般单模的坐标泛函在 \(L_B\) 上为零（有理对偶的不动空间亦零）。第 53 节的饱和列格及自对偶性遂在特殊纤维切出一个半单块，同样矛盾。所有 \(m_j\) 因而都等于 \(n\)，由秩公式得 \(r=s\)。

## 139. 固定三顶点泛点上，含短模的 SMS 有三项

仍取 \(A=T(C_3)\) 的一般铅笔乘法，\(J=\operatorname{rad} A\)，以下用右模。若一个 SMS 有一项 \(U\) 满足 \(UJ^2=0\)，则该 SMS 恰有三项。特别，在 Morita 型计数不同的假想对端中，每个普通简单模的无投射直和项的像都必须恰有三层 Loewy 层。

若 \(U\) 已是普通简单模，用第 138 节的补角及第 31 节即可。否则，根基平方零商的分离箭图由三块组成，分别是两支、三支、三支平行箭的广义 Kronecker 箭图。不可分解非简单的 \(U\) 只支撑于一块 \(H\)。在这两个顶点的支撑上，该模就是通常的 Kronecker 表示。由第 24 节，其 SMS 条件在 socle 商的相应模簇中给出开轨道；限制到这个 Kronecker 表示簇，轨道仍开（变化的基群正是这两个顶点的基群）。Kronecker 表示簇是仿射空间，开轨道意味着 \(\operatorname{Ext}^1_H(U,U)=0\)。这种不可分解模有实根维数向量，属于前投射或前内射分支。对 Morita 型简单像，开轨道也直接来自 Dugas 的开轨道保持定理。[Ringel, Indecomposable representations of the Kronecker quivers](https://arxiv.org/abs/1009.5635) · [Dugas, On periodicity in bounded projective resolutions](https://arxiv.org/abs/1203.2408)

将有向三循环的三个角循环重排，在构造平凡扩张时让 \(H\) 成为底代数的最后两个顶点，得 \(A=T(H[W])\)，第三顶点是单点扩张的新源点。\(U\) 是从 \(H\) 膨胀的模。该扩张模 \(W\) 是正则模。当 \(H\) 有两支箭时，\(W\) 由矩阵 \(I_3,\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3)\) 给出，是三个不同的正则简单模之和。当 \(H\) 有三支箭时，\(W\) 或其对偶由三个秩一映射 \(e_j l_j:k^2\to k^3\) 给出，\(e_j\) 为三个坐标方向，\(l_j\) 的核是三条不同直线。其端同态必须同时保持这三条直线，故在二维空间上是标量，在三维空间上也是同一标量。其 Tits 型值 \(2^2+3^2-3\cdot2\cdot3=-5\)，故这个不可分解模是正则的。

取导出 Auslander–Reiten 平移的幂 \(\Phi=\tau_H^a\)，使 \(\Phi U\) 成为一个普通简单 \(H\)-模的平移。确实前投射、前内射对象经平移的幂达到投射或内射，而汇点投射与源点内射均简单，且 \(\tau_H P_i=I_i[-1]\)。正则性保证 \(W'=\Phi W\) 仍集中于模次数零。Barot–Lenzing 的单点扩张定理给出 \(C=H[W]\) 到 \(C'=H[W']\) 的导出等价。具体的倾斜复形由 \(\Phi^{-1}H\) 的两个投射复形分量与新顶点投射组成；对 \(U\) 取导出 Hom 时，新顶点分量为零，前两项给出 \(\Phi U\)。[Barot–Lenzing, Theorem 1 及其证明](https://www.matem.unam.mx/~barot/articles/onept.pdf)

Rickard 的平凡扩张定理将该倾斜复形 \(P\) 提升为 \(P\otimes_C T(C)\)，端代数为 \(T(C')\)。对从 \(C\) 膨胀的 \(U\)，由诱导限制伴随，各直和项与 \(U\) 的导出 Hom 和提升前相同。因此其像仅在一个上同调次数上非零，且该模的维数向量是一个标准基向量，确实是 \(T(C')\) 的普通简单模的平移。对称代数的导出等价诱导稳定三角等价，整体平移后给出一个含普通简单模的 SMS。删去该项后，第 31 节将其余项对应到二顶点角的 SMS。该角为 \(T(eC'e)\)，其中底角有向无圈，仅有两个顶点，故为广义 Kronecker 路径代数或两个孤立顶点的积。其平凡扩张的根基立方为零，所有 SMS 都有两项。于是原系统有三项。[Rickard, Theorem 3.1](https://doi.org/10.1016/0022-4049(89)90081-9) · [Zhang, Theorems 2.17、3.4](https://arxiv.org/abs/2606.16081)

对假想对端取规范化 Morita 型实现 \(M\)，简单像 \(U_i=s_iM\)（用 \(s_iB\cong S_i\) 并利用左侧投射性）。由于 \(J^3=\operatorname{soc} A\)，每个非投射不可分解 \(U_i\) 都被 \(J^3\) 消去。由刚证结论，若 \(m\ne3\)，则每个 \(U_iJ^2\ne0\)，故它们的 Loewy 长度都恰为三。在 \(E=\operatorname{End}_A(M_A)\) 中这还要求每个 \(s_i\in\operatorname{rad}E\setminus(\operatorname{rad}E)^2\)：规范化使 \(M\otimes_A S_a\) 无投射项，故 \(s_i\) 消去这些模；若 \(s_i\in(\operatorname{rad}E)^2\)，则 \(s_iM\subseteq MJ^2\)，从而 \(s_iM J^2=0\)，矛盾。这个必要条件仍容许第 138 节的合冲自等价，尚未排除所有项都长三的系统。

这个限制可加强到整个嵌入。假如 \(m\ne3\)，则
\[
               B\cap(\operatorname{rad}E)^2=0,\qquad
               B\lhook\joinrel\longrightarrow
               E/(\operatorname{rad}E)^2
               \cong\operatorname{End}_{A/J^2}(M/MJ^2).
\]
事实上，交是 \(B\) 的双边理想，基本对称代数的任意非零双边理想均含有某个 \(s_i\)：先作为左模取一个简单子模，它落在左正则模的 socle 中，再用顶点投影。与上一段矛盾。最后的端环同构由 \(M_A\) 投射并在各不可分解投射上按角取模 \(J^2\) 得到。因此 \(I=B\cap\operatorname{rad}E\) 是含 \(\operatorname{soc}B\) 的平方零双边理想，\(B/I\) 忠实作用于三个模 \(M\otimes_A S_a\) 的直和。\(M/MJ^2\) 作为左 \(B\)-模也含有正则模直和项：每个 \(s_i\) 的作用非零，用一个这样的值定义 \(Bf_i\to M/MJ^2\) 的映射，在本质 socle 上非零故单，因 \(Bf_i\) 内射而分裂。逐一用 Krull–Schmidt 得全部投射各至少一份。这里平方零性属于 \(I\) 和环境代数的根基；任意矩阵重数的这个嵌入仍未给出 \(\ell(B)\) 的上界。

最后，对端补项的各个 \(Q_{ij}\) 可以直接用 \(A\) 的铅笔乘法检验。按 \(M_A\) 的分解取矩阵单位，使 \(f_i\) 属于 \(E\) 的零次半单部分；\(A\) 的路径长度给出 \(E=\bigoplus_{d=0}^3 E_d\)。写 \(s_i=u_i+v_i+w_i\)，各项次数为 \(1,2,3\)。因 \(s_iBs_j=0\)，按投射补项分解恰有 \(\dim s_i E s_j=Q_{ij}\)。于是 \(Q_{ij}\) 是下列实际线性映射的秩：
\[
 \begin{split}
 f_iE_0f_j\oplus f_iE_1f_j&\longrightarrow f_iE_2f_j\oplus f_iE_3f_j,\\
 (x_0,x_1)&\longmapsto (u_ix_0u_j,\ u_ix_1u_j+u_ix_0v_j+v_ix_0u_j).
 \end{split}
\]
这由展开 \(s_i(x_0+x_1+\cdots)s_j\) 即得。\(u_i^2=0\) 且 \(u_iv_i+v_iu_i=0\) 来自 \(s_i^2=0\)。若计数错误则每个 \(u_i\ne0\)。这里用到的一、二次乘法是第 135 节铅笔 \((I_3,\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3))\) 的收缩和对偶。尚缺对可由同一个 \(B\) 的乘法及投射双模补项同时实现的这些矩阵的控制。

## 140. 三项正确的 SMS 也可能在所有合冲上都恰有三层

取第 135、139 节的 \(A=T(C_3)\)，基域代数闭。存在一个由导出等价实现的三项 SMS \(\mathcal U\)，使每个 \(U\in\mathcal U\) 的每个 \(\Omega^q U,\ q\in\mathbb Z\)，取无投射直和项代表后都有 Loewy 长度三。以下固定同一个 \(A\)，整条构造由导出等价实现，无须在中途更换张量的一般点。

把三个普通简单模按第 135 节的铅笔次序编号。用组成向量给出
\[
 G_0^{\rm st}(A)\cong\mathbb Z\oplus\mathbb Z/5,\qquad
 (x_1,x_2,x_3)\longmapsto (r,t)=(x_1-x_2,\ x_2+x_3\bmod 5).
\]
两行都消去原 Cartan 矩阵的列（第二行在模五意义下），映射满，Smith 形由第 76 节得。合冲在这个群上作用为取负。若一个 SMS 成员或它的合冲长度至多二，则第 139 节说明：除普通简单模以外，它对应于分离箭图某个 Kronecker 块的不可分解刚性表示。二重 Kronecker 块只能给 \(|r|=1\)。在两个三重 Kronecker 块上，实根的两个坐标是相邻 \(h_a,h_{a+1}\)，允许对换，其中
\[
 h_0=0,\quad h_1=1,\quad h_{a+1}=3h_a-h_{a-1}.
\]
故当 \(|r|=h_a>1\) 时，取正号归一化后的扭坐标 \(\operatorname{sgn}(r)t\) 必须属于
\[
 \{h_{a-1},h_{a+1},-h_a-h_{a-1},-h_a-h_{a+1}\}\pmod5 .
\]
前两种来自支撑于 \(3,1\) 的边，后两种来自支撑于 \(2,3\) 的边。这个必要条件自动包含任意合冲带来的整体变号。[Ringel, Indecomposable representations of the Kronecker quivers](https://arxiv.org/abs/1009.5635)

现从第 70 节的有序投射组 \((E_i,E_j,E_k)\) 作取值锥变换。按投射间 Hom 的方向取序，写 \(b=c_{jk}\)，投射格上只将 \(E_k\) 换成 \(bE_j-E_k\)，新有向循环次序为 \((i,k,j)\)。顶点标号留在原位。简单模基与投射基按 Euler 配对互为对偶，所以新简单模拉回原格的类恰为 \(s_j'=s_j+b s_k,\ s_k'=-s_k,\ s_i'=s_i\)。Cartan 异角只改变 \(c_{ik}'=c_{ij}c_{jk}-c_{ik}\)。取平凡扩张后的投射复形逐项由原复形诱导，故相同的投射换基和简单模逆转置换基适用于整个平凡扩张。五步的计算如下，\((c_{12},c_{23},c_{31})\) 和三个类均按固定顶点标号列出。

| 取值锥的次序 \((i,j,k)\) | 变换后异角维数 | 三个简单模拉回的稳定类 |
|---|---|---|
| 初始 | \((2,3,3)\) | \((1,0),(-1,1),(0,1)\) |
| \((1,2,3)\) | \((2,3,3)\) | \((1,0),(-1,4),(0,4)\) |
| \((2,1,3)\) | \((2,3,3)\) | \((1,2),(-1,4),(0,1)\) |
| \((2,3,1)\) | \((7,3,3)\) | \((-1,3),(-1,4),(3,2)\) |
| \((3,2,1)\) | \((7,18,3)\) | \((1,2),(-8,0),(3,2)\) |
| \((3,1,2)\) | \((7,123,18)\) | \((-55,2),(8,0),(3,2)\) |

每行的次序是上一行的新循环次序的循环置换，可用第 70 节的相同平凡扩张切口。为核实这些变换都在给定代数上实现，需要验证各次实际取值映射满射。初始铅笔的三个特征点互异，是张量空间中的开轨道。对满秩张量 \(X\otimes Y\twoheadrightarrow Z^*\)，模去 \(Z^*\) 换基就是取其核所对应的 Grassmannian 点。变换后的张量等价于该核到 \(X\otimes Y\) 的含入，再对各因子作所需的对偶与换序。在两端，从满秩线性映射到相应 Grassmannian 都是标架丛，其纤维由被消去因子的换基群传递作用。因此张量的开轨道对应到开轨道。表内各尺寸都严格小于另两尺寸的乘积，所以每个方向的收缩满秩各给出非空开集，它们的交亦非空。每步所得实际开轨道必落在这个交中。故五步均给出导出等价，其复合把最后三个普通简单模送到原 \(A\) 的一个 SMS。[Rickard, Derived categories and stable equivalence, Theorem 3.1](https://doi.org/10.1016/0022-4049(89)90081-9)

最后 \(|r|=55,8,3\) 的允许扭坐标分别为 \(\{1,4\},\{1,3,4\},\{1,3,4\}\)，三个实际归一化扭坐标为 \(3,0,2\)，均未命中。上述短模判据同时排除这三项在全部合冲上出现长度一或二。不可分解非投射模均被 \(J^3=\operatorname{soc} A\) 消去，所以这些 Loewy 长度都恰为三。第 139 节的充分条件因而确实不能通过对一个任意给定的系统反复作合冲而覆盖全部三项系统。最后一个代数的中心仍为四维；这里构造的系统具有正确项数。

## 141. 切口中的 exceptional 模也未必能通过底代数导出等价变为简单模

在同一个 \(A\) 上选二重 Kronecker 切口，底代数写为 \(C=H[W]\)，其中 \(H=kK_2\)，\(W=R_1\oplus R_2\oplus R_3\) 是三个不同管口的正则简单模。新源点记为 \(h\)，其余两点记为 \(1,2\)，路径从 \(h\) 到 \(1\) 再到 \(2\)。取非空真子集 \(I\subset\{1,2,3\}\)，记 \(s=|I|\)，令
\[
 X_I=(k,\ \bigoplus_{i\in I}R_i,\ W\twoheadrightarrow\bigoplus_{i\in I}R_i)
\]
为右 \(C\)-模，并可按 \(T(C)\twoheadrightarrow C\) 膨胀。这六个对象在 \(D^b(C)\) 都是 exceptional 的。确实 \(0\to\bigoplus_{i\notin I}R_i\to P_h\to X_I\to0\) 正合，且不同管的正则简单模之间全部 Hom 与 Ext 均为零。旧顶点是后继闭的，旧投射仍是 \(C\)-投射，可用 \(H\)-投射分辨率计算旧模到 \(X_I\) 的导出 Hom，结果只用其限制 \(\bigoplus_{i\in I}R_i\)。故 \(\operatorname{RHom}_C(X_I,X_I)=k[0]\)。

然而，对任意与 \(C\) 导出等价的普通有限维代数 \(D\)，任何导出等价都不能将 \(X_I\) 送到 \(D\) 的简单模的平移。按 \((h,1,2)\) 排序，普通单模基中的 Euler 矩阵为
\[
       \begin{pmatrix}1&-3&3\\0&1&-2\\0&0&1\end{pmatrix}.
\]
设 \(x=[X_I]=(1,s,s)\)，\(a=y_1-y_2\)。则 \(\langle y,x\rangle=y_h-sa\)，\(\langle x,y\rangle=y_h-(3-s)a\)，且 \(\langle y,y\rangle=y_h^2-3y_ha+a^2\)。在任一侧的 Euler 正交格中，
\[
                    \langle y,y\rangle=(s^2-3s+1)a^2=-a^2 .
\]
若 \(X_I\) 对应于一个简单模的平移，\(D\) 的其余顶点投射模的逆像都在其左正交中，但这些逆像的自 Euler 值是各投射模的端环维数，严格为正。矛盾。因此，即便已知切口中的一个候选成员是 exceptional，仍不能默认有一种底代数导出变换能将其匹配到单模。这里尚未证明这六个 \(X_I\) 中有任何一个属于某个 SMS。与不可延长异常对象有关的较小例子可参见 [Kuznetsov, §3](https://arxiv.org/abs/1304.0903)。

另有一个对任意平凡扩张 \(T(C)\) 都适用的正面判据。若一个 SMS 的每个成员均由同一个商 \(T(C)\twoheadrightarrow C\) 膨胀而来，则这个系统就是普通单模组。两个这样的模之间，任何经投射模分解的映射均为零：从右膨胀模到正则模的像落在右消去 \(DC\) 的部分，即 \(DC\) 本身，而到另一膨胀模的映射消去这个理想。对任一普通单模 \(S\)，SMS 的检测性质在两个方向给出非零普通映射 \(U_i\to S\to U_j\)。第一支满，第二支单，所以复合仍非零且在稳定范畴亦非零。正交性和砖性使 \(i=j\) 且复合可逆，故 \(S\cong U_i\)。所有普通单模均已出现，其余成员被正交性排除。这个结论要求全体成员共用同一切口；上面的 \(X_I\) 说明只看单个对象时匹配要困难得多。

## 142. 固定三顶点代数及其一切对称 Morita 型对端的对称形变

对第 135 节的 \(A=T(C_3)\)，现在允许有限自由对称阶形变改变全部乘法，不再预先保留截面和根基双模。设 \(k\) 代数闭，\(O=k[[t]]\)。任何这样的形变在适当有限扩域的完整赋值环上同构于常值阶。更一般地，与 \(A\) Morita 型稳定等价的每个基本无半单块对称代数 \(B\) 都有同一性质。因而，要排除一个具体的 \(B\)，只须给出一条对称阶形变，其几何一般纤维不同构于 \(B\) 的扩标量。这不要求知道该一般纤维是否满足单模计数。

先证 \(A\) 的断言。Cartan 对角都是二，其余有三，故第 65 节逐列的论证排除全部一般块半单，也排除半单和非半单列混合；几何分解矩阵每列是单位向量。不同特殊顶点要合用一般单模，必须有相同 Cartan 列，故唯一可能的一对是 \(1,2\)。但 \(A/Ae_3 A\) 正是沿 \(1\to2\) 的 Kronecker 路径代数。由于反向角为零，第 127 节的商角不等式排除了同时支撑于 \(1,2\) 的一般行。因此分解矩阵为置换矩阵。

作有限扩张以分裂一般纤维，仍写 \(O\) 为新的完整赋值环。三个一般单模都是一维，其字符在阶上取整：每个阶元素满足首一整方程，\(O\) 整闭。把这三个字符并起来，在提升的特殊幂等元上分别取标准坐标，故给出到 \(O^3\) 的分裂满射。其核 \(J_O\) 各角自由，其特殊纤维是 \(J(A)\)，一般纤维是一般根基。于是阶实际落在第 135 节的固定根基双模空间。具体地，各对角角的根基由一个 socle 元生成：一般纤维上对角角根基就是相应顶点的 socle，因每个角二维且一般代数基本对称；由无挠性，整基元也消去整根基。在该基元上迹取单位。在异角用迹给出完美配对。三组正向乘法的满秩由特殊纤维提升，三个反向连续乘法为零，一方面可由第 135 节在几何一般纤维上检验再用无挠性，另一方面可直接用一般三顶点角的根基四次为零。因此整乘法由一个 \(2\times3\times3\) 的铅笔和完美配对给出。

选使第一矩阵模极大理想可逆的铅笔基，并把第一矩阵化为 \(I_3\)。第二矩阵约化有三个互异特征值，Hensel 引理及相应的三个谱幂等元给出三个秩一自由特征格，故可在 \(O\) 上对角化。三个特征点两两有不同的剩余点；三重传递的公式只用它们的差作分母，所以可用 \(\mathrm{PGL}_2(O)\) 将有序三点恢复为原来的三点。剩余对角标量可由各条特征线换基吸收，并在反向角取对偶基。所得整乘法表就是原来的常值乘法表。这一步证明阶本身在扩张后平凡，强于仅知几何一般纤维同构。

说明如何把这个结论传到任意对称 Morita 型对端。给 \(B\) 一条对称阶形变 \(\mathcal B\)。由第 49 节提升等价，取得 \(\mathcal A,\mathcal M\)，其中实现双模两侧投射。作上述有限扩张后，\(\mathcal A\) 为常值阶。选 \({}_{\mathcal A}\mathcal M_{\mathcal B}\) 的方向，由于 \(\mathcal M\) 为左投射模，它及其左端环均为特殊纤维的扩张，可写 \(E_O=\operatorname{End}_{\mathcal A}(\mathcal M)\)。右作用把 \(\mathcal B^{\rm op}\) 嵌入 \(E_O\)，这个嵌入模参数就是第 49 节的嵌入 \(B^{\rm op}\subset E\)，商 \(P\) 是投射亦内射的 \((B^{\rm op})^e\)-模。有限自由模映射在特殊纤维单，故整嵌入的商仍自由。

在这个常值端环中，任何这样的子代数提升都与常值子代数共轭。简记 \(D=B^{\rm op}\)。若两子代数已模 \(\pi^j\) 重合，以整直和分解把其中一个写成另一个的图，下一阶的差为映射 \(D\to E/D\)。两者乘法封闭使这个映射为导子。由于 \(E/D\) 双模内射，\(HH^1(D,E/D)=0\)，该导子为内导子；从 \(E/D\) 提升相关元素为 \(w\in E\)，用 \(1+\pi^j w\) 或其逆共轭即可消去这阶差。逐阶单位的乘积在完备环内收敛，从而给出所称共轭。这也给出一般的传递结论：若某个基本对称端的每条对称阶形变经有限扩张后平凡，与它 Morita 型稳定等价的基本无半单块对称端亦然。证明使用的是非半单块上正则双模的非投射性、两侧对称性和投射双模补项；对三顶点的额外条件只用于证明起点刚性。这个断言针对一参数完整 DVR，不宣称对所有非约化 Artin 底的切向形变都平凡。[Dugas–Martínez-Villa, Corollary 5.1](https://web.math.ucsb.edu/~asdugas/Research/MoritaSE.pdf) · [Pan, Theorem 6.1 与形式形变比较](https://arxiv.org/html/2611.32253v2#S6.SS1)

## 143. 三个标记点上的二周期投射复形

对上述同一 \(A\)，下面给出在任一 Morita 型对端可以直接检验的投射复形。记 \(u,v:1\to2\)；取对偶异角的基 \(u^*,v^*:2\to1\)，与 \(u,v\) 的乘积为对偶取值乘 socle。沿 \(2\to3\) 的三支箭仍记 \(y_i\)，满足 \(v y_i=\lambda_i u y_i\)，三项 \(u y_i\) 是该角的一组基。在 \([p:q]\in\mathbb P^1\) 处令
\[
              l=p u+qv,\qquad w=-q u^*+p v^*.
\]
有 \(lw=wl=0\)。在右投射模 \(P_i=e_iA\) 之间交替作左乘 \(l:P_2\to P_1\) 与 \(w:P_1\to P_2\)。\(w\) 总为秩二，其像由 \(w\) 和 \(s_2\) 张成。\(l\) 的像由 \(l,s_1\) 及所有 \((p+q\lambda_i)u y_i\) 张成。一般秩五，在三个标记点各降为四。两投射模维数均为七，故非标记点处复形正合，给出 \(\operatorname{im} w\) 的二周期极小完全投射分辨率。标记点 \(p+q\lambda_i=0\) 处，两处同调均为 \(S_3\)，在 \(P_1,P_2\) 中分别由 \(u y_i,y_i\) 的类代表。各箭继续相乘的结果均为零或落在相邻像内。

这个同调结论还可保留消失阶数。在 \(\mathbb P^1\) 上将相邻项依次张量 \(\mathcal O(-1)\) 以使微分为丛态射。\(w\) 的像处处是子丛，\(P_2\) 处的层同调为零；\(P_1\) 处的层同调是三个标记点上各一份 \(S_3\)，长度都为一，因为 \(p+q\lambda_i\) 在相应点简单消失。代入闭点后在另一奇偶位出现的一份 \(S_3\) 是这个挠层的 \(\operatorname{Tor}_1\)。对任一给定的 Morita 型实现施正合的张量函子 \(F\)，得到对端投射模间一对线性铅笔。非标记点仍正合；在恰好三个点出现的层同调各为同一个 \(F(S_3)\)。去掉实现的投射双模直和项后，\(F(S_3)\) 是不可分解非投射模。对端的投射复形并不保证极小，但上面的纤维及其层同调不受影响。

在非标记点，设 \(L=\operatorname{im}w\)。对任一右 \(A\)-模 \(Y\)，用该二周期完全分辨率计算 Tate Hom，得到
\[
 \dim\underline{\operatorname{Hom}}_A(L,Y)-
 \dim\underline{\operatorname{Hom}}_A(\Omega L,Y)
                     =\dim Y e_1-\dim Y e_2.
\]
这是两项有限维二周期向量空间复形中，交错同调维数等于交错链空间维数。故第 140 节稳定格的自由坐标有一个可沿 Morita 型等价运输的范畴解释，且三个退化点同时标记了第三个简单模的像。目前没有从这个复形单独推出该像在对端必为普通单模。
