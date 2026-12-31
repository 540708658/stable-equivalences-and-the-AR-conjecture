# 可对角化的 Nakayama 自同构与可平滑张量因子

2026 年 12 月 26 日。接[对称底代数与任意可平滑因子的计数](稳定AR猜想-对称底代数与任意可平滑因子的计数.md)。取代数闭域 \(k\)，任意特征。Nakayama 自同构的约定为 \(\lambda(xy)=\lambda(y\nu(x))\)，右模约定不变。下文说基本 Frobenius 代数有可对角化的 Nakayama 自同构，指存在一个 Frobenius 泛函使相应自同构作为 \(k\)-线性算子可对角化。

## 1. 结论

设 \(D\) 为连通、非半单、基本自入射代数，有可对角化的 Nakayama 自同构。设 \(E\) 是长度 \(n\ge2\) 的可平滑交换局部 Gorenstein 代数，\(A=D\otimes_k E\)。给定一个无半单块的基本自入射代数 \(B\) 及 \(B\) 和 \(A\) 之间的 Morita 型稳定等价。记 \(s=\ell(D)\)。则 \(B\) 也有可对角化的 Nakayama 自同构，且有 \(n\) 个与 \(D\) Morita 型稳定等价、无半单块并具有可对角化的 Nakayama 自同构的基本代数 \(D_i\)，满足
\[
                 \ell(B)-s=\sum_{i=1}^n(\ell(D_i)-s).                \tag{1}
\]
特别地，若 \(D\) 所在的 Morita 型稳定等价类已满足单模计数，则 \(A\) 的完整 SMS 及与 \(A\) 普通稳定等价的代数的非投射单模数均取值 \(s\)。这里最后一步用项目内完整 SMS 的双模实现及非投射单模像的生成性，参见[中心完全交扩张篇 §3](稳定AR猜想-中心完全交扩张与一般纤维的固定单模.md)及[中心首一关系扩张篇 §5](稳定AR猜想-中心首一关系扩张的对端结构和完整SMS的项数.md)。

## 2. 半线性作用及端环的泛函

先取任意两个无半单块的基本 Frobenius 代数 \(A,B\)，取两侧投射且给出稳定等价的 \({}_B N_A\)。先分裂出去所有投射双模直和项。记 \(H=\operatorname{End}_A(N)\)，则 \(B\subset H\)，\(H/B\) 为投射双模。这里及下文均按通常函数复合乘端环中的元。

给定 \(A,B\) 的 Frobenius 泛函及其 Nakayama 自同构 \(\nu,\tau\)。存在可逆线性映射 \(\theta:N\to N\) 使
\[
                 \theta(bua)=\tau(b)\theta(u)\nu(a).                 \tag{2}
\]
事实上 \(N^r=\operatorname{Hom}_A(N_A,A_A)\)、\(N^\ell=\operatorname{Hom}_B({}_BN,{}_BB)\) 分别为 \(N\) 在模去投射双模的范畴中的双侧逆。故二者稳定同构，也可直接展开 \(N^\ell\otimes_B N\otimes_A N^r\) 比较。两者均无投射双模直和项，因为它们是 \(N\) 的向量空间对偶作一侧扭转。所以实际同构。为核对方向，把 \(N^r\) 的元素 \(f\) 送到 \(\lambda_A f\)，把 \(N^\ell\) 的元素 \(h\) 送到 \(\lambda_B h\)，在 \(N^*=D_kN\) 的通常双模结构下分别得到
\[
                {}_\nu(N^*)_1,\qquad {}_1(N^*)_{\tau^{-1}} .
\]
例如 \(\lambda_A(af(u))=\lambda_A(f(u\nu(a)))\)。取对偶得到 \(N_\nu\cong{}_{\tau^{-1}}N\)，取适当方向的同构即为 (2)。

若 \(\nu\) 可对角化，则可把 (2) 中 \(\theta,\tau\) 同时换为其 Jordan 分解的半单部分。确实乘法及模作用把广义特征值 \(\alpha,\beta\) 的张量积送进广义特征值 \(\alpha\beta\) 的空间。故半单部分保持这些恒等式。此时还只知道 \(\tau_s\) 为代数自同构，下面说明它本身就是一个 Nakayama 自同构。以下仍写 \(\theta,\tau\) 表示换过的作用。

先记一个适用于一般 \(\nu\) 的公式。设投射右 \(A\)-模 \(P\) 有可逆的 \(\nu\)-半线性算子 \(\theta\)，取投射对偶基 \(p_l,f_l\)，即 \(u=\sum_l p_l f_l(u)\)。对 \(X\in\operatorname{End}_A(P)\) 令
\[
              \Lambda_\theta(X)=\sum_l\lambda_A(f_l(X\theta(p_l))).    \tag{3}
\]
这与对偶基无关。插入另一组 \(p'_j,f'_j\) 展开 \(p_l\)，再用
\(\lambda_A(c\nu(a))=\lambda_A(ac)\) 移过 \(f'_j(p_l)\)，对 \(l\) 求和即得另一组的结果。同一展开给出
\(\Lambda_\theta(XY)=\Lambda_\theta(Y\theta X\theta^{-1})\)。

配对完美。若 \(X\ne0\)，取 \(u\) 使 \(X\theta(u)\ne0\)，再取 \(f:P\to A\) 使 \(\lambda_A(f(X\theta(u)))\ne0\)。这是因为投射对偶基能分离点，且可在 \(f\) 的值上左乘任一元素。令 \(Y(v)=u f(v)\)。由 (3) 展开并移过 \(\nu(f(p_l))\) 得 \(\Lambda_\theta(X\theta Y\theta^{-1})=\lambda_A(f(X\theta(u)))\)。亦可用自由模上带可逆矩阵的通常迹公式验证。

取 \(P=N\)。因 \(\theta X\theta^{-1}\) 在 \(B\) 上就是 \(\tau\)，(3) 的配对映射限制到 \(B\) 后仍为完美配对。具体地，双模映射
\[
 B_\tau\longrightarrow H_{\operatorname{Ad}\theta}
       \xrightarrow{\sim} H^*\longrightarrow B^*
\]
中间取 \(x\mapsto(y\mapsto\Lambda_\theta(yx))\)，两端箭头为包含与限制。因 \(H/B\) 为投射双模，扭转与对偶保持投射，复合在稳定双模范畴为同构。两端均无投射双模直和项，故复合本身为同构。于是 \(\Lambda_\theta|_B\) 的 Nakayama 自同构就是 \(\tau\)。这也证明了可对角化的 Nakayama 自同构的存在性在这里的稳定等价下传递。

## 3. 保持作用的形变

回到 \(A=D\otimes E\)。在 \(D\) 上选择相应的 \(\nu_D\) 和 Frobenius 泛函。可选 \(\nu_D\) 保持的半单子代数 \(S_D\) 映同构到 \(D/J(D)\)。这里给出一个直接说明。逐个商 \(D/J(D)^a\) 提升单位截面。到下一层时，先选与作用相容的含幺线性提升，这可在各特征空间分别完成。新核平方零，乘法误差为 \(S_D\) 系数的二次 Hochschild 圈。因 \(k^s\) 可分，此圈有一次原像，取原像的特征值一分量即可保持作用。这里对有限维 Hom 空间取共轭作用，微分与作用交换。亦可用顶点幂等元的可分元 \(\sum e_j\otimes e_j\) 直接作收缩。

对 \(S_D\) 的本原幂等元 \(e\)，若 \(\nu_D(e)\ne e\)，则 \(\lambda_D(e)=\lambda_D(e\nu_D(e))=0\)。对固定的 \(e\)，对应的单模字符 \(\chi_e\) 满足 \(\chi_e(xy)=\chi_e(y\nu_D(x))\)。因此从泛函中减去 \(\sum_e\lambda_D(e)\chi_e\)，仍保持同一个 Nakayama 自同构，且在 \(S_D\) 上为零。因修改在底上为零而每个非零右理想与底相交，修改后的配对仍完美。以下以 \(\lambda_D\) 表示该泛函。

取分裂一般纤维的一参数平滑 \(S/O\)，其中 \(O\) 为等特征完备 DVR，剩余域为 \(k\)，分式域为 \(K\)，\(S_K=K^n\)。取
\[
 \mathcal A=D\otimes S,\qquad \nu=\nu_D\otimes 1,\qquad
 \Lambda_{\mathcal A}=\lambda_D\otimes\mu,
\]
\(\mu\) 为特殊纤维 Frobenius 泛函的任意 \(O\)-线性提升。于是配对完美，Nakayama 自同构为 \(\nu\)。对特殊纤维施 §2，得到可对角化的 \(\theta,\tau\)。

设 \(V=N/NJ(A)\)。由 \(S_D\) 半单性可选右 \(S_D\)-线性截面。因为 \(\theta\) 对 \(S_D\) 半线性，截面所在的 Hom 空间在其共轭作用下不变。取特征值一分量，得到等变截面。因此
\[
                   N\simeq V\otimes_{S_D} A
\]
与 \(\theta\) 相容，右边的作用为 \(\bar\theta\otimes\nu\)。确实截面诱导的右模映射在顶上同构，且两端投射。取 \(\mathcal N=V\otimes_{S_D}\mathcal A\)，配以同一形式的 \(\theta\)。在 \(\mathcal H=\operatorname{End}_{\mathcal A}(\mathcal N)\) 上，\(\operatorname{Ad}\theta\) 有按 \(k\) 中常特征值分解的自由直和项。可由 \(S_D\) 各角的矩阵分解，或先在 \(D\) 上取端环再张 \(S\) 看出。

在 \(\mathcal H\) 中提升 \(B\) 时，始终取 \(\operatorname{Ad}\theta\) 不变的子代数。具体按完全交篇 §3 的提升，每次先按特征空间提升 \(B\) 的一组特征基，包含单位。若已封闭模一致化元的 \(a\) 次幂，则下一层模当前子空间的乘积误差是 \(H/B\) 值的规范化二次圈，且保持作用。该双模投射又内射，故有规范化一次原像。取其特征值一分量，修改提升后保持作用并封闭到下一层。取极限得到 \(\mathcal B\) 和两侧投射的等价双模。此处只对可对角化算子取特征分量，并未除以某个群的阶。

(3) 在投射 \(\mathcal A\)-模上仍定义 \(O\)-线性泛函。其在 \(\mathcal B\) 上的限制约化后由 §2 完美，故整阶上完美，其 Nakayama 自同构为 \(\operatorname{Ad}\theta|_{\mathcal B}\)。

## 4. 一般纤维无矩阵块

在代数闭包 \(\bar K\) 上计算。任一块的中心幂等元均由 Nakayama 自同构固定，这是因为 \(\lambda(cx)=\lambda(xc)=\lambda(x\nu(c))\)。若存在矩阵块 \(F\)，则 \(\operatorname{Ad}\theta\) 在 \(F\) 上为可对角化的内自同构。该块有不变的秩一幂等元 \(f\)。事实上实现内自同构的可逆矩阵的幺幂部分诱导的共轭必须为恒等，故该部分为标量，即恒等。取特征基下的一个对角矩阵单位即可。

由于 \(f\) 不变，完美配对限制到 \(f\mathcal B_{\bar K}f=\bar K f\) 仍完美。确实 \(\Lambda_\theta(fY)=\Lambda_\theta(fYf)\)。特别地
\[
                              \Lambda_\theta(f)\ne0.                   \tag{4}
\]
另一方面，\(f\mathcal N_{\bar K}\) 与 \((1-f)\mathcal N_{\bar K}\) 都是稳定于 \(\theta\) 的投射右模。在 (3) 中取两者对偶基的并，计算 (4) 只须在前者上对恒等映射用 (3)。一般纤维的半单子代数为 \(S_D\otimes\bar K^n\)。重复 §3 取等变顶截面，\(f\mathcal N_{\bar K}\) 是从其顶诱导的模，且 \(\theta\) 由顶上的作用与 \(\nu\) 给出。取顶上逐点的基及其诱导的对偶基，则 (3) 中全部 \(f_l(\theta(p_l))\) 属于 \(S_D\otimes\bar K^n\)。泛函 \(\Lambda_{\mathcal A}\) 在这里为零，矛盾。

一般纤维因此只有与 \(n\) 份 \(D\) 对应的非半单块。每块可取基本满角并保留 Nakayama 自同构的可对角化性。为核对此点，先按 §3 的平方零提升取不变的半单子代数，商是分裂半单代数，仍可用可分性。在被置换的一圈矩阵因子中，某个因子上绕行一次的自同构可对角化，按上段选不变的秩一幂等元，沿圈传递即可。所得满幂等元不变，故泛函在角上完美，限制的自同构仍可对角化。

最后用完全交篇 (5) 的分解映射整核及余核同构，\(d_A\) 满且核秩为 \((n-1)s\)，即得 (1)。把有限多个数据降回 \(k\) 时，如对称底篇 §4，另保留 Frobenius 泛函、特征基和逆矩阵即可。这里不要求特征值在约化后仍互异，保留一组特征基就够了。

**界限。** 此证明需要底代数的 Nakayama 自同构可以选成可对角化的。在一般幺幂情形，等变顶截面和等变提升的一次原像均须另作论证。即使在可对角化情形，(1) 本身也没有排除 \(\ell(D_i)>s\)。
