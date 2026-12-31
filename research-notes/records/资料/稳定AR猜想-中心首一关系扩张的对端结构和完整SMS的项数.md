# 中心首一关系扩张的对端结构和完整 SMS 的项数

2026 年 12 月 15 日。以下取任意特征的代数闭域 \(k\)，用有限维右模。继续 [中心首一关系扩张下有限weak-SMS的限制](<稳定AR猜想-中心首一关系扩张下有限weak-SMS的限制.md>)。这里不要求在底代数上已知计数结论，也不要求底代数对称。

**定理。** 设 \(B\) 为有限维自入射代数，\(m\ge2\)。令
\[
              A=B[x]/(x^m+\sum_{j=0}^{m-1} c_jx^j),\qquad
                 x\ \text{中心},\quad c_j\in Z(B)\cap J(B).
\]
则 \(A\) 上每个有限完整 SMS 的项数等于 \(\ell(B)=\ell(A)\)。所以任何与 \(A\) 普通 \(k\)-线性稳定等价的有限维代数恰有 \(\ell(B)\) 个非投射单模。

还有如下结构结论。设 \(B\) 无半单直因子。给定一个有限完整 SMS，设 \(\Gamma\) 是将它实现为单模像的基本自入射代数，\(\Delta\) 是将它在 \(B\) 上的限制去掉投射项后所得系统实现为单模像的基本自入射代数。两项实现用两侧投射双模给出，两代数均不取半单块。则有含单位的嵌入 \(\Delta\subseteq\Gamma\) 及 \(y\in Z(\Gamma)\cap J(\Gamma)\)，使
\[
                   \Gamma\cong \Delta[Y]/(Y^m+\sum_{j=0}^{m-1}d_jY^j),
            \qquad Y\longmapsto y,\qquad d_j\in Z(\Delta)\cap J(\Delta).
                                                                     \tag{1}
\]
限制与两个等价在稳定范畴中给出交换到自然同构的方块。变量 \(y\) 对应于 \(x\) 的稳定作用。没有预先指定 \(d_j\) 在普通中心中的取值。

证明的要点是检测一次扩张。把限制函子移到另一端并删去投射双模项后，它把每个单模送到另一个单模，因而也是沿一个代数同态的限制。若一个单模扩张被限制成分裂扩张，又被传来的中心变量消去，则它分裂。由此对端由底代数和这个中心变量生成。从双模分解中即可排除全部投射误差。

## 1. 所用的等价及伴随

若 \(B\) 无半单直因子，可先取基本代数。取基本幂等元的角与中心变量的扩张交换。记 \(F:\mathrm{mod}\,A\to\mathrm{mod}\, B\) 为限制，\(G=-\otimes_B A\)。由 [中心首一关系扩张下有限weak-SMS的限制](<稳定AR猜想-中心首一关系扩张下有限weak-SMS的限制.md>)，给定系统的无投射项代表 \(M_i\) 限制到 \(B\) 后，去掉投射项得到同样多项的完整 SMS。两个系统均在各自的 Nakayama 函子作用下封闭。记
\[
       {}_\Gamma N_A,\qquad {}_\Delta L_B
\]
为两项实现，标号使 \(\Gamma\) 的单模 \(S_i\) 对应 \(M_i\)，\(\Delta\) 的单模 \(U_i\) 对应 \(F M_i\) 的非投射部分。两项实现存在，见 [局部形变中由一般纤维的SMS得到特殊纤维的计数](<稳定AR猜想-局部形变中由一般纤维的SMS得到特殊纤维的计数.md>) §1 的矩阵构造。该节只用自入射性。给定的两侧投射张量等价也可直接使用。

说明一下未加对称性时的双模事实。若 \({}_C H_D\) 两侧投射，\(C,D\) 自入射，则
\[
     H^r=\operatorname{Hom}_{D}(H_D,D_D),\qquad
     H^\ell=\operatorname{Hom}_{C}({}_CH,{}_CC)
\]
都两侧投射。比如 \(H^r\) 为左 \(D\)-投射，作为右 \(C\)-模可用 Frobenius 泛函写成 \(D_k({}_C H)\)，故投射。两者分别给右伴随与左伴随，下降到稳定范畴后仍然如此。若两端无半单块且原张量在稳定范畴给等价，则
\[
           H\otimes_D H^r\cong C\oplus P,\qquad
           H^r\otimes_C H\cong D\oplus Q,                                 \tag{2}
\]
其中 \(P,Q\) 为投射双模，\(H^\ell\) 也有同样的式子。第一式中 \(C\) 的包含可取伴随单位。具体地，单位作用在任一单模上是稳定同构，因该单模非投射，普通映射为单射且余核投射。余单位给对偶的满射且核投射。沿组成列归纳即对所有模如此。双模层面上的余核及核均在左侧投射，张量每个右单模后为右投射。于是它们是投射双模。事实上可从左顶的各分量取右模截面，以这些映射在左侧生成相应投射双模到原双模的映射。它在左顶上同构，左侧又均投射，故同构。因两端基本自入射，包络代数自入射，所需分裂均成立。左伴随的情形同理。这里不要求两个伴随的原始双模相等。

## 2. 把函子写成沿子代数的限制

置
\[
                    {}_\Gamma T_\Delta=N\otimes_B L^r ,
\]
其中 \(N\) 在右侧先限制到 \(B\)。此双模两侧投射，且 \(S_i\otimes_\Gamma T\cong U_i\oplus P_i\)，其中 \(P_i\) 投射。可同时分去所有 \(P_i\)。确实，沿 \(e_iT\to S_i\otimes_\Gamma T\) 提升 \(P_i\) 的包含为右模同态，得到
\[
                \bigoplus_i\Gamma e_i\otimes_k P_i\longrightarrow T .
\]
映射在左顶上单射。取补并提升补的基，将它在左侧补成同构，故原映射单射。源为投射内射双模，因而分裂。记去掉该直和项后的双模为 \(T_0\)。

每个 \(U_i\) 一维，故 \({}_\Gamma T_0\cong{}_\Gamma\Gamma\)。取一个这样的同构，右作用给出 \(\varphi:\Delta\to\Gamma\)，从而 \(T_0={}_\Gamma\Gamma_\Delta\)。右侧投射且每种 \(U_i\) 都是它的商，故为投射生成元，\(\varphi\) 单射。今后沿 \(\varphi\) 写 \(\Delta\subseteq\Gamma\)。这个嵌入诱导半单商的同构，因为各单模的限制恰为标号对应的单模。特别地
\[
                    J(\Delta)=\Delta\cap J(\Gamma).
\]
在稳定范畴中用 \(T_0\) 代替 \(T\) 给同一函子，故有定理所述的方块。

取左伴随。由 \({}_\Gamma T_0={}_\Gamma\Gamma_\Delta\) 得
\[
             T_0^\ell\otimes_\Gamma T_0\cong {}_\Delta\Gamma_\Delta.
\]
另一方面，把 \(T=N\otimes_A {}_AA_B\otimes_B L^r\) 的左伴随按反次序展开。用 (2) 得
\[
\begin{aligned}
       T^\ell\otimes_\Gamma T
          &\cong (L^r)^\ell\otimes_B
                     {}_B(N^\ell\otimes_\Gamma N)_B\otimes_B L^r\\
          &\cong (L^r)^\ell\otimes_B {}_BA_B\otimes_B L^r
                       \ \oplus\ (\text{投射双模})\\
          &\cong \Delta^{\oplus m}\oplus(\text{投射双模}) .
\end{aligned}
\]
这里 \({}_BA_B\cong B^{\oplus m}\)。两侧限制 \(A\)-投射双模仍得 \(B\)-投射双模，且两侧投射的双模与投射双模张量仍为投射双模。取左伴随也保投射双模，直接对两个单侧投射模的外张量积取对偶即可。因为 \(\Delta\) 无半单块，其正则双模无投射直和项。事实上这样的直和项必为投射双模块，该块在每个单模上张量后均给投射模，故半单。由 Krull–Schmidt 定理，
\[
                  {}_\Delta\Gamma_\Delta
                        \cong \Delta^{\oplus m}\oplus Q_0                 \tag{3}
\]
且 \(Q_0\) 为投射双模。

## 3. 一次扩张的检测

用 (2) 的单位 \(\eta:\Gamma\to N\otimes_A N^r\) 及双模收缩 \(\pi\) 取
\[
                   y=\pi\big((x\ \text{在 }N\text{ 上的作用})\,
                                      \eta(1)\big)\in Z(\Gamma).
\]
对于每个 \(\Gamma\)-模 \(W\)，\(y\) 在 \(W\) 上的作用送到 \(W\otimes_\Gamma N\) 后，稳定地等于乘 \(x\)。确实，再作用右伴随后，\(\eta_W\) 与 \(\pi_W\) 稳定互逆，且 \(\eta_W\) 对乘 \(y\) 自然。用右伴随在稳定范畴上忠实即可。乘 \(x\) 在每个 \(M_i\) 上稳定为零，故 \(y\) 消去所有单模，属于 \(J(\Gamma)\)。

断言对任意短正合列
\[
                    0\longrightarrow S_j\longrightarrow W
                                  \longrightarrow S_i\longrightarrow0,   \tag{4}
\]
若限制到 \(\Delta\) 后分裂且 \(Wy=0\)，则 (4) 分裂。

用 \(N\) 把 (4) 送到 \(A\)，记源端商模为 \(M=S_i\otimes_\Gamma N\)，子模为 \(V=S_j\otimes_\Gamma N\)，中项为 \(E\)。允许两端有投射项。由 §2，限制到 \(B\) 后扩张分裂，因为再用 \(L^r\) 后扩张类为零，而稳定等价在一次扩张上给同构。乘 \(x\) 在 \(E\) 上稳定为零，限制后仍然如此。在选定的 \(B\)-分裂下，它的非对角分量
\[
                              v:FM\to FV
\]
因此经 \(B\)-投射模分解。

采用 [中心首一关系扩张下有限weak-SMS的限制](<稳定AR猜想-中心首一关系扩张下有限weak-SMS的限制.md>) 的相对正合列
\[
               0\to M\to X\xrightarrow{q}X\xrightarrow{\epsilon}M\to0,
                  \qquad X=GFM,\quad q=1\otimes x-d_M\otimes 1.
\]
设 \(Z=\operatorname{im}q\)，记两支短正合列的连接映射为 \(a:M\to Z[1]\) 及 \(b:Z\to M[1]\)，置 \(\theta=b[1]a:M\to M[2]\)。把所取 \(B\)-截面经伴随变为 \(X\to E\)，限制到 \(Z\subseteq X\) 得 \(s:Z\to V\)。扩张类为 \(\xi=s[1]a\)。复合 \(X\xrightarrow{q} Z\xrightarrow{s}V\) 在 \(u\otimes1\) 处的值是 \(v(u)\)，故该复合经投射模分解。由 \(0\to M\to X\to Z\to0\) 给出的三角，\(s\) 在稳定范畴中经 \(b\) 分解，因而
\[
                      \xi=w[2]\,\theta,\qquad w:M\to V[-1].             \tag{5}
\]

以 \(\mathbb S=[-1]\nu_A\) 记稳定 Serre 函子，取任意 \(c:V[1]\to\mathbb S M\)。则
\[
              (\mathbb S\theta)c:V[1]\longrightarrow (\nu_A M)[1]
\]
是两个移位后的系统成员之间的稳定映射。若非零，必为同构。但 \(F\theta=0\)，因为 \(\epsilon\) 在 \(B\) 上有截面。又 \(F\nu_A\cong\nu_B F\)，故 \(F(\mathbb S\theta)=0\)，而 \(FV\) 稳定非零。矛盾。因此由 Serre 自然性，
\[
             \operatorname{tr}_M(c\,w[2]\,\theta)
                   =\operatorname{tr}_{M[2]}((\mathbb S\theta)c\,w[2])=0 .
\]
配对非退化给 \(\xi=0\)，再由 \(N\) 诱导的等价得 (4) 分裂。这一步既不要求 Nakayama 函子为恒等，也不要求每个 \(M_i\) 没有二周期性。

## 4. 箭、双模与首一关系

取 \(\Delta\) 的一组本原正交幂等元，在 \(\Gamma\) 中仍为完全本原系。由 §3，
\[
                J(\Gamma)=J(\Delta)+\sum_i k e_i y + J(\Gamma)^2 .       \tag{6}
\]
否则在某个 \(e_i J(\Gamma)e_j/e_i J(\Gamma)^2e_j\) 上有非零线性泛函消去相应的前两项。让幂等元按 \(S_i,S_j\) 的标号作用，让根基由这个泛函从商的基向量送入子模，即得到非分裂的 (4)。根基平方作用为零，故这确为模。它限制后分裂且被 \(y\) 消去，矛盾。逐次取 (6) 的乘积并用根基幂零性，得 \(\Gamma=\Delta[y]\)。

因 \(y\) 中心，有限个幂给出双模满射 \(\Delta^{\oplus a}\twoheadrightarrow {}_\Delta\Gamma_\Delta\)。若 (3) 中 \(Q_0\ne0\)，再投影到它便给分裂满射，与 \(\Delta\) 没有投射双模直和项矛盾。所以
\[
                           {}_\Delta\Gamma_\Delta\cong\Delta^{\oplus m}.   \tag{7}
\]
这已经足够计数。为证 (1)，固定 (7) 中的双模同构，\(y^h\) 对应 \(Z(\Delta)^m\) 中的列。模掉 \(J(\Delta)\) 后，每个顶点上所得 \(m\) 维空间均由 \(1,y,\ldots\) 的像张成。乘 \(y\) 为幂零算子，故每处前 \(m\) 列即为基且第 \(m+1\) 列为零。于是 \(1,y,\ldots,y^{m-1}\) 给出 \(\Gamma\) 的左 \(\Delta\)-基。\(y^m\) 的系数属于 \(J(\Delta)\)，又由同 \(\Delta\) 的交换性及展开唯一性，系数在中心内。得 (1)。

## 5. 计数与普通稳定等价

以右投射模的组成向量为 Cartan 矩阵的列。由 (7) 且单模限制仍为配对的单模，\(C_\Gamma=mC_\Delta\)。同理 \(C_A=mC_B\)。用 (2) 的正反张量函子得到
\[
                    \operatorname{coker} C_\Gamma\cong
                              \operatorname{coker} C_A
\]
作为阿贝尔群同构，因为投射双模的作用在这些商中为零。取任一素数 \(p\mid m\)，张量 \(\mathbb F_p\)，两边维数恰为 \(\ell(\Gamma)\) 和 \(\ell(A)\)。这里的 \(p\) 不依赖于 \(k\) 的特征。

若 \(B\) 有半单直因子，先按块分解，各稳定砖位于单个块内，生成性可逐块投影。每个半单块的扩张 Morita 等价于 \(k[x]/(x^m)\)。长度 \(i\) 的非投射不可分解模的稳定端环维数为 \(\min(i,m-i)\)，两种可能长度 \(1,m-1\) 之间又有非零稳定映射，故恰贡献一项。

最后设 \(C\) 为任一有限维代数，与 \(A\) 有普通稳定等价。按 [偶数压缩情形的复核-综合](<稳定AR猜想-偶数压缩情形的复核-综合.md>) §3，在 \(\underline{\mathrm{mod}}\,C\) 中，被所有到非投射单模的映射后复合为零的态射构成幂零理想。理由是去掉投射项后，到单模的投射分解映射必为零，不然会分裂出该单模的投射盖。故理想中每个态射的像都在靶的根基内。将非投射单模族送到 \(A\) 得有限稳定正交砖族 \(\mathcal U\)，相应理想仍幂零。对任意 \(X=X_0\) 依次取左 \(\operatorname{add}\mathcal U\) 逼近并补成三角
\[
                  X_{i+1}\longrightarrow X_i\longrightarrow U_i'
                                          \longrightarrow X_{i+1}[1].
\]
每支第一箭均在该理想中，故某个 \(X_c\to X_0\) 的复合为零。八面体公理给出其锥由 \(U_0',\ldots,U_{c-1}'\) 扩张得到，零映射的锥含 \(X\) 为直和项。因此 \(\mathcal U\) 是完整 SMS，可用以上计数。这里没有假设给定加性等价保三角。

## 6. 范围和续查

这是项目内自检稿。§1 依赖完整系统的双模实现，§2 及 §3 依赖 [中心首一关系扩张下有限weak-SMS的限制](<稳定AR猜想-中心首一关系扩张下有限weak-SMS的限制.md>) 的限制正交和不丢项。单一中心首一关系、任意自入射系数和任意特征均保留。有限 weak SMS 在 [中心首一关系扩张下有限weak-SMS的限制](<稳定AR猜想-中心首一关系扩张下有限weak-SMS的限制.md>) 中只证明与限制等势，本篇不能对仅有弱检测的族直接使用双模实现。多条同时出现、不能写成逐次首一扩张的关系，尚缺限制后正交和检测一次扩张的论证。

与[主记录 §114](../稳定AR猜想-研究记录-2026-11-21.md)的区别在于那里允许多元完全交型关系，使用对称性和 Galois 分解矩阵。这里直接从单个中心变量的作用证明对端也有相同次数的首一关系。逐步检查时应保留 §2 的左伴随次序和 §3 中的 \(F\theta=0\)，不能仅凭 \(\Omega^2 M\cong M\) 与否作判断。
