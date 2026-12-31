# Tame 自入射代数的有限 weak SMS

2026 年 12 月 13 日，项目内推导。底域 \(k\) 代数闭，特征任意，采用有限维右模。去掉半单直因子并取基本代数。文中有限 weak SMS 指有限正交稳定砖组 \(\mathcal S\)，使每个非零稳定对象都有非零稳定态射到其中某一项。SMS 还要求通过有限次扩张生成整个稳定范畴。

## 1. 结论与思路

**定理。** 若 \(A\) 是 tame 自入射代数，则 \(\underline{\mathrm{mod}}\,A\) 的每个有限 weak SMS 都是 SMS。

这个结论解决生成性，单独使用它还得不到一般 tame 自入射代数的项数。结合[从 socle 商的分次到计数](稳定AR猜想-从socle商的分次到tame自入射代数的计数.md)，当该记录中的分次条件成立时，每个有限 weak SMS 恰有 \(s(A)\) 项。特别地，这包括 \(J(A)^4=0\) 的情形。

思路是先按[项目的 SMS 实现论证 §1](稳定AR猜想-自入射代数的零根基余中心归约.md) 构造有限长度范畴 \(\mathcal H\)，暂不要求它有足够投射。它可写成某个完备代数 \(B\) 的有限维模范畴。若 \(B\) 有限维，存在右逼近，弱生成足以推出扩张生成。若 \(B\) 无限维，利用 \(A\) 的 tame 性，排除局部角中三种小的根基立方零商，从 \(B\) 构造一个 \(k[[t]]\) 上的模。它的截断有界地生成而长度无界。把它送回 \(A\) 后，弱生成迫使泛纤维投射，进而截断的稳定同构类最终不变，这与原范畴中的长度矛盾。

## 2. 一个有限长度范畴

写 \(\mathcal S=\{X_1,\ldots,X_l\}\)，各项取无投射直和项的普通代表。以下使用一个有限长度 \(k\)-线性 Abel 范畴 \(\mathcal H\) 和正合函子
\[
              G:\mathcal H\longrightarrow\mathrm{mod}\, A.
\]
写 \(\pi\) 为 \(G\) 后接稳定商。所需性质如下。

* \(\mathcal H\) 只有 \(l\) 个单对象 \(L_i\)，其端环为 \(k\)，且 \(G L_i=X_i\)。各 Hom 和一次扩张空间有限维。
* \(\pi\) 为满函子，即态射上的映射为满射。对所有 \(U,V\in\mathcal H\)，有
\[
   \operatorname{Ext}^1_{\mathcal H}(U,V)
       \ \cong\ \underline{\operatorname{Hom}}_A(\pi U,\pi V[1]).
                                                               \tag{1}
\]
* \(\pi\) 的本质像就是 \(\mathcal F=\operatorname{Filt}(\mathcal S)\)，对直和项封闭。像非零的不可分解对象仍不可分解，其同构类可从像恢复。像为零的不可分解对象只有有限个同构类。

为核实在尚无扩张生成性时也有这些性质，取各 \(X_i\) 的上有界有限生成投射分辨率之和 \(P\)，写 \(D=\operatorname{End}^{\bullet}_A(P)\)，\(E=\prod_i k e_i\) 为链投影张成的子代数。取正 dg 子代数 \(D_+\)，零次为 \(E\)，一次是 \(dD^0\) 在 \(D^1\) 中的一个 \(E\)-双模补空间，更高次保留原分量。包含在所有正次上诱导上同调同构。在右 dg 模导出范畴中取由 \(e_iD_+\) 三角生成的全子范畴。这些对象负次 Hom 为零，零次 Hom 为 \(k\delta_{ij}\)。由 [Rickard–Rouquier, Hypothesis 1 与 Propositions 3.4–3.5 后的说明](https://www.math.ucla.edu/~rouquier/papers/stable.pdf)，它们是一个有限长度心 \(\mathcal H\) 的全部单对象。函子 \(-\otimes^{\mathbf L}_{D_+}P\) 将单对象送到 \(X_i\)，因而将整个心送入普通模，限制为所需正合函子 \(G\)。

这个三角函子后接奇异范畴的商，并用自入射代数的奇异范畴与稳定范畴的等价。对单对象之间的 Hom，零次到稳定 Hom 的映射为满射，所有正次映射为同构。对心中任意两个对象仍然如此。先固定单源对靶的长度归纳，再固定靶对源的长度归纳，比较长正合列。第 \(n\) 次的满性用较短对象第 \(n\) 次的满性和第 \(n+1\) 次的单性，正次的单性另用第 \(n-1\) 次的满性。这给出满性和 (1)。

对不可分解对象，其稳定像的端环为局部环的商。满性还表明若两个不可分解对象的像非零且同构，则提升同构及逆所得的两个复合均为单位，故原对象同构。由 Krull–Schmidt 分解，本质像对直和项封闭。由 (1) 它对扩张封闭，故等于 \(\mathcal F\)。若 \(\pi U=0\)，由 (1) 知 \(U\) 投射且内射。有限长度范畴中不可分解投射至多每个单对象一个。事实上，对某个单商的满射必右极小，因为保持满射不变的自同态不可能幂零，再用 Fitting 分解。因此它是该单对象的投射盖。这些论证都未使用 \(\mathcal F\) 等于整个稳定范畴。

## 3. 用有限维代数的逆系描述 \(\mathcal H\)

令 \(\mathcal H_n\) 为 \(\operatorname{rad}^n U=0\) 的对象组成的全子范畴。这里根基取核，使商为最大的半单商。它在满射下映到靶的根基，在子对象下有相应包含。故 \(\mathcal H_n\) 对子商和有限直和封闭，是 Abel 范畴。每个 \(U\) 都在某个 \(\mathcal H_n\) 中。

在 \(\mathcal H_1\) 取 \(Q_{i,1}=L_i\)。归纳设 \(Q_{i,n}\) 是 \(L_i\) 在 \(\mathcal H_n\) 中的投射盖。在 \(\mathcal H\) 中作泛扩张
\[
 0\longrightarrow K_{i,n}\longrightarrow Q_{i,n+1}
                    \longrightarrow Q_{i,n}\longrightarrow0,\quad
 K_{i,n}=\bigoplus_j D_k\operatorname{Ext}^1_{\mathcal H}(Q_{i,n},L_j)
                                     \otimes_k L_j .
\]
即取使每个连结映射 \(\operatorname{Hom}(K_{i,n},L_j)\to\operatorname{Ext}^1(Q_{i,n},L_j)\) 为同构的扩张。故顶不变，且向 \(Q_{i,n+1}\) 拉回会消去 \(Q_{i,n}\) 被任一半单对象扩张的类。

有 \(\operatorname{rad}^n Q_{i,n+1}=K_{i,n}\)。包含于右侧由商得出，若严格包含，将 \(K_{i,n}\) 映到一个单商并杀掉左侧，推出的非零扩张在 \(\mathcal H_n\) 中，矛盾。于是 \(Q_{i,n+1}\in\mathcal H_{n+1}\)。给定该范畴的满射 \(U\to V\) 及映射 \(Q_{i,n+1}\to V\)，先模去各自第 \(n\) 次根基，用 \(Q_{i,n}\) 的投射性提升到 \(U/\operatorname{rad}^n U\)。再用上述拉回消失提升为 \(Q_{i,n+1}\to U\)。与所给映射的差落入 \(\operatorname{rad}^n V\)，它可经半单满射 \(\operatorname{rad}^n U\to\operatorname{rad}^n V\) 提升。这证明了投射性。

取 \(Q_n=\bigoplus_iQ_{i,n}\)，\(B_n=\operatorname{End}(Q_n)\)。则 \(\operatorname{Hom}(Q_n,-)\) 给出 \(\mathcal H_n\simeq\mathrm{mod}\,B_n\)。由上述根基商和投射性，自然映射 \(B_{n+1}\to B_n\) 满，核为 \(\operatorname{rad}^n B_{n+1}\)，这些等价与限制到较小的 \(\mathcal H_n\) 相容。写
\[
                      B=\varprojlim B_n,\qquad \mathfrak r=J(B).
\]
它是有限箭图的完备路径代数的闭理想商，且 \(B/\mathfrak r^n=B_n\)。确实，顶点取相容的投影，箭取 \(B_2\) 的根基基的逐角相容提升。每一级的根基幂商由相应长度的路生成。逐次修正给出从完备路径代数到 \(B\) 的满射，也表明映到 \(B_n\) 为零的元素都由次数至少 \(n\) 的级数给出。按长 \(n\) 的有限个前缀分组，即得通常的理想幂。常数项为零的理想由几何级数求逆可知正是根基。于是 \(\mathcal H\) 等价于 \(B\) 的有限维模范畴，因为每个有限维模都被某次根基幂零化。

## 4. Tame 性排除的参数族

对任一 \(n\)，\(B_n\) 不可能有如下模族。在 \(\mathbb A^2_k\) 的非空开集上由正则矩阵给出，各模不可分解，每个同构类只出现有限次。相同的排除也适用于 \(B_n\) 的商及这些商的幂等元角。

先看 \(B_n\)。删去有限个参数可令第 2 节的 \(\pi\) 像均非零。\(G|_{\mathcal H_n}\) 是有限维代数模范畴间的正合 \(k\)-线性函子，由一个有限维双模张量给出。取一个有限呈示并在稠密开集上固定各矩阵秩和主子式，所得像仍为固定维数的正则模族。每个像均为一个不可分解非投射模与一个投射模的直和，普通同构类仍只有有限个原像。投射项仅有有限种，而 \(A\) 的 tame 性使另一项可由有限个一参数族及有限个例外覆盖。对每个候选族，给出同构的参数对组成可构造集，这是由加入可逆换基矩阵及其逆后投影得到的。向一参数一侧投影的纤维有限，故此集维数至多一。有限个这样的集不能覆盖一个二维开集。

取商时只需膨胀。对有限维代数 \(D_0\) 的角 \(eD_0e\)，诱导 \(-\otimes_{eD_0e}eD_0\) 全忠实，因为取 \(e\)-部分后即得原模，故保持不可分解和区分同构类。张量在稠密开集上仍由正则矩阵描述，这里无须正合性。于是对角的商也有相同排除。

## 5. 无限维情形给出的完备局部代数

反设 \(B\) 无限维。删掉若干顶点，即模去由这些顶点生成的闭理想，取仍为无限维而顶点数最少的商 \(\Gamma\)。记 \(\mathfrak a=J(\Gamma)\)。和第 3 节相同，\(\Gamma\) 关于通常的根基幂完备分离，每一级截断有限维。任取保留的一个顶点 \(e\)。由于 \(\Gamma/\overline{\Gamma e\Gamma}\) 有限维，存在 \(d\ge1\) 使
\[
                 \mathfrak a^d\subseteq\overline{\Gamma e\Gamma}.
\]
写 \(\Delta=e\Gamma e,\ \mathfrak m=e\mathfrak a e\)。下面核实三个事实。

* \(\Delta\) 是完备局部代数，\(J(\Delta)=\mathfrak m\)，通常的 \(\mathfrak m\)-进拓扑等于从 \(\Gamma\) 继承的拓扑。确实，
\[
 e\mathfrak a^{1+(h-1)(d+1)}e
                 \subseteq\overline{\mathfrak m^h}\subseteq e\mathfrak a^h e .
\]
左边将 \(h-1\) 段 \(\mathfrak a^d\) 各用 \(\overline{\Gamma e\Gamma}\) 代替，段与段之间及两端各留一因子 \(\mathfrak a\)。因此 \(\mathfrak m/\overline{\mathfrak m^2}\) 有限维。取其基的提升，逐次在闭幂之商上作乘积展开，即得有限变量非交换形式幂级数代数到 \(\Delta\) 的满射。按前缀分组说明 \(\overline{\mathfrak m^h}=\mathfrak m^h\)，如第 3 节。
* \(e\Gamma\) 为有限生成左 \(\Delta\)-模。事实上 \(e\mathfrak a^{d+1}\subseteq\overline{\mathfrak m(e\Gamma)}\)，故可取有限个元生成模此闭子空间的商。逐次用这些元和 \(\mathfrak m\) 的生成元展开，余项在 \(\overline{\mathfrak m^h(e\Gamma)}\subseteq e\mathfrak a^h\) 中，系数在 \(\Delta\) 中收敛。故这些元在普通意义下生成。对 \(\Gamma e\) 同理。若 \(\Delta\) 有限维，则 \(\Gamma e\Gamma\) 也有限维且闭，因而 \(\Gamma\) 有限维，矛盾。
* \(\Delta\) 的每个有限维商均满足第 4 节的排除。因为该商杀掉某个 \(\mathfrak m^h\)，故为某个 \(e(\Gamma/\mathfrak a^N)e\) 的商，且 \(\Gamma/\mathfrak a^N\) 为 \(B_N\) 的商。

## 6. 局部角在一个形式幂级数环上有限生成

设 \(V=\mathfrak m/\mathfrak m^2,\ W=\mathfrak m^2/\mathfrak m^3\)。考虑乘法满射 \(V\otimes_k V\to W\)。我们证明存在 \(a\in V\) 使
\[
                              a V=W .                           \tag{2}
\]
只用到 [Ringel, The representation type of local algebras, §3](https://noah.nrw/ubbihs/download/pdf/5112016) 中的三个小商，具体参数族在附录中核实。这里不需要该文的完备局部代数分类。

若 \(\dim V\ge3\)，模去 \(\mathfrak m^2\) 再保留三支环箭就得到附录 (a)，矛盾。若 \(\dim W\le1\)，(2) 由乘法满性成立。故设 \(\dim V=2,\ \dim W\ge2\)。

若 \(\dim W\ge3\)，二次关系空间至多一维。若为零或由一个纯张量 \(u\otimes v\) 生成，可以加关系使二次关系空间成为 \(V\otimes k v\)，前一种情况任取 \(v\ne0\)。模去三次幂后即得附录 (b)。若由一个秩二张量 \(q\) 生成，则取非零 \(\eta\in V^*\) 使 \((\eta\otimes\eta)q=0\)，这只用到 \(k\) 代数闭。在基 \(x,y\) 下令 \(\eta(x)=0,\eta(y)=1\)。于是 \(q=\lambda x^2+\mu xy+\gamma yx\)，且 \(\mu\gamma\ne0\)。加上 \(x^2=0\) 并模去三次幂就得到附录 (c)。这两种商都与第 4 节矛盾。

剩下 \(\dim V=\dim W=2\)。若 (2) 不成立，则所有左乘映射 \(V\to W\) 的秩至多一。取两个像张成 \(W\) 的左乘映射。若它们的核不同，则它们的和可逆，矛盾。所以它们有共同的核 \(kv\)，且已张成左乘空间。二次关系空间遂为 \(V\otimes kv\)，又得到附录 (b)。这证明了 (2)。

仍用 \(a\) 表示在 \(\mathfrak m\) 中的提升。因根基伴随分次代数由一次生成，(2) 右乘任意多的一次元给出
\[
         \mathfrak m^{j+1}=a\mathfrak m^j+\mathfrak m^{j+2}
                                \qquad (j\ge1).
\]
若 \(a\) 幂零，则伴随分次在高次为零，由分离性知 \(\Delta\) 有限维，矛盾。因此 \(R=k[[t]]\to\Delta,\ t\mapsto a\) 单射。取 \(V\) 的基的提升，连同 \(1\) 一起生成左 \(R\)-模 \(\Delta\)。事实上每一级 \(\mathfrak m^j/\mathfrak m^{j+1}\) 由 \(a^{j-1}\) 左乘这些提升的像张成，逐次展开后由完备性即可。这里 \(a\) 无须在 \(\Delta\) 的中心。

## 7. 将局部模送回 \(A\)

由第 5、6 节，\(e\Gamma\) 是有限生成左 \(R\)-模，且含有自由子模 \(Re\)。将它模去 \(R\)-挠子模，得非零有限自由左 \(R\)-模 \(U\)。因为左乘 \(a\) 与右 \(\Gamma\)-作用交换，\(U\) 仍是右 \(\Gamma\)-模。由 \(a(e\Gamma)\subseteq e\mathfrak a=(e\Gamma)\mathfrak a\)，有 \(tU\subseteq U\mathfrak a\)。令
\[
                       U_n=U/t^nU .
\]
这些都是有限维 \(\Gamma\)-模，因而是 \(\mathcal H\) 的对象。它们的长度为 \(n\operatorname{rank}_R U\)，而顶的维数至多为 \(\operatorname{rank}_R U\)。注意第 3 节中 \(U_n\) 所在的截断范畴的指标未必是 \(n\)。

令 \(M_n=G U_n\)，用 \(G\) 作用于乘 \(t\) 的态射赋予它 \(R/(t^n)\)-模结构。由于 \(G\) 正合，
\[
       M_n/t^jM_n\cong M_j\quad(1\le j\le n),\qquad
       \dim_k M_n=n\dim_k M_1 .
\]
这里的同构来自自然投影。故 \(M_n\) 在 \(R/(t^n)\) 上自由，可逐次提升 \(M_1\) 的一组基得到相容的基。于是 \(M=\varprojlim M_n\) 是有限自由 \(R\)-模，带有右 \(A_R\)-模结构，且 \(M_n=M/t^nM\)。由第 2 节的满性，
\[
 \dim_k\underline{\operatorname{Hom}}_A(M_n,X_i)
       \ \le\ \dim_k\operatorname{Hom}_{\mathcal H}(U_n,L_i)
       \ \le\ \operatorname{rank}_R U .                        \tag{3}
\]

## 8. 泛纤维必须投射

令 \(K=k((t))\)。对固定的 \(A\)-模 \(X\)，有
\[
 \dim_k\underline{\operatorname{Hom}}_A(M_n,X)
       \ \ge\ n\dim_K\underline{\operatorname{Hom}}_{A_K}(M_K,X_K).
                                                               \tag{4}
\]
确实，令 \(R_n=R/(t^n)\)。取最高次系数给出 \(D_kR_n\cong R_n\) 作为 \(R_n\)-模，故左侧的态射空间同构于 \(\underline{\operatorname{Hom}}_{A_{R_n}}(M_n,X_{R_n})\)。这是限制标量与余诱导的伴随，两函子都保持投射。

在 \(R\) 上，普通 Hom 由一组线性方程的核给出，经投射分解的部分由
\[
  \operatorname{Hom}_{A_R}(M,A_R)\otimes_R
  \operatorname{Hom}_{A_R}(A_R,X_R)\longrightarrow\operatorname{Hom}_R(M,X_R)
\]
的像给出。由于 \(A\) 为 Frobenius 代数，第一因子同构于 \(\operatorname{Hom}_R(M,R)\)，且与这里两种基变换相容。第二因子就是 \(X_R\)。所以两个矩阵在 \(K\) 和 \(R_n\) 上都计算相应的核、像。在 \(R\) 上取 Smith 标准形，模 \(t^n\) 的核维数至少是泛核维数的 \(n\) 倍，像维数至多是泛秩的 \(n\) 倍。相减即得 (4)。

由 (3)、(4)，\(\underline{\operatorname{Hom}}_{A_K}(M_K,(X_i)_K)=0\) 对所有 \(i\) 成立。若 \(M_K\) 非投射，则相同维数的表示簇中存在一个 \(K\)-点，使全部这些稳定 Hom 为零且稳定自同态空间非零。这是有限个矩阵秩条件。对自同态用同一个 Frobenius 同构，令源和靶同时变化即可。因 \(k\) 代数闭，这个非空可构造集有 \(k\)-点，违反弱生成性。故 \(M_K\) 投射。

## 9. 截断的稳定同构类最终不变

将 \(1_{M_K}\) 经一个有限自由 \(A_K\)-模分解并清去两边的分母，得到 \(A_R\)-映射
\[
        M\xrightarrow{i} P=A_R^h\xrightarrow{p}M,\qquad
                              pi=t^a1_M .
\]
因为 \(M\) 在 \(R\) 上自由，\(i\) 为单射。对于 \(n\ge a,\ n\ge1\)，把下列模看成普通 \(A\)-模，允许无限维。令
\[
   V_n=(M\oplus P)/\{(t^n x,-i x):x\in M\}.
\]
一方面，\(0\to P\to V_n\to M_n\to0\) 分裂。事实上 \(P\) 在 \(A\) 上自由且内射，自入射 Artin 代数上的任意自由模内射也可直接由 Baer 判据及右理想有限生成得到。另一方面，由 \(t^n1_M=t^{n-a}pi\)，变换 \((x,y)\mapsto(x+t^{n-a}p(y),y)\) 给出
\[
                    M_n\oplus P\cong V_n\cong M\oplus P/iM .
\]
因此全部这样的有限维 \(M_n\) 稳定同构。这里没有消去无限直和。比较两个 \(n\) 的同构并投影到有限维项，复合与恒等之差经自由模 \(P\) 分解，因源有限生成，实际经某个有限自由直和项分解。

由第 2 节，\(U_n\) 的所有稳定像非零的不可分解直和项及其重数由 \(\pi U_n\) 决定。因此这些直和项的总长度最终固定。其余直和项只有有限个同构类，而所有不可分解直和项的总个数至多是顶的维数，由第 7 节一致有界。故 \(U_n\) 的总长度有界。这与 \(\operatorname{length}U_n=n\operatorname{rank}_R U\) 矛盾。由此 \(B\) 有限维。

## 10. 有限维时的生成性

现在 \(G:\mathrm{mod}\,B\to\mathrm{mod}\,A\) 由有限维双模张量给出，故有右伴随。对任意 \(A\)-模 \(M\)，右伴随的余单位在稳定范畴中给出 \(M\) 的右 \(\mathcal F\)-逼近，因为从任意 \(G U\) 出发的普通映射均经余单位分解。因此可取右极小逼近，并补成三角
\[
                        F\xrightarrow{f} M\to Y\xrightarrow{w}F[1].
\]
给定 \(T\in\mathcal F\) 和 \(h:T\to Y\)，以 \(wh\) 作连结映射得到三角 \(F\to V\to T\to F[1]\)，并有到原三角的态射，其中 \(F\) 上为恒等。由扩张封闭性 \(V\in\mathcal F\)，故 \(V\to M\) 经 \(f\) 分解。由右极小性，\(F\to V\) 分裂，故 \(wh=0\)。于是 \(h\) 经 \(M\) 分解，再用逼近性得 \(h=0\)。故 \(\operatorname{Hom}(\mathcal S,Y)=0\)。由 Serre 对偶及弱生成性，\(Y=0\)。这证明了定理。

还有一个交叉检查。由 (1) 及弱生成性，\(B\) 上任一投射模 \(Q\) 满足 \(\Omega\pi Q=0\)，所以 \(\pi Q=0\)。取各 \(L_i\) 的投射盖便得 \(\Omega X_i\in\mathcal F\)。这时也可直接用 weak SMS 稿件的移位判据（finite-weak-sms-biserial-261213.tex，包外引用），结合 [Jin, Theorem 5.3](https://arxiv.org/pdf/1812.03737) 得生成性。

## 附录. 三种根基立方零商的二维参数族

本节按 [Ringel, §§3.1–3.4](https://noah.nrw/ubbihs/download/pdf/5112016) 的矩阵构造，明确写出第 4 节所需的二维族。这里用左作用，乘积 \(XY\) 表示先作 \(Y\) 后作 \(X\)，取 \(k\)-对偶即得右模族。把两个参数记为 \(s,t\)，要求 \(s\ne t\)，置 \(W=k^2,\ D=\operatorname{diag}(s,t),\ U=k(1,1)\subset W\)。保持 \(U\) 且与 \(D\) 交换的自同态只有标量。这样的三元组 \((W,U,D)\) 的同构类只允许交换 \(s,t\)。

**(a).** 三环箭根平方零。在 \(k^2\) 上取 \(E_{12},sE_{12},tE_{12}\)，即可。

**(b).** 对 \(X^2=YX=XY^2=Y^3=0\)，取 \(U\oplus W\oplus W\)。\(Y\) 依次为包含和恒等，\(X\) 仅从中间一项到最后一项作用为 \(D\)。在 \(\ker Y\) 上，子空间 \(Y^2M\) 和映射 \(XY^{-1}\) 恢复 \(U,D\)，这里 \(XY^{-1}\) 表示先取任一 \(Y\)-原像再作 \(X\)。若一个幂等元在 \(\ker Y\) 上为零，则它的像也为零，因为任一非零 \(Y\)-稳定子空间都与 \(\ker Y\) 有非零交。因此该模不可分解。取对偶也处理相反的关系。

**(c).** 对 \(X^2=XY-\alpha YX=Y^2X=Y^3=0,\ \alpha\ne0\)，取六份 \(W\) 和一份 \(U\)。记各份为 \(a,b,c,d,e,f,u\)。非零箭如下，未标注者为恒等。
\[
       Y:a\to c\to e,\ b\to d\to f,\qquad
       X:b\to c,\ d\xrightarrow{\alpha}e,\ a\xrightarrow{D}f,\
                         u\lhook\joinrel\longrightarrow e .
\]
关系直接成立。子空间 \(YXM=e\) 中的 \(X\ker Y\) 就是 \(U\)。在 \(e\) 上，依次取 \(Y^2\)-原像、作 \(X\)、取 \(Y^2\)-原像、作 \(YX\)，得到 \(D\)。第一次原像的任意性经 \(X\) 只引入 \(e\) 中的项，而 \(YX\) 杀掉 \(e\) 的 \(Y^2\)-原像，第二次的任意性也被杀掉。因此任何自同态在 \(e\) 上为标量。若幂等元在 \(e\) 上为零，则由 \(YX\) 得像中无 \(b\) 分量，故由 \(Y^2\) 得它在 \(f\) 上也为零。再由 \(X:u\to e\) 得它在 \(\ker Y=e\oplus f\oplus u\) 上为零。由 \(Y\) 幂零得它为零。由此模不可分解，同构也必须保持恢复出的三元组。
