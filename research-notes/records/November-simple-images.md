# 稳定 Auslander–Reiten 猜想研究记录（节选）

收录原记录的以下章节，保留原编号。文内日期属于原记录。其他节号仍指原长稿。

## 5. 从稳定范畴中的简单模像构造正合函子

**本轮给出的研究论证。** 设 \(A\) 自入射，无半单直和因子。取一组对象 \(T_1,\ldots,T_r\)，使 \(\underline{\operatorname{Hom}}_A(T_i,T_j)=\delta_{ij}k\)，且它们在稳定范畴中通过扩张和直和项生成所有对象。下面的构造以得到一个基本自入射代数 \(\Gamma\) 为目的，使 \(\Gamma\) 的 \(r\) 个简单模由一个正合函子送到 \(T_i\)，并诱导 Morita 型稳定等价。Chan–Koenig–Liu 在有限表示型证明了 simple-image 问题，并同时得到了导出提升。本节只记录正合函子的构造；推广到一般情形的部分应单独复核后再作论文引用。[Koenig–Liu](https://arxiv.org/pdf/1009.1427)；[Chan–Koenig–Liu](https://arxiv.org/pdf/1305.2576)

**构造有限长度心。** 取 \(T_i\) 的投射分解 \(P_i^\bullet\)，令 \(P^\bullet=\bigoplus_iP_i^\bullet\)，\(D=\operatorname{End}_A^\bullet(P^\bullet)\)，\(R=\bigoplus_i k e_i\)，其中 \(e_i\) 是相应投影。定义子 dg 代数 \(D_+\)：负次取零，零次取 \(R\)，一次在 \(D^1\) 中取 \(d(D^0)\) 的一个 \(R\)-双模补空间，二次及以上取原来的 \(D^q\)。相乘和微分均封闭。这样 \(H^0(D_+)=R\)，且包含映射在所有正次上诱导上同调同构。令 \(E_i=e_iD_+\) 为右 dg 模。在由这些对象生成的三角范畴内，负次 Hom 为零，零次 Hom 为 \(\delta_{ij}k\)。Rickard–Rouquier 的 Proposition 3.4 及其后关于心的说明给出有限长度心 \(\mathcal H\)，其简单对象为 \(E_i\)。[Rickard–Rouquier](https://arxiv.org/pdf/1008.1976)

**比较扩张。** 导出张量 \(-\otimes^{\mathbf L}_{D_+}P^\bullet\) 把 \(E_i\) 送到 \(T_i\)。心由简单对象逐次扩张生成，故其像集中在上同调零次，得到正合函子 \(G:\mathcal H\to\mathrm{mod}\,A\)。令 \(\pi\) 为 \(G\) 后接稳定投影。对 \(U,V\in\mathcal H\)，比较映射

\[
\operatorname{Hom}_{\operatorname{per}D_+}(U,V[q])
\longrightarrow\operatorname{Hom}_{\underline{\mathrm{mod}}A}
(\pi U,(\pi V)[q])
\]

在 \(q=0\) 满，在 \(q\geq1\) 同构。简单对象的情形分别来自稳定正交性和正次 \(\operatorname{Ext}_A\) 的比较。一般情形对两端长度归纳，应用长正合列，零次的满性恰好足以处理一次的单性。心中的 \(\operatorname{Ext}^1\) 与左端 \(q=1\) 的 Hom 相同。

**构造投射生成元。** 因一次比较为同构，\(\pi\mathcal H\) 对扩张封闭。零次满性和 Krull–Schmidt 分解还给出对直和项的封闭性：不可分解对象的像为零或仍不可分解，因为像的自同态环是局部环的商。因此 \(\pi\) 稠密。取 \(V_i\in\mathcal H\) 提升 \(\Omega_A T_i\)，用一次比较把同构 \(T_i\to(\pi V_i)[1]\) 提升为短正合列

\[
0\longrightarrow V_i\longrightarrow H_i\longrightarrow E_i\longrightarrow0 .
\]

由于连接态射为同构，\(\pi H_i=0\)。对 \(H_i\) 在两端使用一次比较，可得 \(H_i\) 在 \(\mathcal H\) 中既投射又内射。它们的直和满射覆盖各个简单对象，故是投射生成元。取其基本直和项即可写成 \(\mathcal H\simeq\mathrm{mod}\,\Gamma\)，其中 \(\Gamma\) 自入射且有 \(r\) 个简单模。

**得到稳定等价。** 对 \(V\in\mathcal H\) 取投射覆盖并设其核为 \(K\)。若 \(f:U\to V\) 满足 \(\pi f=0\)，则 \(f\) 拉回覆盖短正合列所得的 \(\operatorname{Ext}^1_{\mathcal H}(U,K)\) 类在稳定范畴消失。一次比较的单性说明该类已为零，故 \(f\) 经由投射覆盖分解。反方向来自投射对象的像为 \(A\)-投射模。因此 \(G\) 诱导稳定等价。由 Rickard 的正合提升定理，在上述分裂假设下此等价为 Morita 型。[Dugas–Martínez-Villa 对 Rickard Theorem 3.2 的陈述和引用](https://web.math.ucsb.edu/~asdugas/Research/MoritaSE.pdf)

**对计数的意义。** 若从两个自入射代数的普通稳定等价出发，Koenig–Liu 的 Theorem 3.2 与 Corollary 2.8 保证非投射简单模的像满足这里使用的生成性质。按上述论证，若原等价另一端有 \(r\) 个简单模，便有一个同样具有 \(r\) 个简单模的自入射代数 \(\Gamma\)，与 \(A\) Morita 型稳定等价。这给出的是计数问题的归约；没有证明给定的普通稳定等价本身有正合提升，也没有得到 \(r=\ell(A)\)。一个易错的想法是把 \([T_i]\) 直接当成普通 Grothendieck 群中的线性无关组。对三边 Brauer 星形 \(kC_3/J^4\)，取 \(T_i=\Omega S_i\)，三者的组成因子向量全是 \((1,1,1)\)。

## 6. Morita 型、socle 诱导和 node 操作的关系

**Morita 型的计数问题在一般情形仍未解决。** 例如 Hu–Xi 已对无半单因子的 Frobenius-finite 代数证明相应结论。LZZ 的等价条件并没有证明其中任何一项自动成立。在 Morita 型范围内，正合张量函子、Cartan 矩阵的非单位 Smith 因子和稳定中心均可利用。[Hu–Xi](https://arxiv.org/abs/1412.7301)；[LZZ，§§4–5](https://www.lamfa.u-picardie.fr/alex/LiuZhouZimmermannRevised2.pdf)

“socle 型”须说明是指两端的 \(A/\operatorname{soc}A\cong B/\operatorname{soc}B\)，还是指由这个同构在附加条件下诱导的具体稳定等价。Ohnuki 2002 的主定理要求两个非退化线性泛函在对应根基元素的乘积上相容；§3 处理 Hochschild 扩张。在基本自入射、无半单块的条件下，socle 商有原来的全部简单模，故 socle 商同构本身已经保证简单模个数相等。更精确地，若一个实际的 socle 诱导函子把全部简单模送到简单模，并且这个函子是 Morita 型，Linckelmann 的定理会迫使两端 Morita 等价。因此，对非同构基本代数，这样一个保简单模的函子一旦成立，就能排除该函子是 Morita 型。要排除端点之间存在另一个 Morita 型稳定等价，则还需要代数对的不变量。[Ohnuki 2002](https://ocu-omu.repo.nii.ac.jp/records/2009846)；[Liu–Xi，Corollary 5.3](https://www.wemath.cn/~ccxi/Papers/Articles/mstable1.pdf)

**socle 商直接给出、而函子本身非 Morita 型的小例子。** 取有向三循环 \(C_3\)，令 \(R=kC_3/J^2\)。\(R\) 连通自入射，三个简单模就是其全部非投射不可分解模，稳定范畴等价于 \(\mathrm{mod}\,k^3\)。而 \(R/\operatorname{soc}R=k^3\)，故交换前两个坐标、固定第三个坐标给出一个具体的 \(k\)-线性稳定自等价 \(F\)。\(\Omega_R\) 在三个简单模上是三循环，换位与它不交换，因此 \(F\) 不能由 Morita 型稳定等价双模诱导。恒等函子当然给出同一代数上的 Morita 等价。这个例子区分了“给定函子”和“端点之间是否存在另一个函子”，并说明按 socle 商直接诱导来理解时，存在非 Morita 型的函子。三个简单模在此例中也都是 nodes。

**一个可完全区分三种直接解释的乘积例子。** 令 \(U=k(1\rightleftarrows2)/J^2\)，\(D=k[x]/(x^2)\)，令 \(L,H\) 分别为第 2 节的三边路径和三边星形 Brauer 树代数。考虑

\[
A=U\times L,\qquad B=D\times D\times H .
\]

这两个代数有 \(k\)-线性普通稳定等价。\(U\) 和 \(D\times D\) 的稳定范畴均有两个不可分解对象，它们的自同态环为 \(k\)，彼此 Hom 为零。这给出第一个因子的等价。\(L,H\) 导出等价给出另一个因子的 Morita 型稳定等价。两边都有五个非投射简单模。

* **两端不存在 Morita 型稳定等价。** \(B\) 对称，而 \(U\) 的 Nakayama 置换交换两个顶点，故 \(A\) 不对称。对这些无半单块的代数，Morita 型稳定等价保持对称性。另一个检验是 \(U\) 的 Cartan 矩阵两行均为 \((1,1)\)，余核有自由秩一；\(D\times D\) 的 Cartan 矩阵为 \(2I_2\)，余核有限。两个 Brauer 树因子的 Cartan 矩阵均非奇异。[LZZ，Corollary 5.2 的证明及 §4](https://www.lamfa.u-picardie.fr/alex/LiuZhouZimmermannRevised2.pdf)
* **两端的 socle 商不同构。** 两个小因子的 socle 商维数都是 2。路径代数 \(L\) 的三个投射模组成长度为 \(3,4,3\)，星形代数 \(H\) 的为 \(4,4,4\)。各自再减去三维 socle，得 \(\dim(A/\operatorname{soc}A)=9\) 和 \(\dim(B/\operatorname{soc}B)=11\)。
* **单用标准 node deletion/insertion 也不能联通两端。** \(L,H\) 没有 nodes，且没有简单投射或简单内射，故无论对其余因子做多少次标准 node 删除或插入，都不能触及这个直积因子。\(L,H\) 的维数分别为 10 和 12，所以不同构。两个小因子则确实可以由 node 操作联系：完全拆开后都是两份 \(k(1\to2)\)。[node 插入与拆分的构造](https://www.sciencedirect.com/science/article/pii/S0021869307007107)

因此，上例回答了“端点不属于任一单独情形”的问题。它由已知操作复合而成，且两端不连通。如果目标是连通代数之间、连这些操作的复合也无法解释的 \(k\)-线性稳定等价，本轮没有核实一个满足全部要求的例子。

**项目里的 \(D_4\) 候选。** 已有的六页文稿（文献 *Stable equivalence and symmetry – a counterexample*） 在特征二比较 \(P(D_4)\) 和 \(P^*(D_4)\)。两端连通、自入射、Loewy 长度为五，均有四个简单模。文稿 Theorem 1 主张有保简单模的 \(k\)-线性稳定等价，证明采用分次稳定态射、滤过与平方零范畴扩张的分裂。文稿所引的 Hochschild 计算给出两侧 \(\dim HH^2\) 分别为 3 和 2，足以排除任意 Morita 型稳定等价。两端本身 socle equivalent，故“socle 型”若只描述端点，这一例仍落在其中。若指 Ohnuki 所给的具体函子，则需区分那一构造与文稿的扩张分裂。本轮读取了文稿的陈述、证明思路和引用，未独立复核全部分裂论证或确认公开发表，暂按项目候选记录。[Białkowski–Erdmann–Skowroński，Propositions 6.4、6.5](https://arxiv.org/abs/1711.09743)；[Białkowski](https://arxiv.org/abs/1802.04115)

在选择连通例子时，还有一个现成的排除范围：在代数闭域上，无 Loewy 长度二的块时，有限表示型自入射代数之间的 \(k\)-线性稳定等价有标准导出提升。Li–Liu 的工作处理了非标准情形。因此，在这个范围内找不到所要求的非 Morita 型函子。[Li–Liu](https://arxiv.org/abs/2107.09393)

## 8. 另外两项可复查的计算

**对任意选择都不相容的 Morita 型商候选。** 令 \(C\) 为根基平方零的两顶点代数，每个顶点有一个环，两顶点间每个方向各有一支箭；令 \(A=C\ltimes DC\)。在 \(K^b(A\text{-proj})\) 中，先在第一个顶点、再在第二个顶点作左 tilting mutation。工作计算中，三个对称代数的 Cartan 矩阵依次为
\[
\begin{pmatrix}4&2\\2&4\end{pmatrix},\qquad
\begin{pmatrix}12&6\\6&4\end{pmatrix},\qquad
\begin{pmatrix}12&18\\18&28\end{pmatrix}.
\]
第一次以 \(-[P_1]+2[P_2]\) 替换 \([P_1]\)；第二次的重数也取二。原矩阵和两个新矩阵行列式都是 12。对称代数在顶点 \(i\) 去掉该投射模的 socle，Cartan 矩阵只在 \((i,i)\) 处减一。因此首项的两个商行列式都是 8，末项的两个商分别为 \(-16\) 和 0。两次极小左近似的重数已由第 34 节核实。因此任意匹配均因稳定 Grothendieck 群不同而不能给出这些商之间的 Morita 型稳定等价。对一般普通稳定等价不能直接套用此 Cartan 阻碍；第 2 节排除普通等价使用的是不可约箭头数。

**stable brick 的一阶自扩张不足以单独计数。** 对局部对称代数取基 \(1,x_1,\ldots,x_h,z\)，其中 \(h\ge2\)，\(x_ix_j=\delta_{ij}z\)，且根基消去 \(z\)。令 \(I=(x_2,\ldots,x_h)\)、\(U=A/I\)。有 \(\operatorname{ann}I=\langle x_1,z\rangle\)，故 \(\underline{\operatorname{End}}_A U\cong A/(I+\operatorname{ann}I)\cong k\)。由 \(0\to I\to A\to U\to0\)，\(\operatorname{Ext}^1_A(U,U)\cong\operatorname{Hom}_A(I,U)\)，后者由 \(x_j\mapsto b_jx_1\) 决定，维数 \(h-1\)。因此仅知道 stable brick 条件，并不能得到自扩张维数至少为嵌入维数 \(h\)；若要走这条计数路线，还需用整组简单像的生成性。

## 10. Morita 型稳定等价的自入射归约与等价命题

以下仍假定基域代数闭。去掉半单直和因子后，用 \(\ell(A)\) 表示全部简单模数，\(s(A)\) 表示非投射简单模数。设 \(A_F=eAe\) 是 Frobenius 部分，其中 \(Ae\) 的加性闭包由在 Nakayama 函子的所有正次幂下仍为投射模的投射模构成。对一个给定的 Morita 型稳定等价，有
\[
s(A)-s(B)=\ell(A)-\ell(B)=\ell(A_F)-\ell(B_F).
\]
两个角代数自入射，且限制所给等价仍是 Morita 型。若简单模 \(S\) 满足 \(eS=0\)，去掉投射双模直和项后的正合张量函子将它送到满足 \(fT=0\) 的真正简单模；反向张量函子把 \(T\) 送回 \(S\)。这给出角外简单模的双射，且双向保持投射性。角内顶点对应的原投射模都是投射内射模，如有简单投射内射模就给出半单块。因而全部未定的差数都来自角内。取零角时其简单模数约定为零。[Dugas–Martínez-Villa，Theorem 4.2](https://web.math.ucsb.edu/~asdugas/Research/MoritaSE.pdf)；[Hu–Xi，Lemma 2.4 与 Corollary 4.4 的证明](https://arxiv.org/pdf/1412.7301)

还有一次可选的归约。对一对自入射代数，若所给等价已经把若干简单模送到简单模，取两端由其余简单模对应的幂等元之和所定的角。Hu–Xi 在 §6.1 的构造仍给出 Morita 型稳定等价，双方同时去掉相同数目的简单模。所选顶点集在 Nakayama 置换下稳定，原不可分解投射模的 socle 仍保留在角中，故所得自入射角没有半单块。因此，以两端简单模总数为极小的一对反例具有下列性质：对两端之间任一 Morita 型稳定等价 \(F\)，任意简单模 \(S,T\) 和任意 \(n\in\mathbb Z\)，都有 \(F(S)\not\cong\Omega^nT\) 于稳定范畴。否则可先复合合冲的逆幂再取角。这给出一种有确切适用条件的归纳。[Hu–Xi，§6.1](https://arxiv.org/pdf/1412.7301)

对固定的一对代数，\(s(A)=s(B)\) 等价于以下每一项。

- 两端的 \(HH_0=A/[A,A]\) 维数相等。
- 两端整 Cartan 矩阵的单位 Smith 因子数相等，亦等价于完整 Smith 标准形相同（含零因子）。
- 两端 Cartan 矩阵在任意一个预先指定的域 \(K\) 上秩相同。这里 \(K\) 可以是 \(\mathbb Q\)，也可以是与基域特征无关的 \(\mathbb F_q\)。这是因为稳定 Grothendieck 群是整 Cartan 矩阵的余核，且已经保持。
- 对一个预先指定的偶数 \(2m\ge0\)，两端的 \(\dim HC_{2m}\) 相等。奇数次循环同调的维数已经保持。
- 在对称情形，普通中心维数相等，亦等价于投射中心维数相等。

前三项及对称情形见 [Liu–Zhou–Zimmermann，Proposition 4.1、Theorem 5.1、Corollary 5.2](https://www.lamfa.u-picardie.fr/alex/LiuZhouZimmermannRevised2.pdf)。偶数次循环同调的断言见 [König–Liu–Zhou，Theorem 9.6](https://math0.bnu.edu.cn/~liuym/paper/Koenig-Liu-Zhou-1.pdf)。

一个初等推论是，令 \(D=k[t]/(t^2)\)，则 \(C_{A\otimes D}=2C_A\)，故
\[
G_0^{\rm st}(A\otimes D)\otimes_{\mathbb Z}\mathbb F_2\cong\mathbb F_2^{\ell(A)}.
\]
因而两个双数扩张的这个群同维，也逐对等价于所求。若要求原等价在张量 \(D\) 后仍给 Morita 型稳定等价，这一附加要求会失败；已有两端简单模数相同、扩张后不存在这种等价的例子。[Bouc–Zimmermann，Theorem 14](https://www.lamfa.u-picardie.fr/alex/BZ-PSU3qrefereeb.pdf)

对所有代数闭域同时量化时，还可只考察有限域上的分裂基本模型。若有反例，选定分裂幂等元、根基的分角基、乘法、两个双模及其投射性和张量直和分解的矩阵证书。有限多个系数生成一个有限型整域，局部化后所有证书可在每个纤维核验，幂零根基、分裂半单商及每个 \(Ae_i\) 的维数保持。在闭点遂得到同一简单数差的有限域模型。反之，分裂模型扩到代数闭包保持这些性质。若从特征零反例出发，Chevalley 定理还表明每个充分大的素特征都存在某个这样的模型。这是关于反例存在性的推论。[Stacks Project，Chevalley 定理](https://stacks.math.columbia.edu/tag/054K)

## 16. 普通稳定等价下简单模像的可分次性

设 \(A\) 是有限维基本自入射代数，\(\mathcal S=\{X_1,\ldots,X_r\}\) 是其稳定模范畴中通过扩张生成的有限正交稳定砖组。取没有投射直和项的代表。若连通代数群 \(G\) 代数地作用于 \(A\)，则对每个 \(g\in G(k)\) 和每个 \(j\)，都有 \(A\)-模同构 \({}^{g}X_j\cong X_j\)。特别地，给定 \(A\) 的任一自由有限秩阿贝尔群分次，每个 \(X_j\) 都可以在这个分次下提升。将此结论用于普通稳定等价的简单模像时，仅在自入射的这一端做提升。[Koenig–Liu，Theorem 3.2、Corollary 2.8](https://arxiv.org/pdf/1009.1427)

固定 \(j\)，在固定的向量空间上记 \(Y_g={}^{g}X_j\)。普通 \(\operatorname{Hom}_A(X_i,Y_g)\) 是一族线性方程的核，故维数上半连续。经投射模分解的映射组成复合映射
\[
\operatorname{Hom}_A(X_i,A)\otimes_k\operatorname{Hom}_A(A,Y_g)\longrightarrow\operatorname{Hom}_k(X_i,Y_g)
\]
的像。第二因子由在 \(1\) 处取值平凡化，复合矩阵的系数是 \(g\) 的正则函数，故像的维数下半连续。于是在单位元的某个开邻域上，\(i\ne j\) 的稳定 Hom 仍为零，\(i=j\) 的维数至多一。对每个非零稳定对象 \(Y\)，至少有一个 \(\underline{\operatorname{Hom}}(X_i,Y)\ne0\)，否则扩张生成性将给出 \(\underline{\operatorname{End}}(Y)=0\)。所有 \(Y_g\) 都是非投射不可分解模，故对角的稳定 Hom 维数恒为一。缩小邻域后，普通 Hom 的维数至多为单位元处的维数，投射分解部分的维数至少为单位元处的维数。这两个差的维数相等，故两项分别为常数。普通 Hom 的核族因而为向量丛；恒等映射可局部延拓为一个截面，且其行列式在单位元处非零。因此 \(X_j\) 的同构类稳定子包含一个开邻域。连通性给出整个 \(G\)。当 \(G\) 是环面时，模同构类的不变性给出真正的环面线性化，故给出多分次提升。[Rouquier，Proposition 5.1](https://www.math.ucla.edu/~rouquier/papers/autograd.pdf)

**有限覆盖的计数。** 设 \(A\) 有上述分次，将其沿满射降为有限阿贝尔群 \(G\) 的分次，设本原幂等元齐次且简单模可集中在零次。令 \(\Gamma\) 为对应的分次覆盖代数，其模就是 \(G\)-分次 \(A\)-模。把每个 \(X_i\) 的提升降到 \(G\)-分次，并取全部 \(|G|\) 个分次平移。这些对象在 \(\underline{\mathrm{mod}}\,\Gamma\) 组成一个恰有 \(|G|r\) 项的 simple-minded system。事实上，两个可分次模间的普通稳定 Hom 是各次分次稳定 Hom 的直和。对投射分解理想也成立，因为可经由若干份 \(A\) 分解，再将前后两个态射逐次分解。稳定砖的恒等映射已占据零次的一维，其他次数全为零。这给出正交性及项数。有限覆盖的上拉正合、保投射，将每个 \(X_i\) 送到其全部平移的直和。每个覆盖上的简单模都是下层简单模上拉的直和项，故上述对象通过扩张生成全范畴。这里用到正交砖组的扩张闭包对直和项封闭。[Dugas，Lemmas 2.6–2.7](https://arxiv.org/pdf/1207.7338)

因此，只要覆盖代数的每个 simple-minded system 都有 \(|G|s(A)\) 项，就可对所有普通稳定等价于 \(A\) 的代数 \(B\) 得到 \(s(B)=s(A)\)（此处 \(A\) 无半单块）。这个推论不用构造 \(B\) 的分次。

## 25. 自稳定等价的轨道与 simple-minded system 的基数

在同一稳定范畴内，两组给定的 simple-minded systems（以下简记为 SMS）未必在同一个自稳定等价轨道。Koenig–Liu 的 Examples 3.4、6.3 使用的正是第 2 节的三边 Brauer 树。取三边、重数一的星形代数 \(A=kC_3/J^4\)，记 \(M(i,l)\) 为从顶起组成因子依次为 \(i,i+1,\ldots,i+l-1\) 的不可分解模，指标模三计算。这里仅用从顶起的编号固定箭的方向。两组具体的 SMS 是
\[
\mathcal S=\{M(1,1),M(2,1),M(3,1)\},\qquad
\mathcal T=\{M(1,1),M(2,2),M(3,3)\}.
\]
第二组可由三边路径所对应的 Brauer 树代数的简单模经 Morita 型稳定等价得到。稳定 AR 箭图有三排，长度 \(1,3\) 的对象各有一支不可约入箭，长度 \(2\) 的对象各有两支。在稳定范畴中，这些箭分别来自相邻长度的自然满射和根基嵌入。故两组的入度多集分别为 \(\{1,1,1\}\) 和 \(\{1,1,2\}\)。加性自等价保持不可分解对象间是否有不可约态射，无法将两组互送。原文共列出五个 SMS，恰分成大小为二、三的两个轨道，全部有三项。[Koenig–Liu，Examples 3.4、6.3](https://arxiv.org/pdf/1009.1427)

对自入射、无半单块的代数 \(A\)，Chan–Koenig–Liu 说明，来自 Morita 型稳定等价的简单模像，在 Morita 型稳定自等价群作用下的轨道，与 \(A\) 的 Morita 型稳定等价伙伴的 Morita 等价类一一对应。核心是 Linckelmann 的简单模判据：两个实现同一轨道的来源代数之间，复合得到把全部简单模对应起来的 Morita 型稳定等价，于是来源代数 Morita 等价。因此，要求这些轨道合成一个已经意味着所有这样的伙伴都 Morita 等价于 \(A\)。所需的 AR 结论只要求不同轨道中的系统也有相同基数。表示有限自入射情形中，每个 SMS 都来自某个伙伴，各轨道中系统的项数都等于简单模数。轨道自身的大小可以不同。[Chan–Koenig–Liu，预印本 Theorem 2.8、Corollaries 4.3–4.6](https://arxiv.org/pdf/1305.2576)；[Linckelmann 判据的陈述及应用](https://doi.org/10.1016/j.jalgebra.2016.05.018)

**拟阵交换与 mutation。** 即使把候选集合限制为确实可嵌入 SMS 的对象，同一三边星形代数的 SMS 也不满足拟阵的基交换公理。取 \(\mathcal S\) 和 \(\Omega\mathcal S\)；后者是长度三的三个对象。删去 \(\mathcal S\) 的任一项后，留下两个不同的简单模。任何长度三对象的顶和 socle 是两个不同简单模，必有一个在剩下的二者中。相应的商映射或嵌入在稳定范畴非零。故从 \(\Omega\mathcal S\) 取任何一个成员补入，都破坏正交性。Chan–Koenig–Liu 证明表示有限自入射代数的 SMS 可以由简单模组逐次 mutation 得到；一次不可约 mutation 也可能改变多个对象，不受上面的交换反例影响。[Chan–Koenig–Liu，§5](https://arxiv.org/pdf/1305.2576)

mutation 连通性本身也不能作一般假设。设 \(P\) 为八阶二面体群，在特征二，\(kP\) 上的 SMS 恰是单个不可分解 endotrivial 模，它们都由张量 Morita 型稳定自等价互送。对单项系统，一次非空 mutation 只能给出合冲或余合冲。但 endotrivial 模群为 \(\mathbb Z^2\)，\(\Omega k\) 的幂只生成一个循环子群。因而同一稳定自等价轨道已经可以横跨多个 mutation 连通分支。[Chan–Koenig–Liu，Remark 2.10](https://math0.bnu.edu.cn/~liuym/paper/Chan-Koenig-Liu.pdf)；[Carlson–Thévenaz](https://doi.org/10.1007/s00222-004-0385-0)；[Dugas，§6 Example 4，含一个三维模的显式构造](https://arxiv.org/pdf/1207.7338)

更强的障碍来自项目第 4 节的 Bouc–Zimmermann 例子。取 \(\mathrm{PSU}(3,3)\) 的特征三主块 \(A\) 及其 Brauer 对应块 \(B\)，记 Morita 型稳定等价为 \(F\)。普通中心作为代数不同构，故两块不导出等价。若 \(F(\operatorname{sim}B)\) 可由 \(\operatorname{sim}A\) 经有限次标准 SMS mutation 得到，则对称性及 Dugas 的 Okuyama 倾斜构造，使每一步都可从当前的简单模来源提升到导出等价。遂有导出等价于 \(A\) 的对称代数 \(C\)，其简单模在诱导的 Morita 型稳定等价下恰给出 \(F(\operatorname{sim}B)\)。与 \(F^{-1}\) 复合再应用 Linckelmann 判据，便得 \(B\) Morita 等价于 \(C\)，矛盾。即使将两端限为来自 Morita 型等价的系统，普遍的 mutation 连通性仍会失败。[Bouc–Zimmermann](https://arxiv.org/abs/1501.01461)；[Dugas，§5 与 §6 Example 4](https://arxiv.org/pdf/1207.7338)

## 31. 只匹配一个系统成员的归约

设 \(A\) 为无半单块的基本对称代数，\(\mathcal S\) 为其稳定范畴中的一个 SMS。若有一个稳定自等价把 \(\mathcal S\) 的至少一项送到简单模 \(S_i\)，记变换后的系统为 \(\mathcal T\)。令 \(e=1-e_i\)。Zhen Zhang 的 Theorems 2.17、3.4 给出：在 \(S_i\) 的双侧稳定正交范畴上取文中构造的三角结构，它与 \(\underline{\mathrm{mod}}\,eAe\) 三角等价，\(\mathcal T\setminus\{S_i\}\) 对应于其中的一个 SMS。\(eAe\) 仍对称，若 \(e\ne0\)，每个保留顶点的投射模仍有非零且在根基中的原 socle 元，故没有半单块。这一步把简单模数和给定系统的项数各减一。若原来只有一个简单模，则任何含它的系统只能有这一项，因为每个非投射模从简单模收到非零稳定映射。[Zhang，Theorems 2.17、3.4 及 Proposition 3.11](https://arxiv.org/pdf/2606.16081)

因此，若存在一个对称代数上的 SMS 项数与简单模数不同，取简单模数最少的这类代数，则其中每个项数错误的系统与简单模组在任何稳定自等价作用下都没有共同成员。表示有限时 Zhang 的 Corollary 3.10 用 \(\tau^r\Omega^t\) 找到一个可匹配的成员，Proposition 3.11 据此给出一个计数证明。表示无限时，这两个函子已不足：第 25 节的八阶二面体群代数为对称代数，\(\tau=\Omega^2\)，其三维 endotrivial 模的单项系统与 \(\{\Omega^n k\}\) 没有公共对象。允许用它的逆模张量后，便能把这一项送到 \(k\)。第 33–35 节给出一般对称情形的否定答案。上面关于最小计数反例的必要条件仍然成立。[Zhang，Corollary 3.10](https://arxiv.org/pdf/2606.16081)；[Dugas，§6 Example 4](https://arxiv.org/pdf/1207.7338)

第 25 节的两个多项例子均支持这种较弱的匹配。Brauer 星上的 \(\mathcal S,\mathcal T\) 已共同含 \(M(1,1)\)。在 \(\mathrm{PSU}(3,3)\) 的例子，Sylow 3-子群 \(P\) 具有平凡交性质。向 \(N_G(P)\) 作 Green 对应给出所用的 Morita 型稳定等价；平凡模限制后仍为不可分解、顶点为 \(P\) 的平凡模，所以此等价也已经匹配了一个简单模。这里整个系统既不能由 Morita 型稳定自等价匹配，也不能从简单模组作有限次标准 mutation 得到。对于 Morita 型稳定等价，删除已匹配的简单模有第 10 节的 Hu–Xi 限制构造，可以保留 Morita 型这个额外条件。[Bouc–Zimmermann，§2](https://arxiv.org/pdf/1501.01461)；[Hu–Xi，§6.1](https://arxiv.org/pdf/1412.7301)

## 33. 一个系统成员也不能匹配的对称代数

第 31 节提出的普遍单项匹配命题有反例。下面两端都是代数闭域上的对称 Brauer graph algebras，且导出等价。任取两端的简单模 \(S,T\)，不存在把 \(S\) 送到 \(T\) 的加性稳定等价。因此，固定一个由导出等价得到的 Morita 型稳定等价 \(F\)，系统 \(F(\operatorname{sim} B)\) 的任何成员均不能由 \(A\) 的稳定自等价送到简单模。两端都满足第 21 节的 \((*)\)，也都有四个简单模。

**构造。** 两图的半边集都是 \(\mathbb Z/8\)，设 \(\varphi(h)=h+1\)。以 \(\iota\) 配对半边，以 \(\sigma=\iota\varphi\) 给出图顶点处的循环次序，复合从右到左。取
\[
\begin{array}{c|c|c}
 &\iota&\sigma\\ \hline
 A&(0\,4)(1\,5)(2\,6)(3\,7)&(0\,5\,2\,7\,4\,1\,6\,3)\\
 B&(0\,2)(1\,3)(4\,6)(5\,7)&(0\,3\,6\,5\,4\,7\,2\,1).
\end{array}
\]
两图各有一个顶点、四条边，顶点重数为一；均有图环，故均非二分图。面置换 \(\iota\sigma=\varphi\) 为一个八轮换（另一约定用共轭的 \(\sigma\iota\)）。因此两图的面都只有一个，周长八。Opper–Zvonareva 的 Theorem A 给出相应非局部 Brauer graph algebras 导出等价，Rickard 的结论给出 Morita 型稳定等价。这里用的是 Brauer 图中的环；代数的箭图顶点由四条图边给出。[Opper–Zvonareva，Theorem A](https://arxiv.org/pdf/2103.12049)；[Rickard 结论及其 Morita 型表述](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2C225962EB0088543F7A8855651F90A1/S0027763000010199a.pdf/derived-equivalences-and-stable-equivalences-of-morita-type-i.pdf)

**逐项检验。** 记 \([h]=\{h,\iota h\}\)。代数的箭为 \(a_h:[h]\to[\sigma h]\)，本段路径按发生顺序从左向右书写。接在 \(a_h\) 后的两支箭为 \(a_{\sigma h}\) 和 \(a_{\iota\sigma h}\)，只有前者的乘积非零。记 \(C_h=a_h a_{\sigma h}\cdots a_{\sigma^7 h}\)。在路径代数的箭理想 \(J_Q\) 下，极小关系空间 \(I/(J_QI+IJ_Q)\) 的一组基为
\[
a_h a_{\iota\sigma h}\quad (h\in\mathbb Z/8),\qquad
 C_h-C_{\iota h}\quad (\text{每条边取一个代表 }h).
\]
八条二次关系是不同单项式。每个八次关系的两条路径都不含禁二次子路径，并且与其他边的八次关系有不同起点，故这些八次关系也极小。在 \(C_ha_h\) 中以 \(C_{\iota h}\) 代换 \(C_h\)，所得路径末尾是禁二次路径，故九次零关系已由上述关系推出。[Brauer graph algebra 的关系表示，Soto，§1.1](https://arxiv.org/pdf/2305.06019)

二次零关系 \(a_ha_{\iota\sigma h}\) 的终点是 \([\sigma\iota\sigma h]=[\varphi^2h]=[h+2]\)。在 \(A\) 中它从不回到起点。在 \(B\) 中，恰在 \(h=0,1,4,5\) 时回到起点，即每条边各一次。每个简单模本来还有一个首尾相同的八次关系。由极小投射分解的第二项计数，得到
\[
\dim_k\operatorname{Ext}_A^2(S,S)=1\quad\text{对每个简单 }S,\qquad
\dim_k\operatorname{Ext}_B^2(T,T)=2\quad\text{对每个简单 }T .
\]
在对称代数的稳定范畴中，\(\Omega\) 为 Serre 函子。因此任意 \(k\)-线性加性等价都与 \(\Omega\) 自然交换，保持此维数。

甚至容许非 \(k\)-线性的加性等价，也有同一障碍。对不可分解对象 \(X\)，Serre 对象 \(\mathbb SX\) 的同构类可由加性范畴刻画为唯一容许下列态射的不可分解对象 \(Y\)：存在非零 \(f:X\to Y\)，使每个从 \(Y\) 到不可分解对象的非同构 \(g\) 都满足 \(gf=0\)。存在性由 Serre 对偶对 \(\operatorname{End}(X)/\operatorname{rad}\) 上非零泛函给出（对非同构 \(g:\mathbb SX\to Z\) 和任意 \(p:Z\to\mathbb SX\)，\(pg\) 属于根基）。唯一性也由 Serre 配对得到，因为对任意非零 \(f:X\to Y\)，存在 \(g:Y\to\mathbb SX\) 使其 Serre 迹在 \(gf\) 上非零。于是加性等价逐对象保持 \(\Omega^2 X\) 的同构类。对简单模 \(S\)，\(\underline{\operatorname{Hom}}(\Omega^2S,S)\) 在目标稳定端环 \(\underline{\operatorname{End}}(S)=k\) 上的维数是内在的，即使端环的同构带有域自同构，该维数仍保持。

本例也限制了用局部图变换来实现中间步骤的办法。第一张图的 \(\sigma,\iota\) 交换，第二张不交换。由 Soto 的 Remark 1.18 使用的半边置换论证，从交换的一端作 generalized Kauer moves 仍保持交换性，逆向操作同样适用。因此这两张图不能由此类变换连接。这项判断仅涉及指定的图变换。[Soto，Remark 1.18](https://arxiv.org/pdf/2305.06019)

同一例子的简单模总数却可以从稳定 AR 箭图直接读出。对于每个面周长均至少为三的表示无限 Brauer graph algebra，\(2s(A)\) 等于稳定 AR 箭图中所有秩至少二的管的秩之和。每个奇周长 \(p\) 的面给出秩 \(p\) 的一条管，每个偶周长 \(p\) 的面给出秩 \(p/2\) 的两条管；总周长是图边数的两倍。在上面的例子中，两条秩四的管给出 \(s(A)=4\)。这说明在这样的 Brauer 图之间计数，不依赖于找到对应的简单模。[Duffield，Theorem 4.5](https://arxiv.org/pdf/1509.02478)

**两端均满足 \(J^4=0\) 的版本。** 在半边集 \(\mathbb Z/18\) 上仍用 \(\varphi(h)=h+1,\ \sigma=\iota\varphi\)，用下列各行的九对定义 \(\iota\)：
\[
\begin{aligned}
 &(0,9),(1,16),(2,5),(3,12),(4,13),(6,15),(7,10),(8,17),(11,14),\\
 &(0,13),(1,6),(2,15),(3,8),(4,11),(5,16),(7,12),(9,14),(10,17).
\end{aligned}
\]
两行的 \(\sigma\) 均由六个三轮换组成，每条边的两个半边属于不同的三轮换。现将每条边都细分一次，所有顶点取重数一。所得两图均连通、二分、无图环、无重边，具有六个三价点、九个二价点及一个周长 \(36\) 的面。因此两代数导出等价，均有十八个简单模，且 \(J^4=0\ne J^3\)。

在这一个面的有向周界上，以 \(2h,2h+1\) 记旧位置 \(h\) 细分后的两个位置。若原来 \(h,h'\) 配对，新的配对为 \(2h\leftrightarrow2h'+1,\ 2h+1\leftrightarrow2h'\)（位置模 \(36\)）。逐边比较两次出现之间较短的循环距离，第一图所得距离集合为 \(\{5,7,17\}\)，第二图为 \(\{9,11,13,15\}\)。这些距离是各简单模的自扩张不变量。具体地，设 \(a_n=\dim_k\operatorname{Ext}^n(S,S)\)，取 \(a_0=1,\ a_{-1}=0\)。对无截断边、无图环和重边、重数一的图，Green–Schroll–Snashall–Taillefer 的极小分解公式表明：第 \(n\) 项相较第 \(n-2\) 项多出由两侧 Green walk 各走 \(n\) 步得到的两个投射模。因此最小的 \(n\ge1\) 使 \(a_n>a_{n-2}\)，正是从某一次出现沿周界再到达该边的最短正步数。这里集合不交，两端不能匹配任意一项。该计算使用全部次数的自扩张，以及本节对 Serre 对象的加性刻画。[Green–Schroll–Snashall–Taillefer，预印本 Theorem 7.4](https://arxiv.org/pdf/1302.6413)

## 34. 只含两个简单模且一端根基立方为零的反例

第 8 节的两次 tilting mutation 也给出单项匹配的反例，并可补全当时留下的极小近似计算。取两个箭图顶点，各放一支 loop，另在两顶点之间各放一支互相反向的箭。令 \(C=kQ/J_Q^2\)，\(A=T(C)=C\ltimes DC\)。则 \(A\) 是十二维基本对称代数，\(J(A)^2=\operatorname{soc} A,\ J(A)^3=0\)。其不可分解投射模记为 \(P,Q\)，\(\dim\operatorname{End}(P)=\dim\operatorname{End}(Q)=4\)，\(\dim\operatorname{Hom}(P,Q)=2\)。模同态的复合以下按通常的右向左约定。

在 \(K^b(A\text{-proj})\) 中，取基 \(f_1,f_2\) 张成 \(\operatorname{Hom}(P,Q)\)。对角角中的根基消去非对角 Hom，因为 \(J(A)^2\) 集中在两个对角角。故 \(f=(f_1,f_2)^{\mathsf t}:P\to Q^2\) 是极小左 \(\operatorname{add}(Q)\)-近似。将两项复形 \(X=[P\xrightarrow f Q^2]\) 放在次数 \(-1,0\)，第一次变异给出 \(X\oplus Q\)。对称性及 silting mutation 定理使每次变异都得到 tilting complex。[Aihara–Iyama，Example 2.8、Theorem 2.31](https://arxiv.org/pdf/1009.3370)

令 \(E=\operatorname{End}(Q)\)。复合 \(\operatorname{Hom}(Q,P)\times\operatorname{Hom}(P,Q)\to\operatorname{soc}E\) 是到一维 socle 的完美配对，可用原箭与对偶箭的乘积直接检验。因此
\[
\operatorname{Hom}_{K^b}(Q,X)=E^2/f\operatorname{Hom}(Q,P)
     =E^2/(\operatorname{soc}E)^2.
\]
\(X\) 的任一链端同态给出 \(r:P\to P,\ H:Q^2\to Q^2\)，满足 \(Hf=fr\)。设 \(r\) 的剩余标量为 \(\lambda\)。由 \(f_1,f_2\) 线性无关，得 \(\overline H=\lambda I_2\) 于 \(E/\operatorname{rad}E\) 上。反过来，每个元素全在 \(\operatorname{rad}E\) 中的矩阵 \(H\) 都给出链映射 \((0,H)\)。剩余标量为零的这些链端同态为根基端同态，零伦映射的剩余标量也为零。因此上述 Hom 作为 \(\operatorname{End}_{K^b}(X)\)-模的顶恰为 \(k^2\)：两个标准列向量给出基，所有根基列都由根基矩阵作用在这两列上得到。极小左近似遂为 \(Q\to X^2\)，两分量是度零项的两个标准列向量。写 \(Y\) 为该态射的锥，第二次变异给出 \(X\oplus Y\)。

在 \([P],[Q]\) 基中，\([X]=(-1,2),[Y]=(-2,3)\)。记两次变异后的基本端同态代数的反环为 \(A_1,B\)。用原 Cartan 型计算 Euler 配对，依次得到
\[
C_A=\begin{pmatrix}4&2\\2&4\end{pmatrix},\qquad
C_{A_1}=\begin{pmatrix}12&6\\6&4\end{pmatrix},\qquad
C_B=\begin{pmatrix}12&18\\18&28\end{pmatrix}.
\]
因 tilting complex 在非零悬移处互无 Hom，这些 Euler 配对就是实际的 Hom 维数。特别地，第 8 节的三个 Cartan 矩阵及四个 socle 商行列式均得到验证。

若有加性稳定等价将 \(A\) 的一个简单模送到 \(B\) 的简单模，两者的双侧稳定正交范畴也加性等价。Zhang 的 Theorem 3.4 分别将它们写为删去相应顶点后两个角代数的稳定范畴。两个角都是基本局部对称代数。在 \(A\) 一端，角的维数无论如何都是 \(4\)；在 \(B\) 一端则是 \(12\) 或 \(28\)。这些角无 nodes：对局部非半单对称代数的不可分解投射模 \(L\)，若其长度大于二，则简单 socle 到 \(\operatorname{rad}L\) 的嵌入非分裂，且不能经过投射模分解。否则因投射模亦为内射，能延拓为 \(L\to\operatorname{rad}L\)，该映射在本质 socle 上非零，从而必须单射，与长度矛盾。这排除了简单模出发的几乎裂序列以投射模为中项。四个角也无半单块。由 Martínez-Villa 的 Theorem 2.1，普通加性稳定等价必须保持其稳定 Grothendieck 群，而长度 \(d\) 的基本局部代数的该群为 \(\mathbb Z/d\)。故两个端点的任何简单模都不能匹配。[Zhang，Theorem 3.4](https://arxiv.org/pdf/2606.16081)；[Martínez-Villa，Theorem 2.1](https://doi.org/10.1080/00927872.1990.12098256)

这个例子同时给出有中间代数的正面结果。\(A,A_1\) 之间可以匹配一个简单模，\(A_1,B\) 之间也可以。对改动 \(P_i\) 的不可约 tilting mutation，其余顶点的投射模到 \(S_i\) 的 Hom 都为零。对两项 tilting complex 用 \(\operatorname{RHom}(-,S_i)\)，只有被变异直和项的一处贡献一维，故导出等价把 \(S_i\) 送到新简单模的同调平移。再复合恰当的合冲便得到所需的匹配。这里两个端点已经证明没有直接匹配，所以在允许更换等价的意义下，这条两步链的长度确为最短。

## 35. 加权路径给出的角代数检验

还有一个只有三个简单模、两端均为 Brauer graph algebra 的反例。取路径上依次排放的顶点重数分别为 \((2,3,5,7)\) 与 \((3,7,2,5)\)。两图的重数多集相同，均是二分树且只有一个周长六的面，故由 Opper–Zvonareva 的 Theorem A 导出等价。重数有多个大于一，这里不使用有限表示型的 Brauer 树代数分类。[Opper–Zvonareva](https://arxiv.org/pdf/2103.12049)

若顶点重数依次为 \(a,b,c,d\)，三条边对应的 Cartan 矩阵为
\[
 \begin{pmatrix}a+b&b&0\\ b&b+c&c\\0&c&c+d\end{pmatrix}.
\]
删去一条边对应的幂等元所得角的 Cartan 矩阵就是删去对应行列的主子矩阵。依次计算三个二阶主子式得到
\[
\{71,60,31\}\quad\text{与}\quad\{59,70,41\}.
\]
每个补角仍然对称，其每个投射模因对角元至少四而有长度大于二。第 34 节的 socle 到根基嵌入论证同样适用于非局部对称代数的每个不可分解投射模，故这些角没有 nodes 和半单块。各主子式都是正数，分别给出相应稳定 Grothendieck 群的阶。两组数无交集，所以任意一对简单模都无法在普通加性稳定等价下匹配。

这一检验还可用于任意重数为两两不同素数的树。沿一条边删除后，令 \(U,U^c\) 为两个分量的图顶点集，\(m_v\) 为顶点重数。补角的 Cartan 行列式为
\[
  \left(\prod_v m_v\right)
  \left(\sum_{v\in U}\frac1{m_v}\right)
  \left(\sum_{v\notin U}\frac1{m_v}\right).
\]
因为 Cartan 矩阵为无向顶点–边关联矩阵的加权 Gram 矩阵，对树的每个连通分量用 Cauchy–Binet 展开，删去任一行的极大方阵行列式均为 \(\pm1\)。单点分量贡献一。对相同的重数集合，两个这样的行列式相同，意味着一个子集的倒数和等于另一个子集或其补集的倒数和。子集由其倒数和唯一确定：乘以所有素数之积，再逐一模每个素数即可。故任何可匹配的边都必将带素数标签的顶点集分成同一对无序子集。

**直接比较简单模类的阶。** 仍取三边路径，把两端的顶点重数改为 \((1,4,2,3)\) 与 \((2,1,3,4)\)，仍由相同的分类定理得到导出等价。现在连取角都可省去。按边的顺序有
\[
 C_A=\begin{pmatrix}5&4&0\\4&6&2\\0&2&5\end{pmatrix},
 \qquad C_B=\begin{pmatrix}3&1&0\\1&4&3\\0&3&7\end{pmatrix}.
\]
两矩阵的行列式都是 \(50\)。在 \(\mathbb Z^3/C\mathbb Z^3\) 中，标准基向量 \(e_i\) 的类的阶等于使 \(nC^{-1}e_i\) 为整向量的最小正整数 \(n\)。两边的伴随矩阵分别为
\[
 \begin{pmatrix}26&-20&8\\-20&25&-10\\8&-10&14\end{pmatrix},
 \qquad
 \begin{pmatrix}19&-7&3\\-7&21&-9\\3&-9&11\end{pmatrix}.
\]
故三种简单模类的阶依次是 \(25,10,25\) 与 \(50,50,50\)。两端的稳定 Grothendieck 群均为循环群 \(\mathbb Z/50\)，但两组类的阶没有交集。无 nodes 可由第 34 节的引理及 Cartan 对角元均大于二看出。Martínez-Villa 的 Theorems 1.7、2.1 在这种自入射情形给出的群同构正是 \([X]\mapsto[F(X)]\)：精确序列给出的关系在传输后只差投射项。因而普通加性稳定等价也必须保持每个对象类的阶。还有一个交叉检验：两边删点主子式分别为 \(26,25,14\) 和 \(19,21,11\)，同样不相交。[Martínez-Villa，Theorems 1.7、2.1](https://doi.org/10.1080/00927872.1990.12098256)

这个“阶不相交”的检验有算术限制。若稳定 Grothendieck 群有自由部分，每组简单模都含至少一个无限阶的类，因为它们生成全群。若它是有限阿贝尔 \(p\)-群，把它满射到阶等于其指数的循环群，生成集必有一个成员满阶。因此在这两种情形，单靠类的阶不能排除所有匹配。

## 37. 允许中间伙伴的归约

固定无半单块的对称代数 \(A\)。以其 Morita 型稳定等价伙伴的 Morita 等价类为顶点；若两者间存在一个 Morita 型稳定等价，能将某个简单模送到简单模，则连边。不要求一条路径上的各步相互复合后给出最初指定的函子。第 25 节的轨道对应说明，这也可看成比较来自这些伙伴的简单模像系统，允许在各自的稳定 Picard 群轨道中选代表。第 33–35 节证明这张图一般不是完全图；第 34 节给出距离恰为二的一对顶点。

若每个这样的图都连通，则对称代数之间的 Morita 型稳定 AR 猜想成立。事实上，若有反例，在所有反例中令两端简单模数的**较小者** \(r\) 尽可能小。从有 \(r\) 个简单模的顶点沿一条通往项数不同者的路径行走。第一次发生变化的边两端的数目为 \(r,s\)，其中 \(s\ne r\)。Hu–Xi 的限制构造删除匹配项后得到较小的反例：可删去它匹配的简单模（或同时删去全部匹配项），两端减少相同的正整数，且其余角无半单块。若一端的简单模全部匹配，余下另一端不能再有未匹配简单模，因为简单模像系统扩张生成并检测所有非投射对象。于是较小者严格小于 \(r\)，矛盾。该归纳没有对中间伙伴的维数或其简单模数加上界。[Hu–Xi，§6.1](https://arxiv.org/pdf/1412.7301)

可以进一步先将导出等价的顶点合并，因为这类顶点的简单模数相同。对合并后的图，只需要求每个 Morita 型稳定等价类的各顶点能被上述边连通。同一证明仍成立。在第 25 节的 Bouc–Zimmermann 例子中，一条真实的匹配边能跨越两个不同的导出等价类；第 33 节的两个端点则属于同一导出等价类。**合并后是否总连通仍未知。** 这个问题只涉及计数所需的简单模像系统；若考虑任意抽象 SMS，还要另外处理其简单模来源问题。对一般自入射 Morita 型伙伴，用第 10 节的版本删除两端已经对应的 Nakayama 轨道即可做相同的条件归纳。

## 68. 简单模像的组成支撑与经投射分解的映射

设 \(F:A\text{-mod}\to B\text{-mod}\) 和 \(G\) 是给定的对称代数间 Morita 型稳定等价所对应的一对正合张量函子，选取双侧伴随的代表，去掉半单块且两端基本。写 \(U_i=F(S_i)\)，\(D,E\) 分别为 \(F,G\) 在普通组成向量上的矩阵，令 \(Q_{ij}=\dim\mathcal P_B(U_i,U_j)\)。\(Q\) 对称，由第 43 节的范数伴随可得。若选部分指标 \(I\)，\(D_I\) 表示相应列，\(J\) 是这些列的非零坐标之并。对称矩阵的负惯性指数记作 \(n_-\)。则
\[
 |I|-|J|\ \le\ \dim_{\mathbb R}\ker D_I\ \le\ n_-(C_A)+n_-(Q_{II}) .
\]
特别，若 \(C_A\) 与 \(Q_{II}\) 都半正定，则这些简单模像的组成向量线性无关，可从每个像中选出一个组成因子使所得简单模两两不同。这在普通两两 Hom 正交的子族上只要求 \(C_A\) 半正定，因为此时 \(Q_{II}\) 是非负对角矩阵。

由伴随，\(GF(S_j)\) 中投射 \(P_i\) 的重数（扣除 \(S_j\) 直和项）等于 \(\dim\operatorname{Hom}_B(U_i,U_j)-\delta_{ij}=Q_{ij}\)，这里用了对称代数上 \(\operatorname{soc}P_i\cong S_i\)。所以 \(ED=1+C_A Q\)。将 \(x\in\ker D_I\) 用零延拓到全部指标，有 \(x=-C_A Qx\) 及 \(x^{\mathsf T}Qx=-(Qx)^{\mathsf T}C_A(Qx)\)。在此核中取对 \(Q\) 非负且余维至多 \(n_-(Q_{II})\) 的子空间。映射 \(x\mapsto Qx\bmod\ker C_A\) 在该子空间上单射，像对于 \(C_A\) 的非退化商型为非正子空间，故其维数至多为 \(n_-(C_A)\)。这给出上界；下界来自 \(D_I\) 只使用 \(J\) 中的行。若 \(D_I\) 列独立，则某个满阶子式非零，其行列式展开给出所需的组成因子匹配。

例如 \(A=T(k(1\to2))\) 的合冲自稳定等价将两个简单模送到两个长度为二的投射根基，二者的组成向量都是 \((1,1)^{\mathsf T}\)。两个模自身的普通端环均为 \(k\)，它们之间两个方向的 Hom 各有一维，均经投射分解。因此 \(C_A\) 正定，而 \(Q=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\) 恰有一个负特征值，且 \(\dim\ker D=1\)。这是实际 Morita 型稳定等价中出现的秩亏缺，两端单模数仍然相同。一般反例若在 \(A\) 端单模较多且 \(C_A\) 半正定，则该差至少要求 \(Q\) 有同样多个负特征值。双侧伴随的使用见 [Dugas–Martínez-Villa](https://web.math.ucsb.edu/~asdugas/Research/MoritaSE.pdf)。

## 97. 两组简单像之间的顶、socle 和匹配

以 \(S_i,T_j\) 表示两个无半单块的基本对称代数的单模，\(F,G\) 表示稳定范畴中的互逆等价。令 \(U_i,V_j\) 分别为 \(F S_i,G T_j\) 的无投射项代表。矩阵
\[
 D_{ij}=\dim\underline{\operatorname{Hom}}(F S_i,T_j)
        =[\operatorname{top}U_i:T_j]=[\operatorname{soc}V_j:S_i]
\]
同时记录了两边的顶和 socle。这里对两边至少有一个端点是简单模，因此经过投射分解的态射必为零。若各 \(U_i\) 都有简单顶，则行和皆一，各列非零，故 \(s(A)\ge s(B)\)。若另知各 \(V_j\) 有简单 socle，则列和也都为一，得到双射。对普通 \(k\)-线性稳定等价也能作同样的比较。

试图仅用双向的零次稳定 Hom 构造匹配，有如下连通非局部反例。取 \(t\ge3\)，在有向箭图中取点 \(p,q,i\ (1\le i\le t)\) 及箭 \(a_i:p\to i,\ b_i:i\to q\)，路径从左向右写。给线性空间 \(W=k^2\) 选取向量 \(u_i\)，使 \(ku_i\) 两两不同；把所有长度二路径 \(a_i b_i\) 所张空间模去映射 \(a_i b_i\mapsto u_i\) 的核，得代数 \(C\)。\(A=T(C)\) 基本、连通、对称且 \(J^4=0\)。比较其普通单模组与 \(\Omega^2\) 送出的系统；这是同一代数的 Morita 型自稳定等价。

取右模 \(P_j=e_jA\)。对每个臂点 \(i\)，左乘 \(b_i\) 给 \(P_q\to\operatorname{rad}P_i\) 的投射盖，像的基为 \(b_i,a_i^*,e_i^*\)，其中星号表示平凡扩张中相应的对偶向量。取 \(r_i\in W^*\) 生成消去 \(u_i\) 的一维空间，则
\[
 \Omega^2 S_i =r_iA=\operatorname{span}\{r_i,\ b_j^*\ (j\ne i),\ e_q^*\}.
\]
事实上，\(r_i a_j=r_i(u_j)b_j^*\)，在 \(j\ne i\) 时系数非零，且 \(b_j^*b_j=e_q^*\)。该空间被左乘 \(b_i\) 消去，其维数 \(t+1\) 恰为核维数，因为 \(P_q\) 维数为 \(t+4\)。每个这样的 \(\Omega^2 S_i\) 都有同一个简单顶 \(S_p\)，也都嵌在 \(P_q\) 中从而有同一个简单 socle \(S_q\)。故这 \(t\) 个对象在原单模组中通过任一方向的稳定 Hom 都至多邻接两个对象。Hall 条件可亏缺任意给定的数量，即使两组确由 Morita 型稳定等价相联。它们的中间层却各自遗漏不同的 \(b_i^*\)，体现了用零次 Hom 只读顶与 socle 的限制。

这族是权型 \((2,\ldots,2)\) 的典范代数的平凡扩张，第 18 节给出其全部 SMS 的计数。还有一个正面结论：在第 18 节的所有 \(T(C)\) 上，若允许在次数 \(-1,0,1,2\) 中择一，任意两组有限 SMS 之间都有逐项的非零稳定 Hom 匹配。将两组均提升至 \(\operatorname{coh}\mathbb X\) 及其一次悬移中的 SMC 后，两个类组都是导出 \(K_0\) 的基。两组间 Euler 配对的矩阵整幺模（典范代数导出类型有有限整体维数，投射与单模基对偶）；行列式展开给出一个所有对应 Euler 数均非零的排列。遗传性及两层条件将这些分量的可能次数限制在上述四次，在轨道范畴下推仍非零。一般对称代数上目前缺少这样的有界导出配对。[Geigle–Lenzing](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/geiglenz.pdf) · [Coelho Simões–Pauksztello–Ploog，Theorem 4.1 的遗传箭图版本](https://doi.org/10.1112/S0010437X21007648)

## 99. 三个顶点起，SMS 可有同样的项数而不在同一自等价轨道

令 \(Q\) 是有限连通箭图，固定二部定向，使每个顶点都是源或汇。若顶点至少三个，则 \(T(kQ)\) 有两组 SMS，任何 \(k\)-线性自稳定等价都不能把其中一组送到另一组。取底图中三个不同的顶点 \(u,v,w\)，其中 \(u,v\) 和 \(v,w\) 相邻。在 \(u\) 作源或汇反射，得 \(Q'\)。反射给出两个路径代数的标准导出等价，Rickard 的平凡扩张定理遂给出 \(T(kQ')\) 与 \(T(kQ)\) 之间的导出等价及其诱导的 Morita 型稳定等价。将前者的普通单模组送入后者的稳定范畴，与后者原单模组比较。[Rickard，Derived categories and stable equivalence](https://doi.org/10.1016/0022-4049%2889%2990081-9)

对称代数稳定范畴的 Serre 函子为 \(\Omega\)，故即使只要求 \(k\)-线性加性等价，它也保持两项之间的 \(\dim\operatorname{Ext}^1(X,Y)=\dim\underline{\operatorname{Hom}}(\Omega X,Y)\)。因而若能交换这两组系统，两边的 Gabriel 箭图须同构。路径代数的平凡扩张在每条极大路径上添加一支返回箭，这也可直接由 \(D(kQ)/(J D(kQ)+D(kQ)J)\) 对偶于双边 socle 看出。原来每条极大路径长一，故其箭图的底图是二部图；反射后经过 \(u,v,w\) 的长度二路径是极大路径，产生一条连接 \(u,w\) 的返回箭，底图含三角形。矛盾。最小例子为 \(1\to2\leftarrow3\) 与 \(1\leftarrow2\leftarrow3\)：两组都恰有三项。[Fernández 等，Characterisations of trivial extensions](https://arxiv.org/abs/2206.04581)

更一般地，对上述任意 \(Q\)，第 14 节的导出轨道描述已给出所有 SMS 的相同项数。这里展示了为何普遍计数猜想不需要自等价在所有 SMS 上传递，以及这个更强的性质在最小非局部例子中何时失效。第 37 节所说允许中间系统的连通性条件，比要求自等价传递弱。
