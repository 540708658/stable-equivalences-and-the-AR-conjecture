# 一般交换局部自入射代数上的二周期稳定砖

2026 年 12 月 15 日。以下从[第 93 篇](稳定AR猜想-交换局部完全交上的稳定砖与上同调变量的形式换元.md) §4 的自由代数构造出发。这里给出独立证明，不需要其余各节的 Čech 比较或完全交上的上同调算子。

**定理。** 设 \(k\) 为域，\(A\) 为有限维交换局部自入射 \(k\)-代数，剩余域为 \(k\)。取极小表示
\[
        A=Q/I,\qquad Q=k[[X_1,\ldots,X_r]],\qquad
        \mathfrak n=(X_1,\ldots,X_r),\quad I\subseteq\mathfrak n^2 .
\]
若存在无投射直和项的有限模 \(M\)，使得
\[
                 \underline{\operatorname{End}}_A(M)=k,\qquad
                         \Omega^2 M\cong M ,
\]
则
\[
                       r\le s:=\dim_k I/\mathfrak n I\le 2 .
\]
这里允许周期为一，底域的特征任意。若 \(k\) 代数闭，条件中的稳定端环等于 \(k\) 就是稳定砖条件。

**进一步的结论。** §7 对任意有限周期给出沿偶合冲轨道的稳定 Hom 总维数下界。§8 在特征零时将上面的结论推广到所有周期稳定砖。在正特征时，最小偶周期大于二的稳定砖还须满足 (12) 的整除条件。

**思路。** 在无界完全分辨率上同时改变全部 \(s\) 个关系的系数。引入一个闭的二次生成元，初值为周期同构。把这个生成元与微分一起改变，便可在不要求各零伦二周期的情况下保持曲率关系。由于一次自扩张空间只有一维，模一个标量方程后微分的改变可由换基消去。在同一个下标上比较微分平方的一次关系系数，二次自扩张空间的一维性又使改变后的周期同构在顶上只有一个公共标量。取行列式再添一个方程即得有限长度商，故至多有两个关系。

## 1. 完全分辨率与次数

设 \(A\) 非半单，否则不存在所述 \(M\)。写 \(\mathfrak m=J(A)\)，\(x_i\) 为 \(X_i\) 的像。取 \(I\) 的极小生成元 \(f_1,\ldots,f_s\)。取 \(M\) 的极小投射分辨率开头两步，经给定的 \(\Omega^2M\cong M\) 拼接，得到严格二周期的极小完全自由分辨率 \(P\)。取同调下标，\(d_n:P_n\to P_{n-1}\)，\(\operatorname{coker}d_1=M\)，固定 \(P_n=P_{n-2}\) 和 \(d_n=d_{n-2}\)。令 \(\eta:P_n\to P_{n-2}\) 在每个位置为恒等。微分和周期同构的上标分别是一和二。

记
\[
 \mathcal D^j=\prod_{n\in\mathbb Z}\operatorname{Hom}_A(P_n,P_{n-j}),\qquad
          \delta C=dC-(-1)^j Cd .
\]
所有同伦和换基均在这个无界映射复形中取，不预先要求二周期。由极小完全分辨率的比较和稳定 Serre 对偶，
\[
  H^2\mathcal D=k\cdot[\eta],\qquad
  H^1\mathcal D\cong \underline{\operatorname{Hom}}_A(M,\Omega^{-1}M)
            \cong \underline{\operatorname{Hom}}_A(M,\Omega M)
            \cong D_k\underline{\operatorname{End}}_A(M)\cong k .       \tag{1}
\]
第二处用 \(\Omega^{-1}M\cong\Omega M\)。对偶可用对称性，因为有限维交换局部自入射代数是对称代数。也可直接取 \(P\) 各项的完美迹配对，在 \(\operatorname{Hom}_A(P,M)\) 与 \(\operatorname{Hom}_A(M,P)\) 之间取对偶。后者在 \(P_0\) 处的同调为到 \(\ker d_0=\Omega M\) 的映射模去经投射分解者，由此得到零次稳定端环的对偶。

由于乘 \(x_i\) 在稳定端环中为幂零标量，存在 \(h_i\in\mathcal D^{-1}\) 满足 \(\delta h_i=x_i\,1\)。这里只用到完全分辨率上的通常零伦。每个 \(\delta\)-边界在各顶上的矩阵都是零，因为 \(d_n\) 的所有条目都在 \(\mathfrak m\) 内。

## 2. 同时改变微分和二次生成元

取以 \(Q\) 为中心系数的自由结合分次代数
\[
 \mathcal W=Q\langle H_1,\ldots,H_r,Z\rangle,\qquad
 |H_i|=-1,\quad |Z|=2,\qquad
 \partial H_i=X_i,\quad \partial Z=0,\quad\partial Q=0 .
\]
这里 \(Z\) 与 \(H_i\) 不要求交换。对 \(a\ge1\) 有
\[
     \ker\partial\cap\mathfrak n^a\mathcal W
                              \subseteq\partial(\mathfrak n^{a-1}\mathcal W).
                                                                        \tag{2}
\]
事实上在自由字代数上取次数一的导子 \(\iota_i\)，只将 \(H_i\) 送到 \(1\)，其余字母送到零。它们平方为零、两两反交换，且 \(\iota_i L_{H_j}+L_{H_j}\iota_i=\delta_{ij}\)。先分成 \(\ker\iota_1\oplus H_1\ker\iota_1\)，再在核内对其余字母同样分解。得到有序无重复的 \(H\) 字乘公共核的直和。于是 \(\partial=\sum_i X_i\iota_i\) 是若干带移位的 Koszul 微分的直和。在每个直和项中，系数次数 \(a'\ge a\) 的齐次圈由系数次数 \(a'-1\) 的元给出，因多项式 Koszul 同调只余系数零次的 \(k\)。按 \(X\) 的次数合并即可。虽有正负两种字母次数，每个输入只有有限个字，分解到公共核所用的运算次数有限，所以原像也只需有限个字。

令 \(u_1,\ldots,u_s\) 为互相交换的零次形式变量，\(K=k[[u_1,\ldots,u_s]]\)，\(\mathfrak a=(u_1,\ldots,u_s)\)，\(F=\sum_j u_j f_j\)。在 \(\mathcal W[[u_1,\ldots,u_s]]\) 中求
\[
 \begin{gathered}
     B\in\mathfrak a\,\mathfrak n\,\mathcal W^1[[u]],\qquad
     Z'\in Z+\mathfrak a\,\mathcal W^2[[u]],\\
             \partial B+B^2=F Z',\qquad
             \partial Z'+[B,Z']=0 .                                     \tag{3}
 \end{gathered}
\]
记 \(D_B=\partial+[B,-]\)，误差分别为 \(E=\partial B+B^2-F Z'\) 及 \(G=D_B Z'\)。直接用带号的导子公式给出
\[
              D_B E=-F G,\qquad D_B G=[E,Z'] ,
\]
第二式使用 \([F Z',Z']=0\)。这正是必须同步修改 \(Z\) 的地方。

设两式已解至模 \(\mathfrak a^m\)，其中 \(m\ge1\)。因 \(F,B\) 无常数项，\(E\) 的第 \(m\) 阶系数均为圈，且在 \(\mathfrak n^2\mathcal W\) 中。由 (2) 选系数在 \(\mathfrak n\) 中的 \(B_m\) 消去这一阶。现在 \(E\) 已在 \(\mathfrak a^{m+1}\) 中，故更新后的 \(G\) 的第 \(m\) 阶系数也均为圈，且在 \(\mathfrak n\mathcal W\) 中。再用 (2) 补 \(Z'_m\)。它不改变刚消去的 \(E\) 的第 \(m\) 阶系数，因为 \(F\in\mathfrak a\)。由初值 \(B=0,\ Z'=Z\) 递归即得 (3)。

将 \(H_i,Z\) 分别代为 \(h_i,\eta\)，对 \(Q\) 取商到 \(A\)，得到到 \(\mathcal D\) 的 dg 代数映射。仍用 \(B,Z'\) 记像。此时 \(F=0\)，故
\[
                  (d+B)^2=0,\qquad [d+B,Z']=0 .                        \tag{4}
\]
这里 \(B\) 的每项都是根基矩阵。

## 3. 只需模去一个标量方程

在 \(k\)-向量空间复形 \(\mathcal D\) 上取同调代表的包含 \(j\)、投影 \(p\) 和次数 \(-1\) 的同伦 \(h\)，满足
\[
                       \delta h+h\delta=1-jp,\qquad pj=1.
\]
可在每个次数分别选边界在圈中的补空间、圈在全空间中的补空间，再对后一个补空间上的微分取逆。无界及直积并不影响向量空间的分裂。规定 \(j[\eta]=\eta\)。这些线性操作先在 \(\mathcal D\) 上取定，再逐个 \(u\) 单项式作用，不涉及无穷个下标的逐项求和。

取
\[
                 U=1-h(BU)\in 1+\mathfrak a\,\mathcal D^0[[u]] .
\]
因 \(B\in\mathfrak a\)，此式逐阶唯一确定 \(U\)，且 \(U\) 可逆。令 \(R_1=\delta U+BU\)。由 (4)，
\[
 \delta(BU)=-B^2U-B\delta U=-B R_1,\qquad
                R_1=jp(BU)-h(BR_1).
\]
根据 (1)，固定 \(H^1\mathcal D\) 的基元 \(\xi\)，可写 \(p(BU)=\omega\xi\)，其中 \(\omega\in\mathfrak a\)。算子 \(T\mapsto h(BT)\) 严格提高 \(\mathfrak a\)-阶，故 \(1+h(B\cdot)\) 可逆，且逆仍为 \(K\)-线性。于是 \(R_1\in\omega\mathcal D^1[[u]]\)。

下文用 \(R=K/(\omega)\)。在模 \(\omega\) 后的矩阵上，有
\[
             (d+B)U=Ud,\qquad C:=U^{-1}Z'U,\qquad \delta C=0 .          \tag{5}
\]
这里及下文允许 \(\omega=0\)，也允许 \(R\) 有零因子。为说明最后一式给出怎样的顶矩阵，在模去 \(\omega\) 前先作
\[
                 C=jp C+\delta h C+h\delta C .
\]
由 (5)，最后一项为 \(\omega\) 的倍数。中项在各顶上为零。(1) 给出 \(jp C=a\eta\)，其中 \(a\in K,\ a(0)=1\)。故在模 \(\omega\) 后，每个位置都有
\[
          \overline U_{n-2}^{-1}\,\overline{Z'}_n\,\overline U_n
                             =a\,1_{P_n/\mathfrak mP_n}.                \tag{6}
\]
上划线仅表示再取模 \(\mathfrak m\)。严格周期已把 \(P_n\) 和 \(P_{n-2}\) 的顶用同一基写出。这里得到的是对全部位置共用的一个单位 \(a\)。没有预设约化或完成保持任意无界复形的同调，逐系数延拓的收缩恒等式就足够。

## 4. 只比较 \(I/\mathfrak n I\) 中的系数

把 \(d\) 的矩阵严格二周期地提升到 \(Q\)，记为 \(\widetilde d\)，条目在 \(\mathfrak n\) 中。将 \(h_i\) 的各项任意提升，周期映射 \(\eta\) 提升为原来的单位矩阵。由 (3) 的同一组自由字表达式得到 \(\widetilde B,\widetilde Z'\)。在 \(Q[[u]]\) 上有
\[
             (\widetilde d+\widetilde B)^2\equiv
                       \widetilde d^{\,2}+F\widetilde Z'
                                      \pmod{\mathfrak n I}.             \tag{7}
\]
确实，\([\widetilde d,\widetilde h_i]-X_i\) 的条目在 \(I\) 内，\([\widetilde d,\eta]=0\)。计算 \([\widetilde d,\widetilde B]\) 时与代入 \(\partial B\) 之间的每个误差都含一个 \(I\) 因子，而 \(B\) 的每个字系数本来就在 \(\mathfrak n\) 内。故所有误差均在 \(\mathfrak n I\) 中。这里不需要 \(\widetilde d^{\,2}\) 的各关系系数自身诱导链映射。

将 \(U\) 逐个系数提升到 \(Q\) 并模去 \(\omega\)。由 (5)，
\[
       (\widetilde d+\widetilde B)\widetilde U-\widetilde U\widetilde d
                                                          \in (I)
\]
逐矩阵位置成立。将差左乘 \(\widetilde d+\widetilde B\) 和右乘 \(\widetilde d\) 后相加，两项交叉项相消。由于这两个微分的每个条目均在 \(\mathfrak n\) 内，
\[
     (\widetilde d+\widetilde B)^2\widetilde U
                            \equiv\widetilde U\,\widetilde d^{\,2}
                                      \pmod{\mathfrak n I,\ \omega}.   \tag{8}
\]

固定一个 \(P_n\ne0\) 的位置，令 \(m=\operatorname{rank}_A P_n\)。在相应的周期基下写
\[
         \widetilde d_{n-1}\widetilde d_n
                        \equiv\sum_{j=1}^s f_j T_j
                                  \pmod{\mathfrak n I},\qquad
                       T_j\in\operatorname{Mat}_{m}(k).
\]
\(Q/\mathfrak n I\) 在 \(k\) 上有限维，其子空间 \(I/\mathfrak n I\) 以 \(f_j\) 的类为基。故先取形式系数再模 \(\omega\) 仍可按这组基比较，所用子模为 \((I/\mathfrak n I)\otimes_k R\)。由 (7)、(8) 得
\[
        T_j\overline U_n+u_j\overline{Z'}_n\overline U_n
                                      =\overline U_{n-2}T_j .
\]
左乘 \(\overline U_{n-2}^{-1}\)，用 (6)，即得
\[
       T_j-a u_j\,1_m=\overline U_{n-2}^{-1}T_j\overline U_n
                                       \qquad(1\le j\le s).             \tag{9}
\]
这是同时的左右换基。两侧换基矩阵未必互逆，不可直接使用相似不变量。

## 5. 两个方程与关系数

令 \(c=\det\overline U_n/\det\overline U_{n-2}\in R^\times\)，\(c(0)=1\)。取行列式给出
\[
       P_j(a u_j)=cP_j(0),\qquad P_j(z)=\det(T_j-z1_m)\in k[z].
\]
因为 \(m>0\)，\(P_j(z)-P_j(0)\) 的最高项是 \((-1)^m z^m\)。令 \(d_j\ge1\) 为它的最低非零次，写 \(P_j(z)-P_j(0)=z^{d_j}L_j(z)\)，其中 \(L_j(0)\ne0\)。于是
\[
                 u_j^{d_j}\in(c-1)R .
\]
这里仅用 \(a^{d_j}L_j(a u_j)\) 在局部环 \(R\) 中可逆。即使 \(T_j\) 奇异、一次项消失、特征整除 \(m\) 或 \(R\) 有幂零元，结论仍然成立。

取 \(c-1\) 的任一零常数项提升 \(\gamma\in K\)。商 \(K/(\omega,\gamma)\) 被所有 \(u_j^{d_j}\) 消去，故有限维。因此 \(s\le 2\)。给出一个不使用高度定理的证明。若 \(J\) 是 \(k[[t_1,\ldots,t_l]]\) 的真理想，由 \(b\ge1\) 个元生成，且商长为 \(e<\infty\)，则
\[
  \binom{N+l-1}{l}\ \le\
    \dim_k k[[t_1,\ldots,t_l]]/J^N
       \ \le\ e\binom{N+b-1}{b}.
\]
左式用 \(J^N\subseteq(t_1,\ldots,t_l)^N\)，右式沿 \(J^q/J^{q+1}\) 计数，它由 \(b\) 个生成元的 \(q\) 次单项式在剩余商上生成。令 \(N\) 增大得 \(l\le b\)。先用于 \((\omega,\gamma)\)，再用于 \(I\subset Q\)，得到 \(r\le s\le2\)，定理证毕。

## 6. 与完全交情形的衔接

若 \(r=2\)，则 \(s=2\)，此时 \(A\) 必为完全交。具体地，\(Q\) 为整环，\(f_1\) 为非零因子。若 \(f_2\) 在 \(Q/(f_1)\) 上为零因子，其核为非零的有限长度子模，因为该核被 \((f_1,f_2)\) 消去。于是 \(Q/(f_1)\) 有非零 socle。但关于 \(X_1,X_2\) 的 Koszul 复形计算给出此 socle 等于 \(\operatorname{Tor}^Q_2(k,Q/(f_1))=0\)，矛盾。\(r=1\) 时直接是截断多项式环。

因此非完全交的有限维交换局部自入射代数上，没有周期整除二的稳定砖。二变量的精确分类见[第 94 篇](稳定AR猜想-二变量完全交上的二周期稳定砖.md)。下面改用整条偶合冲轨道研究其他有限周期。一般非周期稳定砖不在这里的论证范围内。

## 7. 任意有限周期的必要条件

仍取开头的 \(k,A\)，只假设 \(M\) 无投射直和项、\(\underline{\operatorname{End}}_A(M)=k\) 且有有限周期。取 \(m\ge1\) 最小使 \(\Omega^{2m}M\cong M\)。这里容许最小正周期为奇数。取无投射项的代表，记
\[
          M_i=\Omega^{2i}M,\qquad W=\bigoplus_{i=0}^{m-1}M_i,\qquad
          b=\sum_{i=0}^{m-1}\dim_k\underline{\operatorname{Hom}}_A(M,M_i).
\]

**定理。** 有
\[
                      \dim_k I/\mathfrak n I\le b+1.                    \tag{10}
\]
若原极小完全分辨率上存在两项，其下标同奇偶而秩不同，则有更强的不等式 \(s\le b\)。特别地，当 \(r\ge3\) 时，任何周期稳定砖都满足
\[
      \sum_{i=1}^{m-1}\dim_k\underline{\operatorname{Hom}}_A(M,\Omega^{2i}M)
                                  \ge s-2\ge r-2 .
\]
所以整条偶合冲轨道不可能两两稳定正交。这一论证没有排除轨道上有非零交叉态射的周期稳定砖。

### 7.1. 只需对第一列做换基

取 \(M\) 的严格 \(2m\) 周期极小完全分辨率 \(P\)，令
\[
             \mathcal P^{(i)}_n=P_{n+2i},\qquad
             \mathcal P=\bigoplus_{i=0}^{m-1}\mathcal P^{(i)} .
\]
它是 \(W\) 的极小完全分辨率。次数二的同构 \(\eta:\mathcal P_n\to\mathcal P_{n-2}\) 将第 \(i\) 项按恒等送到第 \(i+1\) 项，下标模 \(m\)。选取各块的提升时仍令 \(\widetilde d\) 与 \(\eta\) 交换。乘 \(x_j\) 在每个 \(M_i\) 上都稳定为零，故可对 \(\mathcal P\) 用 §§1–2 的构造，得到 (3)、(4)。这里通过直和得到所需的闭二次同构。

取从 \(\mathcal P^{(0)}\) 到 \(\mathcal P\) 的无界映射复形，在它上面取 §3 的同调收缩。第一次同调的维数为
\[
       \dim_k\underline{\operatorname{Hom}}_A(M,W[1])
           =\dim_k\underline{\operatorname{Hom}}_A(W[1],\Omega M)
           =\dim_k\underline{\operatorname{Hom}}_A(W,\Omega^2 M)=b .
\]
第一步用稳定 Serre 对偶，第二步同时施以 \(\Omega\)。最后，
\(\underline{\operatorname{Hom}}_A(\Omega^{2i}M,\Omega^2M)\cong
\underline{\operatorname{Hom}}_A(M,\Omega^{2-2i}M)\)，而 \(1-i\) 遍历模 \(m\) 的全部指标。

以第零项的包含 \(i_0\) 代替 §3 的恒等，解 \(U_0=i_0-h(BU_0)\)。同样有
\[
        \delta U_0+B U_0=jp(BU_0)-h\big(B(\delta U_0+B U_0)\big).
\]
将 \(p(BU_0)\) 的 \(b\) 个坐标都置零，所得商环记为 \(R\)。则 \(U_0\) 是从 \(\mathcal P^{(0)}\) 到扰动后复形的链映射。对第 \(i\) 项，取
\[
              U_i=(Z')^i U_0\,\eta^{-i}|_{\mathcal P^{(i)}} .
\]
这是次数零的链映射。模参数理想后恰为第 \(i\) 项的包含，故合在一起的 \(U\) 为逐项同构，并满足 (5) 的第一个等式。无需令 \((Z')^m\) 事先等于原周期同构，也没有对另外的 \(m-1\) 列再加方程。

### 7.2. 顶矩阵上的根基滤过

令 \(\Lambda=H^0\operatorname{End}_A^\bullet(\mathcal P)=\underline{\operatorname{End}}_A(W)\)，\(J=\operatorname{rad}\Lambda\)，\(e_i\) 表示第 \(i\) 项的投影。各 \(M_i\) 互不同构且稳定端环为 \(k\)，故 \(\Lambda/J=k^m\)。具体地，异项之间往返的复合若非零，则为非零标量，强迫这两项同构。因此对角给出到 \(k^m\) 的代数满射，其核由异项映射组成。长度至少 \(m\) 的异项连乘重复经过某个点，重复段的复合为零，故核幂零。

固定一个下标 \(n\)，令 \(V=\mathcal P_n/\mathfrak m\mathcal P_n\)。由于边界在顶上为零，\(\Lambda\) 作用在 \(V\) 上。对 \(C=U^{-1}Z'U\) 有 \(\delta C=0\)，故 \(\eta^{-1}C\) 为零次闭映射。与 §3 相同，先逐项使用收缩公式再取参数商，得
\[
                     D=\bar\eta_n^{-1}\bar C_n
\]
来自 \(\Lambda\otimes_k R\) 的一个单位，模参数为恒等。其在 \((\Lambda/J)\otimes_k R\) 中的像记为 \((a_0,\ldots,a_{m-1})\)，每个 \(a_i\) 都是单位。因而 \(D\) 保持 \(J^l V\otimes_k R\)，并在每一相邻商的 \(e_i\) 部分上为 \(a_i\) 倍恒等。

像 §4 那样记 \(T_j:V\to\mathcal P_{n-2}/\mathfrak m\mathcal P_{n-2}\) 为关系系数，置 \(L_j=\bar\eta_n^{-1}T_j\)。若 \(G\) 是零次闭映射，则对其作任意提升，\([\widetilde d,\widetilde G]\) 的条目在 \(I\) 中，故 \([\widetilde d^{\,2},\widetilde G]\) 的条目在 \(\mathfrak n I\) 中。比较得
\[
                  T_j\bar G_n=\bar G_{n-2}T_j,\qquad
                  L_j\bar G_n=(\overline{\eta^{-1}G\eta})_n L_j .
\]
共轭 \(G\mapsto\eta^{-1}G\eta\) 给出 \(\Lambda\) 的自同构，保持 \(J\)，并将 \(e_i\) 送到 \(e_{i-1}\)。故各 \(L_j\) 保持上述滤过，在相邻商上只从第 \(i\) 块送到第 \(i-1\) 块。此处没有把 \(T_j\) 本身看作链映射。

### 7.3. 行列式中的各个系数

(7)、(8) 的比较仍成立。用 \(\bar C_n=\overline U_{n-2}^{-1}\overline{Z'}_n\overline U_n\)，在两端用 \(\bar\eta_n\) 取同一组坐标，得到
\[
       L_j-u_jD=(\bar\eta_n^{-1}\overline U_{n-2}^{-1}\bar\eta_n)
                         L_j \overline U_n,\qquad
               \det(L_j-u_jD)=c\det L_j,                                \tag{11}
\]
其中 \(c=\det\overline U_n/\det\overline U_{n-2}\) 与 \(j\) 无关。为取最低非零次，需要排除 \(D\) 的非标量部分使原来为零的低次系数重新出现。

置 \(N_i=\dim e_iV,\ N=\sum_iN_i\)。在适合 \(J^l V\) 的基上，\(\det(L_j-zD)\) 是相邻商上相应行列式的积。逐层按 \(e_i\) 分块。在行列式展开的任一非零项中，每个列指标或者在本块取对角项 \(-za_i\)，或者沿圈取 \(L_j\) 的一项。由于各块的行、列数相等，沿圈流入与流出每块的个数相同，故每层沿每条边取到的个数相同。将各层相加，若 \(z\) 的次数为 \(q\)，这个共同总数必为 \(d=(N-q)/m\)。于是
\[
 [z^q]\det(L_j-zD)=
    \left(\prod_{i=0}^{m-1}a_i^{N_i-d}\right)[z^q]\det(L_j-z1_V)
\]
对可能出现的 \(q\) 成立，若 \(d\) 不是非负整数或超过某个 \(N_i\)，两侧系数都为零。关键是每项所乘的单位只由 \(q\) 决定，包括不同层的项相加时也一样。若 \(m=1\)，这就是标量情形。

取 \(q_j\) 为 \(\det(L_j-z1_V)\) 的最小严格正的非零项次数，最高项保证存在。上式表明换成 \(D\) 后这个系数仍为单位，更低的正次项仍为零。由 (11) 即得 \(u_j^{q_j}\in(c-1)R\)。与 §5 同样，\(b+1\) 个方程给有限长度商，故 \(s\le b+1\)。

若下标同奇偶的项秩不同，选这一奇偶性的 \(n\)。此时 \(N_i\) 并非全相等，\(L_j\) 从各块送到前一块，故 \(\det L_j=0\) 对所有 \(j\) 成立。于是上述证明直接给 \(u_j^{q_j}=0\) 于 \(R\)，无需再模 \(c-1\)，得 \(s\le b\)。这也适用于同一位置所有 \(T_j\) 均奇异的情况。更一般地，若所有使 \(\sum_j w_j T_j\) 奇异的 \(w\in k^s\) 张成 \(k^s\)，将 (11) 的矩阵等式按一组这样的基取线性组合，每次得到相应 \(\sum_j w_j u_j\) 的某个幂为零，仍有 \(s\le b\)。

## 8. 特征零时排除任意有限周期

**定理。** 继续用 §7 的记号。若 \(r\ge2,\ m>1\)，令 \(\beta_j=\operatorname{rank}_A P_j\)。则
\[
                    \sum_{i=0}^{m-1}\beta_{n+2i}=0\quad\text{在 }k\text{ 中}
                                        \qquad(n\in\mathbb Z).           \tag{12}
\]
因而在特征零时，任一周期稳定砖的周期都整除二，进而 \(s\le2\)。若 \(r\ge3\)，不存在任何周期稳定砖。在特征 \(p>0\) 时，(12) 要求 \(p\) 整除每种奇偶在一周期内的自由秩之和。

这里只沿用 §7.2 对关系系数与根基滤过的计算，不依赖 §7.3 的行列式。

### 8.1. 剩余域不可能周期

先验证 \(r\ge2\) 时 \(k\) 的极小分辨率的秩无界。取 \(f_j=\sum_l X_l a_{lj}\)，\(a_{lj}\in\mathfrak n\)。令 \(V\) 以 \(e_l\) 为基。在 \(A\otimes_k\bigwedge V\) 上取 Koszul 微分 \(\partial e_l=x_l\)，令 \(c_j=\sum_l\bar a_{lj} e_l\)。再张量基为 \(z^{(a)},\ a\in\mathbb N^s\) 的分次向量空间，\(\deg z^{(a)}=2|a|\)，记 \(\ell_j\) 为第 \(j\) 个指标减一，遇到负指标时取零。所得非负下标自由复形 \(L\) 的微分为
\[
                       d_L=\partial+\sum_j L_{c_j}\ell_j .
\]
在 \(Q\) 上按上述表达式提升后，平方为 \(\sum_j f_j\ell_j\)。这里不要求 \(L\) 正合。

令 \(F:L\to P(k)\) 为向 \(k\) 的普通极小自由分辨率的比较映射，零次为恒等。它逐次存在，因为是靶复形在正次正合，且零次的增广核为一阶微分的像。将靶微分提升，写其平方模 \(\mathfrak n I\) 的第 \(j\) 个系数为 \(T_j(k)\)。由 \(\widetilde d_{P(k)}\widetilde F-\widetilde F\widetilde d_L\) 在 \(I\) 内及两端微分极小，比较微分平方给出
\[
                   T_j(k)\bar F_n=\bar F_{n-2}\ell_j .
\]
在外次零且 \(|a|=l\) 的部分，对任一线性关系依次作用对应 \(a\) 的 \(l\) 个降指标算子，最后 \(\bar F_0=1\) 逐个读出系数为零。故
\[
                     \beta_{2l}(k)\ \ge\ \binom{s+l-1}{l}.
\]
不需要各 \(T_j(k)\) 在全部顶空间上交换，只需按固定次序相乘。因 \(s\ge r\ge2\)，上述下界趋于无穷。故当 \(M\) 周期时，任何合冲 \(\Omega^jM\) 均不与 \(k\) 同构。

### 8.2. 零伦跨过一周期的差

回到单个 \(M\) 的严格 \(2m\) 周期完全分辨率 \(P\)。在每个位置取同一周期的微分提升。记其平方模 \(\mathfrak n I\) 的系数为
\[
              T_{j,n}:V_n\to V_{n-2},\qquad V_n=P_n/\mathfrak mP_n ,
                         \quad T_{j,n+2m}=T_{j,n}.
\]
取 \(\delta h_l=x_l\)。令 \(\Delta\) 表示平移 \(2m\) 个下标后减去原映射。因为 \(2m\) 为偶数且 \(d\) 严格周期，\(\Delta\) 与 \(\delta\) 交换。因此 \(\Delta h_l\) 是上标 \(-1\) 的闭映射。

任一上标 \(-1\) 的闭映射在各顶上的作用均为零。确实，在任一位置它诱导 \(v:N\to\Omega N\)，其中 \(N=\Omega^n M\)。给定 \(a:\Omega N\to k\)，与 \(a v\) 作稳定 Serre 配对的映射为 \(b:k\to\Omega N\)。因 \(\Omega N\) 为稳定砖且不与 \(k\) 同构，\(ba\) 必稳定为零，否则 \(k\) 包含 \(\Omega N\) 为稳定直和项。因此 \(a v\) 稳定为零。因 \(N\) 无投射项，经投射分解的 \(N\to k\) 已实际为零，所以 \(v\) 在顶上为零。特别 \(\overline{\Delta h_l}=0\)。

如 §8.1 取 \(a_{lj}\)。映射
\[
            k^s\longrightarrow H^{-1}\operatorname{End}_A^\bullet(P),
   \qquad w\longmapsto\left[\sum_l\left(\sum_j w_j\bar a_{lj}\right) h_l\right]
\]
的靶由稳定 Serre 对偶为一维。因 \(s\ge2\)，在核中取 \(w\ne0\)，记 \(a_l=\sum_j w_j a_{lj}\)。于是有上标 \(-2\) 的 \(q\) 满足
\[
                       \delta q=\sum_l\bar a_l h_l .
\]
不要求 \(q\) 周期。设 \(\bar a_l=\sum_t x_t c_{tl}\)，则
\[
               Q'=\Delta q-\sum_{t,l} c_{tl}\,h_t\,\Delta h_l
\]
是上标 \(-2\) 的闭映射，因为 \(\delta(\Delta h_l)=0\)。被减项在顶上为零。记 \(Q_n=\bar q_n:V_n\to V_{n+2}\)，故
\[
                  \overline{Q'}_n=Q_{n+2m}-Q_n .                         \tag{13}
\]

### 8.3. 取迹与首尾项

将 \(\delta q=\sum_l\bar a_l h_l\) 提升并再作用一次带号微分。因 \(d\) 极小且 \(a_l\in\mathfrak n\)，有
\[
                [\widetilde d^{\,2},\widetilde q]
                      \equiv\sum_j w_j f_j\,1
                                      \pmod{\mathfrak n I}.
\]
所以对每个下标，
\[
             T_{j,n+2} Q_n-Q_{n-2} T_{j,n}=w_j\,1_{V_n}.                \tag{14}
\]
这里没有把 \(T_j\) 当作闭映射。对同一奇偶的 \(m\) 个位置 \(n,n+2,\ldots,n+2m-2\) 分别取迹再相加，用矩形矩阵的 \(\operatorname{Tr}(AB)=\operatorname{Tr}(BA)\)，得
\[
  w_j\sum_{i=0}^{m-1}\beta_{n+2i}
       =\operatorname{Tr}\!\left(T_{j,n}(Q_{n+2m-2}-Q_{n-2})\right)
       =\operatorname{Tr}\!\left(T_{j,n}\overline{Q'}_{n-2}\right).     \tag{15}
\]

证明右边为零。按照 §7.2 用位置 \(n-2\) 组成
\(V=\bigoplus_{i=0}^{m-1}V_{n-2+2i}\)，带有 \(\Lambda\) 的作用。将 \(Q'\) 看成从 \(\mathcal P^{(0)}\) 到 \(\mathcal P^{(1)}\) 的零次闭映射，在其余列补零。由于 \(m>1\)，这两个不可分解项不同构，故该矩阵代表 \(J\) 中的元素。它在顶上仅有从第零块到第一块的 \(\overline{Q'}_{n-2}\)，将 \(J^lV\) 送入 \(J^{l+1}V\)。而 §7.2 的 \(L_j\) 保持这些层，从第一块到第零块恰是 \(T_{j,n}\)。两者的复合严格提高根基滤过，故幂零，迹为零。此复合仅有的非零可能块为第零块的对角项，即 (15) 右边所用的矩阵。

取 \(w_j\ne0\) 即得 (12)。在特征零下自由秩之和为正，不可能消失。于是仅余 \(m=1\)，回到 §§1–5。若 \(r=1\)，截断多项式环的不可分解模直接由 Jordan 块给出，周期本就整除二。

这个证明中若直接把 \(q\) 当作周期零伦，(15) 会漏掉首尾项。二周期时第零块与第一块为同一项，以上根基论证不能用，确需另证。
