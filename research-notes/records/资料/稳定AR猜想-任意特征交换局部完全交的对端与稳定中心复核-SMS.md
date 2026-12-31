# 任意特征交换局部完全交的对端与稳定中心复核

2026 年 12 月 15 日。复核[第 92 篇 §§6–7](稳定AR猜想-任意特征交换局部完全交上的完整SMS与Morita型稳定等价.md)。这份复核以该篇 §§1–5 的判据为输入，独立检查其余推理，不对判据自身另作结论。记 \(A\) 为代数闭域 \(k\) 上非半单有限维交换局部完全交，\(h=\dim_k A,\ r=\dim_k J(A)/J(A)^2\)。取右模，\(B\) 基本自入射且无半单直因子。主证明取 \(r\ge2\)。

**结论。** §§6–7 的论证成立。分解映射的两个核在整数格上等距，分裂一般纤维上没有额外的矩阵块。稳定中心的核公式在特征整除 \(h\) 时也正确。由 socle 商恢复完全交所用的 (7) 成立。另有两处可以简化。

* 在 §6.1 的末尾，\(d_B\) 已是一行 \(h\) 个相同的正整数，且整满。因此它的所有项均为一，分裂一般纤维就是 \(K^h\)。这一步已经给出 \(B\) 交换且维数为 \(h\)。 再以双模的矩阵迹减去正则迹的整倍数，得到两个整阶的互逆代数同构，见本复核 §2.4。因此可直接得 \(B\cong A\)，省去原文 §6.2。这一推论对有相同类型形变的交换局部 Frobenius 代数也成立。
* 在 §6.3，把要求为零的复合拉回 \(B\) 端，就能直接用[中心元记录 §2](稳定AR猜想-中心元与合冲轨道的检测.md)。这一步不需要另外构造轨道外砖的形变。

## 1. 实现和提升所需的条件

给定实际的 Morita 型稳定等价 \(F=-\otimes_B N\) 时，\(N\) 在两侧投射。若起点为一组有限完整 SMS，则用[局部形变篇 §1](稳定AR猜想-局部形变中由一般纤维的SMS得到特殊纤维的计数.md)先得到这样的张量稳定等价，且 \(F\) 将全部普通简单模送到所给系统。该步骤中的零次比较取稳定 Hom，正次比较取全矩阵复形上的同调。对简单对象对，前者满、后者同构。先按靶再按源的长度归纳，正次单性只需前一次的满性。零次过渡到一次时，经投射分解的映射在扩张的推拉下为零，所以可取稳定商。由一次比较、本质像对直和项封闭及生成性得到本质满，再提升 \(\Omega U_i\) 到心中以构造投射生成元。详见[第 85 篇复核 §6.3](稳定AR猜想-Koszul有限判据的二次关系例子-SMS.md)。给定实际等价时不需要更换等价。

在两种起点下都可取 \(N'=\operatorname{Hom}_A(N,A)\)。因为 \(A\) 对称，\(N'\cong D_kN\) 作为 \(A\)-\(B\) 双模，而 \(B\) 自入射，故 \(N'\) 在两侧投射。张量伴随下降到稳定范畴，右伴随为逆等价。以下具体核对[局部形变篇 §§2–3](稳定AR猜想-局部形变中由一般纤维的SMS得到特殊纤维的计数.md)用于 §6.1 的部分。

* 单位在每个简单模上稳定可逆，投到目标的非投射部分是同构，故是普通单射且余核投射。按长度归纳，对所有模均如此。在 \(B\) 上得到 \(B\hookrightarrow E=\operatorname{End}_A(N_A)\cong N\otimes_A N'\)，余核 \(P_B\) 左投射，因为对所有右模张量后仍单且 \(E\) 左投射。又 \(S_i\otimes_B P_B\) 右投射。沿 \(e_iP_B\to S_i\otimes_B P_B\) 取右模截面得到
\[
       \bigoplus_i Be_i\otimes_k (S_i\otimes_B P_B)\longrightarrow P_B .
\]
  它在左顶上同构，故满且左分裂，核的左顶为零。所以 \(P_B\) 是投射双模。余单位 \(N'\otimes_B N\to A\) 同理为满射，核为投射双模 \(P_A\)。有限维自入射基本代数是 Frobenius 代数，包络代数仍自入射，因此两列均双模分裂。
* 写 \(E=\operatorname{Mat}_n(A)\)，以 \(A\) 上的 Frobenius 泛函复合矩阵迹。其在 \(B\) 上的限制 \(B\to D_kB\) 是双模稳定同构，因为 \(E=B\oplus P_B\) 且 \(D_kP_B\) 仍投射。\(B\) 的正则双模不含投射双模项。否则有一块的乘法映射双模分裂，该块的任意右模张量此列即为投射，产生半单块。对偶也没有投射项，所以限制映射为普通同构。这说明 \(B\) 对称，并且给出提升子代数时所需的具体对称化迹。
* 给定有限自由交换形变 \(\mathcal A\) 后，在 \(\operatorname{Mat}_n(\mathcal A)\) 内逐阶提升含单位的子代数 \(B\)。乘法缺陷投到 \(E/B\) 是规范化的 Hochschild 二次圈，改变基元的高阶提升量给出余边界。\(E/B\) 是内射双模，故缺陷可逐阶消去。对称化迹的限制在特殊纤维完美，所以提升出的 \(\mathcal B\) 是对称阶。
* \(\mathcal N=\mathcal A^n\) 和 \(\mathcal N'=\operatorname{Hom}_{\mathcal A}(\mathcal N,\mathcal A)\) 两侧投射。对称阶上的底环自由模若特殊纤维投射，可通过提升幂等矩阵及原同构得到投射性。两向的投射误差亦如此。反向评价映射的核提升 \(P_A\) 时，因评价满，商 \(\mathcal A\) 在底环上自由，故核的约化与取核相容。若在整阶上写出分裂，须用相对内射性。具体地，\(\mathcal A^e\) 作为对称阶同构于其底环对偶，故对底环分裂的短正合列是相对内射的，投射双模亦然。本篇只用两个纤维上的分裂也已足够。

上述提升用完备性，未用分式域的特征。

## 2. §6.1 对端局部

### 2.1 任意特征的可分一般纤维

写 \(A=Q/(f_1,\ldots,f_r)\)，\(Q=k[[X_1,\ldots,X_r]]\)，\(\mathfrak n=(X_1,\ldots,X_r)\)。因 \(A\) 有限维，充分高次的 \(\mathfrak n^l\) 包含于 \(\mathfrak n(f_1,\ldots,f_r)\)。所以截去各 \(f_i\) 的高阶项后仍是同一理想的生成元，它们模 \(\mathfrak n(f_1,\ldots,f_r)\) 的像不变。以下取它们为多项式。

考虑局部映射
\[
 R=k[[t_1,\ldots,t_r,u]]\longrightarrow S=k[[X_1,\ldots,X_r,u]],
       \qquad t_i\mapsto f_i(X)+uX_i,\quad u\mapsto u .
\]
有 \(\mathfrak m_R S=(u,f_1,\ldots,f_r)\)，所以 \(S/\mathfrak m_R S=A\)。此理想包含 \(S\) 的极大理想的某个幂，故 \(S\) 对它完备分离。取特殊纤维的一组单项式基，逐次模 \(\mathfrak m_R^l S\) 写出组合并取极限，得 \(R^h\twoheadrightarrow S\)。源、靶为同维正则局部环，闭纤维零维，满足 [Stacks Project, Lemma 10.128.1](https://stacks.math.columbia.edu/tag/00R4) 的三个条件。也可直接在 \(S\) 上用 \(u,f_i+uX_i\) 的 Koszul 复形计算 \(\operatorname{Tor}^R_1(k,S)=0\)，由上述满射取核再用 Nakayama 引理。因此 \(S\) 在 \(R\) 上自由秩 \(h\)。

令 \(L=\operatorname{Frac}(R)\)。\(S_L\) 为域，因为它是有限维整环。多项式
\[
                          \det(J_f(X)+u\,1_r)
\]
在 \(S\) 中非零，因为作为 \(u\) 的多项式首一，所以它在 \(S_L\) 中可逆。这里 \(S_L\) 由 \(X_i\) 作为普通 \(L\) 代数生成，用到上面确实选的是单项式基。可直接在 \(S_L\otimes_L\bar L\) 的每个局部因子上验可分性。记 \(X_i\) 的剩余值为 \(a_i\)，则 \(X_i-a_i\) 生成该因子的极大理想。把多项式关系模极大理想平方，得到以可逆 Jacobian 为矩阵的线性关系，故极大理想等于其平方，只能为零。这一证明不把任意幂级数环的普通微分当作连续微分。

故一般纤维的迹配对在代数闭包上为 \(h\) 个域因子的标准配对，即使 \(\operatorname{char}k\mid h\) 仍非退化。相对于自由基的迹行列式是 \(R\) 中的非零元。取过原点的直线避开其最低次非零齐次部分的零点，就得到 \(\mathcal O=k[[t]]\) 上的有限自由形变 \(\mathcal A\)。\(\mathcal A\) 的完美对称化迹由特殊纤维的 Frobenius 泛函任意提升得到。这里用来检验一般可分性的普通迹配对可以在特殊纤维退化，两种迹的用途应分开。

### 2.2 两个核的整等距

§1 的提升给出 \(\mathcal B\) 及双模。几何一般纤维上 \(A\) 半单，故 \(B\) 一般纤维上的每个模都是投射模的直和项，亦半单。取使两端分裂的有限扩域，可由矩阵单位的有限组代数坐标取得。对可分部分，[Stacks Project, Remark 15.113.6](https://stacks.math.columbia.edu/tag/09E8) 给出整闭包有限且此处只有一个极大理想。其为完整离散赋值环，剩余域仍是 \(k\)，故选一致化元 \(v\) 后由逐次取余即写为 \(k[[v]]\)。有限纯不可分部分在特征 \(p\) 下包含于 \(k((v^{1/p^m}))\)，因为 \(k\) 完美。直接换到底环 \(k[[v^{1/p^m}]]\) 即可。以下仍把所得离散赋值环记为 \(\mathcal O\)，分式域记为 \(K\)。

设
\[
         \mathcal A_K=K^h,\qquad
         \mathcal B_K\cong\prod_{j=1}^s\operatorname{Mat}_{n_j}(K),
         \qquad b=\ell(B).
\]
取特殊本原正交幂等元 \(e_1,\ldots,e_b\) 的一组正交提升 \(\widetilde e_i\)，和为一。令 \(V_j\) 为分裂一般纤维的第 \(j\) 个简单右模。分解映射为
\[
 d_A:\mathbb Z^h\longrightarrow\mathbb Z,\quad d_A=(1,\ldots,1),
 \qquad
 d_B:\mathbb Z^s\longrightarrow\mathbb Z^b,\quad (d_B)_{ij}=\dim_K V_j\widetilde e_i .
\]
所以 \(d_B\) 各列非负，第 \(j\) 列之和为 \(n_j>0\)。每个一般纤维上的有限维模都有一个在阶作用下稳定的格，例如取一组 \(K\) 基在阶下生成的模。幂等元在格上的像为直和项，约化后维数就是一般秩，因此分解映射与实际两向张量交换。整张量保持格的底环自由性，因张量所用的相应一侧投射。

记一般纤维上由 \(\mathcal N,\mathcal N'\) 给出的矩阵分别为 \(T:\mathbb Z^s\to\mathbb Z^h,\ U:\mathbb Z^h\to\mathbb Z^s\)，特殊纤维上为 \(T_0,U_0\)。有
\[
              d_A T=T_0d_B,\qquad d_B U=U_0d_A,\qquad U=T^{\mathsf T}.
\]
最后一式由普通张量伴随及分裂半单性得到，是整数的重数等式。

对 \(y\in\mathbb Z^b\)，\(U_0T_0 y\) 在 \(\operatorname{im}d_B\) 中，因为 \(d_A\) 整满。\(U_0T_0 y-y\) 是特殊投射类的整组合，均可提升。因此 \(d_B\) 整满。另一方面，误差 \(\mathcal P_B\) 是各
\[
        \mathcal B\widetilde e_i\otimes_{\mathcal O}\widetilde e_j\mathcal B
\]
的直和，按特殊纤维分解提升后由投射性提升同构即可。单个这种项在一般类 \(x\) 上的作用为 \((d_B x)_i[\widetilde e_j\mathcal B_K]\)。所以 \(UT|_{\ker d_B}=1\)。同理 \(TU|_{\ker d_A}=1\)。结合 \(U=T^{\mathsf T}\)，两核在标准点积下整等距。整个计算不将整数矩阵先模特征。

### 2.3 重复列和单独坐标

\(\ker d_A\) 由平方长度二的根 \(\epsilon_i-\epsilon_j\) 生成。这些根的非正交图连通。共用恰好一个指标的根有点积 \(\pm1\)，两支不交的根可用跨两者的根连接，互为负号的根也不正交。对 \(h=2\) 同样成立。

\(\ker d_B\) 中平方长度二的整向量也只有一正一负两个坐标，因为 \(d_B\) 各列非负且非零。因此只能来自两个相同列的差。不同重复列组的根互相正交。由整等距、生成性及连通性，恰有一个重复列组，且若其大小为 \(a\)，则 \(a-1=h-1\)。剩余每个坐标泛函在 \(\ker d_B\) 上为零。

若有这样的剩余坐标 \(j\)，因 \(d_B\) 整满，有 \(c\in\mathbb Z^b\) 满足 \(\epsilon_j^{\mathsf T}=c^{\mathsf T}d_B\)。在分裂一般纤维上，把 \(\mathcal B\) 的对称化迹写为 \(\lambda=\sum_l\lambda_l\operatorname{tr}_l\)。对矩阵单位使用循环不变性即可得到此式，无须除以 \(n_l\)。于是
\[
       \lambda(\widetilde e_i)=\sum_l(d_B)_{il}\lambda_l,\qquad
       \lambda_j=\sum_i c_i\lambda(\widetilde e_i)\in\mathcal O .
\]
在 \(V_j\) 的稳定格基下，\(\mathcal B\) 在第 \(j\) 块的投影包含于 \(\operatorname{Mat}_{n_j}(\mathcal O)\)。只支撑在这一块的每个整矩阵都与 \(\mathcal B\) 配对取整。因对称化迹完美，所有这些整矩阵都在 \(\mathcal B\) 中，故该块的单位幂等元在阶内切出恰为 \(\operatorname{Mat}_{n_j}(\mathcal O)\) 的整直因子。约化即得非零半单直因子，与假设矛盾。

所以 \(s=h\)，\(d_B\) 只有一组相同的列。它整满，必有 \(b=1\)，且每列均为一。此时 \(n_j=1\) 对所有 \(j\) 成立，故
\[
                   \mathcal B_K\cong K^h,\qquad B\ \text{交换},\qquad
                   \dim_k B=h .
\]
这里 \(\mathcal B\) 嵌入交换的一般纤维，因而本身交换，约化后仍然交换。这一段仅要求 \(A\) 有上述几何一般纤维为 \(h\) 个点的有限自由交换形变，不再使用完全交。

### 2.4 可直接得到两个阶同构

设 \(A\) 是代数闭域 \(k\) 上非半单有限维交换局部 Frobenius 代数，\(h=\dim_k A\)。假设存在 \(k[[t]]\) 上以 \(A\) 为特殊纤维的有限自由交换代数，其几何一般纤维为 \(h\) 个约化点。设 \(B\) 是基本自入射代数，无半单直因子。给定从 \(B\) 到 \(A\) 的 Morita 型稳定等价，取 §1 构造的提升。则在 §2.2 的分裂扩张后有
\[
                 \mathcal B\cong\mathcal A
                 \quad\text{作为 }\mathcal O\text{-代数},\qquad B\cong A .
\]
因此在第 92 篇中也可从 §6.1 直接进入 §6.3。下面的论证只用 §2.3 及两个互为伴随的张量函子。它没有预先假设 \(B\) 为完全交。

按 §2.3，一般纤维均为 \(K^h\)。将两组坐标各自编号，\(T\) 为 §2.2 的张量矩阵。写 \(\mathbf 1\in\mathbb Z^h\) 为全一列。先证明存在置换矩阵 \(\Pi\)、\(\varepsilon\in\{1,-1\}\) 和整数 \(m\ge0\) 使
\[
             T=\varepsilon\Pi+m\mathbf 1\mathbf 1^{\mathsf T},
          \qquad U=\varepsilon\Pi^{\mathsf T}+m\mathbf 1\mathbf 1^{\mathsf T}.
\]

记 \(t_j\) 为 \(T\) 的第 \(j\) 列。由核上的整等距，\(t_j-t_1\) 在 \(j>1\) 时均为根，且其中不同两个的点积为一。两个不同的根有点积一，当且仅当它们的正指标相同或负指标相同。若前两根有相同正指标、不同负指标，则第三根要与二者的点积都为一，只能也有相同正指标。共用负指标时同理。故这 \(h-1\) 个根可同时写成
\[
               t_j-t_1=\varepsilon(\epsilon_{\pi(j)}-\epsilon_{\pi(1)})
\]
其中 \(\pi\) 是置换。只有一根时也可这样写。于是 \(T=\varepsilon\Pi+c\mathbf 1^{\mathsf T}\)，其中 \(\Pi\epsilon_j=\epsilon_{\pi(j)}\)，\(c\in\mathbb Z^h\)。设 \(\mathcal N_{\mathcal A}\) 自由秩为 \(n\)。把一般纤维的正则 \(\mathcal B_K\)-模送过去，得到 \(T\mathbf 1=n\mathbf 1\)，故 \(h c=(n-\varepsilon)\mathbf 1\)。这是整数等式，因而 \(c=m\mathbf 1\)，非置换位置上的条目给出 \(m\ge0\)。第二式由 \(U=T^{\mathsf T}\) 得到。特别有 \(n=mh+\varepsilon\)。

令 \(\sigma:\mathcal B_K\to\mathcal A_K\) 为置换 \(\Pi\) 给出的代数同构。关键是证明它及其逆都保持整阶。对 \(b\in\mathcal B\) 考察
\[
       \theta(b)=\operatorname{tr}_{\mathcal A}(L_b\mid\mathcal N)
                  -m\operatorname{Tr}_{\mathcal O}(L_b\mid\mathcal B)\,1_{\mathcal A}
                  \ \in\mathcal A .
\]
第一项是在交换环 \(\mathcal A\) 上取自由模自同态的矩阵迹，第二项用 \(\mathcal B\) 正则表示的底环迹。一般纤维上，记 \(f_j,e_i\) 分别为 \(\mathcal B_K,\mathcal A_K\) 的坐标幂等元。则
\[
                 T_{ij}=\dim_K f_j\mathcal N_K e_i .
\]
故第一项的第 \(i\) 坐标为 \(\sum_jT_{ij} b_j\)，正则迹为 \(\sum_j b_j\)，于是 \(\theta(b)=\varepsilon\sigma(b)\)。这证明 \(\sigma(\mathcal B)\subseteq\mathcal A\)。

反向 \(\mathcal N'_{\mathcal B}\) 也自由。事实上 \(N'_B\) 是局部代数上的投射模，提升它的一组自由基，所得映射在特殊纤维是同构，因两侧均为有限自由 \(\mathcal O\)-模，它本身也是同构。由 \(U=T^{\mathsf T}\) 对任意 \(a\in\mathcal A\) 有
\[
      \operatorname{tr}_{\mathcal B}(L_a\mid\mathcal N')
         -m\operatorname{Tr}_{\mathcal O}(L_a\mid\mathcal A)\,1_{\mathcal B}
             =\varepsilon\sigma^{-1}(a)\in\mathcal B .
\]
两向包含给出整阶同构。约化所给的 \(B\to A\) 甚至可在特殊纤维上写成
\[
       b\longmapsto
       \varepsilon\Big(\operatorname{tr}_A(L_b\mid N)
                        -m\operatorname{Tr}_k(L_b\mid B)1_A\Big).
\]
其乘法和可逆性由一般纤维上的置换及整阶的无挠性给出。整个迹计算都不用在 \(k\) 中除以 \(h\)，包括 \(\operatorname{char} k\mid h\) 时。此结论确定了对端代数。为判断指定函子是否经移位来自普通 Morita 等价，仍需处理单模像。

## 3. §6.2 稳定中心的核与乘法

下面独立核对原文的证明，即使不使用 §2.3 末尾关于交换性和维数的简化也能成立。

### 3.1 两端的代数同构

给定 \(D=A,B\)，取两侧均投射的 \(D\)-双模范畴，模去经投射 \(D^e\)-模分解的映射。正则双模在此商中的端环为稳定中心。令
\[
     \mathcal F(X)=N'\otimes_B X\otimes_B N,\qquad
     \mathcal G(Y)=N\otimes_A Y\otimes_A N'.
\]
它们互换两端的上述范畴。事实上，逐侧用有限自由模的直和项可证两侧投射性保持。投射双模也被送到投射双模，只需检验 \(B\otimes_k B\) 的像 \(N'\otimes_k N\) 及反向对应物。固定双模分解后有
\[
       \mathcal G\mathcal F(X)\cong
       (B\oplus P_B)\otimes_B X\otimes_B(B\oplus P_B).
\]
除 \(X\) 外的项都是投射双模，例如 \(P_B\otimes_B X\) 是若干份 \(B\otimes_k X_B\) 的直和项。投影和包含对 \(X\) 自然，给出商中的自然同构，反向同理。又 \(\mathcal F(B)\cong A\oplus P_A\)，所以得到稳定中心的 \(k\)-代数同构，包括乘法和单位。这里使用具体双模分解，没有将它换成普通加性稳定范畴的范畴中心。

另在普通模的 \(G_0\) 上，张量保投射，复合误差在模去投射类后消失，故给出两端的稳定类群同构。分裂基本局部代数 \(D\) 的该群为 \(\mathbb Z/(\dim_k D)\mathbb Z\)，因普通简单模一维，唯一不可分解投射为正则模。这独立给出 \(\dim_k B=h\)。

### 3.2 直接计算正则双模上的投射分解

设 \(D\) 为分裂局部对称代数，暂不假设交换。取对称化迹 \(\lambda\)，对偶基 \(b_i,b_i^*\) 满足 \(\lambda(b_i^*b_j)=\delta_{ij}\)。\(D\otimes_kD\) 取外侧双模作用。以
\[
   x\otimes y\longmapsto(z\longmapsto x\lambda(yz))
\]
写为 \(\operatorname{End}_k(D)\)。双模映射 \(D\to D\otimes_kD\) 在 \(1\) 的像恰对应与所有左乘交换的算子，故为右乘 \(c\)。对应张量确为 \(\sum_i b_i\otimes c b_i^*\)，因为 \(\lambda(c b_i^*z)=\lambda(b_i^* zc)\)。其后接任意 \(x\otimes y\mapsto x a y\) 得 \(\sum_i b_i a c b_i^*\)。取 \(c=1\) 已覆盖全部可能值，投射双模又都是有限自由双模的直和项，所以核恰为
\[
       \operatorname{im}\tau_D,\qquad \tau_D(a)=\sum_i b_i a b_i^* .
\]
对任意 \(d\in D\) 有
\[
 \lambda(d\,\tau_D(a))=\sum_i\lambda(b_i^*d b_i a)
       =\operatorname{Tr}_k(L_dR_a)
       =(\dim_k D)\bar d\,\bar a .
\]
最后一式逐层取根基滤过的迹，每层的作用都是 \(\bar d\,\bar a\) 倍恒等。取 \(\lambda(s_D)=1\) 的 socle 元，则 \(\lambda(d s_D)=\bar d\)。由完美性甚至有精确公式
\[
                  \tau_D(a)=(\dim_k D)\bar a\,s_D .
\]
故 \(h=0\) 于 \(k\) 时核为零，\(h\ne0\) 于 \(k\) 时核为一维 socle。两端维数相同，核维数相同，结合 \(Z(A)=A\) 得 \(\dim_k Z(B)=h\)，故 \(B\) 交换。前一种情形直接得到 \(B\cong A\)，后一种情形得到
\[
                     B/\operatorname{soc}B\cong A/\operatorname{soc}A .
\]
这正是原文 (6)。

## 4. §6.2 从 socle 商恢复完全交

这里先分开嵌入维数和关系数。\(\mathfrak m=J(A)\) 若满足 \(\mathfrak m^2=0\)，则 \(\mathfrak m=\operatorname{soc} A\) 一维，与 \(r\ge2\) 矛盾。所以 \(h\ge 1+r+1\ge4\)。对两端任一代数 \(D\)，极大理想的平方均非零，否则 \(\dim_k D=2\)。因此它包含唯一的极小理想 \(\operatorname{soc}D\)。商掉 socle 不改变嵌入维数，由 (6) 得 \(B\) 的嵌入维数也为 \(r\)。

### 4.1 核对 (7)

设 \(D=Q/J\) 为分裂交换局部有限维自入射代数的极小呈示，\(Q=k[[X_1,\ldots,X_r]]\)，\(J\subseteq\mathfrak n^2\)。记 \(x_i=\overline{X_i}\)，取 \(s\in\mathfrak n\) 使 \(\bar s\) 生成 \(\operatorname{soc}D\)。Koszul 复形为
\[
          K_D=D\otimes_k\bigwedge k^r,\qquad
          \partial=\sum_i x_i\iota_i .
\]
若 \(z\in K_{D,j}\) 是圈且 \(j>0\)，将 \(\partial z=0\) 模 \(J(D)^2\) 得
\[
       \sum_i (x_i\bmod J(D)^2)\otimes\iota_i(z\bmod J(D))=0 .
\]
由 \(x_i\) 的独立性，常数部分的每个收缩均为零。每个正外次的基单项式都可由其中任一指标的收缩读出系数，故 \(z\in J(D)K_{D,j}\)。此处无需除以 \(j\)。

设 \(\lambda:D\to k\) 为 Frobenius 泛函。取 \(uv\) 在 \(e_1\wedge\cdots\wedge e_r\) 上的系数再施以 \(\lambda\)，得到 \(K_{D,i}\) 与 \(K_{D,r-i}\) 之间的完美配对。对 \(u\in K_{D,i+1}, v\in K_{D,r-i}\)，因 \(uv=0\)，导子公式给出
\[
           \langle\partial u,v\rangle=(-1)^i\langle u,\partial v\rangle .
\]
故 \(i\) 次边界的正交补恰为 \(r-i\) 次圈，反取正交补给出逆向等式。任一 \(i<r\) 和 \(|I|=i\)，\(\bar s e_I\) 都是圈，且它与所有互补次数的圈相乘为零，因而是边界。

特别地，\(r\ge2\) 时存在 \(\eta_i\in K_{D,2}\) 使 \(\partial\eta_i=\bar s e_i\)。提升到 \(K_Q\) 得
\[
                s e_i-\partial\widetilde\eta_i\in J K_{Q,1},
       \qquad   X_i s\in\mathfrak n J .
\]
后一式只用再取一次微分。这就证明了 (7)，没有用到 \(D\) 已为完全交。若 \(r=1\)，取 \(J=(X^h),\ s=X^{h-1}\)，便有 \(Xs\notin\mathfrak nJ\)，所以不能略去嵌入维数的条件。

### 4.2 关系数与其余 Betti 数

由 (7) 得 \(\mathfrak n(J+(s))=\mathfrak n J\)。且 \(s\notin J\)，\(\mathfrak n s\subseteq J\)，故
\[
       \dim_k (J+(s))/\mathfrak n(J+(s))=\dim_k J/\mathfrak nJ+1.
\]
在共同的 socle 商中固定极小生成元，分别提升到 \(A,B\)。两份 \(Q\) 到共同商的映射相同，核为同一理想，即 \(J_A+(s_A)=J_B+(s_B)\)。也可以固定 \(A\) 原来的完全交呈示，用 (6) 来选 \(B\) 的生成元。故 \(J_B\) 恰有 \(r\) 个极小生成元。它们在 \(r\) 维正则局部环 \(Q\) 中生成 \(\mathfrak n\)-准素理想，因而是参数系，构成正则列，见 [Stacks Project, Lemma 10.106.3](https://stacks.math.columbia.edu/tag/00NQ) 和 [Lemma 10.104.2](https://stacks.math.columbia.edu/tag/02JN)。这一步得到 \(B\) 为完全交，后面才能用判据确定单模像。

同一证明还给出全部 \(Q\)-Betti 数。令 \(D'=D/\operatorname{soc}D\)，\(\beta_i^Q(D)=\dim_k\operatorname{Tor}_i^Q(k,D)\)。包含 \(k\cong\operatorname{soc}D\hookrightarrow D\) 在 Koszul 同调上将 \(e_I\) 送到 \(\bar s e_I\) 的类，故在 \(i<r\) 时为零，在 \(i=r\) 时为同构。由长正合列有
\[
 \beta_i^Q(D')=\beta_i^Q(D)+\binom r{i-1}\quad(1\le i<r),
 \qquad \beta_r^Q(D')=r,\qquad\beta_r^Q(D)=1 .
\]
因此在这里 \(A,B\) 作为 \(Q\)-模的 Betti 数相同。关系数公式是 \(i=1<r\) 的情形。这些数与剩余域作为 \(D\)-模的 Betti 数须分开。

## 5. §6.3 单模像和给定等价

### 5.1 两个条件

记 \([1]=\Omega^{-1}\)，\(S=B/J(B)\)，\(M=F(S)\) 均取无投射项的代表。实际张量函子及其逆 \(G\) 是稳定范畴上的三角等价。由一次移位的自然同构逐次复合，得到与移位后复合相容的同构，故
\[
  \bigoplus_{q\ge0}\underline{\operatorname{Hom}}_A(M,M[q])
    \cong \bigoplus_{q\ge0}\underline{\operatorname{Hom}}_B(S,S[q])
    \cong \operatorname{Ext}_B^*(S,S)
\]
为分次代数同构。后一式的零次成立，因为 \(S\) 非投射且普通端环是 \(k\)，正次是以合冲计算扩张及 Yoneda 积。由 §4 得到条件 2。

条件 1 只须在 \(M\) 不在 \(k\) 的合冲轨道时验证。此时 \(G(k)\) 也不在 \(S\) 的合冲轨道。给定 \(N=\Omega^l M\)，把任意复合 \(N\to k\to N[1]\) 施以 \(G\) 再移位 \([l]\)，得到
\[
                      S\longrightarrow W\longrightarrow S[1],
               \qquad W=G(k)[l].
\]
\(W\) 为稳定砖且与 \(S\) 不在同一合冲轨道。此时 \(B\) 已知交换局部，故可直接用[中心元记录 §2](稳定AR猜想-中心元与合冲轨道的检测.md)。下面给出计算。

取极小投射盖 \(p:P\to W\)，记 \(K=\ker p,\ \mathfrak b=J(B)\)。用 \(u:S\to W,\ v:K\to S\) 表示上两箭。\(W,K\) 均为不可分解非简单模，故各自的 socle 包含在根基中，否则可劈出简单直和项。取 \(w\in P\mathfrak b\) 使 \(p(w)=u(1)\)。将复合取一次合冲，得到
\[
                     \mathfrak b\longrightarrow S,\qquad x\longmapsto v(wx).
\]
每个 \(x\in\mathfrak b\) 中心且幂零，故在 \(W\) 上的乘法在稳定端环 \(k\) 中为零。将投射分解中的末箭沿 \(p\) 提升，可取 \(a_x:W\to P\) 使 \(p a_x\) 为 \(x\) 的乘法。于是
\[
                        P\longrightarrow K,\qquad z\longmapsto zx-a_xp(z)
\]
为 \(B\)-模同态，把 \(w\) 送入 \(K\mathfrak b\)。又 \(a_xp(w)\) 被 \(\mathfrak b\) 消去，且 \(p a_xp(w)=u(1)x=0\)，所以 \(a_xp(w)\in\operatorname{soc}K\subseteq K\mathfrak b\)。故 \(v(wx)=0\) 对一切 \(x\) 成立。反移位并用 \(G\) 忠实即得条件 1。这一步只需对端交换局部和实际三角等价。

### 5.2 原文另用的形式形变

[短关系复核 §§8.1–8.2](稳定AR猜想-短关系零化理想复核-综合.md) 的第一种情形在这里也适用。若轨道外的 \(N\) 有非零复合 \(N\to k\to N[1]\)，取代表 \(u:N\to k,\ v:\mathfrak m\to N\)。合成 \(u\circ v\) 为零，可对 \(k\to N[1]\to k[1]\) 使用 §5.1 的中心元计算，取一次合冲后 \(\mathfrak m\to k\) 经投射分解的映射普通即为零。又 \(v\) 必消去 \(\operatorname{soc}A\)。否则它是单射，利用 \(A\) 内射将 \(\mathfrak m\hookrightarrow A\) 沿 \(v\) 延拓为 \(N\to A\)，因 \(N\) 无投射项，该映射的像在 \(\mathfrak m\) 中，从而 \(v\) 分裂，与 \(N\not\cong\Omega k\) 矛盾。

因此对 \(x\in\mathfrak m\) 取
\[
                        n*x=nx+z\,u(n)v(x)
\]
确实给出 \(k[[z]]\) 上自由、被 socle 消去的一阶不分裂形变。乘法中二次项含 \(u\circ v\)，一次项用 \(u(n x)=0,\ v(x)y=v(xy)\)。模 \(z^2\) 的扩张由沿 \(v\) 推出再沿 \(u\) 拉回得到。普通 Hom 维数上半连续，投射分解空间由 Frobenius 对偶基给出的矩阵的像计算，维数下半连续。若一般纤维与常值 \(N\) 间某一方向的稳定 Hom 非零，则该方向一般普通 Hom 维数至少为 \(1+\dim\mathcal P(N,N)=\dim\operatorname{End}_A(N)\)，故取等。相应的整 Hom 模模 \(z\) 后单射到 \(\operatorname{End}_A(N)\)，因为约化为零的映射可除以 \(z\)。等维使恒等映射提升为同构，违反一阶不分裂。故两向一般稳定 Hom 均为零。一般纤维无投射项且非零，稳定端环维数由上半连续性恰为一。以上开条件同时成立于某个 \(k\) 点，得到与 \(N\) 正交的非零稳定砖。因 \(B\) 局部，任一非零无投射项模到 \(S\) 的顶商稳定非零。通过等价和共同移位，\(N\) 也检测所有非零稳定对象，产生矛盾。

### 5.3 从稳定单模像到普通 Morita 等价

使用第 92 篇 §§1–5 的判据得到 \(M\cong\Omega^j k\)。反之每个 \(\{\Omega^j k\}\) 都是完整系统，因组成列给出 \(k\) 的扩张生成性，移位是三角自等价。

把给定等价后接 \(\Omega^{-j}\)，用 \(A\) 作为 \(A^e\)-模的双模合冲或余合冲实现。相应短正合列逐侧分裂，故张量仍正合，投射双模项张量后投射，给出与移位的自然稳定同构。去掉投射双模项后记所得双模为 \({}_B X_A\)。这一步也保留自然稳定同构。

此时 \(S\otimes_B X\cong X/J(B)X\) 稳定同构于 \(k\)。若它有普通投射项，取一个自由秩一项的生成元并提升为 \(z\in X\)。记 \(s_A,s_B\) 为两端非零 socle 元。则 \(zs_A\notin J(B)X\)。因 \(X\) 左自由，\(s_B z s_A\ne0\)。局部 Frobenius 代数 \(B\otimes_k A^{\mathrm{op}}\) 的 socle 由 \(s_B\otimes s_A\) 张成，其正则模经 \(1\mapsto z\) 映入 \(X\) 在 socle 上非零，故单且分裂。这与已经去掉投射双模项矛盾。

所以 \(S\otimes_B X\cong k\) 普通成立，\(X\) 的左自由秩为一。由两端等维，右自由秩也为一。左作用 \(B\to\operatorname{End}_A(X_A)\cong A\) 忠实且等维，故为代数同构。这给出普通 Morita 等价，且其稳定函子与原指定等价后接 \(\Omega^{-j}\) 自然同构。

## 6. §7 和嵌入维数一的边界

若 \(r=1\)，则 \(A=k[x]/(x^h)\)。不可分解非投射模为 \(A/(x^l)\)，\(1\le l<h\)。其端环维数为 \(l\)，经投射分解的端同态由 \((x^{h-l})\) 在 \(A/(x^l)\) 中的像给出，故稳定端环维数为 \(\min(l,h-l)\)。稳定砖只有 \(k,\Omega k\)，在 \(h=2\) 时二者相同。它们不能作为两个不同成员同现，因为 \(\Omega k\to k\) 的顶商稳定非零。各自均生成，故有限完整系统恰为这些单项系统。给定 Morita 型稳定等价时，源端全体单模的像构成完整系统，故基本且无半单直因子的 \(B\) 局部。再用 §3.1 的稳定类群及 §5.3 的秩一论证即可。

对于普通加性稳定等价，允许另一端为任意有限维代数。若 \(J(A)^2\ne0\)，按 [Koenig–Liu, Definition 2.1、Lemma 2.3(2) 和 Theorem 3.2](https://arxiv.org/pdf/1009.1427)，另一端所有非投射单模的像构成作者意义下的 SMS。右模可用相反代数处理。其定义中允许加入 \(\mathfrak e(A)\)。这里 \(A\) 自入射且无简单投射，唯一单模也不是结点。事实上 \(k\hookrightarrow J(A)\) 的 socle 嵌入不分裂，因为 \(J(A)\) 的 socle 简单而 \(J(A)\) 非简单。任何 \(k\to A\to J(A)\) 为零，因为第一箭落在 socle，第二箭由根基元决定。故该嵌入不能经投射分解，起于 \(k\) 的左几乎分裂映射的中项不能是投射模。这排除了结点。于是原定义的生成列在 \(A\) 端给出所需三角，故其像为本文的有限完整系统。稳定端除环在这里为 \(k\)，即使给定等价只要求加性也成立。由单项结论知另一端恰有一个非投射单模同构类。

若 \(J(A)^2=0\)，则 \(A=k[x]/(x^2)\)，不用无结点论证。它的稳定范畴只有一个非零不可分解对象同构类。另一端至少有一个非投射单模，否则所有单模投射而稳定范畴为零。不同非投射单模的稳定 Hom 为零，故也至多有一个。

综上，§§6–7 在指定范围内未发现缺口。普通加性稳定等价的计数不要求该函子保三角。关于指定函子经移位来自 Morita 等价的论证用到了实际张量实现。本文也未将完整系统的判据推广至任意正特征有限 weak SMS。
