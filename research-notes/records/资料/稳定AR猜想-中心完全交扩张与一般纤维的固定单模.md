# 中心完全交扩张与一般纤维的固定单模

2026 年 12 月 26 日。代数闭域 \(k\)，特征任意，用有限维右模。此为项目研究记录。以下完整 SMS 指有限的稳定正交砖族，经扩张、有限直和及直和项生成整个稳定模范畴。普通稳定等价只要求稳定模范畴等价，正文先按 \(k\)-线性处理。

## 1. 结论及与旧稿的关系

设 \(D\) 是非零连通有限维 \(k\)-代数，\(Z=Z(D)\)。设
\[
 E=k[[x_1,\ldots,x_e]]/(f_1,\ldots,f_e)
\]
为长度 \(n\ge2\) 的交换局部完全交，取极小表示，即各 \(f_i\in (x)^2\)。对每个 \(i\) 取系数在 \(Z\) 中的提升 \(\widetilde f_i\)，模 \(J(Z)\) 给出 \(f_i\)。令
\[
 T=Z[[x_1,\ldots,x_e]]/(\widetilde f_1,\ldots,\widetilde f_e),
 \qquad A=D\otimes_Z T .                                             \tag{1}
\]
则 \(A\) 没有投射单模，与 \(A\) 普通稳定等价的任一有限维代数的非投射单模数等于 \(\ell(D)\)。若 \(D\) 自入射，\(A\) 上每个完整 SMS 恰有 \(\ell(D)\) 项。直积形式逐块允许不同的 \(e,n\)。

[主记录 §§113–114](../稳定AR猜想-研究记录-2026-11-21.md) 已有对称情形的 Galois 整格论证。这里保留其形变和整格计算，用两个独立参数及投射双模的分解代替对称化迹。新的论证用于 \(e\ge2\)，不要求 \(D\) 对称。\(e=1\) 引用项目内[中心首一关系扩张](<稳定AR猜想-中心首一关系扩张的对端结构和完整SMS的项数.md>)。最后一节把底代数的自入射假设去掉。对截断张量因子的普通稳定等价归约另见合作者 StAR-3 中 AR-additive.tex 定理 1、AR-ideal.tex 命题 10。

## 2. 形变

可令 \(f_i\) 为多项式。取 \(b\) 使 \((x)^b\subseteq (f_1,\ldots,f_e)\)，在 \(b\) 次后截断，每个差属于 \((x)(f_1,\ldots,f_e)\)，故只是用一个模 \((x)\) 为单位阵的矩阵改变生成元。对提升作同一个可逆变换。以下仍记为 \(f_i,\widetilde f_i\)。

令
\[
 R=k[[t_1,\ldots,t_e,u]],\qquad S=k[[x_1,\ldots,x_e,u]],
 \qquad t_i\longmapsto f_i(x)+ux_i .
\]
闭纤维为 \(E\)，从它取一组含 \(1,x_1,\ldots,x_e\) 的单项式基。由完备性，这组元在 \(R\) 上生成 \(S\)，因为 \(\mathfrak m_R S\) 的根是 \(\mathfrak m_S\)。两边正则局部且维数相同，故 \(S\) 自由秩 \(n\)，见 [Stacks, Lemma 10.128.1](https://stacks.math.columbia.edu/tag/00R4)。设 \(K=\operatorname{Frac}R\)。因 \(S\) 是整环，\(S\otimes_R K\) 为域，且是可分扩张。事实上 \(\det(J_f+uI_e)\) 为 \(u\) 的首一多项式，故在此域中非零，而 \(x_i\) 生成该域，微分方程给出全部 \(dx_i=0\)。

以 \(t_i\mapsto\widetilde f_i(x)+ux_i\) 赋予 \(\mathcal T=Z[[x,u]]\) 一个 \(Z\otimes_k R\)-代数结构。上面的同一组单项式是自由基。用 \(J(Z)\) 的有限幂滤过检验从自由模到 \(\mathcal T\) 的映射，各层都是上述基同构的扩标量。特别 \(T\) 在 \(Z\) 上自由秩 \(n\)。由零维完全交的 Gorenstein 性，\(E\) 有完美乘积泛函。把它提升到 \(T\to Z\)，配对矩阵模 \(J(Z)\) 可逆，故在 \(Z\) 上可逆。于是 \(A/D\) 为 Frobenius 扩张，左右均自由秩 \(n\)。

\(J(D)A\) 幂零，商是 \((D/J(D))\otimes_k E\)。故单模由 \(D\) 的单模取 \(x_i=0\) 给出，每个本原投射模的维数为原来的 \(n\) 倍。由中央自由基，\(Z(A)=T\) 为局部环，\(A\) 连通。可先将 \(D\) 基本化，(1) 与取相应满角交换。

取 \(\mathcal A=D\otimes_Z\mathcal T\)。其特殊纤维为 \(A\)。在 \(\bar K\) 上，\(\mathcal T_{\bar K}\) 模 \(J(Z)\) 后为 \(n\) 个域的积，幂等元唯一提升，每个因子在 \(Z_{\bar K}\) 上投射秩一，单位元生成，因而是 \(Z_{\bar K}\)。于是
\[
                    \mathcal A_{\bar K}\cong\prod_{\omega\in\Omega} D_{\bar K}.
\]
\(\Omega\) 是上述域扩张的 \(n\) 个嵌入所成的传递集。Galois 群只置换这些份，保持来自 \(D\) 的顶点标记。

## 3. 两侧投射的等价与形变

下面暂设 \(D\) 自入射。由诱导与余诱导同构，\(A\) 自入射。取 \(A\) 上的一个完整 SMS。由项目内局部形变篇 §1（另见 [局部形变中由一般纤维的SMS得到特殊纤维的计数](稳定AR猜想-局部形变中由一般纤维的SMS得到特殊纤维的计数.md)），有无半单块的基本自入射代数 \(B\) 及两侧投射的 \({}_B N_A\)，使 \(-\otimes_B N\) 诱导稳定等价并把单模逐项送到给定系统。这里用的是该节的矩阵构造，它只需自入射性。若原来已给定自入射端间的 Morita 型稳定等价，本节可从给定双模直接开始。

写 \(M=\operatorname{Hom}_A(N_A,A_A)\)。[中心首一关系扩张 §1](<稳定AR猜想-中心首一关系扩张的对端结构和完整SMS的项数.md>) 中的单位和余单位论证给出
\[
 B\hookrightarrow H=\operatorname{End}_A(N_A)\cong N\otimes_A M,\qquad
 M\otimes_B N\twoheadrightarrow A .
\]
前者的余核 \(P\) 和后者的核 \(Q\) 都为投射双模。这些映射均双模分裂。这里和下文的投射双模指对相应包络代数投射。

现对任意有限自由 \(R\)-代数形变 \(\mathcal A\) 说明提升，其中 \(R\) 为上节所取的形式幂级数环。提升 \(N_A\) 的投射分解，得到 \(\mathcal N_{\mathcal A}\)，令 \(\mathcal H=\operatorname{End}_{\mathcal A}(\mathcal N)\)。它在 \(R\) 上自由，约化为 \(H\)。在 \(\mathcal H\) 中提升 \(B\) 的一组含单位的基，取单位的提升为单位。逐阶调整基的提升使其张成的自由直和项对乘法封闭。具体地，若已封闭模 \(\mathfrak m^q\)，将乘积误差投到模 \(\mathfrak m^{q+1}\) 的商，就得到
\[
 B\otimes_k B\longrightarrow (H/B)\otimes_k(\mathfrak m^q/\mathfrak m^{q+1}).
\]
这是规范化的 Hochschild 二次圈。将三重乘积的两种括号投到同一商即得圈条件。改变第 \(q\) 阶的提升，误差改变相应的一次上链的余边界。由于 \(B\) 基本自入射，\(B^e\) 是 Frobenius 代数，\(H/B=P\) 是内射双模。故误差可消去。完备性给出所求自由子代数 \(\mathcal B\)。

置 \(\mathcal M=\operatorname{Hom}_{\mathcal A}(\mathcal N,\mathcal A)\)。\(\mathcal N,\mathcal M\) 两侧都投射。这里用到，有限自由的 \(R\)-模若在特殊纤维上是某端的投射模，便是该端的投射模。提升对应幂等元和从所取投射模出发的特殊纤维同构，所得映射由行列式是单位而可逆。对双模亦然。于是
\[
 \mathcal N\otimes_{\mathcal A}\mathcal M\cong\mathcal B\oplus\mathcal P,
 \qquad
 \mathcal M\otimes_{\mathcal B}\mathcal N\cong\mathcal A\oplus\mathcal Q . \tag{2}
\]
第一式用 \(\mathcal H/\mathcal B\) 是特殊投射双模 \(P\) 的自由提升。第二式用求值映射，其约化满，故满，其核为 \(Q\) 的自由提升。该核对 \(R\)-分裂列是内射的，因为 \(\mathcal A\) 在 \(R\) 上是 Frobenius 代数，提升特殊纤维的任一 Frobenius 泛函即可，而 \(\mathcal A\otimes_R\mathcal A^{\mathrm{op}}\) 亦如此。因此第二列也分裂。这里从未要求泛函对称。

记 \(Z^{\rm pr}(\Lambda)\) 为乘法经投射 \(\Lambda\)-双模分解的中心元理想，基环取相应的 \(R\) 或域。(2) 给出 \(R\)-代数同构
\[
 Z(\mathcal A)/Z^{\rm pr}(\mathcal A)
        \ \cong\ Z(\mathcal B)/Z^{\rm pr}(\mathcal B).                     \tag{3}
\]
事实上在两侧分别投射的双模范畴中模掉投射双模，左右分别张量 \(\mathcal N,\mathcal M\) 给出等价，因投射双模与两侧投射双模的张量仍为投射双模。取单位双模的自同态环即可。相同论证用于特殊纤维。由于 \(A\) 连通且非半单，特殊稳定中心是非零局部环，故无半单块的 \(B\) 也连通。此处用到一个块的单位经投射双模分解当且仅当该块可分。

## 4. 由两个参数排除固定矩阵块

先给出一个与完全交无关的引理。设 \(\Lambda\) 是有限自由 \(R\)-代数，\(R\) 为域上的形式幂级数环，\(\varepsilon\in Z(\Lambda_K)\) 为幂等元，且其因子是中心单代数。以 \(\chi(z)\) 记 \(z\in Z(\Lambda)\) 在此因子上的标量。它属于 \(R\)，因为它整于 \(R\) 而 \(R\) 整闭。

**引理。** 若 \(\chi(Z^{\rm pr}(\Lambda))\) 不包含在任何高度一素理想中，则 \(\varepsilon\in\Lambda\)。

固定一个高度一素理想 \(\mathfrak p\)。写 \(O=R_{\mathfrak p},\ L=\Lambda_{\mathfrak p}\)，取 \(z\in Z^{\rm pr}(\Lambda)\) 满足 \(\chi(z)\in O^\times\)，将它除以此标量。投射分解可沿乘法满射 \(L\otimes_O L\to L\) 提升，所以有
\[
 c=\sum_i a_i\otimes b_i\in L\otimes_O L,\qquad
 h c=c h\quad (h\in L),\qquad \sum_i a_i b_i=z .
\]
中间的等式用外侧双模作用。令 \(W=\varepsilon L\)，这是 \(L\) 的双模商，有限无挠于离散赋值环 \(O\)，故自由。取投影 \(L\to W\) 的 \(O\)-线性截面 \(s\)。则
\[
             s_0(w)=\sum_{i,j} a_i\,s(b_i w a_j)\,b_j
\]
是双模截面。左右线性各用一次 \(hc=ch\)，投影后得到 \(zwz=w\)。在分式域上这样的双模截面只能是该因子的包含，因为它与乘 \(\varepsilon\) 交换。因此 \(\varepsilon=s_0(\varepsilon)\in L\)。对每个高度一素理想如此，在 \(R\)-基上逐坐标求交得 \(\varepsilon\in\Lambda\)。这里也可直接用 [Stacks, Lemma 15.125.2](https://stacks.math.columbia.edu/tag/0AG0) 的正则局部环唯一分解性。

回到 (1)，设 \(e\ge2\)。由 (3) 将各 \(x_i\) 的类运到另一端，取提升 \(y_i\in Z(\mathcal B)\)。特殊纤维上 \(y_i\) 均幂零。事实上 \(x_i\) 模 \(\mathfrak m\) 幂零，因而 \(y_i\) 的某次幂属于 \(\mathfrak m Z(\mathcal B)+Z^{\rm pr}(\mathcal B)\)，而后一个理想约化后落在 \(Z^{\rm pr}(B)\subseteq J(Z(B))\)。又在 \(\mathcal A\) 中，\(f_j(x)+ux_j-t_j\) 属于 \(J(Z)\mathcal A\)，故存在正整数 \(a\) 使
\[
                 (f_j(y)+u y_j-t_j)^a\in Z^{\rm pr}(\mathcal B)
                      \qquad(1\le j\le e).                              \tag{4}
\]
此处只代入多项式 \(f_j\)，不必把 \(Z\) 的元素提升到 \(\mathcal B\)。

断言 \(\mathcal B_{\bar K}\) 没有被整个 Galois 群固定的单模同构类。若有，所在块也被固定。(2) 在 \(\bar K\) 上给出 Galois 等变的稳定中心同构，所以非半单块等变地对应。由 §2，\(\mathcal A_{\bar K}\) 的任何块都不被全群固定。故这个固定单模所在块必是矩阵块。

其块幂等元 \(\varepsilon\) 在 \(K\) 上有定义。为兼顾正特征，可先在可分闭包上分块。再作纯不可分扩域不会分裂中心的局部因子，因为其剩余域已纯不可分，扩标量后仍局部。故块幂等元已在可分闭包上定义，由不变性降至 \(K\)。其 \(K\)-因子扩标量后为全矩阵代数，故是中心单代数。

在此因子上写 \(\alpha_i=\chi(y_i)\in R\)。由 \(y_i\) 的特殊纤维幂零可得 \(\alpha_i\in\mathfrak m\)，例如对 \(y_i\) 的左乘特征多项式约化即可。于是
\[
              f_j(\alpha)+u\alpha_j-t_j\equiv-t_j\pmod{\mathfrak m^2}.
\]
前两项关系的值有独立的一次部分，不可能同属一个高度一素理想。结合 (4) 和引理得 \(\varepsilon\in\mathcal B\)。因特殊纤维 \(B\) 连通且 \(\mathfrak m\mathcal B\) 在根基内，只可能 \(\varepsilon=1\)。这会使 \(\mathcal B_{\bar K}\) 只有一个单模。下一节的核同构排除这一点，即使 \(D=k\) 也如此。

## 5. 分解映射及计数

对 \(X=A,B\)，设 \(V_X\) 为 \(\mathcal X_{\bar K}\) 的单模类生成的自由阿贝尔群。把 \(X\) 的一组完全本原正交幂等元提升为 \(\hat e_i\)，定义
\[
 d_X:V_X\to\mathbb Z^{\ell(X)},\qquad [U]\longmapsto
                  (\dim_{\bar K} U\hat e_i)_i,\qquad L_X=\ker d_X.
\]
取 Galois 群在两组单模上的共同有限置换商 \(G\)。这些映射 \(G\)-等变，右端作用平凡。

以下给出[主记录 §113](../稳定AR猜想-研究记录-2026-11-21.md)的整格计算在此处所用的细节。无需选取多参数环上的模格。以 \(-\otimes\mathcal N\) 为例，对 \(\mathcal A\) 的每个 \(\hat e_i\)，\(\mathcal N\hat e_i\) 是左 \(\mathcal B\)-投射，且由特殊纤维的本原投射分解提升而来。因此对任意一般模 \(U\)，\(\dim (U\otimes\mathcal N_{\bar K})\hat e_i\) 正是 \(d_B[U]\) 各坐标按上述重数求和。这就证明一般及特殊张量函子在组成群上的映射与 \(d\) 交换。反向同理。

(2) 中投射双模都是特殊投射双模的提升，所以每一项形如 \(\mathcal X\hat e_i\otimes_R\hat e_j\mathcal X\)。在一般纤维上其作用只读 \(d_X\) 的第 \(i\) 个坐标，在 \(L_X\) 上为零。在特殊纤维上其像由投射类生成，而每个投射类均属于 \(d_X\) 的像，可取本身投射提升的一般纤维。这给出
\[
           L_A\cong L_B\quad\text{作为整 }G\text{-格},\qquad
           \operatorname{coker}d_A\cong\operatorname{coker}d_B.             \tag{5}
\]
写 \(s=\ell(D)\)。由 §2，\(d_A\) 为逐顶点求和，故 \(d_B\) 满，且 \(L_B\cong I_\Omega^s\)，其中 \(I_\Omega\) 是 \(\mathbb Z[\Omega]\) 的增广核。其秩为 \(s(n-1)>0\)，排除 §4 末的单个矩阵块，因为任一非零一般单模的 \(d_B\) 向量非零。

设 \(B\) 端的一般单模轨道大小为 \(m_1,\ldots,m_c\)。由 §4，所有 \(m_i\ge2\)。因 \(L_B^G=0\)，各轨道代表的 \(d_B\) 像线性无关，否则对各轨道取平均即得非零有理不动核。它们还整生成，所以 \(c=\ell(B)\)，且 \(L_B\) 为这些轨道各自的增广核之直和。任一传递有限 \(G\)-集 \(\Psi\) 满足 \(H^1(G,I_\Psi)\cong\mathbb Z/|\Psi|\)。这是增广列的不动点正合列，因为 \(H^1(G,\mathbb Z[\Psi])=0\)。后一式也可直接证明，整一次圈在有理数上平均后为余边界，给出它的有理向量各坐标模整数相同，减去常向量即可改成整向量。故
\[
             \bigoplus_i\mathbb Z/m_i\cong(\mathbb Z/n)^s,\qquad
                    \sum_i(m_i-1)=s(n-1).
\]
特别 \(m_i\mid n,\ \prod_i m_i=n^s\)。函数 \((x-1)/\log x\) 在 \(x>1\) 上严格递增，逐项用 \(m_i\le n\) 并比较总和，得 \(m_i=n\) 对每个 \(i\) 成立。于是 \(\ell(B)=s\)。

这证明 \(e\ge2\) 的自入射情形。\(e=1\) 时在 \(T\) 中 \(1,x,\ldots,x^{n-1}\) 构成 \(Z\)-基，\(x^n\) 的系数属于 \(J(Z)\)，故为前引的中心首一关系情形。

普通稳定等价到自入射端时，只需把非投射单模像当作完整 SMS。理由见[中心首一关系扩张 §5](<稳定AR猜想-中心首一关系扩张的对端结构和完整SMS的项数.md>)。去掉投射项后，被全部到非投射单模的映射后复合消去的箭，其像必在靶的根基中，故这个理想幂零。把理想传过去，连续取到系统的左逼近并补为三角，足够长的第一箭复合为零，故由八面体公理得到扩张生成。这一步对加性等价同样成立。像的稳定端环是除环，它作为代数闭域上的有限维代数只能是 \(k\)。不要求原等价保三角，也不主张原等价本身有双模实现。

## 6. 任意底代数

先核查 \(A\) 的 Frobenius 部分。以下 \(\nu_C(P)=P\otimes_C D_k C\)，在右投射模上使用。由 §2 的完美配对得到 \(D\)-\(A\) 双模同构
\[
 {}_D(D_k A)_A\cong D_k D\otimes_D A,\qquad
      \lambda\otimes a\longmapsto \big[b\longmapsto\lambda(\varphi(ab))\big].
\]
这里 \(\varphi:A\to D\) 是§2 的双模泛函。右 \(A\) 作用是预合成左乘，左 \(D\) 作用是预合成右乘。公式由中央基与其对偶基给出双射。因此对任何右 \(D\)-投射模 \(P\)，
\[
                 \nu_A(P\otimes_D A)\cong\nu_D(P)\otimes_D A .
\]
诱导保投射且反映投射，后者因限制回去是原模的 \(n\) 份。每个不可分解投射模都是对应的 \(D\)-投射模的诱导，故两端所有正次 \(\nu\) 迭代均投射的顶点恰为同一组。记其和为 \(p\)，则 Frobenius 部分为
\[
             pAp=(pDp)\otimes_Z T .
\]
\(pDp\) 自入射。逐块记为 \(C\)，中心映射 \(Z\to Z(C)\) 把 \(J(Z)\) 送到 \(J(Z(C))\)。由于这些环是有限维的，扩系数使 \(T\) 变为 \(Z(C)[[x]]/(\widetilde f_i^C)\)，可直接在形式幂级数上取有限维系数的张量积再取余核。因此 \(pAp\) 的各块仍属 (1)，且底代数自入射。允许 \(p=0\)。

再看节点。设 \(J=J(A)\)，\(q\) 是本原顶点。若 \(JqJ\ne0\)，可取某本原投射模 \(P\) 和 \(v\in PJq\) 使 \(vJ\ne0\)。单模 \(\operatorname{top}(qA)\) 嵌入 \(P/vJ\)，像由 \(v+vJ\) 生成。此嵌入不分裂，因为 \(P/vJ\) 的顶单，像在根基中。它也不经投射分解，否则可提升到 \(P\)，得到 \(w\in v+vJ\) 且 \(wJ=0\)，与 \(wA=vA,\ vJ\ne0\) 矛盾。于是从该单模出发的左几乎分裂映射不可能以投射模为靶，故该点不是节点。

若 \(D\) 基本连通且 \(D\ne k\)，每个 \(q\) 至少有 \(J(D)q\ne0\) 或 \(qJ(D)\ne0\)。以 \(x_1\) 乘相应非零元，由自由基知乘积非零，且在 \(JqJ\) 内。无需假设 \(\widetilde f_i\) 的常数项在 \(J(D)^2\) 内。若 \(D=k\)，除 \(k[x]/(x^2)\) 外 \(J^2\ne0\)，因为 \(E\) 自入射局部，单底一维。例外块本身已由 §5 处理。在直积中有这种块时，可将每一份换成 \(k(1\to2)\)，两者的稳定范畴都只有一个不可分解对象且其端环为 \(k\)，非投射单模各一个。替换块无节点，Frobenius 部分为零。

现在源端已无节点。对任一稳定等价的对端，先用 [Xi–Zhang, *New invariants of stable equivalences and Auslander–Reiten conjecture*, Lemma 3.12(1)–(3)](https://www.wemath.cn/~ccxi/Papers/Articles/xz3online.pdf) 消去节点，保留非投射单模数。再用同文 Lemma 5.1(2)，两端 Frobenius 部分稳定等价，且只需在两角验证计数。上面已将源角算出，§5 即可应用。这里并没有对有节点的两端直接使用取角结论，也不需要正的 \(\nu\)-主导维数。

## 7. 范围

一般稳定 AR 猜想尚未解决。本篇没有给出多变量情形中完整 SMS 限制到 \(D\) 仍正交的证明，也没有给仅满足弱检测的有限族计数。主要新步骤是 §4 的投射双模截面，依赖至少两条独立的一次参数关系。§6 所引文献按 \(k\)-线性稳定等价使用。对于任意加性等价，另可沿 StAR-3 的 AR-ideal.tex 引理 7、9 和命题 10 处理取角，须注意其对偶是对相应的除环取的。本文先不以这一点加强 §1 的表述。
